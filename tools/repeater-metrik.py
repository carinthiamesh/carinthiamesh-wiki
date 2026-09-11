#!/usr/bin/env python3
"""Kennzahlen der Repeater-Auswertung aus der Karten-API neu rechnen.

Hintergrund: Die Paketzahl von map.carinthiamesh.com misst zu grossen Teilen
die Naehe zum naechsten Observer, nicht den Netznutzen. Dieses Skript zieht die
Rohdaten und rechnet die Groessen, die auf /repeater-auswertung stehen:

  weiter  Pakete, bei denen nach dem Repeater noch ein weiterer Repeater
          im aufgeloesten Pfad kommt -- also jemand seine Aussendung
          aufgegriffen und weitergetragen hat
  direkt  Pakete, bei denen er an erster Stelle im Pfad steht -- also einen
          Absender unmittelbar gehoert hat
  letzt   Pakete, bei denen er letzter Sender vor einem Observer war -- das
          ist die Groesse, die die Kartenzahl aufblaeht

Aufruf:
    python3 tools/repeater-metrik.py                 # 24 h
    python3 tools/repeater-metrik.py --stunden 48
    python3 tools/repeater-metrik.py --knoten AT-SP-oe8dle-Repeater
"""
import argparse
import collections
import datetime
import json
import re
import sys
import urllib.request

BASIS = 'https://map.carinthiamesh.com'
KAERNTEN = {'K', 'KL', 'VI', 'VL', 'SP', 'SV', 'WO', 'VK', 'HE', 'FE'}


def hole(pfad):
    with urllib.request.urlopen(BASIS + pfad, timeout=180) as r:
        return json.loads(r.read())


def ist_kaernten(name):
    m = re.match(r'^AT-([A-Z]{1,2})-', name or '')
    return bool(m) and m.group(1) in KAERNTEN


def zeige(pk, name_von):
    """Lesbarer Name eines Hops. Ein aufgeloester Pfad kann None enthalten,
    wenn die Karte einen Hop nicht zuordnen konnte."""
    if not pk:
        return '(nicht aufgeloest)'
    return name_von.get(pk) or pk[:8]


def beobachtungen(paket):
    return paket.get('observations') or []


def pfade(paket):
    """(aufgeloester Pfad, ist_deckungsgleich_mit_rohpfad) je Beobachtung.

    Deckungsgleich heisst: jeder Roh-Hop konnte einem Knoten zugeordnet werden.
    Nur dann ist die Position im Pfad verlaesslich -- sonst fehlen Hops und
    'erste Stelle' waere geraten.
    """
    aus = []
    for b in beobachtungen(paket):
        aufgeloest = b.get('resolved_path') or []
        try:
            roh = json.loads(b.get('path_json') or '[]')
        except ValueError:
            roh = []
        aus.append((aufgeloest, len(aufgeloest) == len(roh) and len(aufgeloest) > 0))
    return aus


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stunden', type=int, default=24)
    ap.add_argument('--knoten', help='nur diesen Knoten ausfuehrlich zeigen')
    args = ap.parse_args()

    jetzt = datetime.datetime.now(datetime.timezone.utc)
    seit = (jetzt - datetime.timedelta(hours=args.stunden)).strftime('%Y-%m-%dT%H:%M:%SZ')

    knoten = hole('/api/nodes?limit=1000')['nodes']
    name_von = {n['public_key']: n['name'] for n in knoten}
    pakete = hole('/api/packets?limit=10000&grouped=false&expand=observations'
                  '&since=%s&order=asc' % seit)['packets']
    print('%d Pakete seit %s' % (len(pakete), seit), file=sys.stderr)

    kaernten_pk = {n['public_key'] for n in knoten
                   if n.get('role') == 'repeater' and ist_kaernten(n['name'])}

    weiter = collections.defaultdict(set)
    direkt = collections.defaultdict(set)
    letzt = collections.Counter()
    irgendwo = collections.defaultdict(set)
    letzt_je_observer = collections.defaultdict(collections.Counter)

    for p in pakete:
        pid = p['id']
        for b, (auf, deckungsgleich) in zip(beobachtungen(p), pfade(p)):
            if not auf:
                continue
            for i, pk in enumerate(auf):
                irgendwo[pk].add(pid)
                if i < len(auf) - 1:
                    weiter[pk].add(pid)
            letzt[auf[-1]] += 1
            letzt_je_observer[b.get('observer_name') or '?'][auf[-1]] += 1
            if deckungsgleich and len(auf) > 1:
                direkt[auf[0]].add(pid)

    print('\n=== Letzter Sender vor jedem Observer ===')
    print('(zeigt, warum die Kartenzahl misst, wo der Observer steht)')
    for ob in sorted(letzt_je_observer):
        c = letzt_je_observer[ob]
        gesamt = sum(c.values())
        print('\n  %s -- %d Beobachtungen mit Pfad' % (ob, gesamt))
        for pk, n in c.most_common(4):
            print('     %6d (%4.1f %%)  %s' % (n, 100.0 * n / gesamt, zeige(pk, name_von)))

    if args.knoten:
        treffer = [pk for pk, nm in name_von.items() if nm == args.knoten]
        if not treffer:
            sys.exit('Knoten nicht gefunden: %s' % args.knoten)
        pk = treffer[0]
        print('\n=== %s ===' % args.knoten)
        print('  weiter %d | direkt %d | letzt %d | irgendwo im Pfad %d'
              % (len(weiter[pk]), len(direkt[pk]), letzt[pk], len(irgendwo[pk])))
        nachfolger = collections.Counter()
        vorgaenger = collections.Counter()
        for p in pakete:
            for auf, _ in pfade(p):
                if pk not in auf:
                    continue
                i = auf.index(pk)
                if i < len(auf) - 1:
                    nachfolger[zeige(auf[i + 1], name_von)] += 1
                if i > 0:
                    vorgaenger[zeige(auf[i - 1], name_von)] += 1
        print('  an wen weitergereicht:', dict(nachfolger.most_common(6)))
        print('  von wem bekommen    :', dict(vorgaenger.most_common(6)))
        return

    print('\n=== Kaerntner Repeater ===')
    print('%-28s %7s %7s %7s' % ('Repeater', 'weiter', 'direkt', 'letzt'))
    for pk in sorted(kaernten_pk, key=lambda k: -len(weiter[k])):
        print('%-28s %7d %7d %7d' % (name_von[pk][:28], len(weiter[pk]),
                                     len(direkt[pk]), letzt[pk]))

    allein = 0
    gesamt = 0
    for pk in kaernten_pk:
        for pid in weiter[pk]:
            gesamt += 1
            if not any(pid in irgendwo[o] for o in kaernten_pk if o != pk):
                allein += 1
    print('\nweitergereichte Pakete gesamt: %d -- davon ueber genau einen '
          'Kaerntner Repeater gelaufen: %d' % (gesamt, allein))


if __name__ == '__main__':
    main()

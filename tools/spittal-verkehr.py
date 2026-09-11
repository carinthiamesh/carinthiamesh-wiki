#!/usr/bin/env python3
"""Was hoert ein Observer, und wovon ist etwas lesbar?

Heisst nach dem ersten Anwendungsfall (Spittal), laeuft aber fuer jeden
Observer -- `--observer` nimmt ein Namensstueck.

Die Karte kennt drei Sorten Verkehr, und nur eine davon laesst sich lesen:

  offen        ADVERT, PATH, CONTROL. Gar nicht verschluesselt. Name,
               Position und Pfad stehen im Klartext
  direkt       TXT_MSG, REQ, ANON_REQ, RESPONSE, ACK, MULTIPART. Ende zu
               Ende an einen Empfaenger verschluesselt. Bleibt zu, auch
               fuer uns. Uebrig bleiben Metadaten: Ziel- und Quell-Hash
               (je 1 Byte), Pfad, Laenge, Zeit
  Gruppe       GRP_TXT, GRP_DATA, CHAN. Mit dem Kanalschluessel lesbar.
               `Public` hat einen festen bekannten Schluessel,
               Hashtag-Kanaele rechnen sich als SHA-256("#name")[:16].
               Private Kanaele haben einen Zufallsschluessel und bleiben zu

Vorsicht beim Kanal-Hash: Der ist **ein Byte**, also 256 moegliche Werte
bei ueber 70 gesehenen Kanaelen. Kollisionen sind sicher -- ein Hash-Byte
ist kein Nachweis, auf welchem Kanal ein Paket lief.

Das Skript zaehlt und nennt Kanalnamen. **Nachrichteninhalte gibt es
bewusst nicht aus**, auch nicht die entschluesselten: Ein oeffentlicher
Kanal ist nicht privat, aber Mitschreiben und Weiterverbreiten sind
zweierlei.

Aufruf:
    python3 tools/spittal-verkehr.py                        # Spittal, 24 h
    python3 tools/spittal-verkehr.py --stunden 6
    python3 tools/spittal-verkehr.py --observer AT-WO
    python3 tools/spittal-verkehr.py --observer AT-SP AT-KL
    python3 tools/spittal-verkehr.py --observer alle        # ganzes Netz
"""
import argparse
import collections
import datetime
import json
import re
import sys
import urllib.request

BASIS = 'https://map.carinthiamesh.com'

OFFEN = {'ADVERT', 'PATH', 'TRACE', 'CONTROL'}
DIREKT = {'TXT_MSG', 'REQ', 'ANON_REQ', 'RESPONSE', 'ACK', 'MULTIPART'}
GRUPPE = {'GRP_TXT', 'GRP_DATA', 'CHAN'}


def hole(pfad):
    with urllib.request.urlopen(BASIS + pfad, timeout=300) as r:
        return json.loads(r.read())


def entschluesselt(paket):
    """decoded_json ist ein String im Paket -- hier als dict."""
    d = paket.get('decoded_json')
    try:
        return json.loads(d) if isinstance(d, str) else (d or {})
    except ValueError:
        return {}


def rohpfad(beobachtung):
    try:
        return json.loads(beobachtung.get('path_json') or '[]')
    except ValueError:
        return []


def bezirk(name):
    m = re.match(r'^AT-([A-Z]{1,2})-', name or '')
    return m.group(1) if m else None


def anteil(teil, ganz):
    return 100.0 * teil / ganz if ganz else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--observer', nargs='+', default=['AT-SP-'],
                    help='Namensstuecke der Observer, oder "alle"')
    ap.add_argument('--stunden', type=int, default=24)
    ap.add_argument('--top', type=int, default=12, help='Zeilen je Rangliste')
    args = ap.parse_args()

    alle_observer = args.observer == ['alle']
    seit = (datetime.datetime.now(datetime.timezone.utc)
            - datetime.timedelta(hours=args.stunden)).strftime('%Y-%m-%dT%H:%M:%SZ')

    knoten = hole('/api/nodes?limit=2000')['nodes']
    name_von = {n['public_key']: n['name'] for n in knoten}
    pakete = hole('/api/packets?limit=30000&grouped=false&expand=observations'
                  '&since=%s&order=asc' % seit)['packets']
    print('%d Pakete im Netz seit %s' % (len(pakete), seit), file=sys.stderr)
    if not pakete:
        sys.exit('nichts gehoert -- Zeitraum zu kurz?')

    def unserer(observer_name):
        if alle_observer:
            return True
        return any(s.lower() in (observer_name or '').lower() for s in args.observer)

    meine, nur_meine = [], 0
    for p in pakete:
        hoerer = {b.get('observer_name') for b in (p.get('observations') or [])}
        treffer = {o for o in hoerer if unserer(o)}
        if treffer:
            meine.append(p)
            if not hoerer - treffer:
                nur_meine += 1

    titel = 'alle Observer' if alle_observer else ' + '.join(args.observer)
    print('\n=== %s, %d Stunden ===' % (titel, args.stunden))
    print('gehoerte Pakete: %d von %d im Netz (%.0f %%)'
          % (len(meine), len(pakete), anteil(len(meine), len(pakete))))
    if not alle_observer:
        print('davon nur hier gehoert, sonst von keinem Observer: %d' % nur_meine)
    if not meine:
        return

    print('\n=== Pakettypen ===')
    typen = collections.Counter(entschluesselt(p).get('type', '?') for p in meine)
    for k, v in typen.most_common():
        print('   %-12s %6d  (%4.1f %%)' % (k, v, anteil(v, len(meine))))

    print('\n=== Lesbarkeit ===')
    kat = collections.Counter()
    kanal_name = collections.Counter()
    kanal_hash = collections.Counter()
    hash_zu_name = collections.defaultdict(set)
    for p in meine:
        d = entschluesselt(p)
        ty = d.get('type', '?')
        if ty in GRUPPE:
            hx = d.get('channelHashHex') or d.get('channelHash')
            zu = d.get('decryptionStatus') == 'decryption_failed'
            kat['Gruppenkanal, verschluesselt' if zu else 'Gruppenkanal, lesbar'] += 1
            if zu:
                kanal_hash[hx] += 1
            elif d.get('channel'):
                kanal_name[d['channel']] += 1
                hash_zu_name[hx].add(d['channel'])
        elif ty in DIREKT:
            kat['Direktverkehr, Ende zu Ende -- nie lesbar'] += 1
        elif ty in OFFEN:
            kat['offen (Advert, Pfad, Steuerung)'] += 1
        else:
            kat['sonstiges: ' + ty] += 1
    for k, v in kat.most_common():
        print('   %-44s %6d  (%4.1f %%)' % (k, v, anteil(v, len(meine))))

    print('\n=== lesbare Kanaele ===')
    if kanal_name:
        for k, v in kanal_name.most_common():
            print('   %-16s %5d Nachrichten' % (k, v))
    else:
        print('   keine')

    print('\n=== Hash-Byte -> Kanalname, aus den Paketen gelernt ===')
    for k in sorted(hash_zu_name):
        namen = sorted(hash_zu_name[k])
        warnung = '   <-- zwei Namen auf einem Byte' if len(namen) > 1 else ''
        print('   %-4s %s%s' % (k, ', '.join(namen), warnung))

    bekannt = set(hash_zu_name)
    kollision = sum(v for k, v in kanal_hash.items() if k in bekannt)
    fremd = {k: v for k, v in kanal_hash.items() if k not in bekannt}
    print('\n=== was zu bleibt ===')
    print('   %d Pakete auf %d unbekannten Hash-Bytes -- private Kanaele'
          % (sum(fremd.values()), len(fremd)))
    print('   %d Pakete auf einem Byte, das wir sonst lesen koennen, gingen '
          'trotzdem nicht auf' % kollision)
    print('   -> genau die Kollision, vor der der Kopf dieser Datei warnt')

    print('\n=== Hops bis hierher ===')
    hops = collections.Counter()
    direkt = collections.Counter()
    ersthop = collections.Counter()
    for p in meine:
        d = entschluesselt(p)
        for b in (p.get('observations') or []):
            if not unserer(b.get('observer_name')):
                continue
            roh = rohpfad(b)
            hops[len(roh)] += 1
            aufgeloest = b.get('resolved_path') or []
            if not roh:
                if d.get('type') == 'ADVERT':
                    direkt[name_von.get(d.get('pubKey'), '(unbekannter Absender)')] += 1
                else:
                    direkt['(kein Advert, Typ %s)' % d.get('type')] += 1
            elif aufgeloest and aufgeloest[0]:
                ersthop[name_von.get(aufgeloest[0], aufgeloest[0][:8])] += 1
    beob = sum(hops.values())
    sammel = 0
    for k in sorted(hops):
        sammel += hops[k]
        if k <= 10 or hops[k] > beob / 100:
            print('   %2d Hops %6d  (%4.1f %%)  kumuliert %4.1f %%'
                  % (k, hops[k], anteil(hops[k], beob), anteil(sammel, beob)))
    print('   0 Hops heisst: unmittelbar gehoert, ohne Repeater dazwischen')

    print('\n=== direkt gehoert ===')
    for k, v in direkt.most_common(args.top):
        print('   %-38s %5d' % (k, v))

    print('\n=== erster Hop im Pfad -- wer traegt hier herein ===')
    for k, v in ersthop.most_common(args.top):
        print('   %-32s %5d' % (k, v))

    print('\n=== Adverts nach Herkunft des Absenders ===')
    herkunft = collections.Counter()
    for p in meine:
        d = entschluesselt(p)
        if d.get('type') != 'ADVERT':
            continue
        nm = name_von.get(d.get('pubKey')) or d.get('name') or '?'
        herkunft[bezirk(nm) or 'ohne AT-Schema (SI, IT, sonstige)'] += 1
    for k, v in herkunft.most_common(args.top):
        print('   %-32s %5d' % (k, v))


if __name__ == '__main__':
    main()

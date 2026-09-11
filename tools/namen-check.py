#!/usr/bin/env python3
"""Namens- und Positionsprobleme im Kaerntner Teil der Karte.

Warum das zaehlt: Jede Auswertung filtert auf `AT-<Bezirk>-` -- die
Repeaterliste, /repeater-auswertung, `!netz` und die Netzwache. Wer nicht
ins Schema passt, faellt ueberall heraus. Nicht aussortiert, sondern nie
erfasst. Und knapp daneben ist beim Filtern dasselbe wie weit daneben.

Geprueft wird:

  1  in Kaernten, aber kein gueltiges AT-<Bezirk>- am Anfang
  2  Kaerntner Praefix, Position ausserhalb Kaerntens (inkl. 0,0)
  3  Position fehlt ganz
  4  Position zu grob gerundet
  5  Name genau am Zeichenlimit -- vermutlich abgeschnitten
  6  derselbe Name mit mehreren Schluesseln (Reflash, alte Leiche)
  7  Leerzeichen und Sonderzeichen im Namen
  8  Observer, die als Knoten gar nicht auftauchen

Die Kaerntner Grenze kommt aus data/kaernten-grenze.geojson, nicht aus
einem Rechteck -- ein Rechteck um Kaernten faengt Slowenien mit.

Aufruf:
    python3 tools/namen-check.py
    python3 tools/namen-check.py --nur 1 3 6
"""
import argparse
import collections
import json
import os
import re
import unicodedata
import urllib.request

BASIS = 'https://map.carinthiamesh.com'
KTN = ['K', 'KL', 'VI', 'VL', 'FE', 'HE', 'SV', 'SP', 'VK', 'WO']
SCHEMA = re.compile(r'^AT-(%s)-\S' % '|'.join(KTN))
GEOJSON = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       '..', 'data', 'kaernten-grenze.geojson')


def hole(pfad):
    with urllib.request.urlopen(BASIS + pfad, timeout=180) as r:
        return json.loads(r.read())


def ringe_aus(geometrie):
    if geometrie['type'] == 'Polygon':
        return [geometrie['coordinates'][0]]
    if geometrie['type'] == 'MultiPolygon':
        return [poly[0] for poly in geometrie['coordinates']]
    return []


def grenze_laden():
    gj = json.load(open(GEOJSON, encoding='utf-8'))
    merkmale = gj['features'] if gj.get('type') == 'FeatureCollection' else [gj]
    ringe = []
    for f in merkmale:
        ringe += ringe_aus(f.get('geometry', f))
    return ringe


def in_kaernten(ringe, lat, lon):
    """Punkt in Polygon, Strahlverfahren."""
    for ring in ringe:
        n, j, drin = len(ring), len(ring) - 1, False
        for i in range(n):
            xi, yi = ring[i][0], ring[i][1]
            xj, yj = ring[j][0], ring[j][1]
            if ((yi > lat) != (yj > lat)) and \
                    lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
                drin = not drin
            j = i
        if drin:
            return True
    return False


def nachkommastellen(wert):
    teil = str(wert).split('.')
    return len(teil[1]) if len(teil) > 1 else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--nur', nargs='+', type=int, help='nur diese Pruefungen')
    args = ap.parse_args()

    def dran(nr):
        return not args.nur or nr in args.nur

    ringe = grenze_laden()
    knoten = hole('/api/nodes?limit=2000')['nodes']
    drinnen = [n for n in knoten if n.get('lat') is not None
               and in_kaernten(ringe, n['lat'], n['lon'])]
    mit_schema = [n for n in knoten if SCHEMA.match(n['name'])]
    print('%d Knoten in der Karte | %d mit Position in Kaernten | %d mit Kaerntner Schema'
          % (len(knoten), len(drinnen), len(mit_schema)))

    if dran(1):
        print('\n=== 1. In Kaernten, aber kein gueltiges AT-<Bezirk>- ===')
        leer = True
        for n in sorted(drinnen, key=lambda x: x['name'].lower()):
            if SCHEMA.match(n['name']):
                continue
            leer = False
            grund = []
            m = re.match(r'(?i)^AT[-\' ]([a-z]{1,2})[- ]', n['name'])
            if not re.match(r'(?i)^at', n['name']):
                grund.append('gar kein Schema')
            elif not n['name'].startswith('AT-'):
                grund.append('AT falsch geschrieben oder falsches Trennzeichen')
            elif m and m.group(1) != m.group(1).upper():
                grund.append('Bezirk klein geschrieben')
            elif m and m.group(1).upper() not in KTN:
                grund.append('Kuerzel "%s" ist kein Kaerntner Bezirk' % m.group(1))
            else:
                grund.append('Trennzeichen nach dem Bezirk fehlt')
            print('  %-30s %-10s %s' % (n['name'], n['role'], ', '.join(grund)))
        if leer:
            print('  keine')

    if dran(2):
        print('\n=== 2. Kaerntner Name, Position ausserhalb Kaerntens ===')
        for n in mit_schema:
            if n.get('lat') is None:
                continue
            if not in_kaernten(ringe, n['lat'], n['lon']):
                wo = 'Nullinsel 0,0' if (n['lat'], n['lon']) == (0, 0) \
                    else '%.4f, %.4f' % (n['lat'], n['lon'])
                print('  %-30s %-10s %s' % (n['name'], n['role'], wo))
        nullinsel = sum(1 for n in knoten if (n.get('lat'), n.get('lon')) == (0, 0))
        print('  (netzweit senden %d Knoten 0,0)' % nullinsel)

    if dran(3):
        print('\n=== 3. Keine Position ===')
        for n in sorted(mit_schema, key=lambda x: (x['role'], x['name'])):
            if n.get('lat') is None:
                print('  %-30s %-10s adverts %-3s zuletzt %s'
                      % (n['name'], n['role'], n['advert_count'], n['last_heard'][:16]))

    if dran(4):
        print('\n=== 4. Position zu grob gerundet ===')
        for n in drinnen:
            if max(nachkommastellen(n['lat']), nachkommastellen(n['lon'])) <= 2:
                print('  %-30s %-10s %s, %s  -- bis zu 1 km daneben'
                      % (n['name'], n['role'], n['lat'], n['lon']))

    if dran(5):
        print('\n=== 5. Name am Zeichenlimit, vermutlich abgeschnitten ===')
        mit_pos = [n for n in knoten if n.get('lat') is not None]
        laengen = collections.Counter(len(n['name']) for n in mit_pos)
        limit = max(laengen) if laengen else 0
        print('  Knoten mit Position: laengster Name %d Zeichen, %d stehen genau dort'
              % (limit, laengen[limit]))
        ohne_pos_max = max((len(n['name']) for n in knoten
                            if n.get('lat') is None), default=0)
        if ohne_pos_max > limit:
            print('  Knoten ohne Position kommen auf %d -- Name und Koordinaten'
                  % ohne_pos_max)
            print('  teilen sich offenbar den Platz im Advert. Aus den Daten nicht beweisbar.')
        for n in sorted(knoten, key=lambda x: x['name']):
            if len(n['name']) >= limit and (SCHEMA.match(n['name']) or n in drinnen):
                print('  %-30s %d Zeichen -- pruefen, ob hinten etwas fehlt'
                      % (n['name'], len(n['name'])))

    if dran(6):
        print('\n=== 6. Ein Name, mehrere Schluessel ===')
        nach_name = collections.defaultdict(list)
        for n in knoten:
            nach_name[n['name']].append(n)
        for name, gruppe in sorted(nach_name.items()):
            if len(gruppe) < 2:
                continue
            if not (SCHEMA.match(name) or any(g in drinnen for g in gruppe)):
                continue
            print('  %s (%s), %d Schluessel:' % (name, gruppe[0]['role'], len(gruppe)))
            for g in sorted(gruppe, key=lambda x: x['last_heard'], reverse=True):
                print('      %s  adverts %-3s zuletzt %s'
                      % (g['public_key'][:10], g['advert_count'], g['last_heard'][:16]))
        print('  Reflash erzeugt ein neues Schluesselpaar. Die alte Zeile faellt')
        print('  nach sieben Tagen von selbst weg -- in der Kontaktliste nicht.')

    if dran(7):
        print('\n=== 7. Leerzeichen und Sonderzeichen ===')
        for n in sorted(mit_schema, key=lambda x: x['name']):
            mangel = []
            if ' ' in n['name']:
                mangel.append('Leerzeichen')
            if any(unicodedata.category(c) == 'So' for c in n['name']):
                mangel.append('Emoji')
            if any(c in n['name'] for c in '\'"|#'):
                mangel.append('Sonderzeichen')
            if mangel:
                print('  %-30s %-10s %s' % (n['name'], n['role'], ', '.join(mangel)))
        print('  Kein Fehler, aber unbequem: Anfuehrungszeichen beim Ansprechen,')
        print('  und in Skripten muss jedes davon behandelt werden.')

    if dran(8):
        print('\n=== 8. Observer, die als Knoten nicht auftauchen ===')
        schluessel = {n['public_key'].upper() for n in knoten}
        for o in hole('/api/observers')['observers']:
            if o['id'].upper() not in schluessel:
                print('  %-30s hoert mit, sendet aber selbst keine Adverts' % o['name'])


if __name__ == '__main__':
    main()

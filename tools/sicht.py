#!/usr/bin/env python3
"""Sichtverbindung zwischen zwei Punkten rechnen -- EU-DEM 25 m, k=4/3.

Damit sind die Strecken auf /repeater gerechnet, etwa der Weg nach Lienz.

    python3 tools/sicht.py 46.6031,13.6712 46.86308,12.79075
    python3 tools/sicht.py 46.6031,13.6712 46.86308,12.79075 --mast 10 3

Was herauskommt: Reserve am engsten Punkt in Metern und der Anteil der
ersten Fresnelzone, der dort frei ist. Positiv heisst frei, aber unter
60 % Fresnelzone ist eine Strecke nicht verlaesslich, nur rechnerisch
sichtbar.

Zwei Dinge, die man beim Lesen wissen muss:

  * Liegt die engste Stelle in den ersten hundert Metern, dann ist es der
    eigene Standort, und die Aussage ist wertlos. Das 25-m-Raster glaettet
    spitze Gipfel nach unten -- fuer den Huettenkofel am Nassfeld nennt die
    Landkarte 2013 m, das Modell 1921 m. Die Rechnung setzt die Antenne
    dann zu tief an und meldet die Nachbarkuppe als Hindernis, das in
    Wirklichkeit darunter liegt. Sowas entscheidet sich vor Ort.
  * --punkte entscheidet mit ueber das Ergebnis. Nassfeld -> Dobratsch
    ergab mit 60 Punkten "frei, 224 m", mit 1379 Punkten "blockiert".
    Grob abgetastet springt die Rechnung ueber Gelaende neben dem
    Standort hinweg. Zum Aussortieren taugt grob, zum Bestaetigen nicht:
    fuer eine belastbare Aussage 25 m Abstand nehmen, also
    --punkte (Streckenlaenge in Metern / 25).
  * Das Gelaendemodell kennt keinen Wald, kein Haus und keinen
    Liftmast. Eine Rechnung ersetzt keine Messfahrt -> /wardriving

Die Hoehen kommen von api.opentopodata.org (Datensatz eudem25m), eine
Anfrage je 100 Punkte und hoechstens eine pro Sekunde. Abgefragte Punkte
landen in dem Cache neben dieser Datei, ein zweiter Lauf ist deshalb
schnell.
"""
import json
import math
import time
import urllib.request
import urllib.parse
import os

DEM = 'https://api.opentopodata.org/v1/eudem25m'
LAMBDA = 299792458.0 / 869.618e6      # 0,345 m
K = 4.0 / 3.0
R_EFF = 6371000.0 * K
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dem-cache.json')

try:
    _cache = json.load(open(CACHE))
except Exception:
    _cache = {}
_letzte = [0.0]


def _hole(punkte):
    """Hoehen fuer eine Liste (lat, lon), 100 je Anfrage, 1 Anfrage/Sekunde."""
    fehlt = [p for p in punkte if '%.5f,%.5f' % p not in _cache]
    for i in range(0, len(fehlt), 100):
        block = fehlt[i:i + 100]
        loc = '|'.join('%.6f,%.6f' % p for p in block)
        warte = 1.05 - (time.time() - _letzte[0])
        if warte > 0:
            time.sleep(warte)
        url = DEM + '?locations=' + urllib.parse.quote(loc)
        req = urllib.request.Request(url, headers={'User-Agent': 'carinthiamesh-planning/1.0'})
        for versuch in range(4):
            try:
                with urllib.request.urlopen(req, timeout=90) as r:
                    d = json.loads(r.read())
                break
            except Exception:
                if versuch == 3:
                    raise
                time.sleep(3 * (versuch + 1))
        _letzte[0] = time.time()
        for p, res in zip(block, d['results']):
            h = res.get('elevation')
            _cache['%.5f,%.5f' % p] = None if h is None else float(h)
    return [_cache['%.5f,%.5f' % p] for p in punkte]


def sichern():
    json.dump(_cache, open(CACHE, 'w'))


def hoechster_punkt(p, radius=150.0, schritte=5):
    """Hoechster Rasterpunkt im Umkreis -- der richtige Platz fuer die Antenne.

    Der Kartenpunkt eines Gipfels liegt selten auf der hoechsten Rasterzelle,
    und das 25-m-Raster glaettet spitze Gipfel nach unten. Beim Hochstadel
    nennt die Landkarte 2681 m, das Modell am Kartenpunkt 2605 m -- die
    Rechnung setzt die Antenne dann 76 m zu tief an und meldet die
    Nachbarzelle als Hindernis. Ein Suchlauf ueber die Umgebung behebt das:
    63 m weiter liegt der Punkt 35 m hoeher, und die Strecke ist frei.
    """
    dlat = radius / 111320.0 / schritte
    dlon = dlat / math.cos(math.radians(p[0]))
    gitter = [(round(p[0] + i * dlat, 5), round(p[1] + j * dlon, 5))
              for i in range(-schritte, schritte + 1)
              for j in range(-schritte, schritte + 1)]
    hoehen = _hole(gitter)
    paare = [(h, q) for h, q in zip(hoehen, gitter) if h is not None]
    if not paare:
        return p, None
    hoehe, stelle = max(paare)
    return stelle, hoehe


def entfernung(a, b):
    R = 6371000.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp = math.radians(b[0] - a[0])
    dl = math.radians(b[1] - a[1])
    x = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(x))


def zwischen(a, b, t):
    """Punkt auf dem Grosskreis, Anteil t."""
    p1, l1 = math.radians(a[0]), math.radians(a[1])
    p2, l2 = math.radians(b[0]), math.radians(b[1])
    d = 2 * math.asin(math.sqrt(math.sin((p2 - p1) / 2) ** 2
                                + math.cos(p1) * math.cos(p2) * math.sin((l2 - l1) / 2) ** 2))
    if d == 0:
        return a
    A = math.sin((1 - t) * d) / math.sin(d)
    B = math.sin(t * d) / math.sin(d)
    x = A * math.cos(p1) * math.cos(l1) + B * math.cos(p2) * math.cos(l2)
    y = A * math.cos(p1) * math.sin(l1) + B * math.cos(p2) * math.sin(l2)
    z = A * math.sin(p1) + B * math.sin(p2)
    return (math.degrees(math.atan2(z, math.hypot(x, y))), math.degrees(math.atan2(y, x)))


def profil(a, b, punkte=100, mast_a=3.0, mast_b=3.0):
    """a, b als (lat, lon). Gibt Reserve am engsten Punkt und Fresnelanteil."""
    D = entfernung(a, b)
    stellen = [zwischen(a, b, i / (punkte - 1.0)) for i in range(punkte)]
    hoehen = _hole([(round(p[0], 5), round(p[1], 5)) for p in stellen])
    if hoehen[0] is None or hoehen[-1] is None:
        return None
    ha = hoehen[0] + mast_a
    hb = hoehen[-1] + mast_b
    tiefste = None      # kleinste Reserve in Metern -- entscheidet frei oder zu
    knappste = None     # kleinster Anteil der Fresnelzone -- entscheidet die Guete
    for i in range(1, punkte - 1):
        if hoehen[i] is None:
            continue
        t = i / (punkte - 1.0)
        d1, d2 = D * t, D * (1 - t)
        sichtlinie = ha + (hb - ha) * t
        bauch = d1 * d2 / (2 * R_EFF)
        reserve = sichtlinie - (hoehen[i] + bauch)
        fresnel = math.sqrt(LAMBDA * d1 * d2 / D) if D else 0.0
        anteil = reserve / fresnel if fresnel else 0.0
        stelle = {'reserve': reserve, 'anteil': anteil, 'bei_km': d1 / 1000.0,
                  'gelaende': hoehen[i], 'lat': stellen[i][0], 'lon': stellen[i][1]}
        if tiefste is None or reserve < tiefste['reserve']:
            tiefste = stelle
        if knappste is None or anteil < knappste['anteil']:
            knappste = stelle
    return {'km': D / 1000.0, 'hoehe_a': hoehen[0], 'hoehe_b': hoehen[-1],
            'frei': tiefste['reserve'] > 0,
            'anteil': knappste['anteil'],
            'anteil_bei_km': knappste['bei_km'],
            'anteil_gelaende': knappste['gelaende'],
            'reserve': tiefste['reserve'],
            'bei_km': tiefste['bei_km'],
            'gelaende': tiefste['gelaende'],
            'lat': tiefste['lat'], 'lon': tiefste['lon']}


def _zahlenpaar(s):
    a, b = s.split(',')
    return (float(a), float(b))


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('von', type=_zahlenpaar, help='lat,lon')
    ap.add_argument('nach', type=_zahlenpaar, help='lat,lon')
    ap.add_argument('--mast', nargs=2, type=float, default=[3.0, 3.0],
                    metavar=('A', 'B'), help='Antennenhoehen in Metern')
    ap.add_argument('--punkte', type=int, default=200)
    args = ap.parse_args()
    r = profil(args.von, args.nach, args.punkte, args.mast[0], args.mast[1])
    if r is None:
        raise SystemExit('keine Hoehendaten fuer diese Punkte')
    sichern()
    print('%.1f km, %.0f m -> %.0f m, Masten %.0f/%.0f m'
          % (r['km'], r['hoehe_a'], r['hoehe_b'], args.mast[0], args.mast[1]))
    print('%s: Reserve %+.0f m, erste Fresnelzone %.0f %% frei'
          % ('FREI' if r['frei'] else 'BLOCKIERT', r['reserve'], 100 * r['anteil']))
    print('engste Stelle bei km %.1f, Gelaende %.0f m (%.5f, %.5f)'
          % (r['bei_km'], r['gelaende'], r['lat'], r['lon']))
    if r['bei_km'] < 0.5 or r['km'] - r['bei_km'] < 0.5:
        print('Hinweis: Die engste Stelle ist der eigene Standort. '
              'Mit --mast gegenrechnen.')

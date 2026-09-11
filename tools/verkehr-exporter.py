#!/usr/bin/env python3
"""Prometheus-Exporter: woher der Verkehr kommt, wie weit er getragen wird.

Beantwortet die Frage, die die Karte nicht beantwortet: Welche Gegend
erzeugt wie viel Verkehr, welcher Art ist er, wie viel Sendezeit kostet
er, und wie weit wird er getragen. Ein Paket, das 120 km weit geflutet
wird, kostet jeden Repeater auf dem Weg Sendezeit -- unabhaengig davon,
ob es dort irgendwen interessiert.

    python3 tools/verkehr-exporter.py                  # Port 9464
    python3 tools/verkehr-exporter.py --port 9500 --stunden 6
    python3 tools/verkehr-exporter.py --einmal          # einmal ausgeben, kein Server

Danach http://<host>:9464/metrics. Prometheus scrapet das, Grafana malt
es. Den Verlauf ueber die Zeit haelt Prometheus -- der Exporter selbst
speichert nichts und braucht keine Datenbank.

WIE DIE HERKUNFT BESTIMMT WIRD

Der echte Absender ist bei allem ausser Adverts verschluesselt. Als
Herkunft gilt deshalb der **erste Repeater im aufgeloesten Pfad**, also
wer das Paket zuerst aufgegriffen hat. Das ist ein guter Naeherungswert
und keine Absenderangabe. Wo der erste Hop nicht aufloesbar ist, zaehlt
das Paket als `unbekannt` -- erfahrungsgemaess gut jedes achte.

Zwei weitere Einschraenkungen, die man beim Deuten kennen muss:

  * Gezaehlt wird, was **unsere Observer hoeren**. Gegenden ohne Observer
    in Reichweite erscheinen zu klein -> /repeater-auswertung
  * Der Pfad-Hash ist bei manchen Knoten ein einziges Byte. Mehrdeutige
    Hops loest die Karte teils gar nicht auf, teils falsch.

SENDEZEIT

Aus der Paketlaenge gerechnet, nach der LoRa-Formel von Semtech, mit den
Parametern des AT-Netzes: SF8, 62,5 kHz, explizite Kopfzeile, CRC an.
Die Coding Rate steht im LoRa-Kopf und kann je Sender abweichen -- das
Netz faehrt ueberwiegend CR8, manche Repeater CR5. Voreingestellt ist
CR8, umstellbar mit --cr. Die Zahl ist damit eine gute Schaetzung und
keine Messung.
"""
import argparse
import collections
import datetime
import http.server
import json
import math
import re
import sys
import threading
import time
import urllib.request

BASIS = 'https://map.carinthiamesh.com'
KTN = {'K', 'KL', 'VI', 'VL', 'FE', 'HE', 'SV', 'SP', 'VK', 'WO'}

# LoRa-Parameter des AT-Netzes
SF = 8
BW = 62500.0
PREAMBEL = 8


def hole(pfad, timeout=300):
    with urllib.request.urlopen(BASIS + pfad, timeout=timeout) as r:
        return json.loads(r.read())


def entschluesselt(paket):
    d = paket.get('decoded_json')
    try:
        return json.loads(d) if isinstance(d, str) else (d or {})
    except ValueError:
        return {}


def entfernung(a, b):
    R = 6371.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    x = (math.sin(math.radians(b[0]-a[0])/2)**2
         + math.cos(p1)*math.cos(p2)*math.sin(math.radians(b[1]-a[1])/2)**2)
    return 2 * R * math.asin(math.sqrt(x))


def sendezeit(bytes_gesamt, cr=8):
    """Time on Air in Sekunden, Semtech-Formel."""
    tsym = (2 ** SF) / BW
    praeambel = (PREAMBEL + 4.25) * tsym
    de = 1 if tsym > 0.016 else 0
    zaehler = 8 * bytes_gesamt - 4 * SF + 28 + 16          # CRC an, explizite Kopfzeile
    nenner = 4 * (SF - 2 * de)
    symbole = 8 + max(math.ceil(zaehler / nenner) * (cr - 4 + 4), 0)
    return praeambel + symbole * tsym


def bezirk_von(name):
    m = re.match(r'^AT-([A-Z]{1,2})-', name or '')
    if m:
        return m.group(1)
    if (name or '').startswith('SI-'):
        return 'SI'
    if (name or '').startswith('IT-'):
        return 'IT'
    return 'unbekannt'


def sammeln(stunden, cr):
    """Einmal alles ziehen und die Kennzahlen rechnen."""
    knoten = hole('/api/nodes?limit=2000')['nodes']
    name_von = {n['public_key']: n['name'] for n in knoten}
    ort_von = {n['public_key']: (n['lat'], n['lon']) for n in knoten
               if n.get('lat') is not None and (n['lat'], n['lon']) != (0, 0)}
    seit = (datetime.datetime.now(datetime.timezone.utc)
            - datetime.timedelta(hours=stunden)).strftime('%Y-%m-%dT%H:%M:%SZ')
    pakete = hole('/api/packets?limit=40000&grouped=false&expand=observations'
                  '&since=%s&order=asc' % seit)['packets']

    pro_typ = collections.Counter()
    airtime_typ = collections.Counter()
    pro_bezirk = collections.Counter()
    airtime_bezirk = collections.Counter()
    hops_bezirk = collections.Counter()
    netzlast = collections.Counter()      # Sendezeit mal Hops = Last fuers ganze Netz
    weiten = collections.defaultdict(list)
    bezirkszahl = collections.defaultdict(list)
    beobachtungen = collections.Counter()

    for p in pakete:
        d = entschluesselt(p)
        typ = d.get('type') or 'unbekannt'
        laenge = len(p.get('raw_hex') or '') // 2
        toa = sendezeit(laenge, cr) if laenge else 0.0

        erster = None
        alle = []
        max_hops = 0
        for b in (p.get('observations') or []):
            beobachtungen[b.get('observer_name') or 'unbekannt'] += 1
            aufgeloest = b.get('resolved_path') or []
            max_hops = max(max_hops, len(aufgeloest))
            for i, k in enumerate(aufgeloest):
                if not k:
                    continue
                alle.append(k)
                if i == 0 and erster is None:
                    erster = k

        bez = bezirk_von(name_von.get(erster)) if erster else 'unbekannt'
        pro_typ[(bez, typ)] += 1
        airtime_typ[(bez, typ)] += toa
        pro_bezirk[bez] += 1
        airtime_bezirk[bez] += toa
        hops_bezirk[bez] += max_hops
        netzlast[bez] += toa * max(max_hops, 1)
        if erster in ort_von:
            weit = max((entfernung(ort_von[erster], ort_von[k])
                        for k in alle if k in ort_von), default=0.0)
            weiten[bez].append(weit)
        if alle:
            bezirkszahl[bez].append(len({bezirk_von(name_von.get(k)) for k in alle}))

    return {'pakete': len(pakete), 'stunden': stunden, 'pro_typ': pro_typ,
            'airtime_typ': airtime_typ, 'pro_bezirk': pro_bezirk,
            'airtime_bezirk': airtime_bezirk, 'hops_bezirk': hops_bezirk,
            'netzlast': netzlast,
            'weiten': weiten, 'bezirkszahl': bezirkszahl,
            'beobachtungen': beobachtungen}


def quantil(werte, q):
    if not werte:
        return 0.0
    s = sorted(werte)
    return s[min(len(s) - 1, int(q * (len(s) - 1)))]


def metriken(z):
    a = []
    def zeile(s):
        a.append(s)

    zeile('# HELP meshverkehr_fenster_stunden Laenge des ausgewerteten Zeitfensters')
    zeile('# TYPE meshverkehr_fenster_stunden gauge')
    zeile('meshverkehr_fenster_stunden %d' % z['stunden'])

    zeile('# HELP meshverkehr_pakete Pakete im Fenster, nach Herkunft und Typ')
    zeile('# TYPE meshverkehr_pakete gauge')
    for (bez, typ), n in sorted(z['pro_typ'].items()):
        zeile('meshverkehr_pakete{bezirk="%s",typ="%s"} %d' % (bez, typ, n))

    zeile('# HELP meshverkehr_sendezeit_sekunden Geschaetzte Airtime, nach Herkunft und Typ')
    zeile('# TYPE meshverkehr_sendezeit_sekunden gauge')
    for (bez, typ), s in sorted(z['airtime_typ'].items()):
        zeile('meshverkehr_sendezeit_sekunden{bezirk="%s",typ="%s"} %.3f' % (bez, typ, s))

    zeile('# HELP meshverkehr_reichweite_km Wie weit ein Paket getragen wird, Quantile')
    zeile('# TYPE meshverkehr_reichweite_km gauge')
    for bez, w in sorted(z['weiten'].items()):
        for q in (0.5, 0.9, 0.99):
            zeile('meshverkehr_reichweite_km{bezirk="%s",quantil="%.2f"} %.1f'
                  % (bez, q, quantil(w, q)))
        zeile('meshverkehr_reichweite_km{bezirk="%s",quantil="max"} %.1f' % (bez, max(w)))

    zeile('# HELP meshverkehr_weit_getragen Pakete, die ueber 100 km getragen wurden')
    zeile('# TYPE meshverkehr_weit_getragen gauge')
    for bez, w in sorted(z['weiten'].items()):
        zeile('meshverkehr_weit_getragen{bezirk="%s"} %d' % (bez, sum(1 for x in w if x > 100)))

    zeile('# HELP meshverkehr_bezirke_je_paket Ueber wie viele Bezirke ein Paket im Mittel laeuft')
    zeile('# TYPE meshverkehr_bezirke_je_paket gauge')
    for bez, b in sorted(z['bezirkszahl'].items()):
        zeile('meshverkehr_bezirke_je_paket{bezirk="%s"} %.2f' % (bez, sum(b) / len(b)))

    zeile('# HELP meshverkehr_netzlast_sekunden Sendezeit mal Hops -- was die Gegend das ganze Netz kostet')
    zeile('# TYPE meshverkehr_netzlast_sekunden gauge')
    for bez, s2 in sorted(z['netzlast'].items()):
        zeile('meshverkehr_netzlast_sekunden{bezirk="%s"} %.1f' % (bez, s2))

    zeile('# HELP meshverkehr_hops_gesamt Summe der Hops je Herkunftsbezirk')
    zeile('# TYPE meshverkehr_hops_gesamt gauge')
    for bez, n in sorted(z['hops_bezirk'].items()):
        zeile('meshverkehr_hops_gesamt{bezirk="%s"} %d' % (bez, n))

    zeile('# HELP meshverkehr_beobachtungen Beobachtungen je Observer -- zur Einordnung der Abdeckung')
    zeile('# TYPE meshverkehr_beobachtungen gauge')
    for ob, n in sorted(z['beobachtungen'].items()):
        zeile('meshverkehr_beobachtungen{observer="%s"} %d' % (ob.replace('"', ''), n))

    zeile('# HELP meshverkehr_pakete_gesamt Pakete im Fenster insgesamt')
    zeile('# TYPE meshverkehr_pakete_gesamt gauge')
    zeile('meshverkehr_pakete_gesamt %d' % z['pakete'])
    return '\n'.join(a) + '\n'


class Zustand:
    def __init__(self):
        self.text = '# noch keine Daten\n'
        self.stand = 0.0
        self.sperre = threading.Lock()

    def setzen(self, text):
        with self.sperre:
            self.text = text
            self.stand = time.time()

    def lesen(self):
        with self.sperre:
            return self.text


def sammler(zustand, stunden, cr, intervall):
    while True:
        try:
            zustand.setzen(metriken(sammeln(stunden, cr)))
            print('[%s] Kennzahlen erneuert' % datetime.datetime.now().strftime('%H:%M:%S'),
                  file=sys.stderr, flush=True)
        except Exception as e:
            print('Abruf fehlgeschlagen: %s' % e, file=sys.stderr, flush=True)
        time.sleep(intervall)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--port', type=int, default=9464)
    ap.add_argument('--stunden', type=int, default=24, help='Auswertungsfenster')
    ap.add_argument('--intervall', type=int, default=300, help='Sekunden zwischen zwei Abrufen')
    ap.add_argument('--cr', type=int, default=8, choices=(5, 6, 7, 8),
                    help='Coding Rate fuer die Sendezeitrechnung')
    ap.add_argument('--einmal', action='store_true', help='einmal ausgeben, kein Server')
    args = ap.parse_args()

    if args.einmal:
        sys.stdout.write(metriken(sammeln(args.stunden, args.cr)))
        return

    zustand = Zustand()
    threading.Thread(target=sammler, daemon=True,
                     args=(zustand, args.stunden, args.cr, args.intervall)).start()

    class Griff(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path.startswith('/metrics'):
                nutzlast = zustand.lesen().encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'text/plain; version=0.0.4; charset=utf-8')
                self.send_header('Content-Length', str(len(nutzlast)))
                self.end_headers()
                self.wfile.write(nutzlast)
            else:
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.end_headers()
                self.wfile.write(b'<h1>meshverkehr</h1><p><a href="/metrics">/metrics</a></p>')

        def log_message(self, *a):
            pass

    print('lauscht auf Port %d, Fenster %d h, CR%d' % (args.port, args.stunden, args.cr),
          file=sys.stderr, flush=True)
    http.server.ThreadingHTTPServer(('', args.port), Griff).serve_forever()


if __name__ == '__main__':
    main()

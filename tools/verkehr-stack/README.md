# Verkehrsstatistik

Beantwortet, was die Karte nicht beantwortet: **Welche Gegend erzeugt wie viel Verkehr, welcher Art ist er, und was kostet er das Netz.**

```bash
docker compose -f tools/verkehr-stack/compose.yml up -d
```

Grafana auf `127.0.0.1:3000`, Datenquelle ist vorkonfiguriert. **Nicht ins Internet stellen** — Grafana läuft hier ohne TLS und mit Standardpasswort, das gehört hinter den Tunnel oder ins LAN.

Wer Prometheus und Grafana schon betreibt, nimmt nur den Exporter und trägt `verkehr-exporter:9464` als Ziel ein.

## Die Kennzahlen

| Metrik | Was sie sagt |
|---|---|
| `meshverkehr_pakete{bezirk,typ}` | Pakete im Fenster nach Herkunft und Typ |
| `meshverkehr_sendezeit_sekunden{bezirk,typ}` | geschätzte Airtime derselben Pakete |
| `meshverkehr_netzlast_sekunden{bezirk}` | **Sendezeit × Hops** — was die Gegend das *ganze* Netz kostet |
| `meshverkehr_reichweite_km{bezirk,quantil}` | wie weit ein Paket getragen wird, Median bis Maximum |
| `meshverkehr_weit_getragen{bezirk}` | Pakete über 100 km |
| `meshverkehr_bezirke_je_paket{bezirk}` | über wie viele Bezirke ein Paket im Mittel läuft |
| `meshverkehr_beobachtungen{observer}` | wie viel jeder Observer beisteuert — zur Einordnung |

**`netzlast` ist die interessanteste Zahl.** Ein Paket kostet nicht einmal Sendezeit, sondern einmal je Repeater, der es weiterträgt. Ein kurzes Paket über zwölf Hops belastet das Band mehr als ein langes über zwei.

## Fragen, die sich damit beantworten lassen

```promql
# Wer belastet das Netz am meisten?
topk(10, meshverkehr_netzlast_sekunden)

# Welcher Verkehr aus Spittal geht wohin?
meshverkehr_pakete{bezirk="SP"}

# Wie viel davon wird weiter als 100 km getragen?
meshverkehr_weit_getragen{bezirk="SP"} / sum(meshverkehr_pakete{bezirk="SP"})

# Wächst die Last einer Gegend über die Wochen?
rate(meshverkehr_netzlast_sekunden{bezirk="SP"}[7d])
```

## Was die Zahlen nicht sind

- **Herkunft heißt „erster Repeater im Pfad".** Der echte Absender ist bei allem außer Adverts verschlüsselt. Wo der erste Hop nicht auflösbar ist, zählt das Paket als `unbekannt` — das ist gut jedes achte und der größte Einzelposten in der Statistik
- **Gezählt wird, was unsere Observer hören.** Gegenden ohne Observer in Reichweite erscheinen zu klein → [Das Netz in Zahlen](https://wiki.carinthiamesh.com/repeater-auswertung)
- **Die Sendezeit ist gerechnet, nicht gemessen.** Nach der Semtech-Formel mit SF8, 62,5 kHz und CR8. Wer CR5 fährt, braucht rund 40 % weniger — die Coding Rate steht im LoRa-Kopf und ist je Sender verschieden
- **Keine Nachrichteninhalte.** Der Exporter zählt Pakete und benennt Typen, mehr nicht

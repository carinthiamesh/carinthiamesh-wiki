# CarinthiaMesh — Arbeitsanweisungen

Arbeitsordner für **wiki.carinthiamesh.com**, das Wiki eines MeshCore-Funknetzes in Kärnten. Alle Seiten liegen als Markdown in `pages/` und werden über die Wiki.js-API veröffentlicht.

**Sprache: Deutsch.** Wiki-Seiten, Ankündigungen und Commit-Nachrichten sind deutsch. Code und Dateinamen bleiben ASCII (`pages/netz__einstellungen.md`, `tools/namen-check.py`).

Fachlicher Wissensstand und offene Punkte stehen in **`HANDOVER.md`**, interne Hosts und Zugänge in **`INFRA.md`**. Diese Datei hier beschreibt, **wie** gearbeitet wird.

## Veröffentlichen

```bash
./wiki-push.sh repeater observer     # einzelne Seiten, Dateiname ohne .md
./wiki-push.sh                       # alle
./wiki-pull.sh                       # Live-Stand nach pages/ holen
./wiki-create.sh                     # nur für NEUE Seiten (push kann kein create)
```

`__` im Dateinamen ist ein `/` im Pfad. `pages-index.json` hält ID, Titel, Beschreibung und Tags — ohne Eintrag dort wird eine Seite nicht gepusht.

**Reihenfolge: erst pushen, dann committen.** So steht im Repo nur, was auch live ist. Vor einem Push, der eine Seite stark umbaut, lohnt ein `./wiki-pull.sh` — jemand kann im Browser editiert haben.

**Sprungmarken prüfen.** Wiki.js stellt Überschriften mit führender Ziffer ein `h-` voran: `### 3. Treiber` wird zu `#h-3-treiber`. Nach dem Push gegenprüfen:

```bash
curl -s https://wiki.carinthiamesh.com/flashen | grep -o 'id="[^"]*"'
```

## Commit-Nachrichten

Deutsch, umlautfrei, erste Zeile eine Aussage statt einer Etikette. Der Rumpf erklärt **warum** und nennt, was sich als falsch herausgestellt hat. Beispiele aus der Historie: `Goldeck ist nicht durch den Martennock erledigt`, `Der Treiber kommt vor dem Tastengriff`, `Weg C zurueckgenommen, Zahlen richtiggestellt`.

Jeder Commit endet mit `Co-Authored-By:` und `Claude-Session:`. Gearbeitet wird direkt auf `master`, ohne Branches — jede Änderung wird fertiggestellt und veröffentlicht, nicht geparkt.

## Werkzeuge in `tools/`

| Werkzeug | Zweck |
|---|---|
| `sicht.py` | Geländeprofil zwischen zwei Punkten, EU-DEM 25 m, k=4/3. Grundlage aller Streckenangaben auf `/repeater` |
| `namen-check.py` | Namens- und Positionsprobleme im Kärnten-Ausschnitt, acht Prüfungen |
| `spittal-verkehr.py` | Was ein Observer hört, nach Typ und Lesbarkeit |
| `verkehr-exporter.py` | Prometheus-Exporter: Herkunft, Typ, Sendezeit, Reichweite. Stack in `tools/verkehr-stack/` |
| `repeater-metrik.py` | Weitergereicht/direkt/letzter Sender je Repeater aus den Paketpfaden |
| `owner-info.py` | Owner-Info der Repeater über Funk abfragen (erzeugt Airtime!) |
| `grenze_geojson.py` | erzeugt `data/kaernten-grenze.geojson` |

Alle rechnen gegen `https://map.carinthiamesh.com/api/…` und brauchen keine Zugangsdaten. `sicht.py` legt einen Höhen-Cache neben sich ab (`tools/dem-cache.json`, in `.gitignore`).

## Die Karten-API richtig lesen

Fünf Fallen, die schon jeweils einmal zu einer falschen Aussage im Wiki geführt haben:

1. **Das Sieben-Tage-Fenster.** Die Karte führt nur, was in den letzten sieben Tagen gehört wurde. *Nicht mehr in der Karte* heißt **nicht** *abgebaut* — vor dem Streichen einer Zeile beim Betreiber nachfragen. Umgekehrt kann eine Kartenzeile einen Zustand von vor Tagen zeigen.
2. **Nach dem Namen filtern, nicht nach der Position.** Repeater ohne Koordinaten fallen sonst heraus; so fehlten `AT-SP-Pusarnitz` neun und `AT-KL-Pischeldorf` acht Tage in der Liste.
3. **`packet_count` bei `/api/observers` ist die Gesamtsumme seit `first_seen`**, nicht 24 Stunden. Echte 24-h-Zahlen nur aus `/api/packets` rechnen.
4. **`relay_count_24h` misst die Nähe zum nächsten Observer**, nicht den Netznutzen, und die Werte sind zwischen verschiedenen Tagen nicht vergleichbar — mit jedem neuen Observer steigen sie netzweit. Näheres auf `/repeater-auswertung`.
5. **`hash_size` verfällt mit den Adverts.** Steht dort nichts, kann das heißen *nie gesendet* oder *letztes Advert aus dem Fenster gefallen*.

## Geländeprofile mit `sicht.py`

Drei Dinge entscheiden über das Ergebnis, alle drei haben schon eine veröffentlichte Zahl gekippt:

- **Stützpunktabstand.** Dieselbe Strecke ergab mit 60 Punkten „frei, +224 m" und mit 1379 Punkten „blockiert". Grob abgetastet springt die Rechnung über Gelände neben dem Standort hinweg. **Grob taugt zum Aussortieren, nie zum Bestätigen** — für eine belastbare Aussage 25 m Abstand, also `--punkte (Streckenlänge in Metern / 25)`.
- **Wo die Fresnelzone gemessen wird.** Sie ist in der Streckenmitte breit und an den Enden fast null. `sicht.py` gibt deshalb getrennt aus: kleinste Reserve in Metern entscheidet *frei oder zu*, kleinster Fresnel-Anteil über die **ganze** Strecke entscheidet die Güte. Unter 60 % ist eine Strecke rechnerisch sichtbar und praktisch unzuverlässig.
- **Gipfel liegen im Raster zu tief.** Das 25-m-Modell glättet spitze Gipfel, und der Kartenpunkt trifft selten die höchste Zelle — beim Hochstadel 2681 m laut Karte gegen 2605 m im Modell. Deshalb `hoechster_punkt()` benutzen. **Wo die engste Stelle in den ersten hundert Metern liegt, ist die Aussage wertlos, nicht negativ.**

Und immer dazusagen: gerechnet, nicht gemessen. Das Modell kennt keinen Wald, kein Haus und keinen Liftmast.

## Ankündigungen in `ankuendigungen/`

Ein Ziel je Datei, nichts verschickt sich selbst. Format laut `ankuendigungen/README.md`:

| Muster | Ziel | Regeln |
|---|---|---|
| `*-funk.txt` | Mesh-Kanal | **eine Zeile = eine Sendung**, umlautfrei, unter 130 Zeichen, zwischen zwei Sendungen ≥ 30 s |
| `*-telegram.txt` | Telegram-Gruppe | reiner Text, **keine Sternchen** |
| `*-discord-*.md` | Discord | Discord-Auszeichnung, `<url>` unterdrückt die Vorschau |

Seit 01.09.2026 gilt: Technik und Ausfälle nach Discord, Fragen und Aufrufe nach Telegram, Wiederkehrendes in eigene Kanäle, Einmaliges nach `#kf`.

## Redaktionelle Regeln

- **Keine API-Wege auf öffentliche Seiten.** Endpunkte, `curl`-Zeilen und Query-Parameter gehören nicht ins Wiki.
- **Keine Nachrichteninhalte**, auch keine entschlüsselten. Zählungen und Kanalnamen ja, Texte nie. Ein öffentlicher Kanal ist nicht privat, aber Mitschreiben und Weiterverbreiten sind zweierlei.
- **Korrekturen bleiben sichtbar.** Wenn eine frühere Aussage falsch war, steht das mit Datum und Grund da, statt still ersetzt zu werden. Das ist auf `/repeater` mehrfach so gehandhabt und erwartet.
- **Betreiber namentlich, aber ohne Vorwurf.** Wer einen Namen oder eine Position falsch gesetzt hat, wird benannt, damit er sich erkennt — mit dem Befehl zur Abhilfe daneben.
- **Nicht jede Information ist zur Veröffentlichung.** Im Zweifel nachfragen, bevor etwas ins Wiki oder in eine Ankündigung kommt.

## Wiederkehrende Aufgabe: Listen abgleichen

„Repeaterliste updaten" heißt: `/repeater` gegen die Karten-API prüfen und veröffentlichen. Betroffen sind Hauptliste, die Liste ohne Namensschema, Room Server, *Technischer Stand*, *Wer sich lange nicht gemeldet hat* und *Nachbarschaft*. Dabei:

- Neue und weggefallene Knoten, Positionsdrift über 60 m, Hash-Größen, Datum des letzten Empfangs
- Zeilen mit veralteten Zahlen im Fließtext mitziehen — Adverts, „noch keine Weiterleitung", „zuletzt gehört am …"
- Wer aus dem Fenster zu fallen droht, wird angekündigt; wer herausgefallen ist, bleibt mit Datum stehen

## Kernfakten, die nicht neu recherchiert werden müssen

- **Funkparameter AT-weit:** 869,618 MHz · 62,5 kHz · SF8 · CR8 → `set radio 869.618,62.5,8,8`. Coding Rate darf abweichen, der Rest nicht.
- **Namensschema:** `AT-<Bezirkskennzeichen>-<Ort>`. Kärntner Kürzel: K, KL, VI, VL, FE, HE, SV, SP, VK, WO. Jede Auswertung filtert darauf — Kleinschreibung oder ein Leerzeichen statt des Bindestrichs fällt durch.
- **Namen werden bei 23 Zeichen abgeschnitten** (bei Knoten mit Position).
- **Kanal-Hash ist ein Byte.** Bei über 70 Kanälen sind Kollisionen sicher; er beweist nie, auf welchem Kanal ein Paket lief.
- **Reflash erzeugt ein neues Schlüsselpaar.** Für die Karte ist das ein neuer Knoten, der alte Eintrag bleibt sieben Tage.

## Laufendes Vorhaben: Lienz ans Netz

Osttirol hat Handgeräte, aber keinen Weg dorthin. Stand auf `/repeater#der-weg-nach-lienz`: vier geprüfte Wege, alle mit zwei neuen Standorten außer D1.

| Weg | über | Standorte | schwächste Strecke |
|---|---|---:|---:|
| D1 | Hochstadel 2640 m | **1** | 180 % — aber ohne jede Erschließung |
| B | Golzentipp 2275 m | 2 | 236 % |
| D2 | Scheuchenkopf 2697 m | 2 | 82 % |
| A | Jukbichl 1846 m | 2 | 65 % |

Alle enden am **Zettersfeld Mittelstation 1814 m** (nicht Bergstation — von oben verdeckt die eigene Kuppe die Stadt). Verworfen: Nassfeld, weil dort kein Bauwerk beide Richtungen sieht.

**Der wichtigste Befund ist ein anderer:** Aus dem Gailtal kommt nur der Dobratsch hinaus. Alle acht Gailtaler Repeater gegen alle vier westlichen Ziele gerechnet, keiner erreicht etwas — die Göriacher Alm fehlt 39 m und bleibt auch mit 20 m Mast blockiert. **Der halbe Westen hängt an einem Gerät.**

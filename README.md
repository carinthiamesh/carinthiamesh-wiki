# carinthiamesh-wiki

Arbeitsordner für **[wiki.carinthiamesh.com](https://wiki.carinthiamesh.com)**, das Wiki eines MeshCore-Funknetzes in Kärnten. Hier liegen die Seiteninhalte als Markdown, die Werkzeuge zur Netzauswertung und die fertigen Texte für Funk, Telegram und Discord.

**Das Wiki ist die Veröffentlichung, dieses Repo ist die Werkbank.** Seiten werden hier bearbeitet und über die Wiki.js-API hochgeladen, nicht umgekehrt.

## Was hier liegt

| | |
|---|---|
| `pages/` | alle Wiki-Seiten als Markdown. `__` im Dateinamen ist ein `/` im Pfad |
| `tools/` | Auswertung und Funkstreckenrechnung, siehe unten |
| `ankuendigungen/` | fertige Texte zum Herauskopieren, ein Ziel je Datei |
| `data/` | Geodaten, derzeit die Kärntner Landesgrenze als GeoJSON |
| `pages-index.json` | Seiten-IDs, Titel, Beschreibungen, Tags — braucht das Push-Skript |
| `CLAUDE.md` | wie hier gearbeitet wird: Konventionen, Fallen, redaktionelle Linien |

Nicht veröffentlicht sind `INFRA.md` und `HANDOVER.md` — dort stehen interne Hostnamen, Adressen und Betriebsabläufe. `CLAUDE.md` verweist an einigen Stellen darauf.

## Veröffentlichen

```bash
./wiki-push.sh repeater observer     # einzelne Seiten, Dateiname ohne .md
./wiki-push.sh                       # alle
./wiki-pull.sh                       # Live-Stand nach pages/ holen
./wiki-create.sh                     # nur für NEUE Seiten
```

Braucht `wikijs.env` mit einem API-Schlüssel. **Die Datei liegt nicht im Repo** und steht in `.gitignore`.

## Werkzeuge

Alle in Python 3, ohne Fremdbibliotheken, alle gegen die öffentliche API von `map.carinthiamesh.com`.

| Werkzeug | Zweck |
|---|---|
| `sicht.py` | Geländeprofil zwischen zwei Punkten. EU-DEM 25 m, Erdkrümmung k=4/3, erste Fresnelzone. Grundlage aller Streckenangaben im Wiki |
| `namen-check.py` | Namens- und Positionsprobleme im Kärnten-Ausschnitt, acht Prüfungen |
| `verkehr-exporter.py` | Prometheus-Exporter: woher der Verkehr kommt, wie weit er getragen wird, was er das Netz kostet. Stack in `tools/verkehr-stack/` |
| `spittal-verkehr.py` | was ein einzelner Observer hört, nach Typ und Lesbarkeit |
| `repeater-metrik.py` | weitergereicht, direkt gehört, letzter Sender je Repeater |
| `owner-info.py` | Owner-Info der Repeater über Funk abfragen. **Erzeugt Sendezeit** |
| `grenze_geojson.py` | erzeugt `data/kaernten-grenze.geojson` |

```bash
python3 tools/sicht.py 46.6031,13.6712 46.86308,12.79075 --mast 10 3
python3 tools/namen-check.py --nur 1 3 6
python3 tools/verkehr-exporter.py --einmal
```

`sicht.py` legt einen Höhen-Cache neben sich ab (`tools/dem-cache.json`, nicht im Repo).

## Drei Dinge, die eine Geländerechnung kippen

Alle drei haben hier schon eine veröffentlichte Zahl umgeworfen und stehen deshalb im Kopf von `sicht.py`:

1. **Der Stützpunktabstand.** Dieselbe Strecke ergab mit 60 Punkten „frei, +224 m" und mit 1379 Punkten „blockiert". Grob taugt zum Aussortieren, nie zum Bestätigen — für eine belastbare Aussage 25 m Abstand nehmen.
2. **Wo die Fresnelzone gemessen wird.** Sie ist in der Streckenmitte breit und an den Enden fast null. Die kleinste Reserve in Metern entscheidet *frei oder zu*, der kleinste Fresnel-Anteil über die ganze Strecke entscheidet die *Güte*. Unter 60 % ist eine Strecke rechnerisch sichtbar und praktisch unzuverlässig.
3. **Gipfel liegen im Raster zu tief.** Das 25-m-Modell glättet spitze Gipfel, und der Kartenpunkt trifft selten die höchste Zelle — beim Hochstadel 2681 m laut Karte gegen 2605 m im Modell. Dafür gibt es `hoechster_punkt()`.

Und immer dazusagen: **gerechnet, nicht gemessen.** Das Modell kennt keinen Wald, kein Haus und keinen Liftmast.

## Verwandte Repos

Dieses Repo ist nur die Werkbank fürs Wiki. Die Dienste im Netz haben eigene:

| Repo | Was |
|---|---|
| [meshinfra](https://github.com/achildrenmile/meshinfra) | aus der IT ins Funknetz senden |
| [carinthiameshobserver](https://github.com/achildrenmile/carinthiameshobserver) | Observer-Stack, Bridge und lokaler Broker |
| [meshbot](https://github.com/achildrenmile/meshbot) | Bot-Kommandos im Kanal |
| [meshwatch](https://github.com/achildrenmile/meshwatch) | Netzwache, Ausfallmeldung und Wochenbericht |
| [meshdiscord](https://github.com/achildrenmile/meshdiscord) | Spiegel nach Discord |
| [mc1migrator](https://github.com/achildrenmile/mc1migrator) | Migration von MC1 |

Firmware und Karte kommen von außerhalb: [MeshCore](https://github.com/meshcore-dev/MeshCore), [meshcomod](https://github.com/ALLFATHER-BV/meshcomod), [meshcore-packet-capture](https://github.com/agessaman/meshcore-packet-capture).

## Mitmachen

Das Netz lebt von Leuten, die einen Standort betreiben. Was gebraucht wird, steht unter [Mitmachen](https://wiki.carinthiamesh.com/mitmachen); wer einen Repeater hat, trägt ihn in die [Repeaterliste](https://wiki.carinthiamesh.com/repeater) ein.

Korrekturen an den Seiten gehen am einfachsten direkt im Wiki. Wer an den Werkzeugen etwas verbessert, schickt einen Pull Request.

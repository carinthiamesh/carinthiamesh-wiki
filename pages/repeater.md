# Repeater

Repeater sind die Infrastruktur des Netzes. Sie leiten weiter – als einzige. Ein guter Repeater am Berg bringt mehr als zwanzig Handgeräte im Tal.

## Wann lohnt sich ein Repeater?

Ein Repeater gehört an einen **festen Standort mit Aussicht** und dauerhafter Stromversorgung.

Sinnvoll:
- Erhöhter Standort mit freier Sicht ins Tal
- Dachboden, Hausdach, Mast, Berghütte
- Lücke zwischen zwei bestehenden Abdeckungsgebieten

Nicht sinnvoll:
- Wohnung im Erdgeschoss, Keller
- Standort, der schon von einem anderen Repeater versorgt wird
- Gerät, das du auch mitnimmst

> **Mehr Repeater sind nicht automatisch besser.** Jeder Repeater, der ein bereits versorgtes Gebiet abdeckt, verbraucht Sendezeit für Pakete, die ohnehin ankommen. Vor dem Aufstellen auf der [Karte](https://map.carinthiamesh.com/) schauen, ob dort schon jemand steht.
{.is-warning}

## Standort-Checkliste

Vor der Montage durchgehen. Jedes „nein" ist ein Grund, den Standort nochmal zu überdenken – nicht unbedingt ein Ausschluss, aber du solltest wissen, worauf du dich einlässt.

### Funk

- [ ] **Freie Sicht** in die Richtung, die versorgt werden soll. LoRa ist zwar erstaunlich zäh, aber ein Hang davor kostet mehr als jede Sendeleistung
- [ ] **Höhe über dem umgebenden Gelände** – nicht Meereshöhe. Ein Dach im Tal nützt weniger als ein Hang auf halber Höhe mit Sicht
- [ ] **Antenne kommt senkrecht und frei** – nicht neben einem Blechkamin, nicht unter einem Dachvorsprung, nicht innerhalb eines Metallgeländers
- [ ] **Kabelweg kurz** – jeder Meter Koax kostet Signal in beide Richtungen. Gerät möglichst nah an die Antenne
- [ ] Kein starker Störer daneben – WLAN-Richtfunk, Umrichter, PV-Wechselrichter

### Netz

- [ ] **Auf der [Karte](https://map.carinthiamesh.com/) nachgesehen**, ob das Gebiet schon versorgt ist
- [ ] Der Standort **schließt eine Lücke** oder verbindet zwei Gebiete, statt ein drittes Mal dasselbe Tal abzudecken
- [ ] Du erreichst von dort mindestens einen bestehenden Repeater – sonst hängt dein Node allein in der Landschaft

### Strom

- [ ] **Netzstrom vorhanden** – oder bewusst Solar
- [ ] Bei Solar: Panel **steil montierbar**, damit Schnee abrutscht und der flache Wintersonnenstand trifft
- [ ] Bei Solar: Akku für mehrere trübe Tage bemessen. Der Winter entscheidet, nicht der Sommer
- [ ] Steckdose oder Panel ist gegen versehentliches Abschalten gesichert

### Zugang

- [ ] **Du kommst im Winter hin.** Ein Repeater, den man von Dezember bis April nicht erreicht, fällt genau dann aus
- [ ] Ein Neustart ist ohne Kletterei möglich, oder du nimmst in Kauf, dafür hinzufahren
- [ ] Du weißt, wie du Firmware aktualisierst, ohne das Gerät abzubauen

### Rechtliches und Erlaubnis

- [ ] **Der Eigentümer weiß Bescheid und ist einverstanden** – Hausbesitzer, Grundeigentümer, Hüttenwart, Gemeinde. Schriftlich ist besser als mündlich
- [ ] Bei Mietobjekten: Zustimmung für die Durchführung durch die Gebäudehülle
- [ ] Sendeleistung im Rahmen – 500 mW e.r.p. **inklusive Antennengewinn** → [Rechtliches](/recht)

### Wetter und Sicherheit

- [ ] **Gehäuse dicht**, Kabeleinführung nach unten
- [ ] Befestigung hält Sturm und Schneelast aus – der Mast fällt sonst irgendwann jemandem auf den Kopf
- [ ] **Blitzschutz und Erdung** bedacht

> **Blitzschutz ist kein Nebenthema**, sobald ein Mast auf einem Dach oder exponiert am Berg steht. Das Folgende ist eine Orientierung, **keine Fachplanung** – maßgeblich ist die ÖVE/ÖNORM EN 62305, und bei einem Gebäude mit bestehender Blitzschutzanlage gehört die Anbindung von einer Fachkraft gemacht.
{.is-warning}

Worum es geht: Eine Antenne auf einem Mast ist der höchste Punkt und fängt Ladung ein. Zwei verschiedene Probleme:

**Direkteinschlag** – selten, aber dann total. Dagegen hilft nur eine echte Blitzschutzanlage, in deren Schutzbereich die Antenne liegt. Auf einem Gebäude mit vorhandener Anlage: **nicht selbst anschließen**, sondern anbinden lassen. Ohne Anlage gilt die Faustregel, die Antenne nicht zum höchsten Punkt zu machen.

**Überspannung durch nahe Einschläge und statische Aufladung** – viel häufiger, und dagegen kann man selbst etwas tun:

- **Mast und Antennenhalterung erden**, mit kurzem, direktem Weg nach unten, ausreichendem Querschnitt und ohne enge Biegungen
- **Koax-Schirm am Gebäudeeintritt auf die Erdung legen**
- **Überspannungsableiter** in die Antennenleitung, direkt am Eintrittspunkt
- Bei Solar: Panel- und Akkuleitungen nicht vergessen
- Kein Potenzialunterschied zwischen Antennenerde und Gebäudeerde – sonst fließt der Ausgleichsstrom durch dein Gerät

Bei einer Berghütte oder einem freistehenden Mast ohne Gebäude ist ein Erder nötig, keine Erdungsklemme an irgendetwas Metallischem.

**Was das Gerät selbst angeht:** Ein Repeater für 80 € ist ersetzbar, ein Dachstuhl nicht. Die Prioritäten in dieser Reihenfolge.

Wenn jemand von euch das fachlich gemacht hat und die konkrete Ausführung beschreiben kann: bitte [ergänzen](/mitmachen). Erfahrung von einem echten Aufbau ist mehr wert als diese allgemeine Liste.

### Und danach

- [ ] Name nach Schema `AT-<Bezirk>-<Name>` vergeben
- [ ] Owner Info gesetzt, damit man dich erreicht
- [ ] Regionen eingetragen
- [ ] Reichweite getestet und das Ergebnis im Wiki notiert

Alles dazu → **[Repeater Setup Guide](/repeater-setup)**

**Der Repeater kann nebenbei messen.** Ein Sensor für ein paar Euro am I²C-Bus liefert Gehäusetemperatur oder Solarstrom über die normale Telemetrie mit → [Sensoren am Repeater](/sensoren)

## Hardware

Entscheidend ist der Stromverbrauch. nRF52-Boards laufen solar, ESP32 in der Regel nicht.

Bewährt im CarinthiaMesh ist der **SenseCAP Solar Node P1** von Seeed: Panel, Akku und Outdoor-Gehäuse ab Werk. Sechs der eingetragenen Repeater laufen damit – Dobratsch, Gerlitzen, KFHQ, Göriacher Alm, Pöckau und Koralpe – und damit mehr als mit allem anderen zusammen.

Ebenfalls im Einsatz: **Elecrow ThinkNode M6** (Nötsch), **XIAO nRF52** (Pölling, St. Ulrich), **Heltec** (Knappenberg, Altenberg, Waidegg) und **Heltec Mesh Node T114** (Knappenberg). Heltec V3 ist ESP32 und braucht damit Netzstrom – solar läuft das nicht durch den Winter. Der T114 ist nRF52 und kann solar.

Details und Alternativen → [Geräte](/geraete)

> **Antennen:** RP-SMA, nicht SMA. Die Stecker sehen fast gleich aus und passen nicht zusammen.
{.is-warning}

## Aufbau

Vollständige Checkliste mit allen CLI-Befehlen → **[Repeater Setup Guide](/repeater-setup)**

1. Gerät mit der Rolle **Repeater** flashen → [Firmware flashen](/flashen)
2. Funkparameter setzen → [Funkeinstellungen](/netz/einstellungen)
3. Namen vergeben, der den Standort erkennen lässt
4. Admin-Passwort setzen – ohne das kann jeder deinen Repeater umkonfigurieren
5. Position eintragen, damit der Node auf der Karte erscheint

### Antenne und Aufbau

- Antenne so hoch und frei wie möglich, senkrecht
- Kurze Kabel. Jeder Meter Koax kostet Signal, und zwar in beide Richtungen
- Bei Richtantennen: die 500 mW e.r.p. gelten **inklusive Antennengewinn**. Siehe [Rechtliches](/recht)
- Gehäuse dicht, Kabeleinführung nach unten

## Stromversorgung

Solarbetrieb im Winter ist die eigentliche Herausforderung – kurze Tage, flacher Sonnenstand, Schnee auf dem Panel. Panel möglichst steil montieren, dann rutscht Schnee ab und der flache Wintersonnenstand trifft besser.

Angenehmer Nebeneffekt: PV-Module arbeiten in der Kälte **effizienter**, und Reflexion vom Schnee kann den Ertrag zeitweise sogar über den Nennwert heben.

### Darf man einen Akku unter null Grad laden?

Das ist die Frage, die sich jeder stellt, der einen Gipfelstandort plant – und die Datenblätter machen Angst. Beim **SenseCAP Solar Node P1** steht wie bei fast allen Li-Ion-Geräten:

| | |
|---|---|
| Entladen | −40 bis 60 °C |
| **Laden** | **0 bis 50 °C** |

Der Hintergrund ist real: Wird eine Li-Ion-Zelle unter null Grad geladen, lagert sich Lithium metallisch an der Anode ab statt sich einzulagern. Das ist ein bleibender Schaden und im Extremfall ein Sicherheitsproblem.

**Die Praxis sieht anders aus, und zwar sehr deutlich.**

### Felddaten aus Calgary

[YYCMesh](https://yycmesh.com/) betreibt seit zwei Jahren Dutzende nRF52-Solar-Nodes, darunter drei Gipfelstandorte über 2100 m. Winter dort nicht selten Richtung **−40 °C**. Verbaut überwiegend nackte, ungeschützte 18650 mit 3000–3500 mAh, Panels von 1 bis 6 W, Ladeströme typisch unter 200 mA.

**Ergebnis nach zwei Wintern: null Ausfälle.** Eine Zelle wurde vermessen – rund 3100 mAh Restkapazität gegenüber 3300 mAh neu, Innenwiderstand 26 mΩ bei 30 mΩ Spezifikation. Also innerhalb der Werkstoleranz.

Warum das funktioniert:

- **Geladen wird nur bei Sonne** – also zur wärmsten Tageszeit. Entladen wird nachts, wenn es am kältesten ist. Der natürliche Tageszyklus arbeitet für dich
- **Eigenerwärmung** durch den Ladestrom
- **Treibhauseffekt im Gehäuse** – innen ist es wärmer als die Umgebungsluft
- Vor allem aber: **sehr kleine Ladeströme.** Die Schäden, vor denen das Datenblatt warnt, treten bei zügigem Laden auf. Unterhalb von **0,1 C**, meist unter 0,05 C, ist das Thema praktisch entschärft

### Gerechnet für den P1

Der P1 hat ein **5-W-Panel** und Platz für **vier 18650**. Beim P1-Pro sind vier Zellen mit je 3350 mAh dabei, macht **13,4 Ah**.

Aus 5 W lässt sich im absoluten Bestfall gut 1 A Ladestrom holen. Das sind rund **0,08 C** – und das gilt für den sonnigsten Sommertag. Im Winter, bei tiefstehender Sonne und kurzen Tagen, liegst du weit darunter.

Der P1 sitzt damit **genau in dem Bereich, der sich als unkritisch erwiesen hat.**

### Was wichtiger ist als das Ladethema

**Reservekapazität.** Kälte senkt die nutzbare Kapazität vorübergehend, ohne bleibenden Schaden. YYCMesh nennt 3000 mAh als realistisches Minimum – mit 13,4 Ah bist du weit darüber.

**Panelneigung.** Steil, damit Schnee abrutscht. Ein zugeschneites Panel ist der wahrscheinlichere Ausfallgrund als eine geschädigte Zelle.

### Keinen NTC nachrüsten

Naheliegender Gedanke: einen Temperaturfühler an den TEMP-Pin des Ladereglers, der unter null Grad abschaltet. **Nicht machen.** YYCMesh hat das erwogen und verworfen – eine Thermistor-Abschaltung nützt nichts, wenn das Gerät monatelang unter null steht, dann lädt es eben gar nicht mehr.

Bei uns mit Frostperioden von Wochen statt Monaten wäre es zwar praktikabel, aber angesichts dieser Daten baut man sich eine zusätzliche Fehlerquelle für ein Problem ein, das offenbar keines ist.

**Eine Einschränkung, die ehrlich dazugehört:** Seeed veröffentlicht den Schaltplan des P1 nicht, und es hat auch niemand nachgemessen, ob eine Temperaturabschaltung verbaut ist. Die Entwarnung stützt sich also auf **Felddaten**, nicht auf die Schaltung. Bei zwei Jahren Betrieb unter härteren Bedingungen als unseren ist das eine gute Grundlage – aber es ist eine empirische, keine hergeleitete.

<!-- TODO: Erfahrungswerte Speikkogel eintragen – Panelgröße, Akkukapazität, Laufzeit über Winter -->

## Betrieb

Ein Repeater ist keine Sache, die man aufstellt und vergisst:

- Erreichbarkeit gelegentlich prüfen – am einfachsten über die [Karte](https://map.carinthiamesh.com/)
- Firmware aktuell halten → [Setup Guide](/repeater-setup)
- Ausfälle und Wartung ankündigen

### Ausfall und Wartung melden

Wenn ein Repeater länger weg ist, sucht sonst jemand anderes den Fehler bei sich. Deshalb:

1. **Im Kanal `#at-ktn` kurz Bescheid geben** – was, wie lange, warum. Ein Satz reicht
2. **In der Repeaterliste** unten in der Spalte *Anmerkung* vermerken, wenn es länger dauert
3. Nach der Rückkehr: Eintrag wieder entfernen

Das gilt für geplante Wartung genauso wie für „Akku leer, komme erst nächste Woche hin". Lieber einmal zu viel gemeldet.

Umgekehrt: Bevor du bei einem fremden Repeater einen Ausfall meldest, auf der [Karte](https://map.carinthiamesh.com/) nachsehen, ob er wirklich weg ist oder nur gerade nichts weiterzuleiten hatte. `last_seen` steigt nur bei Verkehr.


## Repeater im CarinthiaMesh

**50 Zeilen** mit Kärntner Namensschema, Stand 11. September 2026 — **zwei davon führt die Karte nicht mehr.** Neu dabei ist `AT-FE-Sankt Urban Rpt`, **der erste Repeater im Bezirk Feldkirchen** und damit der letzte weiße Fleck Kärntens → [Sankt Urban hängt an einem Riegel](#sankt-urban-hängt-an-einem-riegel). Drei tragen Test im Namen: `AT-SV-TestRepeater-PV`, `AT-VI-KF-Test-01` und `AT-SP-VI-Testrepeater`. Was sich aus den Wegen der Pakete über das Netz ablesen lässt und was nicht: **[Das Netz in Zahlen](/repeater-auswertung)**.

**Der Westen ist heute weiter gerückt.** `AT-HE-KREUZBERG` meldet sich seit 10.09., 10:52 und trägt auf Anhieb — er steht auf 1011 m im Lesachtal, **20 km westlich von Waidegg**, und ist damit der westlichste Repeater Kärntens. Sein nächster Nachbar ist 16 km entfernt. Was das für Osttirol bedeutet: **[Der Weg nach Lienz](#der-weg-nach-lienz)**.

Zwei weitere kamen heute dazu: **`AT-SP-Gendorf`** bei Spittal, der sofort Verkehr trägt, und **`AT-SP-VI-Testrepeater`**, der trotz `SP` im Namen 860 m neben `AT-VI-KFHQ` **im Bezirk Villach** steht.

**Und zwei sind heute aus der Karte gefallen, genau wie vorhergesagt:** `AT-HE-Waidegg` und `AT-SP-Leppner_Alm-01`, beide zuletzt am 3. September gehört. **Die Zeilen bleiben stehen** — die Karte hat sie vergessen, das heißt nicht, dass die Geräte weg sind. Wer in der Gegend ist, schaut nach.

> **Die Karte vergisst nach sieben Tagen.** Der älteste Zeitstempel im Datensatz ist am 10.09. um 18:22 der 03.09., 15:54 — auf wenige Minuten genau sieben Tage. Wer länger nichts gehört hat, fällt heraus, egal ob das Gerät noch am Mast hängt. Eine Zeile zu streichen, weil die Karte den Knoten nicht mehr führt, ist deshalb eine Aussage über die Karte und nicht über den Repeater — im Zweifel beim Betreiber nachfragen.
{.is-warning}

Umgezogen ist keiner, alle Positionen liegen innerhalb von 60 m der Vorwerte.

Diese Tabelle ist für das, was die Karte **nicht** wissen kann: wer betreibt das Ding, mit welcher Hardware, welches Gebiet deckt es ab, wen ruft man bei Störungen an. Weiterleitungszahlen stehen bewusst nicht in den Zeilen — sie ändern sich täglich, der gesammelte Stand steht unter [Technischer Stand](#technischer-stand), live liefert ihn `!netz` oder die [Karte](https://map.carinthiamesh.com/).

> **Die Weiterleitungszähler der Karte sind seit Anfang September um ein Vielfaches gestiegen** — bei der Göriacher Alm von 546 am 31.08. auf über 1800 heute. Weitergeleitet wird deswegen nicht mehr: Mit `AT-SP-GaSt-Observer` (02.09.) und `AT-KL-WFR-Observer` (03.09.) hören zwei Observer mehr zu, und damit werden mehr Pfade überhaupt beobachtet. **Zahlen aus verschiedenen Tagen sind deshalb nicht vergleichbar**, und aus den Zeilen unten sind sie darum weitgehend verschwunden. Warum die Zahl auch am selben Tag kein Leistungsmaß ist → [Das Netz in Zahlen](/repeater-auswertung)
{.is-warning}

**Trag deinen Repeater ein.** Name und Position stehen schon da, der Rest fehlt und den weißt nur du.

| Name | Bezirk | Position | Betreiber | Hardware | Anmerkung |
|---|---|---|---|---|---|
| `AT-FE-Sankt Urban Rpt` | **FE** | 46.7521, 14.1727 | Stefan Dobernig |  | **Der erste Repeater im Bezirk Feldkirchen, seit 07.09.2026** — damit ist der letzte weiße Bezirk Kärntens besetzt. 815 m. **Er wird gehört, trägt aber nichts**: zwei Adverts, null Weiterleitungen in 24 h. Nach Klagenfurt ist er verstellt, nach Süden offen — `SI-Golica` auf 30,4 km mit 216 % Fresnelzone → [Sankt Urban hängt an einem Riegel](#sankt-urban-hängt-an-einem-riegel). Am selben Standort steht der Companion `AT-FE-SD` |
| `AT-HE-KREUZBERG` | HE | 46.6562, 12.9772 |  |  | **Neu seit 10.09.2026, 10:52 — und auf Anhieb der westlichste Repeater Kärntens.** 1011 m im Lesachtal, 17 Adverts am ersten Tag, trägt sofort Verkehr. Sein nächster Nachbar ist 16 km entfernt, der Dobratsch **53,3 km** (Strecke frei, Fresnelzone 185 %). **Er ist der Ansatzpunkt für Osttirol** → [Der Weg nach Lienz](#der-weg-nach-lienz). Meldet 1-Byte-Hash, siehe [Technischer Stand](#technischer-stand) |
| `AT-HE-Waidegg` | HE | 46.6301, 13.2240 | OE8CKK Chris, oe8ckk@kommeter.at | Heltec | **Seit 10.09.2026 nicht mehr in der Karte** — zuletzt gehört am 03.09., sieben Tage ohne Empfang. War seit 19.08. der erste Repeater im Bezirk Hermagor. **Sein Anker war der Dobratsch auf 34,3 km** — die vier näheren Nachbarn sind alle vom Gelände blockiert, um 578 bis 1331 m. Die Zeile bleibt, bis jemand vor Ort war |
| `AT-K-Annabichl` | K | 46.6380, 14.3259 |  |  |  |
| `AT-K-Emmersdorf` | K | 46.6747, 14.2806 |  |  | Trägt den Klagenfurter Verkehr Richtung Drautal. Steht 900 m von `AT-K-Emmersdorf HB` entfernt — beide tauchen in denselben Pfaden auf |
| `AT-K-Emmersdorf HB` | K | 46.6666, 14.2795 |  |  | **Steht 900 m von `AT-K-Emmersdorf`** und trug im Vergleich durchweg deutlich weniger. Wer beide betreibt, könnte prüfen, ob einer davon entbehrlich ist — zwei Repeater am selben Ort verlängern Pfade, ohne Abdeckung zu gewinnen |
| `AT-K-Innere Stadt` | K | 46.6248, 14.3047 |  |  | **Neu in der Liste am 02.09.2026.** Er galt zuletzt als stiller Knoten und trägt einen erheblichen Teil des Klagenfurter Verkehrs — bei fünf Adverts insgesamt. Wer ihn betreibt, ist offen |
| `AT-K-KLAGENFURT-HDK` | K | 46.6130, 14.3185 |  |  |  |
| `AT-K-Klagenfurt-SÜD` | K | 46.6090, 14.3522 |  |  |  |
| `AT-K-Maria Saaler Berg` | K | 46.6664, 14.3442 |  |  | Osttor des Zentralraums. Hält die 58,6-km-Strecke zur Göriacher Alm und ist damit die Verbindung Klagenfurt ↔ unteres Gailtal |
| `AT-K-Waldy-SolarRepeate` | K | **sendet `0,0`** |  |  | **Neu seit 06.09.2026.** Trägt schon Verkehr, liegt auf der Karte aber im Golf von Guinea, weil er `0,0` als Position sendet. Wer ihn betreibt: Position in der App eintragen, dann steht er dort, wo er wirklich ist. Der Name ist am Ende abgeschnitten — MeshCore begrenzt die Länge. Meldet 1-Byte-Hash |
| `AT-K-Wölfnitz-9061` | K | 46.6641, 14.2570 |  |  | **Neu seit 28.08.2026.** Klagenfurter Westen, 9061 ist die Postleitzahl. Steht 1,7 km von `AT-K-Emmersdorf HB` und 2,2 km von `AT-K-Emmersdorf` — **drei Repeater auf gut zwei Kilometern**, das verlängert Pfade, ohne Abdeckung zu gewinnen. Wer die drei betreibt, könnte das untereinander abstimmen. Meldet 1-Byte-Hash, siehe [Technischer Stand](#technischer-stand) |
| `AT-KL-Gurnitz` | KL | 46.5988, 14.3854 |  |  | **Die Namensdublette ist weg** — der gleichnamige Knoten 25 m weiter (46.5986) ist seit dem 23.08. aus der Karte verschwunden. Das hier ist der frühere `AT-KL-Gurnitz TEST` |
| `AT-KL-Lambichl` | KL | 46.5773, 14.2800 |  |  | **Position seit dem 24.08. gesetzt** — vorher sendete er `0,0` und lag damit auf der Karte im Golf von Guinea. Inzwischen 25 Adverts, trägt lokal mit. Der alte Eintrag mit dem zweiten Schlüssel ist aus der Karte gefallen |
| `AT-KL-Matzen-JAK-R01` | KL | 46.5148, 14.3605 |  |  | **Steht seit dem 26.08. 1,9 km weiter südöstlich.** Gehört zu den tragenden Knoten im Zentralraum |
| `AT-KL-Pischeldorf` | KL | **meldet keine** |  |  | **Neu in dieser Liste am 06.09.2026, im Netz seit 29.08.** Zehn Adverts, zuletzt gehört am 05.09., keine Weiterleitung. Ohne Koordinaten steht er auf der Karte nicht, ist aber trotzdem da. Wer ihn betreibt: Position in der App eintragen, dann lässt sich auch sagen, was er abdeckt |
| `AT-VI-AnhmLow.RepSol#16` | VI | 46.6586, 13.8974 |  |  | **Neu seit 02.09.2026.** Annenheim unten, 500 m vom oberen Gerät und 1,7 km von der Gerlitzen. Läuft ein, 14 Weiterleitungen am ersten vollen Tag |
| `AT-VI-AnnhmUp.RepSol#14` | VI | 46.6600, 13.8909 |  |  | **Neu seit 03.09.2026.** Annenheim oben, das Gegenstück zu `AT-VI-AnhmLow.RepSol#16` |
| `AT-VI-Dobratsch` | VI | 46.6031, 13.6712 | t.me/oe8yml, oe8yml@rednil.at | SenseCap P1 | Kärnten Funkt Repeater |
| `AT-VI-Gerlitzen` | VI | 46.6737, 13.8966 | t.me/Andrephilipp23 | SenseCap P1 | Kärnten Funkt Repeater |
| `AT-VI-KF-Test-01` | VI | 46.6105, 13.8551 |  |  | **Neu seit 09.09.2026**, erstes Advert um 09:11. Steht **400 m von `AT-VI-KFHQ`** und trug am ersten Tag schon 38 Weiterleitungen. Testknoten dem Namen nach — beim gleichnamigen Vorgänger im Gailtal, `AT-VL-KF-TEST-01`, stand später ein Dauerbetrieb an derselben Stelle |
| `AT-VI-KFHQ` | VI | 46.6087, 13.8505 | t.me/oe8yml, oe8yml@rednil.at | SenseCap P1 | Kärnten Funkt Repeater |
| `AT-VL-Altenberg` | VL | 46.6866, 13.6151 | oe8wbg, wheine89@outlook.de | Heltec | Deckt Millstatt, Seeboden und Ferndorf ab. Der namenlose `Test_kreuzen` 1,3 km westlich ist am 30.08. aus der Karte verschwunden, obwohl er tags zuvor noch gehört wurde |
| `AT-VL-GoeriacherAlm` | VL | 46.5461, 13.5975 | oe8mdt@outlook.com | SenseCap P1 | Unteres Gailtal, Übergang Richtung Slowenien. Einer der verkehrsstärksten Knoten des Netzes, mit vier slowenischen Nachbarn (bis 78 km) und der Koralpe (108 km) |
| `AT-VL-Nötsch` | VL | 46.5886, 13.6208 | t.me/oe8yml, oe8yml@rednil.at | Elecrow ThinkNode M6 | Umbau abgeschlossen, seit 19.08.2026 unter diesem Namen. Meldet sich selten per Advert (siebzehn insgesamt) — wer ihn in der Kontaktliste vermisst, legt ihn von Hand an. Trägt trotzdem, und zwar viel. Am selben Standort läuft seit 01.09. der Room Server `AT-VL-DobratschEcho📢`, siehe [Room Server](#room-server). Die beiden Kärnten-Funkt-Geräte am selben Standort, `AT-VL-KF-TEST-01` und `AT-VL-KF-Spare002`, sind am 30.08. aus der Karte gefallen — sieben Tage ohne Empfang, siehe Kasten oben |
| `AT-VL-9611RP` | VL | 46.5964, 13.6139 |  |  | **Neu seit 28.08.2026.** 9611 ist die Postleitzahl von Nötsch im Gailtal. Steht 1,0 km von `AT-VL-Nötsch`, 4,5 km vom Dobratsch. Läuft sauber durch: sechzehn Adverts, zuletzt gehört am 05.09. **Aus dem Anlaufen ist Tragen geworden** — die Karte zählt für ihn inzwischen sehr viele Weiterleitungen. Vorsicht bei der Zahl: Er steht 1,0 km vom Observer in Nötsch, und Observer-Nähe bläht sie auf. Meldet **3-Byte-Hash**, siehe [Technischer Stand](#technischer-stand) |
| `AT-VL-Oberthörl` | VL | 46.5499, 13.6602 |  |  | **Neu seit 02.09.2026** — und auf denselben Koordinaten wie der frühere `AT-VL-KF-TEST-01`, der Ende August aus der Karte gefallen ist. War auf Anhieb einer der tragenden Knoten im Gailtal. Vier Adverts, zuletzt gehört am 05.09. |
| `AT-VL-Poeckau` | VL | 46.5492, 13.7411 | oe8mdt@outlook.com | SenseCap P1 | Lokaler Verteiler |
| `AT-SV-Knappenberg-Basis` | SV | 46.9404, 14.5639 |  |  | **Neu seit 02.09.2026**, 200 m von `AT-SV-Knappenberg-PV` — damit drei Geräte am selben Standort. Drei Adverts, zuletzt gehört am 08.09., meldet keine Hash-Größe: sieht nach einem Aufbau in Arbeit aus |
| `AT-SV-Knappenberg-PV` | SV | 46.9411, 14.5618 | t.me/oe8hsf | Heltec | Verteiler Knappenberg. Meldet **3-Byte-Hash** — einer von inzwischen vieren, siehe [Technischer Stand](#technischer-stand) |
| `AT-SV-Knappenberg📡` | SV | 46.9688, 14.5738 |  |  | **Neu seit 07.09.2026**, 3,2 km nördlich von `AT-SV-Knappenberg-PV` — damit vier Geräte im Raum Knappenberg. **Hat noch kein einziges Advert gesendet**: Die Karte kennt ihn nur daraus, dass er in den Pfaden anderer Pakete vorkommt. Position und Rolle sind also beobachtet, nicht selbst gemeldet, und die Hash-Größe ist unbekannt. Trägt trotzdem Verkehr |
| `AT-SV-TestRepeater-PV` | SV | 46.9375, 14.5416 | t.me/oe8hsf | Heltec Mesh Node T114 | Hieß bis 22.08.2026 `AT-SV-Knappenberg-Solar`, gleicher Standort. Trägt trotz Testbetrieb durchgehend viel Verkehr |
| `AT-SP-Martennock` | SP | 46.7576, 13.4752 |  |  | **Neu seit 20.08.2026**, trägt seither viel. **Seit 08.09. nicht mehr gehört** — fällt am 15.09. aus dem Sieben-Tage-Fenster, wenn er sich nicht meldet. Er steht 5,4 km südsüdwestlich von Spittal und **1,26 km neben dem geplanten Standort Goldeck**; austauschbar sind die beiden trotzdem nicht, zum Hochstadel fehlen dem Martennock 48 m → [Geplant und im Aufbau](#geplant-und-im-aufbau) |
| `AT-SP-Leppner_Alm-01` | SP | 46.7693, 13.0241 |  |  | **Neu seit 03.09.2026** und der westlichste Repeater Kärntens. Die nächsten Nachbarn sind `AT-HE-Waidegg` (21,7 km) und `AT-SP-Sachsenburg Rep.` (26,0 km) — er steht damit dort, wo die [Lücken](#lücken) im westlichen Drautal beschrieben sind. **Seit 10.09.2026 nicht mehr in der Karte** — ein einziges Advert insgesamt, zuletzt gehört am 03.09. Er trug bis zuletzt Verkehr, meldete sich nur nicht mehr. Meldete zuletzt 3-Byte-Hash. Die Zeile bleibt, bis jemand vor Ort war |
| `AT-SP-Sachsenburg Rep.` | SP | 46.8291, 13.3545 |  |  | Neu seit 24.08.2026, **inzwischen eingelaufen**: 78 Adverts, zuletzt gehört am 06.09. Damit reicht die Kette im Drautal 10,6 km westlich über Spittal hinaus. **Seit 31.08. auf 2-Byte-Hash umgestellt** |
| `AT-SP-Pusarnitz` | SP | 46.8424, 13.3999 |  |  | **Neu in dieser Liste am 30.08.2026, aber nicht neu im Netz** — erstes Advert am 21.08., inzwischen 51, zuletzt gehört am 06.09. Er wurde hier neun Tage lang übersehen. Steht 3,8 km nordnordwestlich von `AT-SP-Sachsenburg Rep.` und 8,0 km von `AT-SP-oe8dle-Repeater`, damit der dritte Repeater im oberen Drautal. **Trägt seit dem 31.08. messbar Verkehr.** Meldet 1-Byte-Hash, siehe [Technischer Stand](#technischer-stand) |
| `AT-SP-Gendorf` | SP | 46.8078, 13.4350 |  |  | **Neu seit 10.09.2026, 12:46.** Bei Spittal, 4,0 km von den Companions rund um `AT-SP-oe8dle`. Drei Adverts, trägt vom ersten Tag an Verkehr. Meldet 1-Byte-Hash |
| `AT-SP-VI-Testrepeater` | **VI** | 46.6048, 13.8407 |  |  | **Neu seit 10.09.2026, 12:44 — und der Name passt nicht zum Standort.** Er heißt `AT-SP-`, steht aber **860 m von `AT-VI-KFHQ`** und damit im Bezirk Villach. Wer ihn betreibt: `set name AT-VI-…` → [Namensgebung](/best-practises#namensgebung). Ein Advert, noch keine Weiterleitung |
| `AT-SP-9872-SAPPL-REP` | SP | 46.7919, 13.6247 |  |  | Steht 66 m von `AT-SP-9872-SAPPL-solar`, offenbar derselbe Standort |
| `AT-SP-9872-SAPPL-solar` | SP | 46.7919, 13.6256 |  |  | Siehe `AT-SP-9872-SAPPL-REP`, 66 m entfernt |
| `AT-SP-oe8dle-Repeater` | SP | 46.8050, 13.4899 | oe8dle@oevsv.at |  | Repeater Spittal, der verkehrsstärkste Knoten im oberen Drautal. 10,6 km westnordwestlich steht seit 24.08. `AT-SP-Sachsenburg Rep.`, 6,6 km östlich seit 10.09. `AT-SP-Gendorf`. 5,4 km südsüdwestlich steht `AT-SP-Martennock` |
| `AT-SP-Relay` | SP | meldet keine |  |  | **Neu am 09.09.2026** — und gleich **mit zwei Schlüsseln** innerhalb von zweieinhalb Stunden (07:16 und 09:59). Keine Position, noch keine Weiterleitung, 1-Byte-Hash. Sieht nach einem Aufbau aus, bei dem gerade geflasht wird; die ältere der beiden Zeilen verschwindet nach sieben Tagen von selbst |
| `AT-VK-Gablern` | VK | 46.5920, 14.6625 |  |  | Meldet sich selten per Advert und leitet trotzdem weiter — beides sind verschiedene Dinge. Trägt den Jauntaler Verkehr, bei neunzehn Adverts insgesamt |
| `AT-VK-KATR01` | VK | 46.5799, 14.7436 |  |  | Meldet seit dem 29.08. **3-Byte-Hash** statt 2, siehe [Technischer Stand](#technischer-stand) |
| `AT-VK-OBERBURG-HDK` | VK | 46.6009, 14.6175 |  |  |  |
| `AT-WO-Brandlalm-HDK` | WO | 46.7248, 14.9685 |  |  | **Neu seit 26.08.2026**, inzwischen in Betrieb und mit den ersten Weiterleitungen. Sechs Adverts, zuletzt gehört am 05.09. Steht 8,1 km westnordwestlich von `AT-WO-Koralpe` und 5,5 km nordöstlich von `AT-WO-V3`, also mitten im dichtesten Teil des Lavanttaler Netzes |
| `AT-WO-Koralpe` | WO | 46.7939, 14.9594 | t.me/JhoGraessl | SenseCap P1 | Zubringer aus der Steiermark und dem restlichen Österreich |
| `AT-WO-Pölling` | WO | 46.7925, 14.7587 | t.me/JhoGraessl | XIAO NRF52 | Lokaler Zubringer fürs Lavanttal. Gehört durchgehend zu den verkehrsstärksten Knoten |
| `AT-WO-St.Ulrich` | WO | 46.7718, 14.8967 | t.me/JhoGraessl | XIAO NRF52 | Lokaler Verteiler für St. Ulrich. Kein Testbetrieb mehr, Suffix seit 19.08.2026 weg. Eines der beiden Osttore des Netzes |
| `AT-WO-V3` | WO | 46.7759, 14.9371 |  |  | Meldet 1-Byte-Hash, siehe [Technischer Stand](#technischer-stand) |

Die Namen und Positionen oben stammen aus der Karte – dort steht nur, was ein Node selbst über sich meldet. **Betreiber, Hardware und Abdeckung weiß niemand außer dir.**

**Nicht in der Tabelle, aber in Kärnten** — fünf Repeater ohne Namensschema. Sie fallen damit aus **jeder** Auswertung heraus, die nach `AT-<Bezirk>-` filtert: aus der Liste oben, aus [Das Netz in Zahlen](/repeater-auswertung), aus `!netz` und aus der [Netzwache](/netzwache). Wer einen davon betreibt, braucht nur `set name AT-VL-<Ort>` → [Namensgebung](/best-practises#namensgebung)

| Name | Position | seit | zuletzt gehört | Anmerkung |
|---|---|---|---|---|
| `OLC Nmbrsttn AT-0` | 46.8109, 13.5874 | 15.08.2026 | 08.09. | Zwischen Seeboden und Spittal, 3,4 km von `AT-SP-oe8dle-Repeater`. Sieben Adverts insgesamt, trägt durchgehend Verkehr |
| `At-Sp-Sachseburg 2` | 46.8290, 13.3544 | 10.09.2026 | 10.09. | **Neu, und er steht 10 m von `AT-SP-Sachsenburg Rep.`** — offenbar ein zweites Gerät am selben Mast. Trägt kräftig mit. Der Name hat zwei Fehler auf einmal: klein geschriebenes `At-Sp-`, das der Filter nicht nimmt, und ein fehlendes `n` in Sachsenburg |
| `At-Sp-Vi-Proberepeater` | 46.8278, 13.3497 | 08.09.2026 | 08.09. | **Neu.** Steht **390 m von `AT-SP-Sachsenburg Rep.`** — dem Namen nach ein Probeaufbau. Ein Advert, noch keine Weiterleitung. Die Schreibweise `At-Sp-` ist nicht das Schema: Es filtert auf Großbuchstaben, damit fällt er aus jeder Auswertung |
| `🤖 Wintermute 📡` | 46.5385, 13.7024 | 08.09.2026 | 08.09. | Im Gailtal, 3,2 km von `AT-VL-Poeckau`. **Fiel am 07.09. aus der Karte und war am 08.09. wieder da — mit neuem Schlüssel**, an derselben Stelle. Für die Karte ist er damit ein neuer Knoten, tatsächlich ist es dasselbe Gerät nach einem Reflash. Trägt wieder Verkehr |
| `TooltimeRepeater` | 46.7700, 13.6500 | 30.08.2026 | 03.09. | Erstes Advert am 30.08. um 02:53, inzwischen zehn. **Die Position ist auf zwei Nachkommastellen gerundet** — auf der Karte kann er damit gut einen Kilometer daneben liegen. Grob im Raum Sappl, 3,1 km von `AT-SP-9872-SAPPL-REP`. Trägt weiter, meldet sich aber seit 03.09. nicht mehr |

**Seit dem 6. September ist keiner weggefallen.** Weiterhin weg sind `SF 7-8 Bridge` am Packsattel, zuletzt am 23.08. gehört — der fiel nach sieben Tagen planmäßig aus der Karte — und `Test_kreuzen` bei Altenberg, der am 29.08. noch gehört wurde und trotzdem verschwunden ist. Dafür gibt es weiterhin keine Erklärung aus den Daten: kein Knoten an der Position, kein ähnlicher Name, kein Umzug.

### Sankt Urban hängt an einem Riegel

`AT-FE-Sankt Urban Rpt` läuft seit dem 7. September auf **46.7521 / 14.1727, 815 m** und ist der erste Repeater im Bezirk Feldkirchen. Er wird von der Karte geführt, hat aber in 24 Stunden **keine einzige Weiterleitung**. Das liegt nicht am Gerät.

**Nach Südosten ist der Standort verstellt.** Alle sechs Klagenfurter Repeater scheitern an derselben Stelle — einem Rücken auf 826 bis 859 m, gut zwei Kilometer südöstlich:

| Ziel | fehlt | Ziel | fehlt |
|---|---:|---|---:|
| `AT-K-Wölfnitz-9061` | −110 m | `AT-K-Annabichl` | −63 m |
| `AT-K-Emmersdorf` | −102 m | `AT-K-Innere Stadt` | −82 m |
| `AT-K-Emmersdorf HB` | −157 m | `AT-K-KLAGENFURT-HDK` | −79 m |

Der Rücken liegt rund 34 m über einer Antenne auf 10 m Mast. **Dagegen hilft kein Mast** — es bräuchte 45 Meter.

**Nach Süden dagegen ist er offen, und zwar besser als erwartet.** Zwei Strecken tragen, beide ohne neues Gerät:

| Ziel | km | 3 m Mast | 15 m | 20 m |
|---|---:|---|---|---|
| **`SI-Golica`** | 30,4 | **frei, 216 %** | — | frei, 303 % |
| `AT-KL-Matzen-JAK-R01` | 30,0 | frei, 34 % | frei, 75 % | frei, **92 %** |

**`SI-Golica` ist die mit Abstand beste Verbindung des Standorts.** 1750 m im Karawankenkamm, und der schwächste Punkt der ganzen Strecke hat 216 % der Fresnelzone frei — bei 3 m Antennenhöhe, ohne Mastbau. Die kleinste Reserve von 12 m liegt am Golica-Gipfel selbst, wo die Fresnelzone nur noch 3,7 m misst; mitten auf der Strecke sind es 40 m Reserve bei 18,6 m Zone. Golica trägt mit über 1100 Weiterleitungen in 24 Stunden ohnehin einen erheblichen Teil des Kärntner Binnenverkehrs, siehe [Nachbarschaft](#nachbarschaft).

**Matzen ist die innerösterreichische Rückfallebene, lebt aber vom Mast.** Bei 3 m sind nur 34 % Fresnelzone frei — rechnerisch eine Verbindung, praktisch keine verlässliche, und genau das erklärt die null Weiterleitungen. Ab etwa 15 m wird sie brauchbar. Die Engstelle ist wieder derselbe Rücken bei km 2,4, deshalb wirkt dort jeder Meter Höhe.

> **Hier stand bis zum 11.09. abends, es gebe genau eine brauchbare Strecke.** Das war falsch — `SI-Golica` war in der ersten Prüfung nicht dabei, weil ich nur Kärntner Knoten gerechnet hatte. Der Hinweis kam aus der Gruppe.
{.is-info}

**Drei Beinahe-Treffer, bei denen auch 30 m Mast nicht reichen:** `AT-K-Maria Saaler Berg` (−8 m bei 3 m, −1 m bei 30 m), `AT-KL-Gurnitz` (−25 m auf −1 m) und `AT-VI-Dobratsch` (41,7 km, ab 30 m Mast rechnerisch frei, aber mit 4 % Fresnelzone wertlos). Bei Maria Saaler Berg liegt die Engstelle **am anderen Ende** — dort müsste die Antenne höher, nicht in Sankt Urban.

**`AT-VI-Gerlitzen` ist endgültig zu**, obwohl er mit 1460 m hoch genug wirkt: −116 m selbst mit 20 m Masten an beiden Enden. Die Blockade sitzt bei km 20,1 auf 1518 m — der Vorberg des Massivs steht zwei Kilometer vor dem Gipfel und ist in der Sichtlinie höher als das Ziel. Der Gerlitzen liegt hinter seiner eigenen Schulter.

**Zwei mögliche Zwischenstandorte**, beide aus dem Gespräch in der Gruppe:

| Standort | Position | km | Fresnelzone |
|---|---|---:|---|
| **Ulrichsberg** | 46.70242, 14.29707 | 11,0 | **148 %** bei 3 m Mast |
| Taubenbühel | 46.66085, 14.05463 | 13,6 | 60 %, grenzwertig |

**Der Ulrichsberg kann mehr, als Sankt Urban anzuschließen.** Von 1010 m sieht er auch `AT-VI-Gerlitzen` (30,7 km, 167 %), `AT-SV-Knappenberg-PV` (33,3 km, 119 %) und `AT-KL-Matzen-JAK-R01` (21,4 km, 114 %) — und mit 10 m Mast den halben Klagenfurter Westen. Er steht deshalb jetzt unter [Geplant und im Aufbau](#geplant-und-im-aufbau). Gebaut werden müsste er trotzdem erst.

> **Die Reihenfolge ist damit klar:** Zuerst `SI-Golica`, denn die Strecke ist schon bei 3 m Antennenhöhe solide und kostet kein Gerät. Matzen als zweites Ziel, dort hilft jeder Meter Mast. Erst wenn beides nicht trägt, lohnt das Gespräch über den Ulrichsberg.
{.is-info}

### Der Weg nach Lienz

**In Lienz gibt es seit dem 4. September Knoten** — `AT-LZ Ladi2` und seit dem 10. September `AT-LZ-OPJ`, beides Handgeräte in der Stadt. Was fehlt, ist der Weg dorthin: **kein einziger Kärntner Repeater sieht das Lienzer Becken.** Der beste Versuch, Dobratsch auf den Hochstein, verfehlt um 30 m; alles andere um mehrere hundert.

Gerechnet mit EU-DEM 25 m, k=4/3, 3 m Antennenhöhe, 200 Stützpunkte je Strecke. **Fünf Wege sind geprüft:** zwei über das Zettersfeld, zwei über die Gipfel nördlich des Drautals und einer ganz ohne Bergstandort. Der einfachste braucht **zwei neue Standorte**, und für den zweiten davon gibt es zwei Zubringer zur Auswahl:

| | Weg A — Jukbichl | Weg B — Golzentipp |
|---|---|---|
| **1. Sprung** | `AT-VI-Dobratsch` → `AT-HE-KREUZBERG`, 53,3 km, Fresnel 185 % — **läuft seit 10.09.** | `AT-VI-Dobratsch` → Golzentipp, 82,8 km, Fresnel 236 % |
| **2. Sprung** | `AT-HE-KREUZBERG` → **Jukbichl**, 6,3 km, Fresnel 228 % | Golzentipp → **Zettersfeld**, 20,2 km, Fresnel 251 % |
| **3. Sprung** | Jukbichl → **Zettersfeld**, 23,8 km, **Fresnel 65 %** | — |
| **letzter Sprung** | Zettersfeld → Lienz, 4,3 km, Fresnel 83 % | Zettersfeld → Lienz, 4,3 km, Fresnel 83 % |
| **neu zu bauen** | Jukbichl + Zettersfeld | Golzentipp + Zettersfeld |
| **Erschließung** | Forstweg | Liftanlage |
| **schwächste Strecke** | **65 %** | **236 %** |

**Weg B ist der belastbarere.** Beide brauchen zwei Standorte, aber Weg A hat mit 65 % Fresnelzone ein schwaches Glied — eine Strecke, die knapp über der Faustregel von 60 % liegt und die ein Mast am Jukbichl auf 177 % hebt. Weg B hat nirgends unter 236 %, dafür einen 82,8-km-Sprung.

**Der Golzentipp sieht als einziger beide Türen ins Becken:** das Zettersfeld (20,2 km, 251 %) **und** die Hochsteinhütte (12,2 km, 116 %). Wer dort baut, hat einen Rückfallpfad.

**Beide Wege enden am Zettersfeld** — das ist die einzige gefundene Tür ins Becken, die auch ohne Mastaufbau trägt.

#### Geprüft und verworfen

- **Nassfeld.** Der Kamm sieht rechnerisch beides, Dobratsch (34,9 km, 258 %) und Zettersfeld (45,9 km, 251 %) — aber nur vom **Trogkofel / Creta di Aip auf 2279 m**, und das ist Fels, auf dem nichts steht und nichts hinkommt. **Alle 26 Bauwerke am Nassfeld über 1650 m wurden gerechnet — Liftstationen, Bergrestaurants, Hütten, Türme, Aussichtspunkte. Kein einziges sieht beides.** Immer blockiert der eigene Kamm bei km 1 bis 4 die Sicht nach Norden: Glocke 2206 m −45 m, Turm 2085 m −173 m, Rudnik-Sattel 1945 m −301 m. Der einzige Punkt mit Sicht aufs Zettersfeld liegt auf 1827 m und sieht dafür den Dobratsch nicht
- **Hochsteinhütte** über Lienz, 2025 m. Sie sieht den Dobratsch auf 77,9 km und wäre ein Standort ganz ohne Zettersfeld — aber mit **23 % Fresnelzone**, Engstelle bei km 19,2. Unter 60 % ist eine Strecke rechnerisch sichtbar und praktisch unzuverlässig. Als Ergänzung neben dem Golzentipp taugt sie, als alleinige Anbindung Osttirols nicht
- **Der Weg über den Kreuzberg zum Nassfeld.** `AT-HE-KREUZBERG` → Nassfeld ist mit −457 m blockiert, Engstelle bei km 7,5 mitten auf der Strecke. Geometrisch auch einleuchtend: Das Nassfeld liegt östlich vom Kreuzberg, die Kette liefe vom Dobratsch nach Westen und wieder zurück Und zwar an der **Mittelstation auf 1814 m, nicht an der Bergstation auf 2206 m**: Von oben verdeckt die eigene Kuppe die Stadt (−1 m), 400 Höhenmeter tiefer ist die Strecke frei. Ein Ergebnis, das man ohne Rechnen nicht vermutet.

**Der Jukbichl sieht Lienz nicht** — dorthin fehlen 488 m, die Schleinitz steht davor. Er ist ein Zubringer zum Zettersfeld, keine Endstation.

#### Alles hängt am Dobratsch

**Aus dem Gailtal kommt genau ein Knoten hinaus, und das ist `AT-VI-Dobratsch`.** Geprüft wurden alle Gailtaler Repeater gegen alle vier westlichen Ziele:

| von | Höhe | Nassfeld | Golzentipp | Jukbichl | Zettersfeld |
|---|---:|---:|---:|---:|---:|
| **`AT-VI-Dobratsch`** | 2141 m | **frei** | **frei** | −361 m | −684 m |
| `AT-VL-GoeriacherAlm` | 1615 m | **−39 m** | −362 m | −150 m | −659 m |
| `AT-HE-KREUZBERG` | 1011 m | −457 m | −227 m | **frei** | −728 m |
| `AT-HE-Waidegg` | 601 m | −92 m | −29 m | −109 m | −1236 m |
| `AT-VL-9611RP` | 656 m | zu | zu | zu | zu |
| `AT-VL-Nötsch` | 556 m | zu | zu | zu | zu |
| `AT-VL-Poeckau` | 571 m | −432 m | −133 m | −344 m | −1072 m |
| `AT-VI-KFHQ` | 498 m | −1083 m | −1043 m | −954 m | −1077 m |

Der Grund ist die Höhe. Die Gailtaler Repeater stehen fast alle im Talboden, und aus dem Talboden sieht man den Talschluss. Der Dobratsch hat 2141 m.

**Die Göriacher Alm ist die einzige, die nahe dran ist** — 39 m fehlen ihr zum Nassfeld. Ein Mast hilft aber nicht: Die Engstelle liegt bei km 0,4 am eigenen Hang, und selbst mit **20 m Mast** bleiben −29 m.

> **Das ist der Flaschenhals des ganzen Westens.** Weg A und Weg B beginnen beide am Dobratsch, ebenso `AT-HE-KREUZBERG` und jeder geprüfte Kandidat Richtung Osttirol. Fällt der Dobratsch aus, ist nicht nur Lienz weg, sondern die Verbindung des halben Landes nach Westen. Ein zweiter Ausgang aus dem Gailtal wäre wertvoller als jeder weitere Repeater im Tal — gefunden haben wir bisher keinen.
{.is-warning}

**Über das Drautal führt ein Weg — aber nur von ganz oben.** Hier stand bis zum 10.09. abends, das Drautal führe nicht hin. Das galt für die Standorte, die geprüft waren: Rücken über Irschen → Lienz −637 m, Emberger Alm −1152 m, Leppner Alm −640 m, alle auf 1700 bis 2100 m. **Ein Durchgang über 405 Standorte im Korridor zeigt, dass es ab etwa 2600 m anders aussieht** — von dort schaut man über den Riegel zwischen Drautal und Lienzer Becken hinweg.

| | Weg D1 — Hochstadel | Weg D2 — Scheuchenkopf |
|---|---|---|
| **Standort** | 46.75989, 12.85753, **2640 m** | 46.86392, 13.10984, **2697 m** |
| **Anbindung** | `AT-VI-Dobratsch`, 64,5 km, 192 % | `AT-VI-Dobratsch`, 51,7 km, 148 % |
| **oder** | **Goldeck, 45,7 km, 140 %** (neu zu bauen) | **Goldeck, 29,0 km, 157 %** (neu zu bauen) |
| **weiter** | **Lienz direkt**, 10,3 km, 180 % | Zettersfeld, 24,3 km, 82 % |
| | Zettersfeld, 12,5 km, 296 % | Dobratsch als zweiter Anker, 51,7 km, 148 % |
| **neu zu bauen** | **einer** | zwei |
| **Erschließung** | **nichts im Umkreis von 3,5 km** | Berghaus 2,9 km |

**Das Goldeck ist der zweite Zubringer zum Hochstadel — und der einzige mit Seilbahn.** Der Martennock, der bis zum 11.09. 1,26 km daneben stand, sah den Hochstadel **nicht** (−48 m, echtes Gelände bei km 0,9); 97 Höhenmeter weiter oben reicht es. Wer den Hochstadel baut, hängt über das Goldeck nicht zwingend am Dobratsch: 45,7 km statt 64,5 km, und der Zubringer stünde im Drautal → [Geplant und im Aufbau](#geplant-und-im-aufbau).

**D1 ist der einzige Standort im ganzen Korridor, der Lienz allein anbindet** — kein Zettersfeld nötig, kein Zwischensprung. Bezahlt wird das mit einem Gipfel ohne Seilbahn, ohne Straße und ohne Strom: Zustieg zu Fuß, Solarbetrieb, im Winter keine Wartung.

**D2 ist der einzige Kandidat, der ohne den Dobratsch auskommen kann.** Er erreicht das Drautal-Netz über `AT-SP-Martennock` (30,2 km, 114 %) oder über ein künftiges Goldeck (29,0 km, 157 %), und das Drautal geht über Spittal eigenständig weiter — siehe [Alles hängt am Dobratsch](#alles-hängt-am-dobratsch). Nach Lienz sieht der Scheuchenkopf selbst nicht (−396 m), er braucht das Zettersfeld.

> **Der Anschluss ans Drautal hängt derzeit an einem einzigen Gerät.** Wer D2 ernsthaft verfolgt, sollte den Zubringer nicht auf einen Knoten stellen, sondern auf das Goldeck — den einzigen geprüften Punkt, der **Scheuchenkopf und Hochstadel** erreicht und obendrein ganzjährig erschlossen ist.
{.is-info}

**Ein Standort mit halber Sicht nützt nichts:** Die **Große Keilspitze** (2739 m) sieht Lienz mit 300 % Fresnelzone — und **keinen einzigen Netzknoten**. Sie ist damit wertlos. Ein Standort braucht beide Richtungen.

### Weg E — die Talkette, ohne jeden Bergstandort

Die Gegenthese zum Gipfel: viele kleine statt eines großen. Gerechnet als Graph über 84 Standorte im Korridor, 1429 Strecken geprüft, davon 300 frei, daraus der Weg mit den wenigsten Sprüngen. Antennenhöhe 15 m an beiden Enden, also Dachstandort.

| von → nach | km | Fresnelzone |
|---|---:|---:|
| `AT-SP-Sachsenburg Rep.` → Lanzewitzen | 2,2 | 158 % |
| Lanzewitzen → Sachsenweg | 3,0 | 502 % |
| Sachsenweg → Schießtratten | 7,3 | 88 % |
| Schießtratten → Blaßnig | 3,4 | 304 % |
| Blaßnig → Egg | 13,4 | 165 % |
| Egg → Ötting | 14,9 | 113 % |
| **Ötting → Stribach-Süd** | **14,2** | **44 %** |
| Stribach-Süd → Lienz | 3,8 | 89 % |

**Sieben neue Standorte, acht Sprünge, 62,3 km Gesamtstrecke.** Kein einziger Bergstandort: Die Orte liegen zwischen 598 und 981 m, alle mit Strom, Zufahrt und Wartung im Winter.

**Es sind aber keine Talböden, sondern Hangterrassen** — Lanzewitzen 954 m, Egg 981 m, Sachsenweg 848 m, bei einem Flussniveau von 560 bis 680 m. Ein erster Versuch, der auf „unter 950 m" filterte, fand keinen Weg und lief in eine Sackgasse. **Über den Talboden geht es nicht, über die Terrassen darüber schon.**

> **Die Kette hängt an einem Glied: Ötting → Stribach-Süd, 14,2 km, 44 % Fresnelzone.** Das ist unter der Faustregel von 60 %, also rechnerisch frei und praktisch wacklig — die längste Strecke der Kette, quer über die Lienzer Klause. Ein höherer Mast an einem der beiden Enden dürfte das heben, ohne Messfahrt würde ich mich darauf nicht verlassen. **Fällt diese Strecke aus, fällt der ganze Weg E.**
{.is-warning}

#### Was die Kette an Hops kostet

Sie bindet Lienz vollständig an, auch Richtung Osten. Die Verbindung dorthin existiert nicht theoretisch: In zwölf Stunden schrieben die Spittaler Observer **441 Beobachtungen mit einem Wiener Knoten im aufgelösten Pfad** mit, Median 11 Hops von Wien bis Spittal.

| Abschnitt | Hops |
|---|---:|
| Wien → Spittal | ~11 (gemessen, Median) |
| Spittal → `AT-SP-Sachsenburg Rep.` | 1–2 |
| Sachsenburg → Lienz über Weg E | **8** |
| **Summe Wien → Lienz** | **~20–21** |
| dieselbe Strecke über Weg D1 | **~14** |

**Bei 2-Byte-Hash passen rund 32 Hops in ein Paket**, bei 3 Byte nur 21 → [Technischer Stand](#technischer-stand). Mit 20 Hops liegt Lienz im grünen Bereich, aber nicht mit viel Luft; der längste beobachtete Pfad im Datensatz hat 51 Hops. **Die sechs zusätzlichen Hops zahlt nicht nur Lienz, sondern jeder, der über diese Kette hinweg funkt** — und jeder Hop wird von allen in Hörweite wiederholt, kostet also Sendezeit im ganzen oberen Drautal.

**Wofür die Kette trotzdem spricht:** Jeder der sieben Standorte versorgt seinen Ort mit, und keiner braucht eine Bergtour. Der Hochstadel versorgt außer der Durchleitung nach Lienz niemanden.

> **Die sieben Orte sind Vorschläge aus dem Geländemodell, keine Zusagen.** Gerechnet wurde gegen den Ortsmittelpunkt aus OpenStreetMap — wo genau dort ein Dach mit Sicht und Strom steht, weiß nur jemand vor Ort. **Angefragt ist bisher niemand.**
{.is-info}

> **Bei den kurzen Strecken liegt die engste Stelle unmittelbar am eigenen Standort.** Über frei oder blockiert entscheidet damit der genaue Antennenplatz, nicht die Strecke: Jukbichl → Zettersfeld springt von 69 % auf 177 % Fresnelzone, wenn der Mast 10 statt 3 m hoch ist. Alles gerechnet, nichts begangen — das Geländemodell kennt weder Wald noch Liftmast → [Wardriving](/wardriving)
{.is-warning}

#### Warum diese Zahlen dreimal gerechnet wurden

Ein Geländeprofil hängt daran, wie eng man die Strecke abtastet, und zwar stärker, als man vermutet. Dieselbe Strecke Nassfeld → Dobratsch ergab:

| Stützpunkte | Abstand | Ergebnis |
|---:|---:|---|
| 60 | 570 m | frei, +224 m |
| 250 | 138 m | frei, +6 m |
| 400 | 86 m | **blockiert, −13 m** |
| 1379 | 25 m | blockiert, −17 m |

**Grob abgetastet springt die Rechnung über das Gelände neben dem eigenen Standort hinweg.** Alles, was auf dieser Seite als frei steht, ist deshalb mit mindestens 200 Stützpunkten gerechnet, die Nassfeld-Strecken mit 25 m — der Auflösung des Geländemodells selbst.

**Der zweite Fehler steckte in der Fresnelzahl selbst.** Bis zum 10.09. abends stand hier bei jeder Strecke der Anteil der Fresnelzone **an der Stelle mit der kleinsten Reserve in Metern** — und das sind zwei verschiedene Fragen. Die Fresnelzone ist in der Streckenmitte am breitesten und an den Enden fast null: Zehn Meter Reserve sind neben dem Mast ein Vielfaches der Zone und in der Streckenmitte ein Bruchteil davon. Lag der tiefste Punkt am Streckenende, stand hier eine schöne Prozentzahl, während mitten auf der Strecke eine viel engere Stelle saß. **Betroffen waren die Gütezahlen, nicht die Aussage frei oder blockiert** — die hängt an der Reserve in Metern. Gerechnet wird jetzt beides getrennt, und die Zahlen auf dieser Seite sind entsprechend kleiner geworden: Dobratsch → `AT-HE-KREUZBERG` stand mit 649 %, richtig sind 185 %.

**Der dritte Fehler saß beim Antennenplatz selbst.** Das 25-m-Raster glättet spitze Gipfel nach unten, und der Kartenpunkt eines Gipfels liegt selten genau auf der höchsten Rasterzelle. Für den Hochstadel nennt die Landkarte 2681 m, das Geländemodell am selben Punkt 2605 m. Eine Rechnung setzt die Antenne dort 76 m zu tief an und meldet dann die Nachbarzelle als Hindernis, das in Wirklichkeit unter ihr liegt — die Strecke zum Dobratsch stand deshalb mit −32 m als blockiert da.

**Abhilfe: den höchsten Rasterpunkt im Umkreis von 150 m suchen und von dort rechnen.** Beim Hochstadel liegt der 63 m neben dem Kartenpunkt und 35 m höher, und damit dreht sich das Ergebnis auf frei mit 192 % Fresnelzone. Dasselbe beim Scheuchenkopf: Kartenpunkt blockiert mit −3 m, höchster Rasterpunkt 60 m weiter frei mit 162 %.

**Daraus folgt eine Faustregel für alles auf dieser Seite:** Wo die engste Stelle in den ersten hundert Metern liegt, ist die Aussage **wertlos, nicht negativ** — sie sagt etwas über das Raster und nichts über den Standort. Belastbar ist eine Strecke erst, wenn ihre Engstelle weiter draußen liegt.

### Geplant und im Aufbau

Ein Standort, der erst existiert, sobald jemand hinauffährt, taucht auf keiner Karte auf. Genau deshalb steht er hier: Wer eine Abdeckungslücke hat, sieht so, ob schon jemand daran arbeitet – und wer einen Standort sucht, sieht, wo noch keiner ist.

| Standort | Bezirk | Position (geplant) | Wer | Stand | Anmerkung |
|---|---|---|---|---|---|
|Bernsteiner Ofen|WO|46.72196, 14.96791|t.me/JhoGraessl|Zusage|Vorgesehener Name `AT-WO-Bernsteiner Ofen`. Die Zusage der Gemeinde St. Georgen liegt vor. Allerdigs ist der Montagemast noch nicht richtig Befestigt und demnach eine Montage aktuell nicht möglich. |
| **Hochstadel** | SP | 46.75989, 12.85753 | offen | Idee | **Der einzige Standort, der Lienz allein anbindet, Weg D1** → [Der Weg nach Lienz](#der-weg-nach-lienz). 2640 m über Oberdrauburg (Landkarte 2681 m). Frei zum Dobratsch (64,5 km, Fresnelzone 192 %), **direkt nach Lienz** (10,3 km, 180 %) und aufs Zettersfeld (12,5 km, 296 %). Zum Martennock blockiert (−59 m). **Der Haken ist die Erschließung: kein Lift, keine Hütte, keine Straße im Umkreis von 3,5 km** — Zustieg zu Fuß, Solarbetrieb, im Winter keine Wartung. Dieselbe Rechnung wie beim Hohen Sonnblick, nur ohne das Observatorium, das sie dort aufgehen lässt |
| **Scheuchenkopf** | SP | 46.86392, 13.10984 | offen | Idee | **Der einzige Kandidat, der nicht am Dobratsch hängt, Weg D2** → [Der Weg nach Lienz](#der-weg-nach-lienz). 2697 m in der Reisseckgruppe. Frei zu **`AT-SP-Martennock` (30,2 km, 162 %)** und damit ans Drautal-Netz, dazu zum Dobratsch (51,7 km, 148 %) als zweitem Anker und aufs Zettersfeld (24,3 km, 82 %). Nach Lienz sieht er selbst nicht (−396 m). Berghaus 2,9 km entfernt. **Sein Wert liegt weniger in Lienz als darin, dass er den Flaschenhals umgeht** |
| **Jukbichl** | SP | 46.70910, 13.00830 | offen | Idee | **Erster Sprung nach Osttirol, Weg A** → [Der Weg nach Lienz](#der-weg-nach-lienz). 1846 m über Dellach im Drautal, über Forstwege erschlossen, keine Seilbahn. Frei zu `AT-HE-KREUZBERG` (6,3 km, Fresnelzone 228 %) und zum Zettersfeld (23,8 km, 69 % — mit 10 m Mast 177 %). **Nach Lienz sieht er nicht** (−488 m), und zur Leppner Alm fehlen 13 m. Engste Stelle beider Strecken liegt am Gipfel selbst, der Antennenplatz entscheidet. Offen: Strom und Zufahrt im Winter |
| **Zettersfeld Mittelstation** | LZ (Tirol) | 46.86308, 12.79075 | offen | Idee | **Die Tür ins Lienzer Becken**, und zwar die einzige gefundene → [Der Weg nach Lienz](#der-weg-nach-lienz). 1814 m, Liftanlage. Frei nach Lienz (4,3 km, Fresnelzone 83 %), zum Jukbichl (23,8 km, 65 %) **und** zum Golzentipp (20,2 km, 251 %) — beide Zubringer enden hier. **Nicht die Bergstation nehmen:** Vom Steinermandl auf 2206 m verdeckt die eigene Kuppe die Stadt (−1 m), erst ein 10-m-Mast macht es frei. **Außerhalb Kärntens** (Lienz, Osttirol), Name daher nicht nach Kärntner Schema |
| **Ulrichsberg** | K | 46.70242, 14.29707 | offen | Idee | **Schließt Sankt Urban ans Netz an und deckt nebenbei den Klagenfurter Westen** → [Sankt Urban hängt an einem Riegel](#sankt-urban-hängt-an-einem-riegel). 1010 m, Wallfahrtskirche mit Zufahrt. Aus dem Gespräch in der Gruppe am 10.09.2026, nachgerechnet am 11.09. **Er sieht beide Richtungen, und das mit Reserve:** `AT-FE-Sankt Urban Rpt` 11,0 km (Fresnelzone 148 %), `AT-VI-Gerlitzen` 30,7 km (167 %), `AT-SV-Knappenberg-PV` 33,3 km (119 %), `AT-KL-Matzen-JAK-R01` 21,4 km (114 %), `AT-KL-Gurnitz` 13,3 km (72 %). **Nach Klagenfurt hinunter entscheidet der Mast:** Innere Stadt, Annabichl und KLAGENFURT-HDK springen von 5 bis 27 % bei 3 m auf 118 bis 163 % bei 10 m, Wölfnitz und Emmersdorf HB gehen erst ab 10 m überhaupt auf. `AT-K-Maria Saaler Berg` bleibt mit −1 m zu, dort liegt die Engstelle am anderen Ende. Offen sind Erlaubnis und Strom |
| Hühnersberg | SP | 46.84301, 13.47837 | oe8cxc@gmail.com | Idee | Vorgesehener Name `AT-SP-Hühnersberg`, geplant mit Elecrow ThinkNode M6. Rund 4 km nördlich von `AT-SP-oe8dle-Repeater` und `AT-SP-dle01-Keepteen` |
| Hermagor | HE | 46.62605, 13.37158 | t.me/oe8ckk | Idee | Vorgesehener Name `AT-HE-Hermagor`, soll beim Bildungscluster laufen (Bundesschulcluster Karnische Region, 10.-Oktober-Straße 9). Lokaler Verteiler für Hermagor Stadt |
| Völkendorf (Villach) | VI | 46.60130, 13.83072 | oe8mdt@outlook.com | Idee | Dach eines Hochhauses nahe der Volksschule Völkendorf, Kontakt zum Hausmeister besteht. Gute Sicht über Villach, Ergänzung zum Dobratsch. Position ist die Volksschule als Anhaltspunkt |
| Klippitztörl / Hohenwart | SV | 46.95422, 14.68539 | t.me/oe8hsf | Idee | Gipfel Hohenwart oberhalb des Klippitztörls. Achtung Bezirksgrenze: der Gipfel liegt in Hüttenberg (SV), Pass und Skigebiet 250 m östlich schon in Bad St. Leonhard (WO) – der Name richtet sich danach, wo das Gerät steht. Position ist der Gipfel, Standort noch offen. **Schließt eine gemessene Lücke:** Von hier ist `Preitenegg` frei erreichbar (18,2 km, Fresnelzone 100 %) — der Ort hört sonst keinen einzigen Repeater → [Lücken](#lücken) |
| Hoher Sonnblick | ZE (Sbg) | 47.05410, 12.95743 | t.me/oe8yml | Idee | **Warum dort:** Das Sonnblick-Observatorium der GeoSphere Austria auf 3106 m wird ganzjährig betrieben und betreut – Strom ist da, und ein Neustart braucht keine Bergtour im Winter, woran sonst jeder Gipfelstandort scheitert. Von dieser Höhe reicht der Funkhorizont rechnerisch rund 230 km, das ist der einzige Punkt in Reichweite, von dem aus sich Kärnten mit Salzburg und Tirol verbinden ließe. Konkret gedacht als **Direktstrecke zum Dobratsch, 74 km**: Geländeprofil geprüft (EU-DEM 25 m, k=4/3), engste Stelle bei km 24 mit 462 m Reserve, erste Fresnelzone sechsfach frei, rund 30 dB Pegelreserve bei SF8. **Außerhalb Kärntens** (Rauris, Bezirk Zell am See), Name daher nicht nach Kärntner Schema. Offen ist die Erlaubnis. **Nachtrag August 2026:** Der Standort ist auch das Tor zum bayerischen Netz. Sonnblick → `AT_JO_Gernkogel` sind 35,3 km frei, Fresnel 100 %, und Sonnblick → Goldeck 50,5 km frei. Damit hinge Kärnten über Salzburg an Bayern. Alle anderen geprüften Gipfel scheitern: Ankogel, Schareck, Edelweißspitze und Großer Hafner sind jeweils nach Norden **oder** Süden blockiert |
| Zirbitzkogel | MT (Stmk) | 47.06362, 14.56722 | t.me/oe8yml | **überholt** | Gipfel 2396 m, Seetaler Alpen. **Seit 04.09.2026 steht 3,0 km entfernt `AT-MU-Zirbitz-01` und läuft** — wer hier noch etwas plant, redet zuerst mit dessen Betreiber. **Außerhalb Kärntens** (Bezirk Murau) |
| Edelweißspitze | ZE (Sbg) | 47.12377, 12.83142 | t.me/JhoGraessl | Idee | 2571 m an der Großglockner-Hochalpenstraße. **Außerhalb Kärntens** (Rauris, Bezirk Zell am See) – Straße und Strom vorhanden, Straße aber im Winter gesperrt |
| Hochkönig / Matrashaus | JO (Sbg) | 47.42000, 13.06194 | | Idee | **Der Schlüsselknoten Richtung Salzburg.** Matrashaus auf 2941 m, **Solarbetrieb** – die Hütte ist nur im Sommer bewirtschaftet, der Node muss also allein durch den Winter kommen. Sonnblick → Hochkönig 41,4 km mit 1036 m Reserve ist die **einzige freie Strecke nach Norden**: Zell am See, Kitzsteinhorn und Dachstein sind vom Sonnblick aus alle verlegt. **Außerhalb Kärntens** (Mühlbach am Hochkönig, Bezirk St. Johann im Pongau) |
| Untersberg / Salzburger Hochthron | SL (Sbg) | 47.71802, 13.00475 | | Idee | Tür nach Salzburg Stadt: Hochkönig → Hochthron 33,4 km frei, von dort weiter zum Gaisberg 12,5 km. Achtung Platzierung – die Reserven liegen bei 32 bzw. 11 m, entschieden wird am Mast, nicht an der Strecke. Richtung Bayern blockiert der eigene Stock (Hochfelln −453 m), dafür braucht es die Westseite. **Außerhalb Kärntens** (Grödig, Bezirk Salzburg-Umgebung); der Hauptgipfel nebenan liegt schon in Bayern |
| Golzentipp | LZ (Tirol) | 46.73433, 12.60362 | | Idee | **Zubringer nach Osttirol, Weg B** → [Der Weg nach Lienz](#der-weg-nach-lienz). 2275 m oberhalb Obertilliach im Lesachtal, mit Liftanlage erschlossen. **Nachgerechnet am 10.09.2026:** Dobratsch → Golzentipp 82,8 km frei, Fresnelzone 236 %. Weiter zum Zettersfeld 20,2 km frei (251 %) oder zur Hochsteinhütte 12,2 km frei (116 %, dort dann 10 m Mast nötig). **Er sieht als einziger Standort beide Türen ins Becken**. **Nach Lienz Stadt sieht er selbst nicht** (−197 m). **Kein lokaler Verteiler** – ins Gailtal hinunter sieht er nicht (Kötschach −377 m, Waidegg −29 m), und `AT-HE-KREUZBERG` ist mit −227 m ebenfalls verlegt: Weg A und Weg B lassen sich in der Mitte nicht verbinden. Engstelle liegt unmittelbar am Gipfel, der Antennenplatz entscheidet. **Außerhalb Kärntens** (Obertilliach, Bezirk Lienz) |
| **Goldeck** | SP | 46.75884, 13.45808 | | **Schlüsselstandort** | **Der wichtigste offene Standort im Westen.** Einziger geprüfter Punkt, der **Hochstadel und Scheuchenkopf** erreicht, und damit der einzige Weg aus dem Dobratsch-Flaschenhals → [Alles hängt am Dobratsch](#alles-hängt-am-dobratsch). **Nicht durch den Martennock erledigt — am 11.09.2026 nachgerechnet.** Der steht 1,26 km östlich, auf **einer** Strecke trennen sich die beiden: **Das Goldeck sieht den Hochstadel (45,7 km, Fresnelzone 140 %), der Martennock nicht (−48 m, Engstelle bei km 0,9 im echten Gelände).** Damit ist das Goldeck der zweite Zubringer zum einzigen Standort, der Lienz direkt anbindet → [Der Weg nach Lienz](#der-weg-nach-lienz). Auf den übrigen neun geprüften Zielen sind beide praktisch gleich: Dobratsch 113 gegen 105 %, Scheuchenkopf 157 gegen 114 %, Zettersfeld, Lienz, Golzentipp und Sachsenburg von beiden aus blockiert. **2117 m, Seilbahn und damit ganzjährig erreichbar** — das ist der zweite Grund für diesen Standort, siehe Hochstadel. Zusätzlich Anker fürs obere Drautal und laut [Nachbarschaft](#nachbarschaft) einer der beiden Punkte, die den Weg nach Bayern öffnen würden |
| Rücken über Irschen (Rittersdorf) | SP | 46.77583, 13.05897 | | Idee | **Schließt das westliche Drautal.** Rund 2115 m. Frei zum Goldeck (30,5 km) und nach Oberdrauburg (7,4 km) – damit hinge das Talende über Goldeck am Dobratsch. Der bestehende Heltec-Node am Leppenberg (46.77604, 13.02746, 1761 m) steht auf der **Westflanke dieses Rückens** und ist dadurch nach Osten verlegt: Emberger Alm −358 m, Goldeck −263 m, jeweils blockiert von genau diesem Rücken. Er wäre der lokale Anschluss, 2,4 km entfernt und frei. Reserven sind mit 8 bis 48 m knapp, der genaue Platz entscheidet – die Koordinate ist gerechnet, nicht begangen |
| Hemmaberg (Globasnitz) | VK | 46.55315, 14.66728 | Christian | Idee | Vorgesehener Name `AT-VK-Hemmaberg`, Hardware voraussichtlich **SenseCAP P1 (Annahme, nicht bestätigt)**. 834 m über dem Jauntal, Wallfahrtsort mit Zufahrt. Strecken gerechnet (EU-DEM 25 m, k=4/3, 3 m Antennenhöhe): frei zu `AT-VK-Gablern` (4,3 km) und `AT-VK-KATR01` (6,5 km), zu `AT-VK-OBERBURG-HDK` nur knapp (6,5 km, Fresnelzone zu 10 % frei). Die wichtigste Strecke ist **frei nach Obergreutschach über 23,2 km** – die beiden geplanten Standorte tragen sich gegenseitig |
| Obergreutschach | VK | 46.76682, 14.68274 | Christian | Idee | Vorgesehener Name `AT-VK-Obergreutschach`, Hardware voraussichtlich **SenseCAP P1 (Annahme)**. Achtung Gemeindegrenze: Obergreutschach gehört zu **Diex**, Untergreutschach zu **Griffen** – beide Bezirk Völkermarkt, der Name richtet sich danach, wo das Gerät steht. **Der Platz entscheidet hier mehr als sonst:** Vom Ortskern (46.76142, 14.68674, 1200 m) ist `AT-WO-St.Ulrich` nur knapp (52 % Fresnelzone) und `AT-WO-Pölling` verlegt. Angegeben ist deshalb der Rücken 670 m nordnordwestlich (1269 m) – von dort frei zu `AT-WO-St.Ulrich` (16,3 km) und zum Hemmaberg (23,8 km). `AT-WO-Pölling` bleibt auch von dort blockiert (6,5 km, Gelände bei km 5). Koordinate ist gerechnet, nicht begangen |

Für **Stand** haben sich vier Stufen bewährt:

| Stufe | Bedeutung |
|---|---|
| **Idee** | Standort im Blick, nichts zugesagt. Genau der richtige Zeitpunkt, um mitzureden |
| **Zusage** | Grundstück, Dach oder Mast ist geklärt, Erlaubnis liegt vor |
| **Im Aufbau** | Hardware da, Montage steht an oder läuft |
| **Läuft** | Zeile wandert nach oben in die Repeaterliste, hier raus |

**So trägst du etwas ein** – such dir aus, was dir leichter fällt:

1. **Direkt im Wiki.** Seite oben rechts bearbeiten, Zeile in die Tabelle, speichern. Braucht einen Wiki-Zugang.
2. **In der Telegram-Gruppe posten**, dann trägt es jemand für dich ein. Nötig sind: Standort, ungefähre Koordinaten, wer sich kümmert, Stufe.

Erwarte nichts Fertiges: **Eine Idee mit Fragezeichen ist der Liste lieber als ein leerer Fleck.** Auch ein „Dachboden in X, wenn sich Strom findet" hilft dem nächsten, der dort ein Funkloch meldet.

**Kein Anspruch, sondern eine Absichtserklärung.** Was hier steht, ist die freiwillige Zusage einer Privatperson – kein Termin, auf den man sich verlassen kann, und keine Verpflichtung. Fällt ein Vorhaben aus, streichen wir die Zeile ohne Diskussion.

### Room Server

**Zwei** in Kärnten, Stand 9. September 2026:

| Name | Position | zuletzt gehört | Anmerkung |
|---|---|---|---|
| `AT-K-S_G_K Room` | 46.6746, 14.2807 | 09.09.2026 | Raum Klagenfurt, 19 Adverts. Hieß bis vor kurzem `S-G-K Room` – seit der Umbenennung auf das Schema `AT-<Bezirk>-<Name>` taucht er in Auswertungen auf. Vorher hat ihn meine erste Auswertung glatt übersehen. Ein Beispiel dafür, wofür das Schema gut ist. Meldet 1-Byte-Hash |
| `AT-VL-DobratschEcho📢` | 46.5887, 13.6206 | 07.09.2026 | **Neu seit 01.09.2026**, dreizehn Adverts. Steht **20 m** von `AT-VL-Nötsch` und dem Observer daneben, also am selben Standort. Er leitet auch weiter — Room Server tun das ab Werk, siehe [Room Server](/room-server). Wer ihn betreibt und wie man hineinkommt, steht nirgends |

**Die beiden Spittaler Räume sind weg.** `AT-SP-Spittal` stand hier zweimal — zwei Schlüssel, 800 m auseinander, beide seit 18.08. ohne Advert. Am 28.08. taucht keiner von beiden mehr in der Karte auf. Ebenso `AT-KL-WFR-RS`, der am 14.08.2026 ein einziges Advert gesendet hatte.

**Nachtrag 30.08.:** Beides ist jetzt erklärt — die Karte hält Knoten nur sieben Tage, siehe den Kasten bei der [Repeaterliste](#repeater-im-carinthiamesh). Die Räume sind aus der Karte gefallen, weil niemand sie gehört hat. Ob im oberen Drautal noch ein Room Server steht, ist damit **offen**, nicht widerlegt.

**Wer die API selbst abfragt, findet im Kärnten-Ausschnitt einen dritten Raum.** Das ist `AT-ST-Köflach-Room` (47.0647, 15.0854, 43 Adverts), und der steht in der **Steiermark** — der Positionsfilter greift bis Köflach hinein, siehe [Nachbarschaft](#nachbarschaft). Netzweit zählt die Karte am 09.09. **27 Räume**.

Was ein Room Server macht → [Room Server](/room-server)

### Technischer Stand

Aus der Karte ausgelesen, Stand 10. September 2026, 18:30. Gezählt sind die 47 Repeater der Hauptliste, die die Karte damals führte, plus die fünf ohne Namensschema, zusammen 52. `AT-HE-Waidegg` und `AT-SP-Leppner_Alm-01` waren zuvor herausgefallen und sind nicht mit dabei.

**Nachtrag 11.09.:** `AT-SP-Martennock` hat sich seit dem 08.09. nicht mehr gemeldet und fällt am 15.09. aus dem Fenster, wenn nichts kommt.

**Neun melden 1-Byte-Hash:** `AT-HE-KREUZBERG`, `AT-K-Annabichl`, `AT-K-Klagenfurt-SÜD`, `AT-K-Waldy-SolarRepeate`, `AT-K-Wölfnitz-9061`, `AT-SP-Gendorf`, `AT-SP-Pusarnitz`, `AT-SP-Relay` und `AT-WO-V3`. **Die drei Neuzugänge von heute sind zu zweit dabei** — offenbar die Werkseinstellung. Wer einen davon betreibt: einmal `get path.hash.mode` prüfen und auf `1` stellen → [Setup Guide](/repeater-setup)

**Drei melden 3 Byte:** `AT-SV-Knappenberg-PV`, `AT-VK-KATR01` und `AT-VL-9611RP`. Das schadet nicht, kostet aber pro Hop ein Byte mehr Sendezeit. Bei 36 ist 2 Byte bestätigt.

> **Die Hash-Größe verfällt mit den Adverts.** Vier Knoten melden derzeit gar nichts, und das hat zwei verschiedene Gründe. `AT-SV-Knappenberg-Basis` und `AT-SV-Knappenberg📡` haben nie ein Advert gesendet, aus dem sich die Größe ablesen ließe. Bei den beiden Annenheimern **ist die Angabe verschwunden, weil ihr letztes Advert aus dem Sieben-Tage-Fenster gefallen ist**. Die Karte weiß also nicht, was ein Repeater eingestellt hat, sondern nur, was er zuletzt gesagt hat.
{.is-info}

#### Wer sich lange nicht gemeldet hat

Von den 52 wurden **36 heute oder gestern gehört** — 21 am 10.09., 15 am 09.09. Am 08.09. zuletzt: dreizehn, darunter `AT-VI-Dobratsch`, `AT-VL-GoeriacherAlm`, `AT-WO-Koralpe` und `AT-WO-Pölling`. Am 07.09.: `AT-VK-KATR01` und `AT-WO-Brandlalm-HDK`. Am 06.09. die beiden Annenheimer, `AT-VI-AnhmLow.RepSol#16` und `AT-VI-AnnhmUp.RepSol#14` — sie fallen am 13.09. heraus, wenn sie sich nicht melden.

**Sechs tragen derzeit keinen Verkehr:** `AT-KL-Pischeldorf`, `AT-SP-Relay` (beide Schlüssel), `AT-SP-VI-Testrepeater`, `AT-SV-Knappenberg-Basis` und `At-Sp-Vi-Proberepeater`. Bei den vier ganz frischen ist das erwartbar, bei Pischeldorf nicht — er läuft seit dem 29. August.

Umgezogen ist keiner, alle Positionen liegen innerhalb von 60 m der Vorwerte.

### Lücken

- **Feldkirchen ist seit 07.09.2026 besetzt** — `AT-FE-Sankt Urban Rpt` ist der erste Repeater im Bezirk und damit war der letzte weiße Fleck Kärntens zu. **Angeschlossen ist er deswegen noch nicht** → [Sankt Urban hängt an einem Riegel](#sankt-urban-hängt-an-einem-riegel)
- **Preitenegg (WO) ist ein gemessenes Loch.** Vom Ort auf 1069 m ist **kein einziger Repeater erreichbar** — alle sechs in Frage kommenden Strecken sind vom Gelände blockiert, gerechnet mit 3 m Antennenhöhe:

  | Ziel | Entfernung | Ergebnis |
  |---|---:|---|
  | `AT-VO-PACK` (Stmk) | 6,3 km | blockiert bei km 5,6, **99 m** zu hoch |
  | `AT-ST-St-Hemma-PV` | 10,9 km | blockiert bei km 6,2, 210 m zu hoch |
  | `AT-WO-Koralpe` | 16,3 km | blockiert bei km 4,7, **nur 37 m** zu hoch |
  | `AT-WO-V3` | 18,1 km | blockiert bei km 17,5, 339 m zu hoch |
  | `AT-WO-St.Ulrich` | 18,7 km | blockiert bei km 11,8, 618 m zu hoch |
  | `AT-WO-Pölling` | 20,5 km | blockiert bei km 3,4, 125 m zu hoch |

  Der Ort liegt auf einer Hochfläche, im Umkreis von 2 km gibt es **keinen höheren Punkt** — zwischen 1021 und 1075 m, das bringt nichts. **Die Koralpe fehlt nur um 37 m**, ein wirklich freier Südhorizont ist also einen Versuch wert; ein Mast löst es nicht, dafür bräuchte es über 50 m. **Der geplante Standort [Klippitztörl / Hohenwart](#geplant-und-im-aufbau) sieht Preitenegg dagegen frei** — 18,2 km, Fresnelzone 100 %. Wer dort baut, versorgt den Ort mit.
- **Hermagor ist seit 19.08.2026 versorgt**: `AT-HE-Waidegg` ist der erste Repeater im Bezirk. Er hängt nicht am nächsten Nachbarn, sondern **am Dobratsch auf 34,3 km** — die vier näheren sind vom Gelände blockiert. Ein Lehrstück: Im Gebirge zählt nicht die Entfernung, sondern wer über den Grat schaut
- **Wo genau die Löcher liegen, weiß niemand.** Die Standorte oben sind gerechnet, nicht gemessen — `!sicht` kennt kein Waldstück und kein Haus. Wer vor dem Bergaufbau wissen will, was wirklich ankommt, fährt die Strecke ab → [Wardriving](/wardriving)
- **Nach Norden ist zu.** Es gibt derzeit keinen Funkweg von Kärnten nach Bayern. Eine Knotenkette bis Landshut existiert rechnerisch, aber die drei entscheidenden Strecken sind vom Gelände blockiert, nicht knapp: Wimberg → Gernkogel 825 m im Strahl, Gernkogel → Spittal 1635 m, Sappl → Emmersdorf 804 m. Ein höherer Mast hilft nicht — zwischen 3 m und 20 m ändert sich das Ergebnis um 17 Meter. Der Tauernhauptkamm steht dazwischen, und **Sonnblick + Goldeck** wären die zwei Standorte, die ihn öffnen
- **Nach Osttirol gibt es jetzt einen gerechneten Weg**, und in Lienz gibt es seit dem 4. September auch Knoten. Es fehlen zwei Standorte dazwischen → [Der Weg nach Lienz](#der-weg-nach-lienz)
- **Nach Nordtirol führt weiter kein Weg.** Von Kitzbühel nach Kärnten geht es rechnerisch zurück über München und dann östlich um die Alpen — der Tiroler Cluster hängt am bayerischen Netz, nicht am Alpenhauptkamm

### Nachbarschaft

An den Grenzen hörbar und für die Abdeckung relevant: Repeater aus der **Steiermark** (`AT-ST-*`, `AT-MU-*`) und aus **Slowenien** (`SI-*`). Sie tauchen auf der Karte auf, gehören aber nicht zu CarinthiaMesh. Im Kärnten-Ausschnitt stehen am 09.09. fünf steirische — Köflach, `AT-ST-Köflach-Zigö-PV`, St. Hemma sowie `AT-MU-Zirbitz-01` und `AT-MU-Mühlen` aus dem Bezirk Murau — dazu neun slowenische. **Die beiden aus Murau haben sich seit dem 6. September nicht mehr gemeldet** und fallen am 13.09. aus der Karte.

**`AT-MU-Zirbitz-01` steht zweimal in der Karte**, mit zwei Schlüsseln auf derselben Position: der alte zuletzt am 06.09. um 10:59 gehört, der neue erstmals um 18:59. Ein Reflash mit neuem Schlüsselpaar — dasselbe Muster wie bei `🤖 Wintermute 📡` im Gailtal und `AT-SP-Relay` in Spittal. **Drei Fälle in vier Tagen: Wer neu flasht, taucht als neuer Knoten auf.** Der alte Eintrag verschwindet nach sieben Tagen von selbst.

> **Ein Kärnten-Ausschnitt nach Koordinaten fängt Fremdes mit.** `Tady_MPPT_Test_RPT` (46.4280, 14.0934) liegt in einem großzügigen Rechteck um Kärnten, seine sechs nächsten Nachbarn sind aber **alle slowenisch** — `SI-Mežakla` auf 2,4 km, `SI-Golica` auf 7,4 km. Der Knoten steht bei Jesenice und gehört weder in diese Liste noch in die der Repeater ohne Namensschema.
{.is-info}

**`AT-VO-PACK` ist wieder da** — der Repeater am Packsattel war Ende August aus dem Sieben-Tage-Fenster gefallen und wird am 10.09. wieder geführt. Wie erwartet: aus der Karte gefallen heißt nicht abgebaut. Für die Rechnung unter [Lücken](#lücken) ändert das nichts: Geländeprofile hängen nicht daran, ob die Karte einen Knoten gerade führt.

**Slowenien trägt Kärntner Binnenverkehr.** Nicht nur Grenzverkehr: ein gemessener Pfad von Klagenfurt nach Spittal läuft über `SI-Golica` — 26,6 km hinunter über die Karawanken, dann 55,9 km hinauf ins Drautal. Wer die Nachbarn abschaltet oder ausfiltert, verliert also auch eigene Strecken.

Hier stand bis zum 29.08.2026, `SI-Golica` sei mit 717 Weiterleitungen in 24 Stunden stärker als jeder Kärntner Knoten außer der Göriacher Alm. Diese Zahl kam aus `relay_count_24h` und ist nicht mehr belastbar — auch am 31.08. meldet die Karte für sämtliche neun slowenischen Knoten in der Box null, während `SI-Golica` gleichzeitig gestern früh gehört wurde und `SI-Zabreška pl.` heute früh. **Sämtliche acht Knoten mit einem Zähler über null stehen an diesem Tag in Kärnten**, siehe [Technischer Stand](#technischer-stand) — ein Beobachtungseffekt, kein Leistungsvergleich. **Der gemessene Pfad bleibt davon unberührt**, der stammt aus den Pfadangaben echter Pakete und nicht aus dem Zähler.

### Pfad-Hashes auflösen

Im „Set Path"-Fenster der App steht ein Pfad als Kette von Hashes, etwa `a92b,d733,0e6c,9c33,f13d,dbbe`. Was die App als `<Unknown Repeater d733>` anzeigt, ist kein fremder Knoten — ihr fehlt nur der Kontakt dazu. **Der Hash ist der Anfang des Public Key**, bei 2-Byte-Pfaden die ersten vier Hex-Zeichen.

**Im Funknetz, ohne Rechner:** `!pfad d733` auf `#at-ktn-bot` → [MeshBot](/meshbot#unbekannten-repeater-auflösen-pfad)

```
!pfad d733
Pfad d733 = AT-K-Maria Saaler Berg: 46.666,14.344, 963/24h, zuletzt 12h
```

Wer keinen Bot zur Hand hat, findet denselben Knoten auf der [Karte](https://map.carinthiamesh.com/) über die Suche nach dem Hash. Knoten außerhalb Kärntens stehen dort nicht drin — für die gibt es die weltweite MeshCore-Karte.

**Zwei Byte sind nur 65 536 Möglichkeiten.** Bei 57 000 bekannten Knoten hat fast jeder Hash mehrere Träger weltweit. Die Zuordnung wird erst durch die Geografie eindeutig — wenn die Alternativen in den Niederlanden und Griechenland liegen, bleibt regional genau eine übrig.

### Liste aktualisieren

Namen und Positionen kommen aus der Karte, alles andere aus der Runde: Betreiber, Hardware, Abdeckung.

Zwei Dinge, an denen sich schon jemand die Zähne ausgebissen hat. **Gefiltert wird nach der Position, nicht nach dem Namen** — sonst fehlen die Repeater, die sich nicht ans Namensschema halten, und die fallen niemandem auf. Und **ein fehlender Knoten ist kein abgebauter Knoten**: Die Karte führt nur, was in den letzten sieben Tagen gehört wurde. Vor dem Streichen einer Zeile also beim Betreiber nachfragen, nicht bei der Karte.

Wer die Liste pflegen will und den Ablauf braucht: in der Telegram-Gruppe fragen, das Vorgehen samt Fallstricken ist aufgeschrieben.

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

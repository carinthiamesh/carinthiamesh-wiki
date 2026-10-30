# Repeater Setup Guide

> Hier ist die kompakte Übersicht für die Repeater-Einrichtung. Ideal als Vorlage für neue Nodes, etwa oben auf der Koralpe oder generell im Netz.
{.is-info}

**Diese Seite beginnt nach dem Flashen.** Das Gerät muss bereits die **Repeater**-Firmware haben, sonst gibt es die Konsole nicht, in die du die Befehle unten tippst → [Firmware flashen](/flashen)

## Kurzfassung

Wenn du nur die Befehle brauchst:

```
password <deinPasswort>
set name AT-WO-Koralpe
set radio 869.618,62.5,8,5
set dutycycle 10
set path.hash.mode 1
set owner.info 📌 Hausdach 5m|📻 RAK 4631|📡 5dBi|🔋 5,2 Ah, 5W 🌞|🌐 Regions (Aktiv)|✉ t.me/dein_handle
set lat 46.7660
set lon 14.9640
set advert.interval 0
set flood.advert.interval 47
set repeat on
region allowf *
region put at
region put at-ktn
region put at-sued
region put europe
region put at-ktn-<bezirk>
region save
```

Danach mit `get <name>` kontrollieren. Details zu jedem Punkt weiter unten.

**Die letzten drei Zeilen werden am ehesten vergessen** und sind die folgenreichsten: Ohne freigeschaltete Region leitet der Repeater nichts weiter, ohne `region save` gilt das nur bis zum nächsten Neustart → [Regionen](/netz/einstellungen#regionen)

---

## 1. Namensgebung

Saubere Zuordnung nach dem Schema `LAND-BEZIRK-NAME` (Bezirk = KFZ-Kennzeichen)
*Beispiel:* `AT-WO-Koralpe`

Weitere Beispiele aus dem laufenden Netz: `AT-WO-St.Ulrich`, `AT-MD-FFHz-R`, `AT-W-1110-MG25-REP`, `AT-MD-2482-Wienerst`

Bezirkskennzeichen für Kärnten: **K** Klagenfurt Stadt · **KL** Klagenfurt Land · **VI** Villach Stadt · **VL** Villach Land · **FE** Feldkirchen · **HE** Hermagor · **SV** St. Veit · **SP** Spittal · **VK** Völkermarkt · **WO** Wolfsberg

Das Schema gilt für **alle** Nodes an festen Standorten – Repeater, Room Server und Observer gleichermaßen. Die Rolle steht nicht im Namen, sie ergibt sich aus der Firmware.

Was nicht hilft: `Heltec V3`, `ThinkNode M6`, `Repeater1`. Davon stehen mehrere auf der Karte und keiner weiß, wer dahintersteckt.

## 2. Funk-Einstellungen

Für stabilen Betrieb in den AT-Regionen:
- **Preset:** EU/UK Narrow
- **Frequenz:** 869.618 MHz
- **Bandbreite:** 62.5 kHz
- **Spreading Factor:** 8
- **Coding Rate:** 8 oder 5

> CR5 wird über CR8 bevorzugt da dies ca 40% Airtime spart.
{.is-info}

In der CLI in einer Zeile:

```
set radio 869.618,62.5,8,5
```

Reihenfolge: Frequenz, Bandbreite, Spreading Factor, Coding Rate.

**Frequenz, Bandbreite und SF müssen exakt stimmen.** Wer hier abweicht, ist für alle anderen unsichtbar. Die Coding Rate ist die Ausnahme: Sie steht im LoRa-Header jedes Pakets, der Empfänger liest sie dort aus. Geräte mit CR5 und CR8 verstehen einander problemlos.

Mehr → [Funkeinstellungen](/netz/einstellungen)

### Duty Cycle auf 10 % stellen

```
set dutycycle 10
```

**Das muss man setzen, ab Werk steht es auf 50 %.**

MeshCore führt pro Gerät ein Sendezeit-Konto über ein Ein-Stunden-Fenster: Es füllt sich laufend nach, nach jeder Sendung wird die Airtime abgezogen, und reicht das Guthaben nicht, wird nicht gesendet, sondern gewartet. Eine echte Bremse also – nur steht sie ab Werk beim Fünffachen dessen, was in Europa erlaubt ist.

Der Grund: Die Firmware ist nicht auf EU eingestellt, sondern auf einen weltweit unverfänglichen Wert. In Regionen ohne Duty-Cycle-Vorgabe ist das sinnvoll, bei uns nicht → [Rechtliches](/recht)

Prüfen:

```
get dutycycle
```

Verfügbar ab Firmware **v1.15.0**. Davor hieß der Befehl `set af 9` – funktioniert weiter, gilt aber als veraltet.

Im Alltag greift die Bremse nie; selbst der meistbeschäftigte Repeater im Netz liegt bei 3 bis 5 %. Sie greift, wenn etwas schiefgeht – eine Schleife, ein defekter Node, ein Bot außer Kontrolle. Dann ist es der Unterschied zwischen „riegelt bei 10 % ab" und „sendet viermal so lange über der gesetzlichen Grenze weiter".

## 3. Firmware, Advertising und Multi-Byte

- **Firmware:** Unbedingt `1.14.1+` nutzen. Verarbeitet neben 1-Byte nun auch 2/3-Byte-Pakete ohne extra Konfig (bis zu ~21-64 Hops möglich). `1.14.0` hatte einen Fehler im Advert-Verhalten.
- **Advertising:** Halt die AirTime sauber.
  - Auto Advert (Zero Hop): `0` (Aus)
  - Auto Advert (Flood): `>= 47 Stunden`

- **Multibyte:** Auch am Repeater sollte man mindestens 2-Byte verwenden, um die Identifikation einfacher zu machen und Kollisionen zu verhindern. Gemacht wird das mit dem Befehl `set path.hash.mode 1` über die CLI

```
set advert.interval 0
set flood.advert.interval 47
set path.hash.mode 1
```

`advert.interval` in Minuten (60–240 oder 0), `flood.advert.interval` in Stunden (3–168). 47 Stunden sind zugleich die Werkseinstellung – häufiger bringt nichts, denn jeder Flood-Advert beschäftigt **jeden** Repeater im Netz.

> **Frisch geflashte Repeater senden alle 2 Minuten einen lokalen Advert**, damit man sie beim Aufbau findet. Sobald du das Intervall einmal manuell setzt, schaltet die Firmware diesen Startmodus ab. Nicht aus Versehen laufen lassen.
{.is-warning}

Zum Path Hash Mode: 0 = 1 Byte, **1 = 2 Byte**, 2 = 3 Byte. Größere Hashes kosten Hops:

| Hash-Länge | maximale Hops |
|---|---|
| 1 Byte | ca. 64 |
| **2 Byte** | **ca. 32** |
| 3 Byte | ca. 21 |

32 Hops sind in einem Netz unserer Größe reichlich – der Kollisionsschutz wiegt schwerer. Auf Repeatern **und** Companions gleich setzen, sonst bringt es nichts.

## 4. Besitzer Info (Owner Info)

Kurz und knackig im Profil hinterlegen, damit die Community weiß, was Sache ist (Beispiel):

<kbd>📌 Hausdach 5m
📻 RAK 4631
📡 5dBi
🔋 5,2 Ah, 5W 🌞
🌐 Regions (Aktiv)
✉ t.me/dein_handle</kbd>

+ 📌 Beschreibt den Montageort und Höhe über dem Boden
+ 📻 Beschreibt die verwendete Hardware
+ 📡 Beschreibt die Antenne bzw. ihren Gain
+ 🔋 Beschreibt die Akkukapazität und die 🌞 mit Watt die Solarleistung
+ 🌐 Bestätigt, dass die Regionen eingetragen und aktiv sind
+ ✉ Beschreibt deine Kontaktmöglichkeit. Kann auch E-Mail, Discord oder sonstiges sein

In der CLI wird `|` zum Zeilenumbruch, du setzt also alles in einem Befehl:

```
set owner.info 📌 Hausdach 5m|📻 RAK 4631|📡 5dBi|🔋 5,2 Ah, 5W 🌞|🌐 Regions (Aktiv)|✉ t.me/dein_handle
```

## 5. Regions vs. Scopes

- **Region:** Infrastruktur-Eigenschaft. Fest im Repeater als Tag hinterlegt (definiert erlaubte Gebiete).
- **Scope:** Flexibler Routing-Tag, der beim Senden der Pakete mitgegeben wird.

Der Repeater vergleicht den Scope eines ankommenden Pakets mit seinen Regionen und entscheidet danach, ob er es weiterreicht. Ohne Regionen läuft jedes Flood-Paket bis zum Hop-Limit durchs ganze erreichbare Netz.

Verfügbar ab Firmware **1.10**.

### Regionen

Für uns in Kärnten sind folgende Regionen wichtig:

<kbd>*
at
at-ktn
at-ktn-(Bezirk nach KFZ-Kennzeichen)
at-sued
europe</kbd>

Alle auf **Flood Allowed**. `*` ist keine Wildcard für „alle Regionen“, sondern die Null-Region: Sie steht für Pakete ohne Region-Scope → [Was `*` bedeutet](/netz/einstellungen#was-bedeutet)

Am einfachsten geht das in der App unter **Manage Regions** – jeder Eintrag lässt sich dort einzeln schalten.

### Über die CLI

Bestand ansehen:

```
region
region get at-ktn
```

**Den ganzen Baum auf einmal** anlegen – `<bezirk>` durch dein Kfz-Kürzel ersetzen:

```
region def at at-ktn at-ktn-<bezirk>|at at-sued
region put europe
region allowf *
region allowf at
region allowf at-ktn
region allowf at-ktn-<bezirk>
region allowf at-sued
region allowf europe
region save
```

Was `region def` macht: Ein Cursor startet bei der Wurzel `*`. Jeder Name wird als Kind des Cursors angelegt, danach rückt der Cursor dorthin. Die Form `name|sprung` legt `name` an und setzt den Cursor anschließend auf `sprung` – so kommt man wieder nach oben, um einen zweiten Ast zu beginnen.

Ergibt diesen Baum:

```
*
├── at
│   ├── at-ktn
│   │   └── at-ktn-<bezirk>
│   └── at-sued
└── europe
```

`at-sued` hängt also **parallel** zu `at-ktn` unter `at`, nicht darunter. `europe` steht daneben direkt unter `*`.

Einzeln geht es auch:

```
region put at-ktn at
region allowf at-ktn
region save
```

`region put <name> [parent]` legt an, der zweite Parameter ist die übergeordnete Region. Ohne Angabe hängt sie unter der Wurzel `*`. Seit Firmware v1.15.0 ist sie dabei gleich auf *Flood Allowed*; davor folgt ein `region allowf <name>`. Blockieren geht mit `region denyf <name>`.

Standard-Scope für selbst erzeugte Flood-Pakete:

```
region default at-ktn
```

Der Standard-Scope gilt für das, was der Repeater **selbst** sendet: seine Flood-Adverts, und Antworten auf Anfragen, deren Scope er nicht erkennt (etwa DIRECT-Anfragen ohne Regions-Code). Ohne ihn gehen diese Pakete ohne Scope hinaus und werden von Repeatern mit `region denyf *` verworfen. **Was ein Repeater weiterleitet, ändert der Standard-Scope nicht**, das bestimmen `allowf` und `denyf`. Welcher Scope bei uns der richtige Standard ist, wird noch gemeinsam abgestimmt. Empfohlen ist hier `at-ktn`. Ausgelesen wird er mit `region default`, gelöscht mit `region default <null>`.

> **Korrektur vom 27.10.2026:** Hier stand zusätzlich `region home at-ktn-wo` als „Heimatregion". In der Firmware v1.18.0 wird die Heimatregion nur gespeichert und angezeigt, ausgewertet wird sie nirgends. Im Quelltext stehen an den Stellen, an denen sie einmal genutzt werden soll, nur Platzhalter-Kommentare. Der Befehl schadet nicht, bewirkt aber nichts. Die Zeile ist deshalb gestrichen. Hat ein Repeater `region home` gesetzt, muss nichts geändert werden.
{.is-info}

> **`region save` nicht vergessen.** Änderungen gelten sonst nur bis zum nächsten Neustart.
{.is-warning}

## 6. Der Rest

Kurz abgehandelt, aber nicht weglassen:

**Admin-Passwort** – als Allererstes. Solange das Standardpasswort drin ist, kann sich jeder in Funkreichweite anmelden und deinen Repeater umkonfigurieren.

```
password <deinPasswort>
```

**Position** in Dezimalgrad, sonst erscheint der Repeater nicht sinnvoll auf der [Karte](/netz/karte):

```
set lat 46.7660
set lon 14.9640
```

**Weiterleitung** muss an sein, sonst ist es kein Repeater:

```
set repeat on
```

**Sendeleistung** in dBm. 22 dBm sind rund 158 mW:

```
set tx 22
```

> Der rechtliche Grenzwert von 500 mW ist **e.r.p., also inklusive Antennengewinn**. Mit einer Richtantenne ist die Reserve schnell aufgebraucht → [Rechtliches](/recht)
{.is-warning}

**Multi-Acks** – gehört eigentlich auf den **Companion**, nicht hierher. Die Bestätigung einer Direktnachricht sendet immer das Zielgerät, und das ist bei normalen Nachrichten ein Handgerät. Am Repeater wirkt die Einstellung nur für Nachrichten, die an ihn selbst gehen.

Einstellen also dort → [Companions](/companions). Schadet am Repeater nicht, bringt aber wenig.

**Gast-Zugang** – lass das Gast-Passwort **leer**, damit sich jeder anmelden und nachschauen kann:

```
set guest.password
```

Das ist gefahrlos. Ein Gast sieht Status, Telemetrie, Nachbarn und die Owner Info. **CLI-Befehle sind Admin-Sache** und für Gäste gesperrt, ebenso die Zugriffsliste. Wer den Repeater umkonfigurieren will, braucht das Admin-Passwort aus Punkt 6.

Offene Repeater sind gute Praxis: Wer wissen will, wie es einem Node geht, muss dann nicht erst jemanden anschreiben.

**Optional:** `set loop.detect moderate` erkennt im Kreis laufende Pakete.

**Uhr:** Nach dem Einrichten einmal `clock sync` geben und mit `clock` kontrollieren. Das Weiterleiten hängt nicht von der Uhr ab, die **Sichtbarkeit** schon: Ein Repeater, dessen Uhr zurückspringt, wird für alle unsichtbar, die ihn schon kannten. Warum das passiert und was dagegen hilft, steht auf [Messen und Prüfen](/messen#die-uhr-clock-time-und-die-falle-clkreboot).

## 7. Firmware aktualisieren

Am montierten Repeater geht das **ohne Abbau und ohne USB-Kabel**. Zwei Schritte, die sich trennen lassen:

1. **Den Update-Modus einschalten** geht auch aus der Ferne: In der MeshCore-App als Admin am Repeater anmelden, im Reiter *Command Line* den Befehl eingeben und auf `OK` warten.
2. **Die Firmware hochladen** geht nur in Reichweite von Bluetooth bzw. WLAN, also aus der Nähe des Geräts. Aufs Dach musst du dafür nicht, unter dem Dach reicht meist.

```
start ota
```

Was danach passiert, hängt vom Chip ab:

| Plattform | Beispiele | Was `start ota` tut |
|---|---|---|
| **ESP32** | Heltec V3 | Öffnet einen **offenen WLAN-Accesspoint `MeshCore-OTA`**. Die Antwort nennt die Adresse, dort lädst du im Browser die neue Firmware hoch |
| **nRF52** | RAK, ThinkNode M6, SenseCAP, T114 | Startet **BLE-DFU**. Das Update läuft über Bluetooth mit der App *nRF Device Firmware Update* |

> **`start ota` nur absetzen, wenn du in Reichweite bist oder gleich hinfährst.** Der Befehl lässt sich als Admin auch über Funk schicken. Dann steht der Repeater im OTA-Modus und wartet auf jemanden, der nicht kommt. Beim ESP32 kommt dazu, dass ein **offener, unverschlüsselter Accesspoint** aufmacht.
{.is-danger}

Nicht jeder Build hat OTA einkompiliert. Antwortet das Gerät mit `Error`, kann die Firmware es nicht, dann bleibt nur USB.

### nRF52 im Einzelnen (Stand der MeshCore-FAQ)

1. Auf dem Handy die App **nRF Device Firmware Update** laden (iOS und Android, gleiche Bedienung).
2. Beim [Flasher von MeshCore](https://flasher.meshcore.io) die **ZIP**-Version der Firmware für das Gerät laden, nicht die UF2.
3. Als Admin anmelden, `start ota` eingeben, auf `OK` warten.
4. In der DFU-App unter *Settings* **Packet receipt notifications** einschalten und *Number of Packets* auf 10 (RAK) bzw. 8 (T114; 8 geht auch bei RAK) stellen.
5. Die ZIP-Datei wählen, das Gerät in der Liste wählen und *Upload* tippen. Das dauert einige Minuten.

Findet die App das Gerät nicht: `start ota` noch einmal geben, dann *Force Scanning* in der App einschalten. Bricht es ab: Bluetooth am Handy aus und an, dann Handy neu starten, dann das Gerät in den Bluetooth-Einstellungen des Handys vergessen und über die DFU-App neu verbinden. Ein Companion lässt sich auf diesem Weg erst ab Firmware **v1.15** aktualisieren; ob dieselbe Grenze für Repeater gilt, steht in der FAQ nicht.

> **Das Risiko ist ein abgebrochenes Update.** Bei nRF52-Geräten bleibt der Repeater dann im Bootloader und wartet auf ein USB-Kabel, also auf einen Besuch vor Ort. Die MeshCore-FAQ empfiehlt dafür ausdrücklich den **OTAFIX-Bootloader**. RAK beschreibt bei seinem Bootloader 0.4.4 eine robustere Behandlung von Bluetooth-Updates. Ob das in der Praxis hilft, ist bei uns nicht beobachtet. Wie man ein hängendes RAK-Gerät wieder hochbringt, steht auf [WisMesh Tag](/wismesh-tag).
{.is-warning}

**Vorsicht beim Vorgehen:**

- Nicht alle Repeater auf einmal. Erst einen leicht erreichbaren, einen Tag beobachten, dann die nächsten.
- Nur bei guter Akku- bzw. Solarlage und stabilem Handy-Akku. Handy während des Updates nicht sperren und nicht bewegen.
- Einen Repeater am Dach nicht eigens deswegen anfahren. Beim nächsten ohnehin geplanten Besuch mitnehmen.

> **Korrektur vom 27.10.2026:** Hier stand, das Update gehe „nicht aus der Ferne". Das war zu streng. Anmelden und `start ota` gehen per Funk, nur das Hochladen braucht Nähe. Ebenfalls neu: die nRF-App (vorher stand dort nRF Connect), das Risiko eines abgebrochenen Updates und der Hinweis auf den OTAFIX-Bootloader. Alles nach der MeshCore-FAQ und dem Quelltext von v1.18.0 belegt, bei uns nicht ausprobiert.
{.is-info}

### Was v1.18.0 (15.10.2026) für Repeater ändert

Beispielstand, aus den Release-Notes von MeshCore ([Blog](https://blog.meshcore.io/2026/10/15/release-1-18-0)). Welche Version unsere Repeater fahren, weiß die Karte nicht.

- Pakete mit Transport-Code 0 gelten jetzt als **ohne Scope** (#3568).
- Die Schleifenerkennung „minimal" ist jetzt Standard (#3239). `set loop.detect moderate` bleibt eine Option.
- ACK im Direktmodus wird mit der eingestellten Verzögerung weitergeleitet, vorher war sie 0 (#3573).
- Mehrere Prüfungen gegen fehlerhafte Pakete (#3386, #3393, #3395).
- Die Uhrzeit bleibt über Neustarts erhalten (#1896).
- Die Sperre gegen das Booten bei niedriger Batteriespannung ist auf den meisten nRF52-Boards abgeschaltet (#2377). Wie sich das bei Solar-Repeatern auswirkt, wissen wir nicht.

Die Release-Notes nennen die Prüfungen nicht als Sicherheitskorrektur. Ein dringender Grund zum Update ist in v1.18.0 für Repeater nicht erkennbar. Für Repeater mit Firmware **1.14.0** gilt das nicht: Sie hatte einen Fehler im Advert-Verhalten.

## 8. Kontrolle

Nach dem Setzen einmal alles zurücklesen:

```
get name
get radio
get dutycycle
get path.hash.mode
get advert.interval
get flood.advert.interval
get owner.info
region
```

Tippfehler in der Frequenz fallen sonst erst auf, wenn wochenlang niemand den Repeater hört.

## Danach

- Auf der [Karte](/netz/karte) nachsehen, ob der Repeater auftaucht
- In [Repeater](/repeater) eintragen, wer ihn betreibt und was er abdeckt
- [Best Practises](/best-practises) lesen

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

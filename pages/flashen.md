# Firmware flashen

> **Ein Gerät bekommt seine Rolle beim Flashen** – Companion, Repeater oder Room Server. Es gibt keine Firmware, die alles kann. Der Vorgang läuft im Browser, dauert wenige Minuten und ist für alle drei Rollen derselbe: **nur der eine Auswahlpunkt unterscheidet sich.**
{.is-info}

**Entfällt, wenn dein Gerät MeshCore ab Werk hat.** Der Seeed Wio Tracker L1 Pro und der SenseCAP Solar Node P1-Pro sind so bestellbar → [Geräteliste](/geraeteliste). Ab Werk ist das ein **Companion**; wer daraus einen Repeater machen will, flasht trotzdem.

## Welche Rolle?

| Rolle | Wofür | Danach weiter mit |
|---|---|---|
| **Companion** | Handgerät zum Schreiben und Lesen. Der Normalfall für den Einstieg | [Schnellstart Schritt 3](/schnellstart) – App per Bluetooth koppeln |
| **Repeater** | Fester Standort mit Aussicht, leitet fremde Pakete weiter | [Repeater Setup Guide](/repeater-setup) – Konfiguration über die CLI |
| **Room Server** | Gruppenchat mit Speicher an einem festen Standort | [Room Server](/room-server) |

Was die Rollen im Netz unterscheidet und was du wirklich brauchst → [Rollen](/rollen)

> **Die Rolle steckt in der Firmware, nicht in einer Einstellung.** Aus einem Companion wird kein Repeater, indem man einen Haken setzt – du flasht ihn neu. Umgekehrt genauso, und beliebig oft.
{.is-info}

## Was du brauchst

- **Chrome oder Edge.** Der Flasher spricht über Web Serial mit dem Gerät, und das kann **Firefox nicht** — dort fehlt der Knopf zum Verbinden, ohne Fehlermeldung
- Ein **USB-Datenkabel**. Viele beiliegende Kabel sind reine Ladekabel ohne Datenadern. Wird das Gerät nicht erkannt, ist das der erste Verdacht → [Wenn das Board nicht erkannt wird](#wenn-das-board-nicht-erkannt-wird)
- Unter **Windows** meist einen **USB-Seriell-Treiber**. Der Heltec V3 hängt an einem CP2102, und den bringt Windows nicht mehr von selbst mit → [Treiber](#h-3-treiber)
- Das Gerät selbst, **868 MHz**. 915 MHz ist die US-Variante und hier nicht zulässig → [Rechtliches](/recht)

## Zwei Wege, je nach Chip

Welchen Weg du gehst, entscheidet nicht der Hersteller, sondern der Chip. Es gibt genau zwei Familien, und sie werden unterschiedlich in den Flash-Modus gebracht.

| | **nRF52840** | **ESP32-S3** |
|---|---|---|
| Flash-Modus | **DFU** – RESET zweimal tippen | **Download-Modus** – BOOT halten, RESET tippen |
| Erkennbar an | Es erscheint ein **USB-Laufwerk** | Nichts sichtbar, nur ein neuer serieller Port |
| Stromverbrauch | sparsam, solartauglich | durstig, braucht Netzstrom |

**nRF52840 – mit DFU-Modus:**

- Seeed Wio Tracker L1 Pro
- SenseCAP T1000-E
- RAK WisMesh Tag ([Reparatur und Bootloader](/wismesh-tag)), RAK WisMesh Pocket V2
- RAK WisBlock Starter Kit (RAK4631)
- Elecrow ThinkNode M1, M2, M3
- XIAO nRF52840 + Wio-SX1262
- Heltec Mesh Node T114

**ESP32-S3 – ohne DFU-Modus:**

- Heltec LoRa 32 V3 und V4
- Heltec Wireless Tracker V2
- LilyGo T-Deck Plus

Welcher Chip in deinem Gerät steckt, steht in der [Geräteliste](/geraeteliste) in der Spalte *Chip*.

> **Der Unterschied ist nur die Handbewegung am Anfang.** Der Rest im Flasher ist für beide gleich, und meistens braucht es die Handbewegung gar nicht: Ein Gerät, das noch nichts oder eine funktionierende Firmware drauf hat, meldet sich von selbst. Die Griffe unten sind für den Fall, dass es das nicht tut.
{.is-info}

## Schritt für Schritt

1. **Gerät per USB anstecken.** Eingeschaltet lassen
2. In Chrome oder Edge **[flasher.meshcore.io](https://flasher.meshcore.io)** öffnen
3. **Gerät auswählen** – die Liste zeigt die Boards nach Namen, etwa `Heltec V3` oder `RAK4631`
4. **Rolle wählen** – `Companion`, `Repeater` oder `Room Server`, siehe die Tabelle oben
5. **Version wählen.** Der Flasher schlägt die aktuelle vor, daneben liegt der Changelog. Nimm die vorgeschlagene, außer du hast einen Grund
6. **`Erase device` nicht anhaken** – siehe die Warnung unten
7. **Flashen.** Während `Flashing…` steht: Kabel stecken lassen, Gerät nicht ausschalten
8. Danach zeigt der Flasher `Configure via USB` und `Flash Again` an

Wie es weitergeht, hängt an der Rolle:

- **Companion** → [Schnellstart Schritt 3](/schnellstart). Konfiguriert wird über die App per Bluetooth, `Configure via USB` brauchst du nicht
- **Repeater** → [Repeater Setup Guide](/repeater-setup). Hier ist die Konsole nützlich: Repeater-Builds haben eine echte Textkonsole, über die alle `set`-Befehle laufen. Frisch geflashte Repeater senden **alle zwei Minuten** einen lokalen Advert, bis das Intervall einmal gesetzt ist – nicht laufen lassen
- **Room Server** → [Room Server](/room-server). Admin-Passwort setzen nicht vergessen

## Nach dem Flashen: konfigurieren

Ein frisch geflashtes Gerät funkt noch nicht im CarinthiaMesh – es funkt irgendwo. Vier Dinge fehlen, und die ersten beiden entscheiden darüber, ob dich überhaupt jemand hört.

**Wo du das einstellst, hängt an der Rolle** – und der Unterschied ist größer, als er klingt:

| Rolle | Wo | Wie |
|---|---|---|
| **Companion** | In der App per Bluetooth → [Apps](/apps) | In Menüs, **nicht** über eine Kommandozeile |
| **Repeater** | Über die Konsole | Als Textbefehle, alle im [Repeater Setup Guide](/repeater-setup) |
| **Room Server** | Über die Konsole | Wie beim Repeater, dazu Admin- und Gastpasswort → [Room Server](/room-server) |

> **Ein Companion hat keine eigene Kommandozeile.** Was die Apps als Konsole anbieten, ist die Kommandozeile eines **fremden** Repeaters oder Room Servers, den du dir per Login holst. Dein eigenes Handgerät stellst du immer über die Oberfläche ein – die `set`-Zeilen unten sind für Repeater. Mehr dazu → [Apps](/apps#kommandozeile-nur-für-repeater-nicht-fürs-handgerät)
{.is-info}

**1. Funkparameter.** Die vier Werte müssen auf **jedem** Gerät im Netz identisch sein. Stimmt einer nicht, bist du unsichtbar – kein Fehler, keine Meldung, einfach Stille.

869,618 MHz · 62,5 kHz · SF8 · CR8. Das ist die österreichweite Absprache, nicht nur unsere → [Funkeinstellungen](/netz/einstellungen)

Am Repeater über die Konsole, am Handgerät in den Funkeinstellungen der App:

```
set radio 869.618,62.5,8,8
```

> **Der häufigste Anfängerfehler steckt in der Firmware selbst.** Manche Builds starten mit den alten Werten 869,525 / 250 kHz / SF11. Damit hörst du niemanden und niemand dich – das sieht aus wie ein Hardwaredefekt, ist aber nur das falsche Preset.
{.is-warning}

**2. Path Hash Mode auf 2 Byte.** In der App heißt der Punkt meist *Path Hash* oder *Multi-Byte Path*, am Repeater:

```
set path.hash.mode 1
```

Der Path Hash ist die Abkürzung, mit der ein Paket seinen Weg notiert – ein paar Zeichen je Repeater statt des vollen Schlüssels. Mit **einem** Byte gibt es nur 256 Möglichkeiten, und in einem wachsenden Netz landen dann zwei verschiedene Knoten auf demselben Kürzel. Pfade werden mehrdeutig, und die App zeigt für zwei Repeater denselben Eintrag.

**Im CarinthiaMesh: 2 Byte, auf Repeatern und Companions gleichermaßen.** Nur wenn beide Seiten es setzen, bringt es etwas.

**3. Name.** Bei einem Handgerät frei wählbar – Rufzeichen, Vorname, Spitzname. Feste Standorte folgen dem Schema `AT-<Bezirk>-<Name>` → [Namensgebung](/best-practises#namensgebung)

**4. Regionen** – nur bei Repeatern, Room Servern und Observern:

```
region allowf *
region put at
region put at-ktn
region put at-sued
region put europe
region put at-ktn-<bezirk>
region save
```

Ein Repeater leitet **nur** Pakete weiter, deren Region er freigeschaltet hat. Fehlt die Freischaltung, wirft er sie weg, ohne dass es irgendwo auffällt – er sendet weiter Adverts und sieht auf der Karte kerngesund aus. Was ein Region-Scope ist und warum er über die Sendezeit des ganzen Netzes entscheidet → **[Regionen](/netz/einstellungen#regionen)**

> **`Erase device` löscht deine Identität.** Der Flasher warnt selbst davor: Ein voller Erase nimmt den privaten Schlüssel deines Nodes mit. Danach bist du für alle anderen ein **neuer, unbekannter Knoten** – deine Kontakte müssen dich neu aufnehmen, gespeicherte Pfade zu dir sind wertlos, und in fremden Kontaktlisten steht dein alter Name als Karteileiche.
>
> **Beim Aktualisieren also nie anhaken.** Sinnvoll ist es nur, wenn du ein Gerät bewusst neu aufsetzt oder von einer anderen Firmware wie Meshtastic kommst.
{.is-warning}

## Wenn das Board nicht erkannt wird

Der Reihe nach: erst das Kabel, dann der Treiber, dann der Griff. Wer gleich mit dem Griff anfängt, drückt Knöpfe an einem Gerät, das der Rechner ohnehin nicht sieht.

> **Das gilt unabhängig von der Firmware.** Ob auf dem Gerät MeshCore, Meshtastic oder noch gar nichts läuft, ändert nichts: Der USB-Seriell-Chip sitzt vor der Firmware. Wer beim Wechsel von Meshtastic hier hängen bleibt, sucht am falschen Ende.
{.is-info}

### 1. Kabel

**Viele beiliegende USB-C-Kabel sind reine Ladekabel ohne Datenadern.** Anderes Kabel nehmen, direkt am Rechner, **nicht am Hub**.

Die Probe: Steckst du an und im Gerätemanager beziehungsweise in `dmesg` passiert **gar nichts** – auch kein unbekanntes Gerät –, ist es fast sicher das Kabel oder der Port. Ein Treiberproblem sieht anders aus: Da erscheint etwas, nur eben mit einem Ausrufezeichen.

### 2. Welcher Chip sitzt da überhaupt?

Der USB-Seriell-Chip hat nichts mit dem Funkchip zu tun. Unter Windows im **Gerätemanager** beim fraglichen Eintrag → *Eigenschaften* → *Details* → *Hardware-IDs* nachsehen, unter Linux `lsusb`:

| Hardware-ID | Chip | Treiber |
|---|---|---|
| `VID_10C4` / `PID_EA60` | **CP2102** (Silicon Labs) – so beim Heltec V3 | CP210x, siehe unten |
| `VID_1A86` / `PID_7523` | **CH340**, häufig auf Nachbauten | WCH `CH341SER` |
| `VID_303A` | **native USB des ESP32-S3**, kein Brückenchip | keiner nötig – hier liegt es am Modus, weiter bei Schritt 4 |

**Die ID entscheidet, welchen Treiber du brauchst.** Wer für einen CH340 den Silabs-Treiber installiert, kommt keinen Schritt weiter.

### 3. Treiber

**Windows bringt den CP210x-Treiber nicht mehr von selbst mit.** Den *CP210x Universal Windows Driver* bei [silabs.com](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers) laden und entpacken. Dann im Gerätemanager beim Gerät mit dem gelben Ausrufezeichen → *Treiber aktualisieren* → *Auf dem Computer nach Treibern suchen* → auf den entpackten Ordner zeigen. Danach **ab- und wieder anstecken**.

Sitzt dort ein CH340, ist es derselbe Ablauf mit dem `CH341SER`-Paket von WCH.

**Unter Linux ist es meistens kein Treiberproblem** – `cp210x` und `ch341` sind im Kernel. Zwei andere Dinge stehen im Weg:

```bash
sudo apt remove brltty          # greift sich CP2102-Ports als Braillezeile
sudo usermod -aG dialout $USER  # danach ab- und wieder anmelden
```

**`brltty` ist der Klassiker:** Der Dienst für Braillezeilen erkennt den CP2102 als solche und belegt den Port, worauf er im Flasher wieder verschwindet. In `dmesg` steht dann, dass der Port erst auftaucht und Sekunden später wieder weg ist.

Fehlt die Gruppe `dialout`, existiert `/dev/ttyUSB0` zwar, ist aber nicht lesbar – der Browser zeigt eine leere Portliste.

> **Für macOS liegt uns kein geprüfter Bericht vor.** Wenn du dort flasht: **bitte hier ergänzen**, was nötig war und was nicht.
{.is-info}

### 4. Der Griff, je nach Chip

Erst wenn der Port da ist und trotzdem nichts geht:

**ESP32-S3** (Heltec V3, V4, T-Deck) – Download-Modus von Hand:

1. **BOOT gedrückt halten**
2. **RESET kurz drücken** und loslassen
3. **BOOT loslassen**

Der Bildschirm bleibt dabei dunkel, das ist richtig so. Im Flasher jetzt erneut verbinden.

**nRF52840** (RAK, XIAO, T114, Wio Tracker) – DFU-Modus:

1. **RESET zweimal kurz hintereinander tippen**, innerhalb von etwa einer halben Sekunde
2. Am Rechner erscheint ein **USB-Laufwerk** mit einem Namen wie `RAK4631` oder `XIAO-SENSE`

Das Laufwerk ist das Zeichen, dass der Bootloader läuft. Erscheint es nicht, war der Doppeltipp zu langsam – nochmal, zügiger.

## Häufige Stolpersteine

| Symptom | Ursache | Abhilfe |
|---|---|---|
| Kein Verbinden-Knopf im Browser | Firefox | Chrome oder Edge nehmen |
| Gerät taucht gar nicht auf, nirgends | Ladekabel ohne Datenadern | Anderes Kabel, direkt am Rechner |
| Gelbes Ausrufezeichen im Gerätemanager | Treiber fehlt | Hardware-ID ablesen, passenden Treiber nachinstallieren |
| Treiber installiert, Port bleibt weg | Treiber passt nicht zum Chip | `10C4:EA60` ist CP210x, `1A86:7523` ist CH340 – nicht verwechseln |
| Linux: Port erscheint und verschwindet gleich wieder | `brltty` belegt ihn | `sudo apt remove brltty` |
| Linux: Portliste im Browser bleibt leer | Benutzer nicht in `dialout` | `sudo usermod -aG dialout $USER`, neu anmelden |
| Gerät taucht nicht auf, Kabel und Treiber sind gut | Bootloader nicht aktiv | Griff oben, je nach Chip |
| Display bleibt nach dem Flashen schwarz | Bei Custom Firmware die app-only- statt der merged-Datei erwischt | Mit der merged-Datei neu flashen |
| Nach dem Flashen kennt dich niemand mehr | `Erase device` war angehakt | Nicht reparierbar, nur neu bekannt machen |
| Konsole im Flasher zeigt nur Zeichensalat | Erwartetes Verhalten | Siehe unten |

> **Companion-Builds haben keine serielle Textkonsole – Repeater schon.** Ein Companion legt auf USB das binäre Companion-Protokoll, kein Textprotokoll: PuTTY, `config.meshcore.io` und die `Console` im Flasher zeigen deshalb Zeichensalat oder gar nichts. Das ist **kein Defekt**, sondern der Unterschied zwischen den Rollen. Companion konfigurierst du über die App per Bluetooth → [Apps](/apps), einen [Repeater](/repeater-setup) über die Konsole.
{.is-warning}

## Eigene Firmware flashen

Für Sonderfälle nimmt der Flasher unter **Custom Firmware** auch eine eigene Datei:

- **`.bin`** für ESP32-Geräte
- **`.zip`** für nRF52-Geräte

So läuft der [Observer](/observer#a1-firmware-flashen), der eine erweiterte Firmware braucht.

## Rolle später ändern

Geht jederzeit: **einfach neu flashen**, diesmal mit der anderen Rolle. Dieselbe Hardware, andere Firmware – auch der Weg von und zu Meshtastic ist nichts anderes → [FAQ](/faq).

Ein Gerät, das die Rolle wechselt, **behält seine Identität**, solange du `Erase device` nicht anhakst. Es taucht also unter demselben Schlüssel wieder auf – für die Karte und für alle Kontaktlisten ist es derselbe Knoten, nur mit anderem Verhalten. Wer einen Companion zum Repeater macht, sollte deshalb auch den **Namen** auf das Schema `AT-<Bezirk>-<Name>` umstellen → [Namensgebung](/best-practises#namensgebung).

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

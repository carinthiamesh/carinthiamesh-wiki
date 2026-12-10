# CarinthiaMesh Observer

> **Eigenständige ESP32-S3 Observer-Firmware für CarinthiaMesh — ohne Raspberry Pi und ohne Docker-Bridge.** Ein einzelnes LoRa-Board meldet alle gehörten Pakete direkt per WLAN/MQTT an CoreScope und prüft zusätzlich deine Repeater aktiv per MeshCore.
{.is-success}

> **Quellcode & fertige Releases:** [github.com/carinthiamesh/observer-firmware](https://github.com/carinthiamesh/observer-firmware) · Aktuelle Version: **`v1.1.0`** · *(Alternative Docker-Bridge: [observer-docker-bridge](https://github.com/carinthiamesh/observer-docker-bridge))*
{.is-info}

Während der klassische [Observer-Aufbau](/observer) aus einem Companion-Node und einer separaten Bridge (z. B. auf einem Raspberry Pi) besteht, vereint der **CarinthiaMesh Observer** alles direkt auf dem ESP32-S3: passiven LoRa-Empfang, paralleles MQTT(S)/WSS-Publishing, ein Web-UI zur Konfiguration, aktive Repeater-Health-Checks, Firmware-Updates per WLAN sowie ein eigenes OLED-Dashboard an den Boards mit Display (Heltec V3/V4, LilyGO T3-S3).

---

## Was der Observer macht

- **Passiver LoRa-RX-Observer:** Hört dauerhaft auf den [CarinthiaMesh-Funkparametern](/netz/einstellungen) (`869.618 MHz`, `BW 62.5 kHz`, `SF 8`, `CR 4/8`) mit und schickt jedes empfangene Paket inkl. RSSI und SNR direkt an bis zu **4 parallele MQTT-Broker** (`tcp`, `tls`, `ws`, `wss`).
- **Aktive Repeater-Health-Checks:** Fragt konfigurierte Repeater stündlich (oder manuell per Web-UI / OLED-Menü) verschlüsselt über das MeshCore-Protokoll ab (Ed25519 → X25519 ECDH, AES-128-ECB + 2-Byte HMAC-SHA256) und veröffentlicht Status (Akku in mV/%, Uptime, Noise Floor, Duty Cycle, Paketzähler), Telemetrie (CayenneLPP) und Owner-Info.
- **Symmetrisches 2-Byte-Hop-Routing, Session-Retention & dynamische Timeouts:** Repeater-Sessions bleiben aktiv erhalten — bei einzelnen verpassten Antworten werden zuerst nur die Requests wiederholt statt ständig neu einzuloggen. Direkt nach `Login OK` sendet der Observer einmalig ein `PAYLOAD_TYPE_PATH` (`0x08`) mit dem gespiegelten Rückweg, sodass Antworten **`DIRECT`** statt `FLOOD` zurückkommen. Anfrage-Timeouts skalieren dynamisch mit Hop-Anzahl (`4,5 s + 3 s/Hop`, unbekannter Pfad `12 s`) und EMA-geglätteter RTT (`4,5 s–30 s`).
- **Zero-Touch-Defaults:** Beim ersten Start generiert der Observer automatisch sein eigenes Ed25519-Keypair, einen eindeutigen Namen (`CM-Observer-XXXX` aus der ESP32-MAC) und vorkonfigurierte CarinthiaMesh-Defaults (`IATA: KLU`, WSS-Broker `mqtt.carinthiamesh.com:443` mit aktivierter TLS-Zertifikatsprüfung).

---

## Unterstützte Hardware

| Board | Environment | Display & Bedienung | Besonderheiten | Getestet | OTA-Update |
|---|---|---|---|---|---|
| **Heltec WiFi LoRa 32 V3** | `heltec_v3` | SSD1306 128×64 OLED + `PRG`-Taster | 6 Status-Seiten, 11 Screensaver (30 FPS), 4 Helligkeitsstufen, Akku-ADC, PWM-Status-LED (`GPIO35`), Deep-Sleep-Shutdown | ✅ | ⚠️ ungetestet |
| **Heltec WiFi LoRa 32 V4** | `heltec_v4` | SSD1306 128×64 OLED + `PRG`-Taster | Wie V3 + integrierter PA/FEM & natives USB-CDC | ✅ | ✅ |
| **Heltec Wireless Stick Lite V3** | `heltec_wsl3` | Headless + `PRG`-Taster (nur Aufwecken aus dem Deep-Sleep) | Kompakt, Akku-ADC, PWM-Status-LED (`GPIO35`) | ⚠️ | ⚠️ ungetestet |
| **LilyGO T3-S3 (SX1262)** | `lilygo_t3s3` | SSD1306 128×64 OLED + `BOOT`-Taster | Natives USB-CDC, OLED-Dashboard wie V3, Status-LED (`GPIO37`) | ⚠️ | ❌ kein OTA (nur ein App-Slot) |
| **Seeed XIAO ESP32-S3 + Wio-SX1262** | `xiao_esp32s3` | Headless (Web-UI & USB-Serial) | Extrem kompakt & stromsparend, PWM-Status-LED (`GPIO21`) | ⚠️ | ⚠️ ungetestet |

✅ auf Hardware getestet · ⚠️ vorbereitet, aber ungetestet (Rückmeldungen erwünscht)

---

## Installation & Erstinbetriebnahme

### Option A: Fertige Komplett-Binary (empfohlen)

Am einfachsten geht es im Browser mit dem **[Web-Flasher](https://map.carinthiamesh.com/flasher)** (Chrome/Edge, USB-Kabel): Board wählen, Version wählen, flashen.

Auf der [GitHub-Releases-Seite](https://github.com/carinthiamesh/observer-firmware/releases) liegt pro Board eine fertige **Merged-Binary** (inkl. Bootloader, Partitionstabelle, Firmware und LittleFS-Web-UI):

- `carinthiamesh-observer-<board>-<version>.bin` für `heltec_v3`, `heltec_v4`, `heltec_wsl3`, `lilygo_t3s3` und `xiao_esp32s3`

Diese Datei wird ab Flash-Offset **`0x0`** geflasht (per Web-Flasher oder `esptool`):

```bash
esptool.py --chip esp32s3 write_flash 0x0 carinthiamesh-observer-heltec_v3-v1.1.0.bin
```

Daneben liegt ab v1.1.0 pro Board (außer LilyGO T3-S3) eine **`.ota`-Datei**. Sie ist nur für das [Update per WLAN](/carinthiamesh-observer/ota) gedacht und **nicht** für den Web-Flasher oder `esptool`.

### Option B: Selbst bauen mit PlatformIO

```bash
# Firmware bauen & flashen (Heltec V3)
pio run -d firmware -e heltec_v3 -t upload
pio run -d firmware -e heltec_v3 -t uploadfs

# Alternativ für Seeed XIAO ESP32-S3
pio run -d firmware -e xiao_esp32s3 -t upload
pio run -d firmware -e xiao_esp32s3 -t uploadfs
```

> **Hinweis zu `uploadfs`:** Das LittleFS-Image enthält eine Kopie der Web-UI (`index.html`); ab v1.1.0 ist die Web-UI zusätzlich in die Firmware eingebettet und kommt mit jedem Update mit. Ein erneutes `uploadfs` überschreibt die gespeicherte `/config.json` auf dem Gerät — vorher am besten im Web-UI ein Backup exportieren.
{.is-warning}

### Erststart über den Setup-AP

Ist noch kein WLAN gespeichert (oder das konfigurierte WLAN nicht erreichbar), startet der Observer nach dem Timeout automatisch einen eigenen Access Point:

- **SSID:** `CarinthiaMesh-Setup`
- **Adresse:** `http://192.168.4.1`

Dort trägst du WLAN-Zugangsdaten und optional einen Namen sowie Repeater für Health-Checks ein, speicherst und startest den Observer neu. Beim ersten Aufruf hilft eine eingebaute Schritt-für-Schritt-Anleitung (jederzeit über **„? Hilfe“** aufrufbar).

---

## Updates per WLAN (OTA)

Ab **v1.1.0** lassen sich Updates ohne USB-Kabel direkt in der Web-UI einspielen (*Konfiguration → Firmware-Update*): online aus dem neuesten Release oder per Datei-Upload. Die Konfiguration bleibt erhalten, und startet ein Update nicht sauber, kehrt der Observer automatisch zur vorherigen Version zurück.

- **Anleitung mit Bildern:** [Observer per WLAN aktualisieren](/carinthiamesh-observer/ota)
- **Teststand:** OTA ist bisher nur auf dem **Heltec V4** getestet; Heltec V3, Wireless Stick Lite V3 und XIAO ESP32-S3 sind vorbereitet, aber ungetestet. **LilyGO T3-S3** hat kein OTA.
- **Umstieg von v1.0.x:** einmalig per [Web-Flasher](https://map.carinthiamesh.com/flasher) (vorher Config exportieren, danach wieder einspielen).

---

## Web-UI & Konfiguration

Im Betrieb ist das Web-UI direkt unter der IP-Adresse des Observers auf Port `80` erreichbar und in drei Bereiche gegliedert:

1. **Status:** Uptime, NTP-Status, WLAN-RSSI, Verbindungsstatus aller konfigurierten MQTT-Broker, LoRa Noise Floor & RX-Paketzähler, Akku/USB-Status, freier Heap sowie eine Tabelle aller konfigurierten Repeater mit aufklappbaren Detailwerten und Einzel-/Gesamt-Fetch-Buttons.
2. **Konfiguration:**
   - **Node & Identität:** Observer-Name, IATA-Code, **PWM-Status-LED** (Modus: `Sanftes Ausblenden` / `Kurzes Blinken` / `Aus` sowie Helligkeitsregler `10–255`), Ed25519 Public Key kopieren oder Keypair neu generieren.
   - **Display (OLED, nur Boards mit Display: Heltec V3/V4, LilyGO T3-S3):** Auswahl aus 11 Screensavern (`dotwave` (Default), `terrain`, `torus`, `plasma`, `eyes`, `matrix`, `life`, `stars`, `warp`-Hyperspace, `radar`, `bounce`) oder `off` (Display aus), Animations-Geschwindigkeit (`0.25x` bis `1.5x`, Default `0.5x`), Idle-Timeout bis zum Screensaver (Default `60 s`), Helligkeit, Auto-Rotate, 180°-Flip und eine **Live-128×64-Canvas-Vorschau**. Änderungen werden beim Speichern sofort live übernommen.
   - **Multi-MQTT-Broker (einklappbar):** Bis zu 4 Broker gleichzeitig als übersichtliche, standardmäßig eingeklappte Accordions. Pro Broker konfigurierbar: `Transport` (`TCP` / `WebSockets`), `WebSocket-Pfad`, `Keepalive`, `TLS verwenden` (`use_tls`), `TLS-Zertifikat prüfen` (`verify_tls` gegen das eingebaute ESP-IDF Root-CA-Bundle für externe Broker wie `mqtt.carinthiamesh.com:443` oder `abydos.hu:8883`), optionaler **Broker IATA Code** (überschreibt `{IATA}` in Status- und Packets-Topics pro Broker) sowie getrennte Schalter für `Packets`, `Status` und `Health`.
   - **CoreScope Repeater-Picker:** Lädt alle Repeater von `map.carinthiamesh.com` automatisch paginiert nach (`role=repeater`) und bietet eine Live-Suche nach **Name oder Public Key** (inkl. 250 ms Debounce). Pro Repeater lassen sich optional ein Admin-Passwort (leer = Gastmodus) und ein fester **2-Byte-Hop-Pfad** (z. B. `F5EB, 5F46`) hinterlegen. Anleitung → [Repeater für Health-Checks eintragen](#repeater-für-health-checks-eintragen).
   - **Firmware-Update (OTA, ab v1.1.0):** Nach Updates suchen und online installieren, `.ota`-Datei hochladen, OTA-Passwort setzen. Details: [Observer per WLAN aktualisieren](/carinthiamesh-observer/ota).
   - **Backup & Systemsteuerung:** Vollständiger Export (`GET /api/config/export`, automatisch benannt als `<Name>_YYYY-MM-DD_HH-MM.json`) und atomarer Import (`POST /api/config/import`) der kompletten `config.json` inkl. Ed25519-Keypair sowie Buttons zum **Neu starten** (`POST /api/reboot`) und **Ausschalten** in den Deep-Sleep (`POST /api/shutdown`).
3. **Live-Logs:** Laufender Ringpuffer mit Filter nach `SYS`, `RX`, `HEALTH` und `MQTT` sowie Pause-Funktion.

---

## Repeater für Health-Checks eintragen

Der Observer fragt die eingetragenen Repeater **stündlich** ab: Akku, Uptime, Noise Floor, Telemetrie und Owner-Info. Die Ergebnisse landen im Health-Dashboard auf [map.carinthiamesh.com](https://map.carinthiamesh.com). Damit das klappt, braucht er für jeden Repeater einen Weg, auf dem Anfrage **und** Antwort durchkommen.

### Schritt für Schritt

1. Web-UI des Observers öffnen (`http://<IP-des-Observers>`) → Reiter **Konfiguration** → Abschnitt **„Repeater (Health-Check Liste)“**.
2. **„Aus CoreScope laden“** klicken. Das lädt alle Repeater von der Karte. Internet braucht dafür nur dein Browser, nicht der Observer.
3. Ins Suchfeld Namen oder Anfang des Public Keys tippen und beim richtigen Treffer **„+ Übernehmen“** klicken. Name und Public Key sind dann ausgefüllt.

   ![Repeater-Suche: Nach „Aus CoreScope laden“ zeigt die Suche nach „Gerlitzen“ zwei Treffer mit „+ Übernehmen“](/observer-health-picker-suche-desktop.png =800x)

   ![Repeater-Suche am Handy](/observer-health-picker-suche-mobil.png =300x)
4. In der neuen Zeile:
   - **Admin-Passwort:** leer lassen = Anmeldung als Gast. Das reicht für alle Werte, solange der Repeater Gäste ohne Passwort zulässt. Hat der Betreiber ein Gast- oder Admin-Passwort gesetzt, muss es hier stehen.
   - **Fixer Pfad:** leer, wenn dein Observer den Repeater direkt hört. Sonst die Repeater dazwischen, siehe [Den richtigen Pfad finden](#den-richtigen-pfad-finden).

   ![Ausgefüllte Repeater-Zeile: AT-VI-KFHQ, Passwort leer (Gastmodus), fixer Pfad 5A28, CD52, 457A](/observer-health-repeater-zeile-desktop.png =800x)

   ![Ausgefüllte Repeater-Zeile am Handy](/observer-health-repeater-zeile-mobil.png =300x)
5. Ganz unten **„Speichern“**.
6. Testen: Reiter **Status** → „Repeater Health-Status“ → beim Repeater **„Fetch“** oder **„Alle jetzt abfragen“**. Erreichte Repeater zeigen Akku, Uptime, Temperatur und Antwortzeit, solche ohne Antwort stehen als **Offline** mit leeren Werten ([was das heißt](#was-keine-antwort-bedeutet)).

   ![Repeater Health-Status: vier Repeater Online mit Akku, Uptime und Antwortzeit, ein Beispiel-Repeater Offline ohne Werte](/observer-health-status-tabelle-desktop.png =800x)

   ![Repeater Health-Status am Handy](/observer-health-status-tabelle-mobil.png =300x)

   Den Ablauf jeder Abfrage zeigt der Reiter **Live-Log** mit dem Filter **Health**: Anmeldung, Status, Telemetrie und Owner-Info, jeweils mit Versuchen und Antwortzeit.

   ![Live-Log mit Filter Health: Abfrage von AT-VL-Nötsch mit Status OK, Telemetrie OK und Owner-Info](/observer-health-live-log-desktop.png =800x)

   ![Live-Log mit Filter Health am Handy](/observer-health-live-log-mobil.png =300x)

Ohne CoreScope geht es mit **„+ Repeater manuell hinzufügen“** (Name und 64-stelliger Public Key). Das Häkchen links in der Zeile **pausiert** einen Repeater, ohne ihn zu löschen.

### Den richtigen Pfad finden

**Ein Hop ist ein Repeater auf dem Weg**, geschrieben als die **ersten 4 Zeichen seines Public Keys**. Der Pfad zählt vom Observer aus nach außen, mit Komma getrennt, ohne den Ziel-Repeater selbst. Beispiel: `5A28, CD52` heißt „zuerst über den Repeater mit Key `5A28…`, dann über `CD52…`, dann zum Ziel“.

So kommst du zum Pfad:

1. **Wen hört dein Observer direkt?** Die Karte zeichnet auf, wer wen gehört hat. Die Liste für einen Knoten gibt es im Browser unter
   `https://map.carinthiamesh.com/api/nodes/<Public Key>/neighbors`
   (für deinen Observer seinen Public Key einsetzen; `count` = wie oft gehört, `avg_snr` = Signalqualität). Diese Repeater trägst du **ohne Pfad** ein.
2. **Für weiter entfernte Repeater** einen dieser Nachbarn suchen, der das Ziel gut hört: dieselbe Abfrage mit dem Key des Nachbarn. Taucht das Ziel dort oft und mit aktuellem Datum auf, ist der Nachbar dein erster Hop.
3. Reicht ein Hop nicht, wiederholst du das vom Nachbarn aus. **Mehr als 2–3 Hops werden unzuverlässig:** Jede Funkstrecke muss in beide Richtungen halten, und die Antwortzeit steigt auf 5–7 s.
4. Alle Zwischen-Repeater sollten **2-Byte-Pfade** können (bei neuerer Firmware Standard). Repeater mit 1-Byte-Pfadkennung haben im Test weder als Ziel noch als Hop zuverlässig geantwortet.

Kommt eine Antwort über Umwege zurück (`FLOOD`), merkt sich der Observer diesen Rückweg für die laufende Sitzung selbst.

### Was „keine Antwort“ bedeutet

Zeigt die Tabelle in der Web-UI des Observers einen Repeater als **Offline**, heißt das nur: **Dieser Observer hat auf diesem Weg keine Antwort bekommen.** Im Health-Dashboard auf der Karte steht so ein Repeater als **„nicht erreichbar“**, solange die Karte ihn selbst noch hört. Mögliche Gründe:

| Grund | Woran man es erkennt |
|---|---|
| **Nicht erreicht:** Funkstrecke auf dem Pfad zu schwach, oder die Antwort kommt nicht zurück | Der Repeater ist laut Karte aktiv, aber kein Hop auf deinem Pfad hört ihn oft |
| **Passwort gesetzt:** kein Gastzugang ohne Passwort | Der Weg ist gut (der letzte Hop hört ihn oft und aktuell), trotzdem keine Antwort. Ein falsches oder fehlendes Passwort wird **nicht** abgelehnt, sondern ignoriert. Für den Observer sieht das genauso aus wie kein Funkkontakt. Den Betreiber fragen |
| **Repeater aus** | Die Karte hat ihn seit Tagen nicht gehört |
| **Zwischen-Repeater leitet nicht weiter** | Ältere Firmware oder 1-Byte-Pfadkennung beim Hop |

> **Bitte Rücksicht aufs Band:** Für jeden Repeater ohne Antwort sendet der Observer **jede Stunde 5 Login-Versuche**, bei langen Pfaden über mehrere Repeater. Im Health-Dashboard steht er dann als „nicht erreichbar“, obwohl er vielleicht einwandfrei läuft. Repeater, die dauerhaft nicht antworten, daher **pausieren** und erst wieder aktivieren, wenn der Weg oder das Passwort geklärt ist.
{.is-warning}

### Beispiel: Observer in Nötsch

Ein Heltec V4 in Nötsch im Gailtal hört direkt nur den Repeater im Ort (`AT-VL-Nötsch`, Key `5A28…`) gut. Alles andere läuft über ihn, weiter Richtung Villach zusätzlich über den Dobratsch (`CD52…`) und den Gerlitzen (`457A…`). Ergebnis eines Testlaufs am 10.12.2026:

| Repeater | Pfad | Ergebnis |
|---|---|---|
| AT-VL-Nötsch | direkt | erreicht, 1,5 s |
| AT-VI-Dobratsch, AT-VL-9611RP, AT-VL-Oberthörl, AT-HE-Waidegg | `5A28` | erreicht, 2–7 s |
| AT-VI-Gerlitzen, AT-VL-VELDEN, AT-SP-MilstAlm | `5A28, CD52` | erreicht, 4–6 s |
| AT-VI-KFHQ, AT-VI-Testrepeater | `5A28, CD52, 457A` | erreicht, ~6,5 s |
| Mehrere Repeater mit gutem Funkweg | 1–3 Hops | keine Antwort, vermutlich Passwort gesetzt |
| Repeater mit 1-Byte-Pfadkennung | `5A28, CD52, 457A` | keine Antwort |

**Fazit:** 10 von 26 Repeatern lieferten Werte. Die übrigen 16 antworteten nicht: nicht erreicht, Passwort gesetzt oder aus.

---

## OLED-Display & Bedienung (Heltec V3/V4, LilyGO T3-S3)

Beim Start zeigt das Display eine kleine Boot-Animation (3×3-Punktequadrat) mit dem jeweiligen Startschritt. Danach läuft das 128×64-OLED mit **800 kHz I²C** (auf **30 FPS** limitierter Screensaver für niedrige CPU-Last), weichen **`200 ms / 50 ms / 200 ms` Fade-Übergängen** zwischen den Seiten und zeigt im Header jeder Status-Seite die aktuelle **UTC-Zeit (`HH:MM:SS`)**.

### Status-Seiten

| Seite | Inhalt |
|---|---|
| **`1/6 SYSTEM`** | IP-Adresse, MQTT-Status & RX-Pakete, Noise Floor, Uptime, Akku / USB-Power |
| **`2/6 HEALTH`** | Online-/Gesamtzahl aktiver Repeater, Zeitpunkt des letzten Checks, aktueller Poll |
| **`3/6 REPEATER`** | Zuletzt abgefragter Repeater (Name, Online/Offline, Akku mV/%, RSSI & SNR) |
| **`4/6 LORA`** | Frequenz & Bandbreite (`869.618 MHz BW62.5`), `SF8 CR4/8 22dBm`, Noise-Floor-Balken, RX-Zähler |
| **`5/6 HARDWARE`** | CPU-Auslastung (%), RAM-Belegung (%), Akku (%) jeweils mit Fortschrittsbalken, SoC-Temperatur (`°C`) & freier Heap |
| **`6/6 OBSERVER`** | Node-Name & `[IATA]`, gekürzte Public-Key-ID, WLAN-RSSI, Firmware-Version |

### Bedienung über den `PRG`-Taster (LilyGO: `BOOT`)

Ein einziger Taster, zwei Arten zu drücken:

| | Status-Seiten | Screensaver | Menü |
|---|---|---|---|
| **Kurz drücken** (< 0,7 s) | nächste Status-Seite | aufwecken (ohne weiterzublättern) | nächster Menüpunkt |
| **Lang drücken** (≥ 0,8 s, löst schon beim Halten aus) | Menü öffnen | aufwecken und Menü öffnen | gewählten Menüpunkt ausführen |

Das Menü schließt sich nach **15 s** ohne Tastendruck von selbst. Ohne Tastendruck wechselt der Observer nach dem Idle-Timeout (Default `60 s`) in den Screensaver; mit `AutoRot` blättern die Status-Seiten alle 10 s weiter.

**Menüpunkte** (in dieser Reihenfolge):
  - `Fetch All Now` (sofortigen Health-Check aller aktiven Repeater starten und direkt zur Seite `2/6 HEALTH` springen)
  - `Saver` (Animation wechseln: `dotwave` → `terrain` → `torus` → `plasma` → `eyes` → `matrix` → `life` → `stars` → `warp` → `radar` → `bounce` → `off` → wieder von vorne; wird sofort gespeichert)
  - `AutoRot` (automatischer Seitenwechsel alle 10 s ein/aus)
  - `Flip 180` (Display um 180° drehen)
  - `Bright` (4 echte Hardware-Stufen: `Min`, `Low`, `Med`, `High` über 3-Zonen-SSD1306-Kurve mit `VCOMH`, `Pre-Charge` und `Contrast`)
  - `Reboot` (ESP32 neu starten)
  - `Shutdown` (Deep-Sleep: blendet OLED aus, schaltet `VEXT` & SSD1306 ab, legt SX1262 schlafen und trennt WiFi/MQTT; Aufwecken jederzeit per **`PRG`**-Taste (LilyGO: `BOOT`) oder **`RST`**)

Alle Einstellungen aus dem Menü (`Saver`, `AutoRot`, `Flip 180`, `Bright`) werden sofort gespeichert und erscheinen auch in der Web-UI.

Bei den Boards **ohne Display** (Wireless Stick Lite V3, XIAO) gibt es kein Menü; der `PRG`-Taster des Wireless Stick Lite weckt den Observer nur aus dem Deep-Sleep.
  - `Exit`

---

## MQTT-Topics

Die Platzhalter `{IATA}` und `{PUBLIC_KEY}` werden automatisch durch die konfigurierten Werte ersetzt:

| Zweck | Default-Topic | Retain | Intervall / Auslöser |
|---|---|---|---|
| **Observer-Heartbeat** | `meshcore/{IATA}/{PUBLIC_KEY}/status` | `true` | Bei MQTT-Connect & alle 5 Min (inkl. Firmware, Radio, Noise Floor, Akku) |
| **Passiver LoRa-RX** | `meshcore/{IATA}/{PUBLIC_KEY}/packets` | `false` | Sofort bei jedem empfangenen LoRa-Paket (Raw-Hex, RSSI, SNR) |
| **Repeater-Health** | `carinthiamesh/health/<repeater_pubkey>` | `true` | Stündlich & manuell (inkl. `observer_id`, `observer_name`, `status`, `telemetry`, `owner_info`) |

---

## USB-Serial-Konfiguration (115200 Baud)

Für Web-Flasher, Diagnose oder automatisiertes Provisioning versteht der Observer über USB-Serial (115200 Baud, zeilenbasiert) folgende Befehle:

| Befehl | Funktion |
|---|---|
| `CM_CFG_GET` | Gibt die aktuelle `config.json` zwischen den Zeilen `CM_CFG_BEGIN` und `CM_CFG_END` aus |
| `CM_CFG_SET <json>` | Merged eine komplette oder partielle JSON-Konfiguration, validiert und speichert atomar nach `/config.json`. Antwort `CM_CFG_OK` bzw. `CM_CFG_ERR <Grund>`. Ab v1.1.0 auch `ota_password` (leer = Passwort löschen) und `ota_url`, z. B. `CM_CFG_SET {"ota_password":""}` bei vergessenem OTA-Passwort |
| `CM_REBOOT` | Startet den ESP32 sauber neu (`CM_REBOOT_OK`) |
| `CM_SHUTDOWN` | Fährt den Observer sauber in den Deep-Sleep herunter (OLED, `VEXT`, SX1262, WiFi & MQTT aus; Wake per `PRG`/`BOOT` / `RST`) |
| `CM_STATS` | Gibt Live-Systemmetriken (CPU-Last, SoC-Temperatur, freier Heap, AP-Modus, aktiver Screensaver) als JSON aus |
| `CM_FETCH` | Löst sofort einen manuellen Health-Check aller aktiven Repeater aus (`CM_FETCH_OK`, `CM_FETCH_BUSY` oder `CM_FETCH_NO_TARGETS`) |

> Beim Öffnen des seriellen Monitors setzen viele Programme den ESP32 zurück. Ohne Reset geht es z. B. mit `pio device monitor --rts 0 --dtr 0`.
{.is-info}

---

## Lokale Web-API

Alle Funktionen der Web-UI sind auch per HTTP auf Port `80` erreichbar:

| Methode | Pfad | Funktion |
|---|---|---|
| `GET` | `/api/status` | Live-Status (WLAN, MQTT, LoRa, Akku, Repeater) |
| `GET` / `POST` | `/api/config` | Konfiguration lesen / speichern |
| `GET` | `/api/config/export` | Komplette Konfiguration als Datei (inkl. Keypair) |
| `POST` | `/api/config/import` | Konfiguration einspielen |
| `GET` | `/api/logs` | Event-Log (Ringpuffer) |
| `POST` | `/api/health/trigger` | Health-Check sofort starten |
| `POST` | `/api/keygen` | Neues Ed25519-Keypair erzeugen |
| `POST` | `/api/reboot` · `/api/shutdown` | Neustart · Deep-Sleep |
| `GET` | `/api/ota/status` | OTA-Status, laufende Version, Rollback-Info (ab v1.1.0) |
| `POST` | `/api/ota/check` · `/api/ota/install` | Nach Update suchen · Online-Update installieren |
| `POST` | `/api/ota/upload` | `.ota`-Datei hochladen (Rohdaten) |
| `POST` | `/api/ota/settings` | OTA-Passwort und Update-Quelle ändern |

Ist ein OTA-Passwort gesetzt, verlangen `/api/ota/install`, `/api/ota/upload` und `/api/ota/settings` den Header `X-OTA-Password` (Status und Suche gehen ohne).
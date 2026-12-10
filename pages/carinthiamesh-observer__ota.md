# Observer-Firmware per WLAN aktualisieren (OTA)

> Diese Seite gilt für den **[CarinthiaMesh Observer](/carinthiamesh-observer)** (eigene ESP32-S3-Firmware, ab **v1.1.0**) – nicht für den Observer mit Companion-Node und Docker-Bridge (siehe [Observer einrichten](/observer)). Die Erstinstallation läuft über den [Web-Flasher](https://map.carinthiamesh.com/flasher).
{.is-info}

Ab Firmware **v1.1.0** kann der CarinthiaMesh Observer neue Firmware **über das WLAN** einspielen. Du brauchst dafür kein USB-Kabel. Deine Einstellungen (WLAN, MQTT, Schlüssel, Repeater-Liste) bleiben dabei erhalten.

> **Wichtig vorab**
>
> - **Getestete Boards:** OTA ist bisher nur auf dem **Heltec WiFi LoRa 32 V4** auf echter Hardware getestet.
>   **Heltec V3**, **Wireless Stick Lite V3** und **XIAO ESP32-S3** sind vorbereitet, für OTA aber noch **ungetestet**.
>   **LilyGO T3-S3** unterstützt **kein OTA**. Updates gehen dort nur per USB bzw. Web-Flasher.
> - **Umstieg von v1.0.x:** Der Wechsel von v1.0.x auf v1.1.0 geht **einmalig über den Web-Flasher**, weil v1.0.x noch keine OTA-Funktion hat.
>   **Exportiere vorher deine Konfiguration** (Konfiguration → *Backup & Wiederherstellung* → *Config exportieren*) und importiere sie danach wieder.
>   Alle späteren Updates gehen dann per OTA.

Die Bilder zeigen jeweils die Ansicht am **PC** und am **Handy**. Name, WLAN, IP-Adresse und Schlüssel in den Bildern sind Beispielwerte.

---

## 1. Web-Oberfläche öffnen

Öffne die Web-Oberfläche des Observers im Browser. Dein PC oder Handy muss dafür im **selben WLAN** sein wie der Observer. Die Adresse findest du so:

- Das **Display** des Observers zeigt die IP-Adresse an (Zeile `IP: …`).
- Alternativ in der Geräteliste deines Routers (z. B. FritzBox → *Heimnetz*).

Gib die Adresse in den Browser ein, z. B. `http://192.168.1.50`. Beim ersten Öffnen erscheint ein Willkommens-Fenster. Schließe es mit **„Verstanden, schliessen“**.

![Willkommens-Fenster (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/01-willkommen-desktop.png =800x)

![Willkommens-Fenster (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/01-willkommen-mobil.png =300x)

Tippe oben auf **„Konfiguration“** und scrolle nach unten bis zum Abschnitt **„Firmware-Update (OTA)“**. Dort siehst du:

- **Installiert:** die aktuell laufende Firmware-Version,
- **Board:** deinen Board-Typ (z. B. `heltec_v4`),
- **Partition:** den Speicherbereich, aus dem die Firmware gerade läuft (`app0` oder `app1`; wechselt bei jedem Update).

Solange kein OTA-Passwort gesetzt ist, erscheint der gelbe Hinweis **„Kein OTA-Passwort gesetzt“**.

![Überblick Firmware-Update (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/02-ota-ueberblick-desktop.png =800x)

![Überblick Firmware-Update (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/02-ota-ueberblick-mobil.png =300x)

---

## 2. OTA-Passwort setzen (empfohlen)

Ohne Passwort kann **jedes Gerät in deinem Heimnetz** eine Firmware einspielen. Über das offene Einrichtungs-WLAN (`CarinthiaMesh-Setup`) ist OTA ohne Passwort grundsätzlich gesperrt.

1. Klappe unten **„OTA-Einstellungen (Passwort & Update-Quelle)“** auf.
2. Trage bei **„Neues OTA-Passwort“** ein Passwort mit **mindestens 8 Zeichen** ein.
3. Klicke auf **„OTA-Einstellungen speichern“**.

![OTA-Passwort eingeben (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/03-ota-passwort-eingeben-desktop.png =800x)

![OTA-Passwort eingeben (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/03-ota-passwort-eingeben-mobil.png =300x)

Danach steht beim Feld **„OTA-Passwort“** der Hinweis **„(gesetzt)“**. Ab jetzt muss das Passwort **oben in dieses Feld** eingetragen sein, bevor du ein Update startest oder die OTA-Einstellungen änderst. Der gelbe Passwort-Hinweis verschwindet.

![OTA-Passwort gesetzt (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/04-ota-passwort-gesetzt-desktop.png =800x)

![OTA-Passwort gesetzt (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/04-ota-passwort-gesetzt-mobil.png =300x)

> **Passwort ändern oder entfernen:** Trage oben das aktuelle Passwort ein. Gib dann unter *OTA-Einstellungen* ein neues Passwort ein oder setze den Haken **„Passwort entfernen“**, und speichere. Vor dem Entfernen fragt der Browser noch einmal nach.

---

## 3. Online-Update (aus dem offiziellen Release)

Unter **„Online-Update“** sucht **„Nach Updates suchen“** auf GitHub nach dem neuesten Release. Der Observer braucht dafür Internet.

Gefunden werden Versionsnummer, die OTA-Datei für dein Board samt Größe, ein Link zur Release-Seite und die Release-Notes. Ist das Release neuer als die installierte Version, heißt der Button **„Jetzt installieren“**; ist es gleich alt oder älter, steht dort **„Erneut installieren“** (wie im Bild).

![Update gefunden (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/05b-online-update-gefunden-desktop.png =800x)

![Update gefunden (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/05b-online-update-gefunden-mobil.png =300x)

Ein Klick auf den Button öffnet einen **Bestätigungsdialog**. Danach lädt der Observer die Firmware selbst von GitHub herunter. Der Fortschrittsbalken zeigt *„Firmware wird heruntergeladen… 440 KB / 1.26 MB“*, insgesamt dauert das rund 25 Sekunden.

![Download läuft (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/05c-online-update-download-desktop.png =800x)

![Download läuft (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/05c-online-update-download-mobil.png =300x)

Anschließend meldet die Seite *„Update installiert. Observer startet neu…“*, der Observer startet neu und die Seite lädt sich danach selbst neu. Der weitere Ablauf ist derselbe wie in Schritt 5.

> Gibt es für dein Board kein OTA-Image (z. B. LilyGO T3-S3 oder ein Release vor v1.1.0), meldet die Suche *„kein OTA-Image fuer dieses Board“*:

![Update-Suche ohne OTA-Image (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/05-online-update-suche-desktop.png =800x)

![Update-Suche ohne OTA-Image (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/05-online-update-suche-mobil.png =300x)

---

## 4. Firmware-Datei hochladen

Diesen Weg nutzt du, wenn du die Firmware-Datei selbst hast, z. B. zum Testen oder ohne Internet am Observer.

**Die richtige Datei:**

- aus einem Release: `carinthiamesh-observer-<board>-<version>.ota`
- aus einem eigenen Build: `firmware/.pio/build/<board>/firmware.bin`
- **Nicht** das große **8-MB-Merged-Image** für den Web-Flasher. Das lehnt der Observer ab (siehe Schritt 6).

**So geht's:**

1. Falls ein OTA-Passwort gesetzt ist: Passwort oben ins Feld **„OTA-Passwort“** eintragen.
2. Unter **„Datei hochladen (offline)“** auf **„Datei auswählen“** klicken und die Datei wählen.
3. Auf **„Firmware hochladen“** klicken. Es erscheint ein **Bestätigungsdialog** („Firmware … installieren? Der Observer startet danach neu.“). Bestätige mit **OK**.

![Datei auswählen (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/06-datei-auswaehlen-desktop.png =800x)

![Datei auswählen (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/06-datei-auswaehlen-mobil.png =300x)

Der **Fortschrittsbalken** zeigt den Upload. Das dauert im Heimnetz etwa 10–15 Sekunden. Lass die Seite währenddessen offen.

![Upload läuft (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/07-upload-fortschritt-desktop.png =800x)

![Upload läuft (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/07-upload-fortschritt-mobil.png =300x)

Nach dem Upload erscheint **„Update installiert. Observer startet neu, Seite wird danach neu geladen…“**. Der Observer startet neu. Sobald er wieder erreichbar ist, **lädt die Seite sich von selbst neu**, normalerweise nach 15–30 Sekunden.

![Update installiert, Neustart (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/08-upload-neustart-desktop.png =800x)

![Update installiert, Neustart (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/08-upload-neustart-mobil.png =300x)

---

## 5. Nach dem Neustart: Probebetrieb und Bestätigung

Nach dem Neustart zeigt der Abschnitt *Firmware-Update* die **neue Version** und den Hinweis **„Neue Firmware laeuft im Probebetrieb …“**. Die Partition hat gewechselt (`app0` ↔ `app1`).

![Probebetrieb (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/09-probebetrieb-desktop.png =800x)

![Probebetrieb (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/09-probebetrieb-mobil.png =300x)

Läuft die neue Firmware **etwa 60 Sekunden stabil**, bestätigt der Observer sie automatisch. Im Tab **„Live-Log“** steht dann **„OTA: Firmware … bestaetigt“** (ggf. auf *Aktualisieren* klicken). Der Probebetrieb-Hinweis verschwindet. Fertig!

![Bestätigung im Live-Log (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/10-live-log-bestaetigt-desktop.png =800x)

![Bestätigung im Live-Log (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/10-live-log-bestaetigt-mobil.png =300x)

> **Tipp:** Trenne den Observer während des Probebetriebs nicht vom Strom und drücke nicht die Reset-Taste.
> Startet er in dieser Minute neu, gilt das Update als fehlgeschlagen und die vorherige Version wird wiederhergestellt (siehe Schritt 7).

---

## 6. Typische Fehlermeldungen

**Kein Passwort eingetragen**: Ein OTA-Passwort ist gesetzt, aber das Feld „OTA-Passwort“ ist leer. Meldung: **„Fehler: OTA-Passwort erforderlich“**.
→ Passwort oben eintragen und erneut hochladen.

![Fehler: OTA-Passwort erforderlich (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/11-fehler-ohne-passwort-desktop.png =800x)

![Fehler: OTA-Passwort erforderlich (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/11-fehler-ohne-passwort-mobil.png =300x)

**Falsches Passwort**: Meldung **„Fehler: Falsches OTA-Passwort“**.
→ Passwort prüfen. Nach mehreren Fehlversuchen musst du kurz warten („Zu viele Fehlversuche, bitte kurz warten“).

![Fehler: Falsches OTA-Passwort (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/12-fehler-falsches-passwort-desktop.png =800x)

![Fehler: Falsches OTA-Passwort (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/12-fehler-falsches-passwort-mobil.png =300x)

**Falsche Datei**: Wenn die Datei gar keine Firmware ist (im Beispiel ein Config-Backup `.json`), erscheint
**„Fehler: Keine ESP32-Firmware (falsche Datei? Bitte die \*.ota-Datei bzw. firmware.bin verwenden, nicht das Merged-Image)“**.
Am Gerät ändert sich nichts.

![Fehler: falsche Datei (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/13-fehler-falsche-datei-desktop.png =800x)

![Fehler: falsche Datei (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/13-fehler-falsche-datei-mobil.png =300x)

**Merged-Image erwischt**: Dateien über 4 MB, wie das 8-MB-Image für den Web-Flasher, lehnt schon der Browser ab. Oben auf der Seite erscheint
**„Datei ist zu gross (8.00 MB). Bitte die \*.ota-Datei bzw. firmware.bin verwenden, nicht das Merged-Image.“**

![Fehler: Merged-Image (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/14-fehler-merged-image-desktop.png =800x)

![Fehler: Merged-Image (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/14-fehler-merged-image-mobil.png =300x)

> Firmware für ein **anderes Board** lehnt der Observer ebenfalls ab („Firmware ist fuer Board '…', dieses Geraet ist '…'“). Das Häkchen **„Board-Pruefung ueberspringen“** ist nur für ältere eigene Builds ohne Board-Kennung gedacht. Im Normalfall lässt du es aus.

---

## 7. Wenn ein Update schiefgeht: automatische Rückkehr (Rollback)

Startet eine neue Firmware nicht sauber, kehrt der Observer **automatisch zur vorherigen Version** zurück. Gründe dafür sind z. B. ein Absturz, kein WLAN innerhalb von 3 Minuten oder ein Neustart während des Probebetriebs. Deine Einstellungen bleiben erhalten.

Im Abschnitt *Firmware-Update* siehst du danach wieder die alte Version und den gelben Hinweis
**„Ein vorheriges Update (…) startete nicht sauber und wurde verworfen.“** In Klammern steht die verworfene Version.

![Rollback-Hinweis (PC)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/15-rollback-hinweis-desktop.png =800x)

![Rollback-Hinweis (Handy)](https://raw.githubusercontent.com/carinthiamesh/observer-firmware/main/docs/ota/img/15-rollback-hinweis-mobil.png =300x)

Was tun? Meist reicht es, das Update **noch einmal** einzuspielen und den Observer in der ersten Minute in Ruhe zu lassen. Klappt es wiederholt nicht, melde dich bitte mit der Version und dem Live-Log bei uns.

---

## 8. Für Fortgeschrittene: Upload aus PlatformIO

Wer die Firmware selbst baut, kann sie direkt aus PlatformIO per WLAN einspielen. Statt eines COM-Ports gibst du die **IP-Adresse** an. Ein gesetztes OTA-Passwort übergibst du über die Umgebungsvariable `OBSERVER_OTA_PASSWORD`:

```bash
# Linux / macOS
OBSERVER_OTA_PASSWORD='dein-passwort' pio run -d firmware -e heltec_v4 -t upload --upload-port 192.168.1.50
```

```powershell
# Windows PowerShell
$env:OBSERVER_OTA_PASSWORD = 'dein-passwort'
pio run -d firmware -e heltec_v4 -t upload --upload-port 192.168.1.50
```

`heltec_v4` ersetzt du durch dein Board (`heltec_v3`, `heltec_wsl3` (Wireless Stick Lite V3), `xiao_esp32s3`). Ohne Passwort lässt du die Variable weg. Ohne Variable und bei gesetztem Passwort fragt das Skript in einem interaktiven Terminal nach dem Passwort.

So sieht eine erfolgreiche Ausgabe aus (gekürzt):

```text
Uploading .pio\build\heltec_v4\firmware.bin
[OTA] Sende firmware.bin (1325488 B) an http://192.168.1.50:80/api/ota/upload ...
[OTA] OK nach 12.2 s: {"status":"ok","message":"Firmware installiert. Observer startet neu..."}
[OTA] Observer startet neu. Das Update wird nach erfolgreichem Start automatisch bestaetigt.
========================= [SUCCESS] Took 78.14 seconds =========================
```

> **Achtung beim seriellen Monitor (Board mit nativem USB, z. B. Heltec V4):** Öffnest du in der ersten Minute nach dem Update den seriellen Monitor, kann das Board neu starten. Dann gilt das Update als fehlgeschlagen (Rollback).
> In dieser Zeit den Monitor nur ohne Reset öffnen: `pio device monitor -d firmware -e heltec_v4 --rts 0 --dtr 0`.

---

## 9. OTA-Passwort vergessen?

Das Passwort lässt sich **per USB** zurücksetzen:

1. Observer per USB-Kabel mit dem PC verbinden.
2. Seriellen Monitor öffnen, z. B. `pio device monitor -d firmware -e <board> --baud 115200 --rts 0 --dtr 0` oder ein anderes Terminalprogramm mit 115200 Baud.
3. Diese Zeile senden (mit Enter abschließen):

   ```text
   CM_CFG_SET {"ota_password":""}
   ```

4. Der Observer antwortet mit `CM_CFG_OK`. Das OTA-Passwort ist jetzt entfernt, und du kannst in der Web-Oberfläche ein neues setzen (Schritt 2).

# RAK WisMesh Tag mit MeshCore: Reparatur, Bootloader und Fehlerbehandlung

Stand **07.11.2026**, erarbeitet an zwei Tags, die im DFU-Modus hingen oder nicht mehr starteten. Beispielstand der Versionen: MeshCore `companion-v1.18.0`, RAK-Bootloader `0.4.4`, MeshCore-Bootloader `0.9.2-OTAFIX2.2`. Alle Versionen ändern sich, maßgeblich sind die [Quellen](#quellen). Hardware: RAK WisMesh Tag (RAK4631, nRF52840), Firmware: MeshCore Companion BLE.

**So lesen:** **[geprüft]** wurde am Gerät so beobachtet. **[Doku]** steht so in der Herstellerdoku und wurde nicht selbst geprüft. **[Annahme]** ist plausibel, aber nicht bewiesen. **[offen]** wurde nicht getestet.

## Das Wichtigste in fünf Schritten

1. **Akku komplett aufladen.** Ein tiefentladenes oder nur halb geladenes Tag startet instabil, fällt von selbst in den DFU-Modus oder meldet sich nicht am USB. Mit dem **Original-Magnetkabel** laden, direkt am PC oder an einem 5-V-Netzteil (0,5 A laut RAK), mehrere Stunden. Das Gerät dabei nicht bewegen und den Magnetstecker sauber und gerade aufsetzen. **[Annahme, bei Fall 2 plausibel]**
2. **In den DFU-Modus gehen:** hinten am Reset-Taster **zweimal schnell** drücken (Abstand etwa eine halbe Sekunde). Am PC erscheint das Laufwerk `RAK4631`. **[geprüft]**
3. **OTAFIX-Bootloader flashen:** die Datei für das Tag aus dem [MeshCore-Flasher](https://flasher.meshcore.io/) auf das Laufwerk kopieren, zum Beispiel
   ```text
   wismesh_tag_bootloader-0.9.2-OTAFIX2.2.uf2
   ```
   Danach das Tag wieder in den DFU-Modus bringen (Schritt 2). **[geprüft]**
4. **Flash komplett löschen, nur bei Startproblemen:** die **boardspezifische Erase-Firmware des MeshCore-Flashers** auf das Laufwerk kopieren. Das Tag landet wieder im DFU-Modus. **[geprüft]**
   ```text
   FLASH_ERASE_nrf52_softdevice_v6.uf2
   ```
5. **Neueste MeshCore-Companion-Firmware flashen** (BLE-Variante für das Tag). Das Gerät startet selbst neu. **[geprüft]**
   ```text
   RAK_WisMesh_Tag_companion_radio_ble-vX.Y.Z-<hash>.uf2
   ```

Danach am Handy das alte Gerät entfernen und neu koppeln ([Bluetooth-Kopplung](#bluetooth-kopplung-reparieren)).

> **Achtung, Datenverlust:** Schritt 3 und 4 überschreiben die App und löschen gespeicherte Daten. Bei einem Erase gehen **MeshCore-Identität, Kontakte und Einstellungen verloren**. Vorher sichern, falls möglich. Bei einem reinen Firmware-Update ohne Problem **keinen** Erase und keinen Bootloader-Wechsel machen. Der MeshCore-Flasher warnt ebenfalls davor.
{.is-danger}

> **Nicht die generische Meshtastic-Erase für MeshCore.** Sie funktioniert nur mit dem Meshtastic-Bootloader und löscht den Bereich ExtraFS laut OTAFIX-README nicht richtig für MeshCore. Nur die Erase-Firmware des MeshCore-Flashers verwenden.
{.is-warning}

Hilft Schritt 1 bis 5 nicht, weiter bei [Wenn nichts hilft](#wenn-nichts-hilft).

## Zwei Fälle aus der Praxis

### Fall 1: das Tag lief nicht mehr

- **Symptom:** Das Tag meldete sich als Laufwerk `RAK4631` (UF2-Bootloader 0.4.3, RAK). **[geprüft]**
- **Reparatur:** MeshCore-UF2 auf das Laufwerk kopiert, danach den Bootloader auf RAK 0.4.4 aktualisiert und MeshCore neu aufgespielt. Läuft seitdem. **[geprüft]**
- **Ursache:** Den ursprünglichen Absturz kennen wir nicht.

### Fall 2: das hartnäckige Tag

- **Symptom:** Das Tag „hatte nicht geladen", rote LED, am PC erst gar kein Gerät, später nur im DFU-Modus. Nach dem Flashen von MeshCore weder USB-Gerät noch Bluetooth, die blaue LED blinkte, und es fiel von selbst wieder in den DFU-Modus. **[geprüft]**
- **Nicht geholfen haben:** RAK-Bootloader 0.4.4 plus MeshCore. Außerdem der Meshtastic-Bootloader (OTAFIX 2.4) mit der generischen Meshtastic-Erase-Datei plus MeshCore. **[geprüft]**
- **Kontrolltest mit Meshtastic** (Firmware 2.7.26 für das Tag): lief stabil, USB und Bluetooth in Ordnung. Damit waren Akku, Funkchip, USB und Magnetkontakt nach dem vollen Aufladen in Ordnung. **[geprüft]**
- **Geholfen hat:** voll laden, dann der **MeshCore-Bootloader** `0.9.2-OTAFIX2.2-BP1.3` aus dem MeshCore-Flasher, dann die **Erase-Firmware des MeshCore-Flashers**, dann MeshCore Companion v1.18.0 BLE. Das Tag läuft seitdem stabil. **[geprüft]**
- **Warum es funktioniert hat, wissen wir nicht sicher.** Wahrscheinlich war ein Rest im Bereich ExtraFS die Ursache, den die generische Erase nicht sauber löschte. Es haben sich aber Akkustand, Bootloader und Erase fast gleichzeitig geändert, wir können sie nicht trennen. **[Annahme]**

## Zustände erkennen

Tag per USB an den PC anstecken (hier Windows) und nachsehen:

| Beobachtung am PC | Bedeutung |
|---|---|
| Laufwerk `RAK4631` mit `INFO_UF2.TXT`, `CURRENT.UF2`, `INDEX.HTM`, USB-ID `239A:0029` | UF2-Bootloader. Firmware lässt sich durch Kopieren aufspielen. **[geprüft]** |
| Nur ein COM-Port, kein Laufwerk, USB-ID `239A:002A` | Serieller **DFU-Modus** (DFU = Device Firmware Update), entsteht nach einem „1200-Baud-Touch". Flashen nur mit `adafruit-nrfutil`. **[geprüft]** |
| COM-Port, kein Laufwerk, USB-ID `239A:8029` | Eine App läuft (MeshCore oder Meshtastic). **[geprüft]** |
| „Unbekanntes USB-Gerät (Fehler beim Anfordern einer Gerätebeschreibung)" | USB-Erkennung schlägt fehl: Kabel, Port, Hub, Magnetkontakt oder schwacher Akku. **[geprüft]** |
| Nichts am PC | Kabel ohne Datenleitung, Gerät stromlos, Kontaktproblem. Siehe [Anschluss und Strom](#anschluss-und-strom-magnetstecker). |

**Bootloader-Version prüfen:** Datei `INFO_UF2.TXT` auf dem Laufwerk öffnen. Beispiele:

| Eintrag | Bedeutung |
|---|---|
| `UF2 Bootloader 0.4.3` | RAK alt (Mai 2023) |
| `0.4.4` | RAK neu (Juni 2026) |
| `0.9.2-OTAFIX2.4` | Meshtastic-OTAFIX |
| `0.9.2-OTAFIX2.2-BP1.3` | MeshCore-Flasher |

## Anschluss und Strom (Magnetstecker)

- Das Tag hat einen **magnetischen 4-Pin-Anschluss**, kein USB-C. **[Doku]**
- Nur das **Original-Magnetkabel** liefert Daten. Ein reines Ladekabel lädt zwar (rote LED), aber der PC erkennt kein Gerät. **[Annahme, passt zu den Fehlern]**
- Stecker sauber halten und **gerade und fest** aufsetzen. Wackelt er, bricht die Datenverbindung ab.
- Bei Fehlern **nicht über einen USB-Hub** flashen, sondern direkt am Rechner.
- Laden mit 5 V und 0,5 A, laut RAK empfohlen. Das Tag lädt auch im ausgeschalteten Zustand. **[Doku]**

## Tiefentladung und Akku

Ein leerer oder schwacher Akku ist der erste Verdacht, bevor man den Bootloader anfasst. **[Annahme]**

- **Warum:** Beim Start zieht der Funkteil Strom. Ist der Akku tiefentladen oder schwach, bricht die Spannung ein, der Chip startet neu und landet im Bootloader. **[Annahme]**
- **Das Tag in Fall 2 „hatte nicht geladen"** und zeigte erst nach dem vollen Aufladen ein stabiles Verhalten (Meshtastic-Kontrolltest). Ob die Entladung die Ursache war, ist nicht bewiesen, weil sich mehrere Dinge zugleich änderten. **[geprüft: Verlauf, Annahme: Ursache]**
- **Nach jedem Abbruch erst wieder voll laden**, bevor man weiter flasht.
- **Nicht bei schwachem Akku updaten.** Ein Stromverlust beim Schreiben kann die App-Firmware ungültig machen.
- **Tags vor dem Flashen oder Ausliefern vollständig laden.**
- **Akkuanzeige:** Die Prozent werden aus der gemessenen Spannung über eine feste Kurve gerechnet, das Tag hat keinen Fuel-Gauge-Chip. Eine Kalibrierung gibt es nicht. Ein Tag blieb bei 93 % stehen, bei 4,11 V, was rund 90 bis 93 % entspricht. Ob der Lader früher aufhört oder das Tag etwa 2 % zu niedrig misst, lässt sich mit einem Multimeter am Akku trennen. **[Annahme, offen]**

## Taster und LEDs

Laut RAK **[Doku]**:

| Taste oder LED | Funktion |
|---|---|
| Vorderer Taster | Meshtastic-Funktionen: einmal Benachrichtigung schließen, doppelt Position senden, dreifach GPS an/aus, **lang: Gerät ausschalten** |
| Hinterer Taster (Reset) | **Einmal: Reset. Zweimal schnell: DFU-Modus.** Kann nicht zum Ausschalten benutzt werden |
| Rote LED | Lädt, leuchtet, sobald das USB-Kabel steckt |
| Grüne LED | Dauerhaft: an. **Atmend: BLE-DFU-Modus.** Blinkend: MCU-Aktivität |
| Blaue LED | Nachricht empfangen (Meshtastic) |

Beobachtet **[geprüft]**:

- Nach dem Bootloader-Update ohne App blinken **rot, grün und blau**. Das Tag wartet auf Firmware.
- Mit laufender MeshCore-BLE-Firmware blinkt **blau**, vermutlich heißt das „Bluetooth sichtbar". **[Annahme]**
- Bei Fall 2 blinkte blau, obwohl kein MeshCore-Bluetooth gesendet wurde. **Blau blinken beweist also nicht, dass Bluetooth funktioniert.**

Einschalten ist in der RAK-Doku nicht beschrieben, ein langer Druck vorn ist naheliegend. **[offen]**

### Tastendrücke in der MeshCore-Firmware

Die Tabelle oben gilt für **Meshtastic** (RAK-Doku). Mit der MeshCore-Companion-Firmware passiert bei den Tastendrücken etwas anderes. Das Folgende steht im Quellcode von `companion-v1.18.0` (Datei `ui-orig/UITask.cpp`, die das Tag-Build einbindet, siehe [platformio.ini](https://github.com/meshcore-dev/MeshCore/blob/companion-v1.18.0/variants/rak_wismesh_tag/platformio.ini#L92)). **[Quellcode gelesen, nicht am Gerät geprüft, außer wo vermerkt]**

Es gilt für den **Benutzertaster** (Pin 9 im Quellcode). Zwischen zwei Drücken dürfen höchstens **280 Millisekunden** liegen, sonst zählt es als einzelner Druck ([MomentaryButton.cpp](https://github.com/meshcore-dev/MeshCore/blob/companion-v1.18.0/src/helpers/ui/MomentaryButton.cpp#L3)).

| Druck | Wirkung | Quelle |
|---|---|---|
| **Einmal kurz** | Weckt das Display und aktualisiert es. Das Tag hat kein Display, es ist also nichts zu sehen. | [`handleButtonShortPress`](https://github.com/meshcore-dev/MeshCore/blob/companion-v1.18.0/examples/companion_radio/ui-orig/UITask.cpp#L532) |
| **Zweimal** | Sendet einen **Advert** und piept zur Bestätigung. | [`handleButtonDoublePress`](https://github.com/meshcore-dev/MeshCore/blob/companion-v1.18.0/examples/companion_radio/ui-orig/UITask.cpp#L551) |
| **Dreimal** | Schaltet den **Buzzer** an oder aus. Der Wert wird gespeichert. Beim Einschalten piept das Tag einmal. **[vom Nutzer berichtet: funktioniert]** | [`handleButtonTriplePress`](https://github.com/meshcore-dev/MeshCore/blob/companion-v1.18.0/examples/companion_radio/ui-orig/UITask.cpp#L567) |
| **Viermal** | Schaltet **GPS** an oder aus und piept zur Bestätigung. | [`handleButtonQuadruplePress`](https://github.com/meshcore-dev/MeshCore/blob/companion-v1.18.0/examples/companion_radio/ui-orig/UITask.cpp#L603) |
| **Lang** | In den **ersten 8 Sekunden nach dem Start**: öffnet die Rettungskonsole (CLI/Rescue). Danach: **schaltet das Tag aus.** | [`handleButtonLongPress`](https://github.com/meshcore-dev/MeshCore/blob/companion-v1.18.0/examples/companion_radio/ui-orig/UITask.cpp#L626) |

- **Wie lange „lang" ist,** habe ich im Quellcode nicht ermittelt. **[offen]**
- **Der zweite Taster** (Pin 12 im Quellcode) ist nicht untersucht. Nach RAK-Doku ist der hintere der Reset-Taster. **[offen]**
- **Dreimal** hat im Quellcode zwei Zweige. Für das Tag gilt der Zweig „Buzzer an/aus", weil für das Board kein Vibrationsmotor (`HAS_DRV2605`) eingetragen ist. Bei Geräten mit Vibrationsmotor wechselt der Dreifachdruck stattdessen durch vier Alarmmodi.
- **Aus Versehen gedrückt:** Viermal drücken schaltet GPS um, und langes Drücken nach dem Start schaltet das Tag aus. Ob das in der Tasche vorkommt, ist nicht beobachtet. **[offen]**

### Ton abstellen (Buzzer)

Das Tag piept von selbst, der Ton kommt vom Gerät und nicht vom Handy.

1. **Den Benutzertaster dreimal kurz drücken.** Das schaltet den Buzzer aus. **[vom Nutzer berichtet: funktioniert, Firmware v1.18.0, Stand 07.11.2026]**
2. Der Wert wird gespeichert und bleibt nach einem Neustart erhalten. **[Quellcode gelesen, nicht am Gerät geprüft]**
3. Der gleiche Dreifach-Druck schaltet den Ton wieder ein. Dann piept das Tag zur Bestätigung einmal. Beim Ausschalten gibt es keine Bestätigung, das Tag hat kein Display. **[Quellcode gelesen, nicht am Gerät geprüft]**

**Von der App aus geht es nach dem Quellcode nicht.** Im Companion von v1.18.0 gibt es keinen Befehl dafür. **[Quellcode gelesen, nicht am Gerät geprüft]**

> **Nicht mit Meshtastic verwechseln.** Bei Meshtastic mutet vier- oder einmaliges Drücken (die Quellen widersprechen sich). Bei MeshCore löst **vierfaches Drücken GPS an/aus** aus, doppeltes sendet einen Advert, langes schaltet aus. Der hintere Taster ist der Reset-Taster und schaltet nichts stumm.
{.is-warning}

Welcher der beiden Taster der Benutzertaster ist, nennt der Quellcode nicht. Nach der RAK-Doku ist es der **vordere**. **[Annahme, offen]**

## Bootloader und OTAFIX

> **Was der OTAFIX-Bootloader bringt, wissen wir noch nicht.** Er wird als Verbesserung beschrieben (OTA-Delta-Updates für MeshCore, bessere Wiederholungslogik bei abgebrochenen Updates). Bei einem Tag (Fall 2) lief danach alles stabil. **Das beweist nicht, dass er die Abstürze behebt.** Wir spielen ihn auf Tags ein und beobachten, ob die Ausfälle seltener werden. Erst dann sagen wir „behoben".
{.is-info}

| Quelle | Datei | Bemerkung |
|---|---|---|
| **MeshCore-Flasher** (empfohlen) | `wismesh_tag_bootloader-0.9.2-OTAFIX2.2.uf2` von `flasher.meshcore.io/firmware/` | Bei Tag 2 erfolgreich, meldet sich als `0.9.2-OTAFIX2.2-BP1.3`. **[geprüft]** |
| OTAFIX-Projekt (mikecarper) | `update-wismesh_tag_bootloader-0.9.2-OTAFIX2.4_nosd.uf2`, Release `0.9.2-OTAFIX2.4` | Neuere OTAFIX-Version mit OTA-Delta-Updates für MeshCore. Es gibt noch neuere Versionen (2.4.12). **[Doku]** |
| Meshtastic-Projekt | eigene Variante | Mit Meshtastic-Erase. Bei Tag 2 allein nicht ausreichend. **[geprüft]** |
| RAK | `update-wiscore_rak4631_board_bootloader-0.4.4_nosd.uf2`, Ordner `bootloader/RAK4630/Latest` im Repo `RAKWireless/WisBlock` | Offizieller RAK-Bootloader mit „BLE OTA resiliency". Bei Tag 1 eingesetzt. **[geprüft]** |

**Einspielen:** Update-Dateien (Familien-ID `0xD663823C`) werden per Kopieren auf das Laufwerk eingespielt. Das Tag startet danach neu und meldet sich oft **nicht** am PC. Dann den DFU-Modus neu auslösen (hinterer Taster zweimal schnell) oder das Magnetkabel neu aufsetzen. **[geprüft]**

**Weitere Wege:** serielles DFU mit `adafruit-nrfutil`, BLE-DFU mit nRF Connect und als letzter Ausweg SWD (J-Link oder RAKDAP1). **[Doku, nur seriell geprüft]**

**Serielles DFU (so haben wir es bei Tag 1 gemacht):**

1. Tag im seriellen DFU-Modus (`239A:002A`, COM-Port, kein Laufwerk).
2. Werkzeug installieren, am besten in einer venv:
   ```bash
   pip install adafruit-nrfutil
   ```
3. Flashen (COM-Port anpassen):
   ```bash
   adafruit-nrfutil --verbose dfu serial --package wiscore_rak4631_board_bootloader-0.4.4_s140_6.1.1.zip --port COM13 -b 115200 --singlebank
   ```
   Ist das Tag noch nicht im DFU-Modus, `--touch 1200` anhängen. Die Ausgabe endet mit „Device programmed.", Dauer etwa 21 Sekunden.
4. Danach meldete sich das Tag zunächst nicht am PC, die LEDs blinkten rot, grün und blau. Erst nach **Kabel abziehen und wieder einstecken** erschien das Laufwerk `RAK4631` mit `UF2 Bootloader 0.4.4`.
5. MeshCore-UF2 wieder aufspielen.

## Erase (Flash löschen)

> **Warnung: Die MeshCore-Identität geht verloren.** Ein Erase löscht Identität, Kontakte und Einstellungen. Nur bei Startproblemen, nie bei einem reinen Update.
{.is-danger}

- **MeshCore:** `FLASH_ERASE_nrf52_softdevice_v6.uf2` von `flasher.meshcore.io/firmware/` (im Flasher der Knopf „Erase Flash"). Es ist eine normale nRF52-App, die den Flash formatiert und das Gerät danach im UF2-Modus belässt. **[geprüft]**
- **Meshtastic:** `meshtastic_factory_erase.uf2` **nicht für MeshCore verwenden** (siehe Warnung oben).

## Firmware aufspielen

- **Quelle:** GitHub `meshcore-dev/MeshCore`, Release `companion-vX.Y.Z`.
- **Datei:** `RAK_WisMesh_Tag_companion_radio_ble-vX.Y.Z-<hash>.uf2` für Bluetooth. Die Variante `_usb_` ist für reinen Kabelbetrieb, das schließen wir aus dem Dateinamen.
- **Beispiel Stand 07.11.2026:** `companion-v1.18.0`, Datei `RAK_WisMesh_Tag_companion_radio_ble-v1.18.0-81dbae5.uf2` (768.000 Bytes). **[geprüft]**
- UF2-Datei auf das Laufwerk `RAK4631` kopieren, nicht umbenennen. Das Laufwerk verschwindet nach wenigen Sekunden, das Tag startet neu und meldet sich als COM-Port mit `239A:8029`.
- **Dateiprüfung:** Eine gültige Firmware-UF2 beginnt mit den Bytes `55 46 32 0A` und hat die Familien-ID `0xADA52840`.

## Bluetooth-Kopplung reparieren

**Symptom:** Das Tag blinkt blau, die App zeigt es an, aber die Verbindung klappt nicht. Ursache vermutlich: Das Handy hat noch die alten Kopplungsschlüssel, das Tag nach Erase oder Neuflashen nicht mehr. **[Annahme]**

**iPhone** **[geprüft]**:

1. Einstellungen, Bluetooth: Eintrag `MeshCore-…` suchen, auf ⓘ tippen, „Dieses Gerät ignorieren". Der Eintrag erscheint nur, wenn das Tag in Reichweite sendet.
2. In der MeshCore-App den gespeicherten Eintrag löschen.
3. Bluetooth aus und an, App komplett beenden und neu öffnen.
4. Neu suchen und koppeln. Standard-PIN bei MeshCore-Companion: `123456` (Standardwert, vom Admin änderbar).
5. Letzter Ausweg: Einstellungen, Allgemein, Übertragen/Zurücksetzen, Zurücksetzen, Netzwerkeinstellungen. **Das löscht auch gespeicherte WLAN-Passwörter.**

Hat das Tag nach dem Erase keinen eigenen Namen, ähnelt der Bluetooth-Name anderen MeshCore-Geräten in der Nähe. Am PC lässt sich mit einem BLE-Scan (zum Beispiel Python `bleak`) prüfen, ob das Tag den MeshCore-Dienst `6e400001-b5a3-f393-e0a9-e50e24dcca9e` sendet. **[geprüft]**

**Android:** In den Bluetooth-Einstellungen das Gerät „vergessen" und in der App neu verbinden. **[offen, nicht geprüft]**

## Mögliche Ursachen für „Tag hängt im DFU-Modus"

Alles **[Annahme]**:

1. Doppelter Reset-Tap oder Taster beim Booten gedrückt (Tasche, Schlüsselbund).
2. **Akku tiefentladen oder schwach** (siehe [Tiefentladung und Akku](#tiefentladung-und-akku)).
3. App-Firmware ungültig: Stromverlust beim Schreiben, abgebrochenes OTA-Update.
4. Reste im Flash (ExtraFS) aus einer früheren Firmware, die ein sauberes Starten verhindern.
5. Alter Bootloader ohne die BLE-OTA-Wiederholungslogik (RAK 0.4.3 aus dem Jahr 2023).
6. Hardwaredefekt, nur wenn nach vollem Aufladen auch Meshtastic nicht stabil läuft.

## Wenn nichts hilft

1. **Kontrolltest mit Meshtastic:** `firmware-rak_wismeshtag-<version>.uf2` aus dem Paket `firmware-nrf52840-<version>.zip` vom `meshtastic/firmware`-Release. Läuft Meshtastic stabil, sind Hardware und Akku in Ordnung, dann liegt es an Flash-Resten oder am Bootloader. **Nicht** die Datei `rak_wismeshtap` nehmen, das ist ein anderes Gerät. **[geprüft]**
2. Läuft auch Meshtastic nicht stabil und fällt das Tag von selbst in den DFU-Modus, nachdem es voll geladen war, ist es wahrscheinlich ein Hardwareproblem (Akku, Ladeschaltung, Kontakt). Dann Garantie oder Reparatur. **[Annahme]**
3. Beim Zurückschicken **ehrlich angeben, dass der Bootloader getauscht wurde.** Der RAK-Bootloader lässt sich per UF2 wieder einspielen.
4. Letzte Eskalation: SWD mit J-Link oder RAKDAP1. `nrfjprog --recover` löscht auch die MeshCore-Identität.

## Entscheidungsbaum

1. Tag reagiert nicht: **voll laden**, mit dem Original-Kabel, direkt am PC.
2. Hinten **zweimal schnell** drücken. Erscheint `RAK4631` als Laufwerk, weiter bei 3. Sonst Kabel, Port und Magnetkontakt prüfen, Tag stromlos machen, erneut versuchen.
3. Bootloader-Version in `INFO_UF2.TXT` lesen. Ist sie alt (0.4.3) oder nicht der MeshCore- oder OTAFIX-Bootloader: Bootloader flashen ([Bootloader und OTAFIX](#bootloader-und-otafix)), DFU neu auslösen.
4. Kein Start nach dem MeshCore-Flash: **MeshCore-Erase-Firmware** ([Erase](#erase-flash-löschen)), dann MeshCore neu flashen. Die Identität geht verloren.
5. Läuft, aber kein Bluetooth in der App: Kopplung entfernen und neu koppeln ([Bluetooth-Kopplung](#bluetooth-kopplung-reparieren)).
6. Läuft weiter nicht: **Meshtastic-Kontrolltest** ([Wenn nichts hilft](#wenn-nichts-hilft)).
7. Nach der Reparatur: Bootloader-Version notieren und das Gerät beobachten.

## Vorbeugung

Das sind Empfehlungen, die wir für sinnvoll halten, **keine bewiesenen Ursachen** **[Annahme]**:

- Tags **vollständig laden**, bevor man sie flasht oder ausliefert, und den Akku nicht tiefentladen.
- Beim Flashen nur das **Original-Magnetkabel**, direkt am Rechner, ohne Hub.
- Auf Tags den **OTAFIX-Bootloader** aus dem MeshCore-Flasher einsetzen und beobachten, ob die Ausfälle seltener werden. Erst dann sagen wir „behoben".
- Taster nicht doppelt drücken (Tasche, Schlüsselbund). Updates nicht bei schwachem Akku und bei Bluetooth-Updates das Gerät nicht bewegen und das Handy nicht sperren.
- Pro ausgefallenem Tag kurz notieren: Akkustand, vorheriges Update, Taster-Nutzung, Bootloader-Version, ob es wieder auftritt. So lässt sich die Ursache später eingrenzen.

> **Noch offen**
>
> - Ablauf der Kopplung auf Android
> - Einschalten des Tags (die RAK-Doku beschreibt es nicht)
> - Ton abstellen: welcher Taster genau, und ob der Wert nach einem Neustart bleibt
> - Bootloader-Update per Bluetooth mit nRF Connect
> - Akkuanzeige: ob der Lader früher aufhört oder die Messung abweicht
> - Ob der OTAFIX-Bootloader die Ausfälle im Feld verringert
{.is-warning}

## Quellen

Versionen und Dateinamen oben sind der Stand vom 07.11.2026. Maßgeblich sind diese Seiten:

- MeshCore Releases: <https://github.com/meshcore-dev/MeshCore/releases>
- MeshCore Web-Flasher (Bootloader und Erase-Firmware für das Tag): <https://flasher.meshcore.io/>
- OTAFIX-Bootloader (mikecarper): <https://github.com/mikecarper/Adafruit_nRF52_Bootloader_OTAFIX>
- Meshtastic-Bootloader: <https://github.com/meshtastic/nRF52_Bootloader/releases>
- RAK Bootloader (Latest): <https://github.com/RAKWireless/WisBlock/tree/master/bootloader/RAK4630/Latest>
- RAK WisMesh Tag Quick Start (Taster, LEDs, Anschluss): <https://docs.rakwireless.com/product-categories/meshtastic/wismesh-tag/quickstart>
- Meshtastic Firmware: <https://github.com/meshtastic/firmware/releases>
- adafruit-nrfutil: <https://github.com/adafruit/Adafruit_nRF52_nrfutil>

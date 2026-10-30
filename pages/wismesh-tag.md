# RAK WisMesh Tag mit MeshCore: Firmware, Bootloader und Fehlerbehandlung

Beispielstand vom **25.10.2026**: MeshCore `companion-v1.18.0`, RAK-Bootloader `0.4.4`. Beide Versionen ändern sich. Aktuelle Stände stehen unter [Quellen](#h-8-quellen). Geschrieben nach einem Tag, das plötzlich im DFU-Modus hing. Hardware: RAK WisMesh Tag (RAK4631, nRF52840), Firmware: MeshCore Companion BLE.

## 1. Mein Tag reagiert nicht, was tun?

- Ein Tag, das „tot" wirkt und sich am PC als USB-Laufwerk `RAK4631` meldet, ist meist **nicht kaputt**. Es steckt im **Bootloader**. Das ist das kleine Startprogramm, das die eigentliche Firmware lädt. Die Firmware fehlt oder ist ungültig.
- **Reparatur:** die aktuelle MeshCore-Datei „Companion BLE" (Endung `.uf2`) auf das Laufwerk kopieren. **UF2** ist ein Dateiformat, das man wie auf einen USB-Stick kopiert. Das Tag startet danach von selbst neu.
- **Danach** kann die Bluetooth-Kopplung am Handy unbrauchbar sein. Das alte Gerät am Handy entfernen und neu koppeln ([Abschnitt 5](#h-5-bluetooth-kopplung-reparieren)).
- **Vorbeugung:** den Bootloader von 0.4.3 auf 0.4.4 aktualisieren ([Abschnitt 4](#h-4-bootloader-aktualisieren-nur-für-fortgeschrittene)). Der Hersteller beschreibt 0.4.4 als verbessert („BLE OTA resiliency"): Nach einem fehlgeschlagenen Update über Bluetooth bleibt das Gerät im Bluetooth-Update-Modus und fällt nicht in den USB-Modus. Ob das die Ausfälle im Feld verhindert, wissen wir nicht. Wir beobachten es.

Die Ursache des ursprünglichen Absturzes wurde nicht ermittelt. Vermutlich war es einer dieser Fälle:

1. Reset-Taster doppelt angetippt oder beim Booten gedrückt (Tasche, Schlüsselbund).
2. Stromverlust beim Schreiben der Firmware: Akku fast leer, USB-Wackler, abgebrochenes Update.
3. Die Firmware hat selbst in den Update-Modus geschaltet (Befehl aus der App oder per Kabel).
4. Alter Bootloader 0.4.3 (Mai 2023) ohne die Wiederholungslogik für Bluetooth-Updates.

Die Hardware ist eher unwahrscheinlich: Das Gerät lief sofort wieder, sobald Firmware drauf war.

## 2. Zustände erkennen

Tag per USB an den PC (hier Windows) anstecken und nachsehen:

| Beobachtung am PC | Bedeutung |
|---|---|
| Laufwerk `RAK4631` mit `INFO_UF2.TXT`, `CURRENT.UF2`, `INDEX.HTM`, USB-ID `239A:0029` | UF2-Bootloader. Firmware lässt sich durch Kopieren aufspielen. |
| Nur ein COM-Port, kein Laufwerk, USB-ID `239A:002A` | Serieller **DFU-Modus** (DFU = Device Firmware Update). Entsteht nach einem „1200-Baud-Touch". Flashen nur mit `adafruit-nrfutil`. |
| COM-Port, kein Laufwerk, USB-ID `239A:8029` | MeshCore läuft normal. |
| „Unbekanntes USB-Gerät (Fehler beim Anfordern einer Gerätebeschreibung)" | USB-Erkennung schlägt fehl. Kabel, Port oder Hub wechseln, Gerät stromlos machen. |
| Nichts am PC, LED blinkt | Siehe LEDs unten. |

**Bootloader-Version prüfen:** Datei `INFO_UF2.TXT` auf dem Laufwerk öffnen.

- Alt: `UF2 Bootloader 0.4.3`, Date `May 20 2023`
- Neu: `UF2 Bootloader 0.4.4`, Date `Jun 17 2026`
- SoftDevice (Bluetooth-Unterbau) in beiden Fällen: `S140 6.1.1`

**LEDs:**

- Nach dem Bootloader-Update ohne MeshCore blinken **rot, grün und blau**. Der Bootloader läuft, es ist keine Firmware geladen. Das Gerät wartet im Update-Modus.
- Mit MeshCore-Companion blinkt **blau**. Vermutlich heißt das „Bluetooth sichtbar, wartet auf Verbindung".

## 3. Firmware aufspielen

**So kommt das Tag in den Bootloader:**

- **Doppel-Tap auf Reset** (zwei kurze Drücke). Der Reset-Taster sitzt auf der **Rückseite** des Tags, der andere Taster auf der Vorderseite. Das Laufwerk `RAK4631` erscheint. So beschreibt es RAK.
- **Per Software:** serielle Verbindung mit 1200 Baud öffnen und wieder schließen. Das Tag springt in den seriellen DFU-Modus (kein Laufwerk, `239A:002A`). Weiter mit `adafruit-nrfutil`, siehe [Abschnitt 4, Weg B](#h-4-bootloader-aktualisieren-nur-für-fortgeschrittene).

**Schritte:**

1. Tag per USB anschließen und in den Bootloader bringen. Das Laufwerk `RAK4631` erscheint.
2. Optional ein Backup: `CURRENT.UF2` vom Laufwerk an einen sicheren Ort kopieren.
3. Aktuelle Datei laden: GitHub `meshcore-dev/MeshCore`, Release `companion-vX.Y.Z`. Dateiname:
   ```text
   RAK_WisMesh_Tag_companion_radio_ble-vX.Y.Z-<hash>.uf2
   ```
   Beispiel Stand 25.10.2026: `companion-v1.18.0`, Datei `RAK_WisMesh_Tag_companion_radio_ble-v1.18.0-81dbae5.uf2` (768.000 Bytes).
4. Die UF2-Datei auf das Laufwerk `RAK4631` kopieren. Nicht umbenennen.
5. Das Laufwerk verschwindet nach wenigen Sekunden, das Tag startet neu und meldet sich als COM-Port mit `239A:8029`.

Für den Betrieb mit Bluetooth die Variante `companion_radio_ble` nehmen. `companion_radio_usb` ist vermutlich für reinen Kabelbetrieb, das schließen wir aus dem Dateinamen.

Dateiprüfung: Eine gültige Firmware-UF2 beginnt mit den Bytes `55 46 32 0A` und hat die Familien-ID `0xADA52840` (nRF52840).

## 4. Bootloader aktualisieren (nur für Fortgeschrittene)

> **Warnung: Datenverlust möglich.** Das Update überschreibt die App und kann gespeicherte Daten löschen: Kopplung, MeshCore-Identität, Kontakte. **Vorher sichern.** Danach muss MeshCore neu aufgespielt werden.
{.is-danger}

> **Backup vorher.** Nur updaten, wenn der Akku nicht schwach ist und die USB-Verbindung stabil ist.
{.is-warning}

Quelle (RAK): `github.com/RAKWireless/WisBlock`, Ordner `bootloader/RAK4630/Latest`. Dort liegen:

- `update-wiscore_rak4631_board_bootloader-0.4.4_nosd.uf2`: Selbstupdate per Laufwerk. Laut RAK-README der einfachste Weg.
- `wiscore_rak4631_board_bootloader-0.4.4_s140_6.1.1.zip`: Paket für `adafruit-nrfutil` oder Bluetooth.
- `...hex`: nur für SWD (Programmiergerät wie J-Link oder RAKDAP1).

**Weg B: serielles DFU (so haben wir es gemacht)**

1. Tag im seriellen DFU-Modus (`239A:002A`, COM-Port, kein Laufwerk).
2. Werkzeug installieren, am besten in einer venv:
   ```bash
   pip install adafruit-nrfutil
   ```
3. Flashen (COM-Port anpassen):
   ```bash
   adafruit-nrfutil --verbose dfu serial --package wiscore_rak4631_board_bootloader-0.4.4_s140_6.1.1.zip --port COM13 -b 115200 --singlebank
   ```
   Wenn das Tag noch nicht im DFU-Modus ist, `--touch 1200` anhängen.
4. Die Ausgabe endet mit „Device programmed." Dauer etwa 21 Sekunden.
5. **Danach meldete sich das Tag zunächst nicht am PC.** Die LEDs blinkten rot, grün und blau. Erst nach **USB-Kabel abziehen und wieder einstecken** erschien das Laufwerk `RAK4631` mit `UF2 Bootloader 0.4.4`.
6. MeshCore-UF2 wieder aufspielen ([Abschnitt 3](#h-3-firmware-aufspielen)).

**Weitere Wege (bei uns nicht getestet):** Selbstupdate per UF2-Laufwerk, Update per Bluetooth mit der App nRF Connect, und als letzter Ausweg SWD, wenn das Tag gar nicht mehr am USB erscheint. Siehe den gelben Block am Ende.

## 5. Bluetooth-Kopplung reparieren

Symptom: Das Tag blinkt blau, die App zeigt es an, aber die Verbindung klappt nicht. Wahrscheinlich hat das Handy noch die alten Kopplungsschlüssel und das Tag nach dem Reset nicht mehr.

**iPhone** (bei uns hat es danach wieder funktioniert):

1. Einstellungen, Bluetooth: Eintrag `MeshCore-…` suchen, auf ⓘ tippen, „Dieses Gerät ignorieren". Der Eintrag erscheint nur, wenn das Tag in Reichweite sendet.
2. In der MeshCore-App den gespeicherten Eintrag löschen.
3. Bluetooth aus und wieder an, App komplett beenden und neu öffnen.
4. Neu suchen und koppeln. Standard-PIN bei MeshCore-Companion: `123456` (Standardwert, vom Admin änderbar).
5. Letzter Ausweg: Einstellungen, Allgemein, Übertragen/Zurücksetzen, Zurücksetzen, Netzwerkeinstellungen. **Das löscht auch gespeicherte WLAN-Passwörter.**

**Android:** wahrscheinlich entsprechend: in den Bluetooth-Einstellungen das Gerät „entkoppeln" bzw. „vergessen" und in der App neu verbinden. Der genaue Ablauf ist nicht geprüft.

## 6. Fehlersuche: Entscheidungsbaum

1. Tag reagiert nicht, kein Bluetooth: am PC anstecken, Zustand nach [Abschnitt 2](#h-2-zustände-erkennen) bestimmen.
2. Laufwerk `RAK4631` da: Firmware kopieren ([Abschnitt 3](#h-3-firmware-aufspielen)). Fertig.
3. Kein Laufwerk, nur COM-Port `002A`: seriell flashen ([Abschnitt 4, Weg B](#h-4-bootloader-aktualisieren-nur-für-fortgeschrittene)) oder Doppel-Tap versuchen.
4. Nichts erscheint: anderes Kabel, anderer Port ohne Hub, Tag stromlos machen (Kabel ab, Akku bzw. Taster-Reset), dann Doppel-Tap.
5. Tag läuft, App verbindet nicht: [Abschnitt 5](#h-5-bluetooth-kopplung-reparieren).
6. Nichts hilft: Update per Bluetooth (nRF Connect) oder SWD. Beides ist bei uns nicht getestet.
7. Nach der Reparatur: Bootloader-Version prüfen, bei 0.4.3 auf 0.4.4 aktualisieren.

## 7. Vorbeugung

Das sind Empfehlungen, die wir für sinnvoll halten, nicht bewiesene Ursachen:

- Den Taster nicht doppelt drücken (Tasche, Schlüsselbund).
- Den Akku nicht tiefentladen.
- Updates nicht bei schwachem Akku oder instabiler Verbindung machen.
- Bei Updates über Bluetooth das Gerät nicht bewegen und das Handy nicht sperren.
- Bootloader 0.4.4 breit einspielen und beobachten, ob die Ausfälle seltener werden. Erst dann sagen wir „behoben".
- Pro ausgefallenem Tag kurz notieren: Akkustand, vorheriges Update, Taster-Nutzung, Bootloader-Version. So lässt sich die Ursache später eingrenzen.

> **Noch zu ergänzen**
>
> - Bedienung der Taster im Detail (wie erreicht man den Reset-Taster auf der Rückseite, was macht der Taster vorne)
> - Tastenkombinationen für Bootloader, Werksreset und Ausschalten
> - Bedeutung weiterer LED-Muster
> - Ablauf auf Android (Kopplung)
> - Bootloader-Update per Bluetooth mit nRF Connect
> - Selbstupdate des Bootloaders per UF2-Laufwerk
{.is-warning}

## 8. Quellen

Versionen und Dateinamen oben sind ein Beispielstand vom 25.10.2026. Maßgeblich sind diese Seiten:

- MeshCore Releases: <https://github.com/meshcore-dev/MeshCore/releases>
- RAK Bootloader (Latest): <https://github.com/RAKWireless/WisBlock/tree/master/bootloader/RAK4630/Latest>
- RAK Bootloader-README: <https://github.com/RAKWireless/WisBlock/blob/master/bootloader/RAK4630/README.md>
- adafruit-nrfutil: <https://github.com/adafruit/Adafruit_nRF52_nrfutil>

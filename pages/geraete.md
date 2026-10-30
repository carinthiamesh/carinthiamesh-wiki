# Geräte

> **Preise, Bezugsquellen und bekannte Fehler stehen auf der [Geräteliste 2026](/geraeteliste).** Diese Seite hier erklärt die Auswahl, die Liste dort ist die Tabelle zum Mitpflegen.
{.is-success}

> Die Hardware ist bei MeshCore, Meshtastic und MeshCom weitgehend dieselbe. Die Firmware entscheidet, in welchem Netz das Gerät landet, und lässt sich jederzeit wechseln. Du musst dich also nicht vorher für ein Netz entscheiden.
{.is-info}

**Immer die 868-MHz-Variante kaufen.** 915 MHz ist die US-Version und in Österreich nicht zulässig. Das steht in Shops oft klein im Variantenwähler.

## Zum Ausprobieren

Billig, offen, ohne Gehäuse. Ein Fehlkauf kostet nichts.

### Heltec LoRa32 V3
- ca. 20 €
- ESP32, USB-C, OLED-Display
- Kein Akku, kein Gehäuse
- Am Netzteil auch als fester Knoten brauchbar
- **Nicht für Solarbetrieb** – der ESP32 ist zu durstig

## Ohne Basteln loslegen

### Seeed Wio Tracker L1 Pro
- ca. 40–65 €
- Als Variante **mit MeshCore ab Werk** bestellbar
- Auspacken, koppeln, Kanal wählen

### RAK WisMesh Tag
- ca. 48 € in EU-Shops (EU868), in den USA rund 29 $
- Kreditkartenformat, nRF52840 + SX1262 (RAK4631-Modul), GPS, Lagesensor
- **IP66** — das einzige Taschengerät hier, das Regen ab Werk aushält
- 1000-mAh-Akku, 2–3 Tage mit aktivem GPS
- Antennen sind eingebaut, kein Stecker, nichts anzuschrauben
- Kein Display: alles läuft über die App
- Kommt mit Meshtastic, wird auf MeshCore umgeflasht → [Firmware flashen](/flashen)
- Hängt das Tag im Bootloader oder lässt sich nicht koppeln → [Tag reparieren](/wismesh-tag)

> **Geladen wird über ein Magnetkabel, das beiliegt — kein USB-C.** Ist es weg, lädt das Gerät nicht mehr, bis Ersatz da ist. Wer viel unterwegs ist, legt sich ein zweites hin.
{.is-warning}

### SenseCAP T1000-E
- ca. 40–65 €
- Kreditkartenformat, Akku, GPS
- Wird auf MeshCore umgeflasht → [Firmware flashen](/flashen)

## Für feste Standorte / Repeater

Hier zählt Stromverbrauch. nRF52-basierte Boards laufen solar, ESP32 in der Regel nicht.

### SenseCAP Solar Node P1 / P1-Pro — die Empfehlung
- ca. 65–90 €, nRF52840 + SX1262
- 5-W-Panel, Platz für vier 18650, Mastmontage, Outdoor-Gehäuse ab Werk
- **Der verbreitetste Repeater im CarinthiaMesh**: Dobratsch, KFHQ, Göriacher Alm, Pöckau und Koralpe laufen damit
- Zum Ladeverhalten unter null Grad siehe [Repeater](/repeater#darf-man-einen-akku-unter-null-grad-laden)

### RAK WisMesh Repeater Mini
- ca. 90–100 €, nRF52840 (RAK4631)
- 3200-mAh-Akku, 1,9-W-Panel, IP67, Blade-Antenne liegt bei
- Kleineres Panel als der P1 — für Standorte mit wenig Wintersonne knapp

### Heltec Mesh Node T114
- ca. 20 €, nRF52840 + SX1262, GPS und TFT als Zubehör
- 11 µA im Tiefschlaf, Anschlüsse für USB, Akku und Panel — die günstige Basis für einen Selbstbau-Repeater
- Im CarinthiaMesh an einem Standort im Einsatz (Knappenberg)

> **Antennen:** Diese Geräte nutzen **RP-SMA**, nicht SMA. Die Stecker sehen fast gleich aus und passen nicht zusammen. Vor dem Bestellen zweimal hinschauen.
{.is-warning}

## Standalone

Geräte mit eigenem Display und Tastatur, die ohne Handy funktionieren.

### LilyGo T-Deck / T-Deck Plus
- Display, Tastatur, Akku
- Läuft eigenständig, kein Handy nötig

### LilyGo T-LoRa Pager

<!-- TODO: Preise und Bezugsquellen ergänzen -->

## Eigenbau

<!-- TODO: DIY-Repeater dokumentieren, sobald die ersten Exemplare laufen -->

Kommt, sobald die ersten Geräte im Einsatz sind.

---

<!-- Quelle Geräteempfehlungen: https://kaernten-funkt.at/geraete-lizenzfrei/ -->

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

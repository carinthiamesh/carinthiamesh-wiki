# Geräteliste 2026

> **Diese Seite lebt von Korrekturen.** Preise ändern sich, Firmware-Fehler werden behoben, neue Geräte kommen dazu. Wenn du etwas besser weißt oder einen anderen Preis siehst: bearbeiten, Datum dazuschreiben, fertig. Lieber eine korrigierte Zeile als eine gepflegte Lücke.
{.is-info}

Alle Preise in Euro, **Stand 15. August 2026**, aus EU-Shops — also ohne Zoll und ohne Einfuhrumsatzsteuer. Kaufst du direkt in China, kommen beide dazu.

**Immer die 868-MHz-Variante.** 915 MHz ist die US-Version und in Österreich nicht zulässig. Das steht in Shops oft klein im Variantenwähler.

---

# Fertig kaufen

Auspacken, laden, koppeln. Kein Löten, kein Gehäusebau.

## Handgeräte

Der **Chip** entscheidet, wie das Gerät in den Flash-Modus kommt — nRF52840 über DFU, ESP32 über den Download-Modus → [Firmware flashen](/flashen).

| Gerät | Chip | Preis | Bezug | Anmerkung |
|---|---|---|---|---|
| **Seeed Wio Tracker L1 Pro** | nRF52840 | 57,99 € | Hexaspot, BerryBase.at | Als Variante **mit MeshCore ab Werk** bestellbar |
| **SenseCAP T1000-E** | nRF52840 + LR1110 | 47,99 € | Hexaspot, BerryBase.at | Kreditkartenformat, IP65, GPS, 700 mAh |
| **RAK WisMesh Tag** | nRF52840 | 47,00 € | Hexaspot | Schlüsselanhängerformat, 1000 mAh |
| **RAK WisMesh Pocket V2** | nRF52840 | 99,00 € | Hexaspot | 3200 mAh, Solaranschluss, Standardantenne schwach |
| **Elecrow ThinkNode M1** | nRF52840 | 56,85 € | OpenELAB | E-Paper, GPS, 1200 mAh |
| **Elecrow ThinkNode M3** | nRF52840 | 46,95 € | OpenELAB | Tracker |
| **LilyGo T-Deck Plus** | ESP32-S3 | ab ~95 € | Passion Radio, eBay | Tastatur und Display, funktioniert ohne Handy. Rund ein Tag Laufzeit |

![Wio Tracker L1 Pro](/geraet-wio-l1-pro.jpg =360x)
*Seeed Wio Tracker L1 Pro. Foto: Sesivany, Wikimedia Commons, CC BY-SA 4.0*

![SenseCAP T1000-E](/geraet-t1000e.jpg =360x)
*SenseCAP Card Tracker T1000-E. Foto: XoMEoX, Wikimedia Commons, CC BY 4.0*

## Repeater für feste Standorte

| Gerät | Panel / Akku | Preis | Bezug | Anmerkung |
|---|---|---|---|---|
| **SenseCAP Solar Node P1-Pro, MeshCore vorinstalliert** | 5 W, 4× 18650 | **99,90 €** | Antratek | **Preis-Leistungs-Sieger**, kein Flashen nötig |
| **SenseCAP Solar Node P1** | 5 W, ohne GPS und Akku | 79,90 € | Antratek | Zellen selbst dazukaufen |
| **SenseCAP Solar Node P1-Pro (Meshtastic)** | 5 W, 4× 18650 | 118,88 € | Antratek, Hexaspot | Dasselbe Gerät, 19 € teurer als die MeshCore-Variante |
| **Elecrow ThinkNode M6** | 6 W mit MPPT, 7000 mAh | 99,00 € | OpenELAB | IP65, GPS. **Aufhängung filigraner als beim P1** — für stark exponierte Gipfel mit Wind und Schneelast weniger geeignet |
| **RAK WisMesh Repeater Mini** | 1,9 W, 3200 mAh | 107,00 € | Hexaspot | IP67, Blade-Antenne dabei. Kleines Panel — für wenig Wintersonne knapp |

![RAK4631-Solarrepeater](/geraet-rak4631-solar.jpg =420x)
*Solar-Repeater mit RAK4631 unter MeshCore. Foto: Fabian Horst, Wikimedia Commons, CC BY 4.0*

---

# Selber bauen

Board, Antenne, Akku und Gehäuse getrennt. Billiger, aber du baust und dichtest selbst.

| Board | Chip | Preis | Bezug | Anmerkung |
|---|---|---|---|---|
| **XIAO nRF52840 + Wio-SX1262 Kit** | nRF52840 | 17,00 € | Botland | Sparsam und billig — **aber zwei offene MeshCore-Fehler**, siehe unten |
| **Heltec LoRa 32 V3** | ESP32-S3 | 22,95 € | Hexaspot | Der Klassiker, OLED, jede Anleitung passt |
| **Elecrow ThinkNode M2** | nRF52840 | 23,95 € | OpenELAB | Reiner Transceiver |
| **Heltec LoRa 32 V4** | ESP32-S3 | 24,95 € | Hexaspot | Nachfolger des V3, funktional gleichwertig |
| **RAK WisBlock Starter Kit (RAK4631)** | nRF52840 | ab 27,99 € | Hexaspot | Baukasten, gut dokumentiert |
| **Heltec Wireless Tracker V2** | ESP32-S3 + GPS | 34,95 € | Hexaspot | |
| **Heltec Mesh Node T114** | nRF52840 | ~35–40 € | eBay, muzi.works | 11 µA Tiefschlaf. **Kein günstiger EU-Shop bekannt** — wer einen findet, bitte hier eintragen |

![Beispiel Selbstbau](/geraet-tbeam.jpg =360x)
*Selbstbau-Node mit LilyGo-Board und externer Antenne. Foto: Chiffre01, Wikimedia Commons, CC0*

## Zubehör

| | Preis | Bezug |
|---|---|---|
| Antenne 2,6 dBi | 9,95 € | Hexaspot |
| Antenne 6 dBi abgestimmt | 62,50 € | Hexaspot |
| Richtantenne 13 dBi | 199,00 € | Hexaspot |
| LiPo-Akku 3000 mAh | 13,95 € | Hexaspot |

> **Antennen sind RP-SMA, nicht SMA.** Die Stecker sehen fast gleich aus und passen nicht zusammen.
{.is-warning}

---

# DIY oder fertig?

| Einsatz | Empfehlung | Warum |
|---|---|---|
| **Handgerät** | fertig kaufen | Ein T1000-E für 47,99 € unterbietest du mit Board, Akku und Gehäuse nicht |
| **Repeater am Netzstrom** | selber bauen | T114 oder Heltec V3 im Gehäuse, ab rund 35 € |
| **Solar-Repeater** | fertig kaufen | Panel, Zellen, Masthalter und IP-Gehäuse einzeln kosten mehr und halten weniger |
| **Zum Ausprobieren** | selber bauen | XIAO-Kit 17 €, Heltec V3 22,95 € — ein Fehlkauf tut nicht weh |

---

# Was davon läuft bei uns

Stand 24. August 2026, aus der [Repeaterliste](/repeater#repeater-im-carinthiamesh):

| Gerät | Standorte |
|---|---|
| **SenseCAP Solar Node P1** | 6 — Dobratsch, Gerlitzen, KFHQ, Göriacher Alm, Pöckau, Koralpe |
| **Elecrow ThinkNode M6** | 4 — Nötsch dreimal, Klagenfurt Innere Stadt |
| **Heltec** | 3 — Knappenberg, Altenberg, Waidegg |
| **XIAO nRF52** | 2 — Pölling, St. Ulrich |
| **Heltec Mesh Node T114** | 1 — Knappenberg, ehemals `AT-SV-Knappenberg-Solar` |

Das sind 16 von 35 Repeatern. **Bei den übrigen 19 weiß niemand, was verbaut ist** — die Karte meldet keine Hardware, das trägt nur der Betreiber ein.

Alles andere in dieser Liste ist **Papierform** — Datenblatt und Berichte anderer, von uns nicht erprobt. Wer eines davon in Betrieb nimmt: bitte hier eine Zeile ergänzen.

---

# Bekannte Probleme

Der Stand ändert sich schnell. **Vor dem Kauf die Issue-Nummer nachschlagen**, statt dieser Seite blind zu glauben.

| Gerät | Problem | Stand |
|---|---|---|
| **XIAO nRF52840 + Wio-SX1262** | MeshCore reagiert nach dem Trennen der Stromversorgung nicht mehr ([#2068](https://github.com/meshcore-dev/MeshCore/issues/2068)), dazu Probleme im Repeater-Betrieb ([#2535](https://github.com/meshcore-dev/MeshCore/issues/2535)) | **offen**, 03.08.2026 |
| **RAK WisMesh Card** | Laufzeit unter MeshCore rund 2 Tage statt etwa 5 unter Meshtastic | Erfahrungsberichte |
| **Heltec V3 / V4** | ESP32 zieht als Repeater 47–72 mA. Low-Power-Forks kommen auf 5–10 mA | dauerhaft, Bauartsache |

**Erledigt und nicht mehr aktuell:**

- **ThinkNode M6, Solarladung:** Die verbreitete Warnung, MeshCore steuere den Laderegler nicht an, ist **falsch**. [Issue #2410](https://github.com/meshcore-dev/MeshCore/issues/2410) ist geschlossen, die Ladung läuft vollständig in Hardware. Das Gerät lädt erst nach, wenn der Akku auf etwa 45 % gefallen ist — das ist Ladelogik, kein Fehler
- **Heltec V4, Stromaufnahme:** Die Regression aus MeshCore v1.12 ([#1558](https://github.com/meshcore-dev/MeshCore/issues/1558)) ist behoben

---

# Bezugsquellen und Preisfallen

| Shop | Land | Anmerkung |
|---|---|---|
| **OpenELAB** | EU-Lager | Führt die ganze ThinkNode-Reihe |
| **BerryBase.at** | AT/DE | Seeed-Geräte, österreichische Preise mit USt |
| Hexaspot | NL | Große Auswahl, Versand 1–3 Tage |
| Antratek | DE | Günstigster bekannter Preis für den P1-Pro |
| Botland | PL | Günstig bei XIAO-Kits |

**Worauf zu achten ist:**

- **Derselbe Heltec V3 kostet 22,95 € bei einem und 40,00 € bei einem anderen Händler.** Immer zwei Shops vergleichen
- **Auf eBay wird regelmäßig eine V2 als V3 verkauft**
- **Direktkauf in China** wirkt billiger, bis Zoll und Einfuhrumsatzsteuer dazukommen
- **Die MeshCore-Variante kann billiger sein als die Meshtastic-Variante** desselben Geräts — beim P1-Pro sind es 19 €

---

# Bilder

Fotos aus Wikimedia Commons, Lizenz jeweils in der Bildunterschrift. **Eigene Fotos sind willkommen** und besser als jedes Katalogbild — gerade von unseren eigenen Standorten. Hochladen geht im Editor über das Bildsymbol.

Verwandte Seiten: [Geräte](/geraete) · [Repeater](/repeater) · [Repeater Setup Guide](/repeater-setup) · [Funkeinstellungen](/netz/einstellungen)

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

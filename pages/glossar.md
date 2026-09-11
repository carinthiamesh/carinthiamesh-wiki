# Glossar

Begriffe, die im Wiki und im Netz vorkommen – je ein Satz.

## Funktechnik

**LoRa** – Funkverfahren für sehr kleine Datenmengen über große Entfernungen bei winziger Sendeleistung. Die Basis von MeshCore, Meshtastic und MeshCom.

**868 MHz** – das Frequenzband, in dem LoRa in Europa lizenzfrei betrieben werden darf. In den USA ist es 915 MHz, deshalb beim Kauf auf die Variante achten.

**SF (Spreading Factor)** – wie stark das Signal gespreizt wird. Höherer SF bedeutet mehr Reichweite und Störfestigkeit, aber deutlich längere Sendezeit. Wir nutzen SF8.

**BW (Bandbreite)** – wie breit das Signal im Spektrum ist. Schmaler heißt empfindlicher, aber langsamer. Wir nutzen 62,5 kHz.

**CR (Coding Rate)** – wie viel Fehlerkorrektur mitgesendet wird. Mehr Korrektur, mehr Robustheit, mehr Sendezeit. Wir nutzen 8.

**Preset** – ein Satz zusammengehöriger Funkparameter. Unseres heißt in der Community **EU/UK Narrow**.

**e.r.p.** – abgestrahlte Leistung inklusive Antennengewinn. Der rechtliche Grenzwert bezieht sich darauf, nicht auf die Leistung am Modul.

**Duty Cycle / Sendezeitanteil** – Anteil einer Stunde, den ein Gerät senden darf. Bei uns 10 %, also 360 Sekunden. Die Firmware setzt das selbst durch, steht ab Werk aber auf 50 % – `set dutycycle 10` → [Best Practises](/best-practises)

**RSSI** – Empfangsfeldstärke, in dBm. Je näher an null, desto stärker.

**SNR** – Signal-Rausch-Abstand, in dB. Sagt mehr über die Verbindungsqualität aus als RSSI allein. LoRa funktioniert auch bei negativem SNR, bei SF8 bis etwa -10 dB → [Mobil und portabel](/mobil)

**RP-SMA** – Antennenstecker der meisten LoRa-Boards. Sieht SMA sehr ähnlich, passt aber nicht dazu.

## Netz

**Node** – ein Gerät im Netz, egal welcher Rolle.

**Mesh** – Netz, in dem Nachrichten über Zwischenstationen weitergereicht werden, statt eine zentrale Basisstation zu brauchen.

**Hop** – eine Weiterleitung. „3 Hops" heißt, die Nachricht lief über drei Repeater.

**Advert** – die Meldung eines Node „es gibt mich". *Zero-Hop* erreicht nur die Nachbarschaft, *Flood* läuft durchs ganze Netz.

**Pfad** – die Kette von Repeatern, über die dein Gerät einen bestimmten Kontakt erreicht. Wird nach dem ersten Kontakt gespeichert und danach gezielt benutzt. Nach einem Standortwechsel veraltet er → [Mobil und portabel](/mobil)

**Flood** – Sendeart, bei der jeder Repeater das Paket weitergibt, weil noch kein Pfad bekannt ist. Findet immer ans Ziel, kostet aber Sendezeit im ganzen Netz.

**Direct** – Sendeart über einen bekannten Pfad. Nur die Repeater der gespeicherten Kette leiten weiter, alle anderen ignorieren das Paket.

**Kanal** – Gruppenchat. Wer den Schlüssel hat, liest mit. Nachrichten werden nicht gespeichert. Kanäle fluten immer, weil es kein einzelnes Ziel gibt.

**Direktnachricht (DM)** – Nachricht an einen einzelnen Kontakt, Ende-zu-Ende verschlüsselt.


**Path Hash Mode** – wie lang der gekürzte Hash ist, mit dem Wegpunkte in Paketen gekennzeichnet werden. 0 = 1 Byte, 1 = 2 Byte, 2 = 3 Byte. Bei uns 1.

**Multi-Acks** – zusätzliche Bestätigungen für Direktnachrichten. Der Wert zählt die *zusätzlichen* ACKs: 1 bedeutet zwei Bestätigungen insgesamt.

**Hashtag-Kanal** – Kanal wie `#at-ktn`, dessen Schlüssel aus dem Namen berechnet wird. Offen für jeden, der den Namen kennt → [Kanäle](/kanaele)

## Rollen

**Companion** – Handgerät, das sendet und empfängt, aber nicht weiterleitet. Wird per Bluetooth mit einer App bedient → [Companions](/companions)

**Repeater** – fester Node, der Pakete weiterleitet. Die einzige Rolle, die das tut → [Repeater](/repeater)

**Room Server** – fester Node, der Gruppennachrichten speichert, damit man sie später abholen kann. Leitet nebenbei auch weiter wie ein Repeater → [Room Server](/room-server)

**Sensor** – Node-Rolle, die Messwerte bereithält statt zu chatten. Aktuelle Werte für alle, Verlauf nur für Angemeldete → [Rollen](/rollen#sensor-die-rolle-die-nicht-chattet)

**Standalone** – Gerät mit eigenem Display und Tastatur, das ohne Handy funktioniert, etwa ein T-Deck.

## Anderes

**Meshtastic** – anderes LoRa-Mesh-Projekt auf derselben Hardware. Jedes Gerät leitet weiter, ausgelegt auf spontane Ad-hoc-Netze.

**MeshCom** – LoRa-Mesh-Projekt aus dem Amateurfunkumfeld, nicht mit MeshCore zu verwechseln.

**Firmware** – die Software auf dem Gerät. Sie entscheidet, in welchem Netz das Gerät mitmacht und welche Rolle es hat. Lässt sich wechseln → [Geräte](/geraete)

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

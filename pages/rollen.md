# Rollen

> Bei MeshCore gibt es keine Alles-Könner-Firmware. Beim Flashen bekommt das Gerät einen festen Job. Das ist der wichtigste Unterschied zu Meshtastic – und der Grund, warum das Netz sauber bleibt.
{.is-info}

## Welche Rolle brauche ich?

**Du willst schreiben und lesen, das Gerät ist bei dir** → [Companion](/companions)

**Du hast einen festen Standort mit Aussicht** → [Repeater](/repeater)

**Du willst Gruppenchats, die auch ankommen, wenn jemand offline war** → [Room Server](/room-server)

**Du willst kein Handy dabeihaben** → Standalone (Gerät mit eigenem Display und Tastatur, z. B. T-Deck)

**Du willst etwas messen und die Werte abrufbar machen** → [Sensor](#sensor-die-rolle-die-nicht-chattet)

Als Einsteiger nimmst du **Companion**. Immer.

**Rolle gewählt? Dann aufspielen** → [Firmware flashen](/flashen). Die Rolle wird beim Flashen festgelegt und lässt sich später jederzeit ändern, indem du neu flasht.

## Die Rollen in einem Satz

| Rolle | Was das Ding tut |
|---|---|
| [**Companion**](/companions) | Dein Gerät. Sendet und empfängt für dich, das Handy ist die Tastatur |
| [**Repeater**](/repeater) | Ruft weiter. Hört ein Paket und gibt es nochmal laut, damit es weiter kommt |
| [**Room Server**](/room-server) | Schwarzes Brett mit Gedächtnis. Speichert Beiträge, du holst sie später ab |
| **Standalone** | Companion ohne Handy – Display und Tastatur sind am Gerät, z. B. T-Deck |
| **Sensor** | Misst etwas und gibt die Werte auf Anfrage heraus. Kein Chat |

## Die Rollen im Überblick

| Rolle | Leitet weiter? | Braucht Handy? | Wo? |
|---|---|---|---|
| Companion | nein (abschaltbare Option, bleibt bei uns aus) | ja (App via Bluetooth) | am Körper, unterwegs |
| Repeater | **ja**, mit Schleifenerkennung und Regionsprüfung | nein | fester Standort, erhöht |
| Room Server | **ja**, ab Werk – und speichert obendrein | nein | fester Standort mit Strom |
| Standalone | nein | nein | am Körper, unterwegs |
| Sensor | **ja**, ab Werk | nein | dort, wo es was zu messen gibt |

> Dass Room Server und Sensor mit weiterleiten, überrascht viele. Es ist so gebaut: Ein Knoten, der ohnehin fest steht und Strom hat, ist als Relais nützlich. Nur haben beide **nicht** die Schleifenerkennung und Regionsprüfung des echten Repeaters. Für tragende Infrastruktur an einem wichtigen Standort deshalb einen [Repeater](/repeater) nehmen.
{.is-info}

## Warum leiten Handgeräte nicht weiter?

Weil Sendezeit die knappste Ressource im Netz ist. Wir haben 10 % Sendezeitanteil pro Gerät und Stunde – mehr gibt die Regulierung nicht her.

Wenn jedes Handgerät jede Nachricht weiterreicht, verbraucht sich dieses Budget mit Verkehr, der nichts bringt: Handgeräte stehen tief, bewegen sich, sind mal an und mal aus. Ein Repeater am Berg deckt mehr ab als zwanzig Handys im Tal.

Deshalb: **Weiterleiten machen nur die, die dafür stehen.** Alle anderen senden und empfangen.

## Sensor: die Rolle, die nicht chattet

Ein Sensor-Knoten misst etwas – Temperatur, Luftfeuchte, Spannung, Position, Füllstand – und hält die Werte bereit. Er schreibt nicht in Kanäle. Wer etwas wissen will, fragt ihn.

- **Aktuelle Werte** gibt er jedem heraus, der fragt
- **Verlauf** (Mittel-, Minimal- und Höchstwerte über einen Zeitraum) nur, wer angemeldet ist
- **Alarme** kann er von sich aus schicken, wenn ein Wert eine Schwelle reißt

Als Datenformat dient Cayenne LPP – dasselbe, das auch anderswo in der LoRa-Welt üblich ist.

Interessant für einen Repeater-Standort am Berg: Batteriespannung, Innentemperatur und ob die Solaranlage noch nachlädt, ohne hinaufzufahren.

Im CarinthiaMesh ist bisher keiner dokumentiert. Wenn du einen betreibst, [trag ihn ein](/mitmachen).

## Und was ist ein Observer?

Ein [Observer](/observer) ist **keine eigene Rolle**. Das ist ein Companion mit einem Programm daneben, das jedes gehörte Paket an die [Karte](/netz/karte) meldet. Die Firmware ist dieselbe – der Unterschied liegt im Rechner, der danebensteht.

Dasselbe gilt für [meshinfra](/meshinfra), das über einen solchen Node Nachrichten aus der eigenen IT ins Netz schickt.

## Die Rolle ist beim Flashen fix

Willst du die Rolle wechseln, flasht du neu. Das dauert wenige Minuten und ist kein Drama – aber es passiert nicht in der App per Schalter.

Praktisch heißt das: Kauf dir kein Gerät „als Repeater", wenn du erst schauen willst, ob dir MeshCore taugt. Nimm ein günstiges Board als Companion, und wenn es dir gefällt, besorg separate Hardware für den festen Standort.

Mehr dazu → [Geräte](/geraete)

## Ein Companion muss kein Handgerät sein

Die Rolle sagt, was die Firmware kann – nicht, wer davor sitzt. Ein Companion an einem festen Standort, per WLAN oder USB an einem Server, wird zum Anschlusspunkt für die eigene IT:

- als [Observer](/observer): hört mit und meldet jedes gehörte Paket an den Analyzer
- als Sende-Endpunkt: [meshinfra](/meshinfra) schickt Monitoring-Meldungen und Ankündigungen ins Netz

Beides läuft am selben Node gleichzeitig. Weitergeleitet wird trotzdem nichts – das bleibt Sache der Repeater.

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

# FAQ

## Brauche ich eine Funklizenz?

Nein. Keine Lizenz, keine Prüfung, keine Anmeldung. Das Band ist frei nutzbar → [Rechtliches](/recht)

## Was kostet der Einstieg?

Ab ca. 20 € für ein Heltec V3 zum Ausprobieren. Wer es fertig will, zahlt 40–65 € für ein Gerät mit Akku und Gehäuse → [Geräte](/geraete)

Danach nichts mehr. Kein Vertrag, keine Gebühren.

## Brauche ich Internet oder Handynetz?

Nein. Genau darum geht es. Die Geräte funken direkt untereinander und über Repeater. Das Handy dient nur als Bedienoberfläche und ist per Bluetooth verbunden – es muss keinen Empfang haben.

## Wie weit reicht das?

Ehrlich: sehr unterschiedlich. LoRa braucht Sichtverbindung. Im bebauten Gebiet können es wenige hundert Meter sein, mit freier Sicht auf einen Repeater am Berg auch zweistellige Kilometerzahlen.

Entscheidend ist nicht die Sendeleistung, sondern der Standort. Ein Gerät am Fenster leistet mehr als eines im Keller.

## Kann ich telefonieren oder Bilder schicken?

Nein. Text. Das Netz ist auf sehr kleine Datenmengen ausgelegt.

## Ist das verschlüsselt?

Direktnachrichten sind Ende-zu-Ende verschlüsselt.

Kanäle sind AES-verschlüsselt, aber bei einem **öffentlichen** Kanal ist der Schlüssel öffentlich. Jeder in Funkreichweite kann mitlesen und unter beliebigem Namen senden. Für Privates: Direktnachricht oder eigener Kanal mit eigenem Schlüssel.

## Ich höre niemanden. Ist mein Gerät kaputt?

Mit hoher Wahrscheinlichkeit nicht. Prüfe die **Funkparameter**: 869,618 MHz, 62,5 kHz, SF8, CR8. Manche Firmware-Builds starten mit veralteten Werten – damit ist man allein auf seiner Frequenz und es sieht aus wie ein Defekt → [Funkeinstellungen](/netz/einstellungen)

## Meshtastic oder MeshCore?

Beide laufen auf derselben Hardware, die Firmware entscheidet. Du kannst umflashen und zurückflashen.

Meshtastic ist für spontane Ad-hoc-Netze gebaut, jedes Gerät leitet mit weiter. MeshCore geht von geplanter Infrastruktur aus: nur feste Repeater leiten weiter, Handgeräte senden und empfangen. Das erzeugt deutlich weniger Hintergrundverkehr.

Ein Entweder-oder ist es nicht. Etliche betreiben schlicht zwei Boards.

## Muss mein Gerät immer laufen?

Nein. Handgeräte schaltet man ein, wenn man sie braucht. Nur [Repeater](/repeater) und [Room Server](/room-server) sollen durchlaufen.

## Funktioniert das auch unterwegs?

Ja. Dein Handgerät darf sich bewegen, fest stehen müssen nur Repeater und Room Server. Was dich unterwegs ausbremst, ist meist kein Funkloch: Dein Gerät merkt sich pro Kontakt den Weg über bestimmte Repeater, und nach einem größeren Standortwechsel stimmt dieser Weg nicht mehr.

Die Nachricht schlägt dann ein paar Mal fehl, bevor das Gerät den Weg neu sucht. Setzt du den gespeicherten Pfad nach dem Ortswechsel selbst zurück, ersparst du dir das → [Mobil und portabel](/mobil)

## Kann ich das im Ausland verwenden?

In der EU gilt dieselbe harmonisierte Regelung. Ob das jeweilige Netz auf denselben Funkparametern läuft, ist eine andere Frage – die Werte sind eine regionale Absprache, keine Vorschrift.

## Wie soll ich mein Gerät nennen?

Bei einem **Handgerät** frei – Rufzeichen, Vorname, Spitzname. Hauptsache man kann dich damit ansprechen. Standardnamen wie `Heltec V3` helfen niemandem, davon stehen mehrere auf der Karte.

**Fest verbaute Geräte** – Repeater und Room Server – folgen dem Schema `AT-<Bezirk>-<Name>`, z. B. `AT-WO-Koralpe`. Das Bezirkskürzel ist das Kfz-Kennzeichen → [Repeater Setup Guide](/repeater-setup)

## Wie werde ich auf der Karte sichtbar?

Position im Gerät setzen und einen Advert senden. Danach erscheint der Node auf [map.carinthiamesh.com](https://map.carinthiamesh.com/) → [Node-Karte](/netz/karte)

## Warum dauert eine Direktnachricht so lang, der Kanal aber nicht?

Weil eine Direktnachricht **quittiert** wird: Sie muss hin und die Bestätigung denselben Weg zurück. Eine Kanalnachricht wird abgeschickt und ist fertig, niemand antwortet. Dazu kommt der gespeicherte Pfad, den nur Direktnachrichten haben — stimmt er nicht mehr, vergehen drei Fehlversuche, bevor das Gerät neu sucht. Mit Zahlen → [Direktnachrichten](/kanaele#warum-sie-über-mehrere-hops-zäh-werden)

## Wo frage ich nach, wenn etwas nicht geht?


Im Funknetz im Kanal **`#at-ktn`** – dort sind die Kärntner Nodes.

Wenn dein Gerät noch **nicht** funktioniert, hilft dir das naturgemäß wenig. Dann frag in der **[Telegram-Gruppe](https://t.me/+iG58z0aZ6u5iZWM0)** – dort sitzen Leute, die das alles schon einmal aufgebaut haben.

Siehe auch [Kanäle](/kanaele) und [Mitmachen](/mitmachen).

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

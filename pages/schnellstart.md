# Schnellstart: In 30 Minuten im Netz

> Du brauchst keine Funklizenz und keine Prüfung. Ein Gerät ab ca. 20 €, ein USB-Kabel und ein Handy reichen.
{.is-info}

## Was du bekommst

Textnachrichten über Funk, ohne Handynetz und ohne Internet. Reichweite je nach Standort einige Kilometer, über die Repeater am Berg deutlich mehr. Kein Vertrag, keine laufenden Kosten.

Was es **nicht** ist: kein Ersatz fürs Handy, keine Sprache, keine Bilder. Text, und der braucht Sekunden statt Millisekunden.

## Schritt 1 – Gerät besorgen

Wenn du nur schauen willst, ob dir das taugt:

**Heltec LoRa32 V3** – ca. 20 €. Platine ohne Gehäuse und ohne Akku. Reicht zum Mitlesen und Schreiben.

Wenn du es gleich richtig willst:

**Seeed Wio Tracker L1 Pro** – ca. 40–65 €, gibt es mit MeshCore ab Werk. Auspacken, koppeln, fertig.

Wichtig: immer die **868-MHz-Variante** kaufen. 915 MHz ist die US-Version und hier nicht zulässig.

Mehr Auswahl → [Geräte](/geraete)

## Schritt 2 – Firmware flashen

Entfällt, wenn dein Gerät MeshCore ab Werk hat.

1. Gerät per USB an den Rechner
2. Im Browser (Chrome oder Edge, Firefox kann kein WebSerial) den [MeshCore-Flasher](https://flasher.meshcore.io) öffnen
3. Gerätetyp wählen
4. Als Rolle **Companion** wählen
5. Flashen, dauert wenige Minuten

Ausführlich, mit den Griffen für den Fall, dass das Board nicht erkannt wird → **[Firmware flashen](/flashen)**

> Die Rolle wird beim Flashen festgelegt. Companion = dein Handgerät zum Schreiben und Lesen. Repeater ist eine andere Firmware und gehört nur an feste Standorte. Als Einsteiger nimmst du Companion.
{.is-warning}

## Schritt 3 – App koppeln

App installieren:

- **MeshCore** – [Android](https://play.google.com/store/apps/details?id=com.liamcottle.meshcore.android), [iOS](https://apps.apple.com/nz/app/meshcore/id6742354151), [Web](https://app.meshcore.nz/)
- **MeshOS** – [Web](https://www.meshcore.co.uk/meshos/), iOS über TestFlight

Gerät einschalten, in der App per Bluetooth koppeln.

**Namen vergeben.** Der ist für alle im Netz sichtbar. Bei einem Handgerät bist du frei – Rufzeichen, Vorname, Spitzname, was dir taugt. Nur fest verbaute Geräte wie [Repeater](/repeater-setup) und [Room Server](/room-server) folgen dem Schema `AT-<Bezirk>-<Name>`.

## Schritt 4 – Funkeinstellungen setzen

**Das ist der Schritt, an dem die meisten scheitern.** Zwei Geräte hören einander nur, wenn die Funkparameter exakt übereinstimmen.

| Parameter | Wert |
|---|---|
| [Frequenz](/glossar) | 869,618 MHz |
| [Bandbreite](/glossar) | 62,5 kHz |
| [Spreading Factor](/glossar) | 8 |
| [Coding Rate](/glossar) | 8 |

**Wo gibst du das ein?** In der App unter den Geräte- bzw. Funkeinstellungen. Dort gibt es Felder für Frequenz, Bandbreite, SF und CR, oft auch eine fertige Preset-Auswahl – dann heißt unseres **EU/UK Narrow**.

Wer lieber tippt: Dieselben Werte gehen als Befehl im Chat-Kontakt des Geräts:

```
set radio 869.618,62.5,8,8
```

> Eine serielle Textkonsole über USB gibt es bei Companion-Geräten **nicht**. PuTTY und ähnliche Terminalprogramme zeigen nur Zeichensalat – das ist normal und kein Defekt. Eingestellt wird über die App.
{.is-info}

Gleich mit erledigen, einmalig:

```
set dutycycle 10
```

Damit hält sich dein Gerät an die in Europa erlaubte Sendezeit. Ab Werk steht dieser Wert auf 50 % → [Best Practises](/best-practises)

> **Achtung:** Manche Firmware-Builds starten mit 869,525 MHz / 250 kHz / SF11. Das sind veraltete Werte. Damit hörst du niemanden und niemand hört dich – es sieht aus wie ein defektes Gerät, ist aber nur das falsche Preset. Werte kontrollieren, bevor du die Fehlersuche startest.
{.is-danger}

Warum diese Werte → [Funkeinstellungen](/netz/einstellungen)

## Schritt 5 – Erste Nachricht

Der Kanal **Public** ist in der App vorkonfiguriert. Dort schreibst du dein erstes „Servus".

Danach den Kärntner Kanal anlegen: neuen Kanal erstellen, als Namen **`#at-ktn`** eintragen. Den Schlüssel berechnet die App aus dem Namen, du musst nichts abtippen → [Kanäle](/kanaele)

Wenn niemand antwortet, heißt das nicht, dass es kaputt ist. Prüfe in dieser Reihenfolge:

1. Funkparameter aus Schritt 4 – wirklich alle vier?
2. Antenne angeschraubt? **Nie ohne Antenne senden**, das zerstört den Sendeverstärker.
3. Standort – LoRa braucht Sichtverbindung. Im Keller geht nichts, am Fenster oder draußen deutlich mehr.
4. Ist ein Repeater in Reichweite? → [Node-Karte](/netz/karte)
5. Du selbst fehlst auf der Karte? → [Wie ein Knoten auf die Karte kommt](/netz/karte#wie-ein-knoten-auf-die-karte-kommt)

Kommst du nicht weiter, frag in der [Telegram-Gruppe](https://t.me/+iG58z0aZ6u5iZWM0) – dafür brauchst du kein funktionierendes Funkgerät.

## Wie geht's weiter

- [Rollen](/rollen) – Companion, Repeater, Room Server: was macht was
- [Best Practises](/best-practises) – Namensgebung, Sendezeit, Rücksicht im Netz
- [Repeater](/repeater) – wenn du einen festen Standort beitragen willst
- [Mitmachen](/mitmachen) – Fragen stellen, mithelfen

---

<!-- Kontaktkanal: #at-ktn, siehe /kanaele -->
<!-- Quelle Funkparameter und Geräteempfehlungen: https://kaernten-funkt.at/meshcore/ -->

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

# Best Practises

> Das Band gehört allen. Alles, was hier steht, läuft auf dasselbe hinaus: sparsam mit Sendezeit umgehen, damit für alle etwas übrig bleibt.
{.is-info}

## Sendezeit ist die knappe Ressource

Wir haben **10 % Sendezeitanteil pro Gerät und Stunde**. Das ist keine Empfehlung, sondern die Bedingung, unter der wir das Band überhaupt nutzen dürfen → [Rechtliches](/recht)

### Was 10 % konkret heißen

Eine Stunde hat 3600 Sekunden. 10 % davon sind:

> ### 360 Sekunden Sendezeit pro Stunde und Gerät
{.is-info}

Also sechs Minuten Senden pro Stunde. Das klingt nach viel, bis man ausrechnet, wie lange ein einzelnes Paket dauert.

### Die Firmware hält das ein – aber erst, wenn du es einstellst

MeshCore hat eine eingebaute Bremse: ein Sendezeit-Konto pro Gerät über ein Ein-Stunden-Fenster. Es füllt sich laufend nach, nach jeder Sendung wird die tatsächliche Airtime abgezogen, und ist das Guthaben leer, bleibt das Paket in der Warteschlange, bis wieder etwas nachgeflossen ist.

**Nur steht dieser Grenzwert ab Werk auf 50 %** – dem Fünffachen des in Europa Erlaubten. Die Firmware ist nicht auf EU voreingestellt.

```
set dutycycle 10
get dutycycle
```

Gilt für **Repeater und Companions gleichermaßen**, ab Firmware v1.15.0.

Ein Netz, in dem das niemand gesetzt hat, hält die 10 % nur deshalb ein, weil zu wenig Verkehr da ist – nicht weil etwas es erzwingen würde.

### Wie lange ein Paket dauert

Bei unserem Preset (869,618 MHz, 62,5 kHz, SF8):

| Nutzlast | CR8 | CR5 | Pakete/Stunde bei CR8 |
|---|---|---|---|
| 16 B – ein kurzes „Servus" | 247 ms | 185 ms | 1458 |
| 32 B – ein Satz | 378 ms | 267 ms | 952 |
| 64 B – zwei Sätze | 640 ms | 431 ms | 562 |
| 126 B – volles Paket | 1132 ms | 738 ms | 318 |

**Eine einzige Nachricht belegt also eine Viertel- bis ganze Sekunde die Luft.** Nicht Millisekunden, wie man es vom Internet kennt. Deshalb ist LoRa langsam, und deshalb ist Sendezeit die Währung.

### Beispiel: du als Handgerät

Du schreibst an einem Tag 20 Nachrichten à 64 Byte. Macht 20 × 640 ms = **13 Sekunden Sendezeit — am ganzen Tag.** Dein Stundenbudget allein wären 360 Sekunden.

Als normaler Nutzer kommst du dem Limit nie nahe. Du bist nicht das Problem.

### Beispiel: ein Repeater

Ein Repeater sendet nicht nur eigenes, er reicht **jedes fremde Paket weiter**. Und da wird es interessant.

Der verkehrsstärkste Repeater im Netz leitet an einem starken Tag rund **3550 Pakete** in 24 Stunden weiter — gemessen am 15.08.2026 bei `AT-WO-Pölling`. Wer die Spitze hält, wechselt: Am 24.08. war es `AT-WO-St.Ulrich` mit 2704 Paketen. Gerechnet wird hier mit dem höheren Wert und mit vollen 126-Byte-Paketen, also mit der Obergrenze:

| | Sendezeit in 24 h | Duty Cycle |
|---|---|---|
| mit CR8 | 1,12 Stunden | **4,6 %** |
| mit CR5 | 0,73 Stunden | **3,0 %** |

Der meistbeschäftigte Repeater im Netz liegt also bei etwa der **Hälfte des erlaubten Budgets** – und das ist eine Obergrenze, weil längst nicht jedes Paket volle 126 Byte hat. Real dürfte er bei 2 bis 3 % liegen.

Das ist die eigentliche Aussage: **Wir haben Luft, aber keine unbegrenzte.** Verdoppelt sich der Verkehr, sind die vier großen Repeater am Limit. Deshalb CR5 auf Repeatern, deshalb sparsame Adverts, deshalb keine Repeater in bereits versorgten Gebieten.

### Warum ein Hop nicht ein Paket ist

Eine Nachricht, die über drei Repeater läuft, wird **viermal gesendet**: einmal von dir, dreimal weitergereicht. Sie kostet also nicht 640 ms Netzsendezeit, sondern 2,5 Sekunden – verteilt auf vier Geräte.

Deshalb ist ein Flood-Advert so teuer: Er läuft durchs **ganze** Netz und beschäftigt jeden einzelnen Repeater. Bei 35 Repeatern in Kärnten ist ein einziger Flood-Advert rund 35 Sendungen — und die slowenischen und steirischen Nachbarn, die ihn ebenfalls weiterreichen, sind da noch nicht mitgezählt.

Jedes Paket, das gesendet wird, belegt die Luft für alle anderen. Bei einem Mesh mit Repeatern vervielfacht sich das.

## Namensgebung

Der Name ist für alle sichtbar. Er soll zwei Fragen beantworten: **Wer bist du, und was ist das für ein Gerät?**

Für **Handgeräte** gibt es keine Vorschrift: Rufzeichen, Vorname, Spitzname – Hauptsache ansprechbar.

Für **fest verbaute Geräte** – Repeater und Room Server – gilt das Schema verbindlich, damit man auf der Karte etwas damit anfangen kann.

Schema im österreichischen Netz: **`AT-<Bezirkskennzeichen>-<Name>`**, z. B. `AT-SP-Speikkogel`.

Bezirkskürzel: K, KL, VI, VL, FE, HE, SV, SP, VK, WO. Volle Tabelle und Begründung → [Repeater Setup Guide](/repeater-setup)


**Das ist das verbindliche Schema im CarinthiaMesh.** Volle Bezirkstabelle → [Repeater Setup Guide](/repeater-setup)

Was nicht hilft: Standardnamen wie `Heltec V3` oder `SeedWioTrackerL1Pro`. Auf der Karte stehen davon mehrere, und keiner weiß, wer dahintersteckt.

## Adverts sparsam

- **Zero-Hop** ist der Normalfall. Erreicht die direkte Nachbarschaft, kostet fast nichts.
- **Flood Advert** läuft durchs ganze Netz und beschäftigt jeden Repeater. Nur, wenn du wirklich netzweit auffindbar sein musst.

Nicht: Flood-Advert im Minutentakt, weil gerade niemand antwortet.


### Advert-Intervalle an festen Nodes

Frisch geflashte Repeater senden alle 2 Minuten einen lokalen Advert, damit man sie beim Aufbau findet. **Diesen Startmodus nach dem Aufbau abschalten** – sonst läuft Dauerfeuer.

```
set advert.interval 0
set flood.advert.interval 47
```

**47 Stunden sind die Untergrenze** und zugleich die Werkseinstellung. Häufiger bringt nichts – jeder Flood-Advert beschäftigt jeden Repeater im Netz.

## Nachrichten

- Kurz fassen. Lange Texte kosten proportional Sendezeit.
- Nicht spammen, wenn keine Antwort kommt. LoRa braucht Sekunden, nicht Millisekunden – und dein Gegenüber schaut vielleicht erst in einer Stunde aufs Handy.
- Keine Bilder, keine Dateien. Das Netz ist für Text.
- Automatische Pings und Bots nur nach Absprache.

## Automatisierte Meldungen

Server, Monitoring oder ein Agent können ins Netz senden → [meshinfra](/meshinfra). Dafür gelten dieselben Maßstäbe wie für getippte Nachrichten, nur strenger – eine Maschine wird nicht müde.

- **Automatisiertes kennzeichnen.** Was nicht in dem Moment ein Mensch getippt hat, bekommt einen Zusatz wie `(sent by meshinfra)`. Wer darauf antwortet, soll wissen, dass am anderen Ende niemand sitzt.
- **Wiederkehrendes auf den eigenen Kanal.** Alarme, Monitoring, Statusmeldungen haben auf dem Gemeinschaftskanal nichts verloren.
- **Neuigkeiten, die alle angehen, dürfen dorthin, wo alle mitlesen** – selten, relevant, mit Bezug zum Kanal. Ob getippt oder abgesetzt, ändert daran nichts.
- **Mengenbegrenzung pro Stunde**, nicht nur Abstand zwischen zwei Sendungen. Ein Alarmsturm läuft sonst ungebremst durch, nur langsamer.
- **Kein Überbrücken getrennter Funknetze.** Nichts weitersenden, was aus einem anderen Netz stammt.

## Repeater nur, wo sie fehlen

Ein Repeater in einem Gebiet, das schon versorgt ist, verbessert nichts und verbraucht Sendezeit. Vor dem Aufstellen auf die [Karte](https://map.carinthiamesh.com/) schauen. Details → [Repeater](/repeater)

## Vertraulichkeit

Kanäle sind AES-verschlüsselt. Bei einem **öffentlichen** Kanal ist der Schlüssel aber öffentlich – die Verschlüsselung hält fremden Verkehr aus dem Kanal heraus, sie schützt nicht davor, dass jemand mitliest.

> Über offene Kanäle nichts Vertrauliches: keine Adressen, keine Telefonnummern, keine Passwörter. Für Privates gibt es Direktnachrichten oder einen eigenen Kanal mit eigenem Schlüssel.
{.is-warning}

## Hardware

- **Nie ohne Antenne senden.** Das zerstört den Sendeverstärker.
- Nur 868-MHz-Geräte. 915 MHz ist die US-Version und hier nicht zulässig.
- Bei Richtantennen die 500 mW e.r.p. im Blick behalten – Antennengewinn zählt mit.

## Und das Wichtigste

Bevor du eine Fehlersuche startest: **Funkparameter prüfen.** 869,618 MHz, 62,5 kHz, SF8, CR8. Das ist der häufigste Fehler überhaupt und sieht aus wie ein Hardwaredefekt → [Funkeinstellungen](/netz/einstellungen)

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

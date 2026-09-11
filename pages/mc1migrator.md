# mc1migrator — Nachrichtenverlauf mitnehmen

> Wer von der offiziellen MeshCore-App auf MeshCore One wechselt, verliert den Nachrichtenverlauf. Kontakte, Kanäle und Schlüssel bleiben, weil sie im Gerät stecken — die Nachrichten aber liegen in der App. mc1migrator rechnet sie um.
{.is-info}

**[mc1migrator.oeradio.at](https://mc1migrator.oeradio.at)**

## Wozu das gut ist

Beim Appwechsel bleibt fast alles erhalten, weil es im Companion gespeichert ist und nicht in der App → [Apps](/apps#von-einer-app-zur-anderen-wechseln). Eine Ausnahme gibt es:

| Was | Liegt wo | Beim Wechsel |
|---|---|---|
| Kontakte, Kanäle, Schlüssel | **Gerät** | bleibt |
| Gespeicherte Pfade | **Gerät** | bleibt |
| **Nachrichtenverlauf** | **App** | **weg** |

Ein gemeinsames Austauschformat gibt es nicht. Die offizielle App kann ihre Datenbank zwar ausgeben, aber zum Archivieren — nicht zum Einspielen anderswo. MeshCore One wiederum liest nur seine eigenen `.mc1backup`-Dateien. mc1migrator schließt genau diese Lücke, und nur diese: **MeshCore → MeshCore One**, keine andere Richtung.

## Was du brauchst

- Die **Datenbank aus der MeshCore-App**, ab Version 1.43.0
- Eine **eigene Sicherung aus MeshCore One** als Vorlage
- Einen Browser — es läuft alles auf deinem Gerät

> **Die Sicherung aus MeshCore One ist nicht optional.** Ohne sie muss das Werkzeug ein Gerät erfinden, und die Felder eines solchen Datensatzes wechseln von App-Fassung zu App-Fassung. Mit deiner echten Sicherung als Vorlage bleibt dein Gerät samt Kontakten und Kanälen unangetastet, und der Verlauf kommt schlicht dazu.
{.is-warning}

## Schritt für Schritt

### 1. Datenbank aus der MeshCore-App holen

> **Der Node muss verbunden sein, sonst gibt es den Menüpunkt nicht.** Das ist die Stelle, an der die meisten hängenbleiben: Man sucht in den Einstellungen nach einer Ausgabefunktion und findet keine — weil die App sie erst zeigt, wenn ein Gerät gekoppelt ist. Also zuerst verbinden, dann in die Einstellungen.
{.is-warning}

Dort die Datenbank exportieren. Heraus kommt eine SQLite-Datei. Wo sie landet, hängt vom Handy ab — auf iOS meist „Dateien", auf Android der Downloads-Ordner.

Braucht mindestens **App-Fassung 1.43.0**.

### 2. Sicherung aus MeshCore One holen

In MeshCore One eine Sicherung erzeugen. Ergibt eine Datei auf `.mc1backup`.

**Diese Datei ist Pflicht, nicht Zierde.** Sie liefert dein Gerät, deine Kanäle und deine Kontakte — ohne sie müsste das Werkzeug ein Gerät erfinden, und daran scheitert das Einlesen.

### 3. Beides auf mc1migrator.oeradio.at laden

Auf **[mc1migrator.oeradio.at](https://mc1migrator.oeradio.at)**, und zwar **in dieser Reihenfolge**:

1. Unter **„Vergleichsdatei prüfen"** die `.mc1backup` wählen. Es erscheint der Hinweis, dass sie als Vorlage dient — erst dann stimmt der nächste Schritt.
2. Oben die **Datenbank** wählen.

Das Werkzeug erkennt selbst, welche Tabelle den Verlauf enthält und welche Spalte Text und Zeit trägt. Im Protokoll steht dann sinngemäß *„Erkannt: Verlauf in … Nichts weiter zu tun."*

> **Zuordnung nur im Ausnahmefall.** Klappt der Abschnitt „Zuordnung ansehen oder ändern" von selbst auf, ließen sich Text- oder Zeitspalte nicht sicher erkennen. Dann dort Nachrichtentext und Zeitpunkt selbst wählen — der Rest ist freiwillig.
{.is-info}

### 4. Erzeugen, herunterladen, einspielen

Auf **Erzeugen** drücken. Die Datei lädt sich herunter, darunter steht, wie viele Nachrichten übernommen wurden und wie viele Kontakte dazukamen.

Diese neue `.mc1backup` in MeshCore One wiederherstellen.

> **Erscheint eine rote Meldung über einen unbekannten Kanal**, dann liegen Nachrichten in einem Kanal, den es in deiner Sicherung nicht gibt. Sie werden eingelesen, sind aber nirgends zu sehen. Lege den Kanal in MeshCore One an und spiele erneut ein.
{.is-warning}

## Wenn du prüfen willst, ob es überhaupt geht

Im Abschnitt „Vergleichsdatei prüfen" gibt es den Knopf **„Unverändert neu verpacken"**. Der gibt deine eigene Sicherung zurück, inhaltlich unangetastet, nur einmal durch dasselbe Verfahren gereicht.

Lässt sich diese Datei einlesen, funktioniert der Weg an sich, und ein Problem läge an den Nachrichten. Lässt sie sich nicht einlesen, passt etwas Grundsätzliches nicht — dann bitte melden, mit den Fassungsnummern beider Apps.

## Was dabei passiert

Deine Sicherung wird **ergänzt, nicht ersetzt**. Gerät, Kanäle und Kontakte bleiben, wie sie sind. Dazu kommen:

- die **Nachrichten** aus der alten Datenbank
- **Kontakte, die dort fehlten** — bereits vorhandene werden über den Public Key wiedererkannt und nicht doppelt angelegt

Nachrichten hängen sich an den passenden Kanal oder Kontakt. Findet sich kein Kanal mit der Nummer aus der alten Datenbank, sagt das Werkzeug es — solche Nachrichten werden zwar eingelesen, aber nirgends angezeigt.

## Datenschutz

**Nichts verlässt dein Gerät.** Die Datei wird im Browser gelesen, umgerechnet und wieder heruntergeladen; es gibt keinen Server, der etwas davon sieht. Das ist keine Nettigkeit, sondern nötig: In der Datenbank stehen deine privaten Nachrichten und die Public Keys deiner Kontakte.

## Grenzen

> **Das Werkzeug ist neu, von August 2026, und hat bisher wenige Sicherungen gesehen.** Die Struktur ist gegen eine echte Sicherung aus MeshCore One 1.3.0 abgeglichen, aber die Datenbank der offiziellen App ist nirgends dokumentiert — die Spalten werden erkannt, nicht nachgeschlagen. Behalte deine ursprüngliche Sicherung, bis du den Verlauf in der App gesehen hast.
{.is-warning}

Weitere Grenzen, ehrlich benannt:

- **Nur in eine Richtung.** MeshCore → MeshCore One. Nicht zurück, nicht zu MeshCore Open, nicht zu MeshOS.
- **Reaktionen, Anhänge und Room-Nachrichten** werden nicht übernommen, nur Text.
- **Zeitstempel** sind so gut wie die der Quelldatenbank.
- Ändert MeshCore One sein Format, muss nachgezogen werden. Weil deine eigene Sicherung als Vorlage dient, überlebt das Werkzeug einiges davon, aber nicht alles.

## Quelltext

Offen unter [github.com/achildrenmile/mc1migrator](https://github.com/achildrenmile/mc1migrator). Wer nachsehen will, was mit seinen Nachrichten passiert, kann das — und wer einen Fehler findet, weiß, wohin damit.

## Wenn nichts zu sehen ist

Die häufigste Beobachtung: Die Datei wird angenommen, der Verlauf taucht aber nicht auf. Der Reihe nach:

| Beobachtung | Wahrscheinliche Ursache |
|---|---|
| Datei wird als ungültig abgewiesen | Vorlage vergessen oder falsche Datei geladen |
| Kommt durch, nichts zu sehen | Nachrichten in einem Kanal, den es nicht gibt — das Werkzeug meldet das |
| Einzelne Gespräche fehlen | Der Gesprächspartner steht nicht in den Kontakten |
| Alles am falschen Datum | Zeitspalte falsch erkannt, Zuordnung aufklappen und prüfen |

Bleibt es dabei: in der [Telegram-Gruppe](https://t.me/+iG58z0aZ6u5iZWM0) melden. Hilfreich ist, welche Fassungen der beiden Apps im Spiel sind.

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

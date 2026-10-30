# Rechtliches

> Kurzfassung: Du brauchst **keine Funklizenz**, keine Prüfung und keine Anmeldung. Die Geräte sind in Österreich und der EU frei verwendbar, solange du im Band bleibst und die Grenzwerte einhältst.
{.is-success}

## Welches Band

MeshCore läuft bei uns im Bereich **869,4–869,65 MHz**. Das ist nach der harmonisierten EU-Entscheidung **2006/771/EG** das Band Nr. 54, *„Non-specific short-range devices"*. In Österreich umgesetzt über die Frequenznutzungsverordnung, Anlage 2.

**Die Erlaubnis zum Betrieb steht in einer anderen Vorschrift als die Frequenz**, und das ist die wichtigere der beiden. Die Frequenznutzungsverordnung sagt, *was* in dem Band laufen darf. Dass du es **ohne Antrag** betreiben darfst, steht in der **Generellen-Funkanlagen-Bewilligungsverordnung 2026** — GenBV 2026, BGBl. II Nr. 93/2026, in Kraft seit 15. April 2026. Sie ergeht auf § 28 Abs. 10 TKG 2021 und erteilt die Bewilligung für Funkanlagen in EU-weit harmonisierten Frequenzbereichen **pauschal und kostenfrei**. Deshalb gibt es kein Formular, keine Gebühr und kein Register, in das man sich einträgt.

Für dieses Band gilt:

| Grenzwert | Wert |
|---|---|
| Sendeleistung | **500 mW e.r.p.** |
| Sendezeitanteil | **10 %** pro Gerät und Stunde |
| Kanalraster | keines |

Unsere Betriebsfrequenz **869,618 MHz** liegt mit 62,5 kHz Bandbreite vollständig in diesem Band.

## Was die drei Punkte praktisch bedeuten

### 500 mW e.r.p.

**e.r.p. heißt inklusive Antennengewinn.** Die üblichen 22 dBm am Modul sind rund 158 mW – da ist Luft. Eine Richtantenne mit ordentlichem Gewinn kann diese Reserve aber aufbrauchen. Wer am Repeater eine Richtantenne einsetzt, sollte nachrechnen.

### 10 % Sendezeitanteil

Gilt **pro Gerät und pro Stunde**, unabhängig von der Frequenz. Alternativ erlaubt die Norm die Zugriffsverfahren nach **EN 300 220** – Listen-Before-Talk mit adaptiver Frequenzwahl.

Was 360 Sekunden pro Stunde praktisch bedeuten, mit Beispielrechnungen → [Best Practises](/best-practises)

Das ist auch der Grund für unser schmales Preset: Ein Paket mit SF8 und 62,5 kHz belegt die Luft deutlich kürzer als dasselbe Paket mit SF11 und 250 kHz. Dasselbe Stundenbudget reicht damit für mehr Nachrichten. Siehe [Funkeinstellungen](/netz/einstellungen).

### Kein Kanalraster

Für dieses Band ist keines vorgeschrieben. In der konsolidierten Fassung der Entscheidung (Stand 13.08.2019, zuletzt geändert durch 2019/1345) steht in der Spalte für Kanalraster und Zugriffsregeln nur: Techniken zum Spektrumszugriff und zur Störungsminderung anwenden – alternativ 10 % Sendezeitanteil.

> Das oft zitierte 25-kHz-Raster mit dem Zusatz „das ganze Band darf auch als ein Kanal genutzt werden" steht in **benachbarten Zeilen** – bei den Bändern für Alarmanlagen. Es gilt für unser Band nicht. Ältere Ausgaben von ERC/REC 70-03 führen die Rasterangabe breiter; wer die zitiert, zitiert einen überholten Stand.
{.is-warning}

## Häufige Missverständnisse

**„869,618 MHz ist vorgeschrieben."**
Nein. Die Regulierung gibt ein Band frei, keine einzelne Frequenz. 869,525 und 869,618 MHz sind beide legal. 869,618 ist eine **Absprache** der österreichischen Community – auf dem Firmware-Default funkt man nur allein.

**„Ich brauche ein Rufzeichen."**
Nein. Das ist Amateurfunk, ein anderes Thema. Hier reicht ein Name, unter dem man dich ansprechen kann.

**„Ich muss das anmelden."**
Nein. Die Bewilligung ist pauschal erteilt und kostet nichts — GenBV 2026, BGBl. II Nr. 93/2026. SRD-Geräte im freigegebenen Band sind anmelde- und gebührenfrei, und es gibt kein Register, in das man sich einträgt.

**„915 MHz geht auch."**
Nein. Das ist die US-Version und in Österreich nicht zulässig. Beim Kauf auf die 868-MHz-Variante achten.

## Was nicht geht

- Sendeleistung über den Grenzwerten, etwa durch Verstärker
- Betrieb außerhalb des Bandes
- Senden ohne Antenne – zerstört ohnehin das Gerät

---

*Diese Seite ist eine Zusammenfassung nach bestem Wissen und keine Rechtsberatung. Maßgeblich sind die geltenden Fassungen der genannten Vorschriften.*

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

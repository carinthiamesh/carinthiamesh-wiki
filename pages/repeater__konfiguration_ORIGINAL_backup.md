# So konfigurierst du deinen Repeater

> Checkliste für einen Repeater im CarinthiaMesh. Die Befehle gibst du seriell über die CLI ein oder in der App, nachdem du dich als Admin am Repeater angemeldet hast.
{.is-info}

## Kurzfassung

```
password <deinPasswort>
set name AT-VI-Dobratsch
set radio 869.618,62.5,8,5
set path.hash.mode 1
set multi.acks 1
set owner.info 📌 Dach 12m|📻 RAK 4631|📡 5dBi|🔋 5,2 Ah 5W ☀️|🌐 Regions aktiv|✉ t.me/deinkontakt
set lat 46.6030
set lon 13.6720
set advert.interval 0
set flood.advert.interval 47
set repeat on
region allowf at
region allowf at-ktn
region save
```

Danach mit `get <name>` kontrollieren. Details zu jedem Punkt weiter unten.

## Voraussetzung: Firmware

Mindestens **1.14.1**.

Ab dieser Version verarbeitet der Repeater neben 1-Byte- auch 2- und 3-Byte-Pakete, die von Companions kommen – ohne dass dafür etwas eingestellt werden muss. **1.14.0 hatte einen Fehler im Advert-Verhalten**, 1.14.1 ist die Korrektur. Wer noch darunter liegt, aktualisiert zuerst.

---

## 1. Admin-Passwort

```
password <deinPasswort>
```

**Als Erstes, vor allem anderen.** Solange das Standardpasswort drin ist, kann sich jeder in Funkreichweite auf deinem Repeater anmelden und ihn umkonfigurieren.

Optional für Nur-Lese-Zugang:

```
set guest.password <anderesPasswort>
set allow.read.only on
```

## 2. Name

```
set name AT-VI-Dobratsch
```

Der Name steht auf der [Karte](/netz/karte) und in jeder Kontaktliste. Er soll erkennen lassen, **wo** das Ding steht.

Schema im österreichischen Netz: **`AT-<Bezirkskennzeichen>-<Name>`**

| Bezirk | Kürzel |
|---|---|
| Klagenfurt Stadt | K |
| Klagenfurt Land | KL |
| Villach Stadt | VI |
| Villach Land | VL |
| Feldkirchen | FE |
| Hermagor | HE |
| St. Veit an der Glan | SV |
| Spittal an der Drau | SP |
| Völkermarkt | VK |
| Wolfsberg | WO |

Beispiele aus dem laufenden Netz: `AT-WO-Koralpe`, `AT-WO-St.Ulrich`, `AT-MD-FFHz-R`, `AT-W-1110-MG25-REP`, `AT-MD-2482-Wienerst`

Für Kärnten also etwa `AT-SP-Speikkogel`, `AT-VI-Dobratsch`, `AT-K-Zentrum`.

Das Schema gilt für **alle** Nodes an festen Standorten – Repeater, Room Server und Observer gleichermaßen. Die Rolle steht nicht im Namen, sie ergibt sich aus der Firmware und ist beim Analyzer ohnehin sichtbar.

Was nicht hilft: `Heltec V3`, `ThinkNode M6`, `Repeater1`. Davon stehen mehrere auf der Karte und keiner weiß, wer dahintersteckt.

## 3. Funkparameter

```
set radio 869.618,62.5,8,5
```

Reihenfolge: **Frequenz, Bandbreite, Spreading Factor, Coding Rate**

**Frequenz, Bandbreite und SF müssen exakt stimmen** – 869,618 MHz / 62,5 kHz / SF8. Wer hier abweicht, ist für alle anderen unsichtbar.

**Die Coding Rate ist die Ausnahme.** Sie steht im LoRa-Header jedes Pakets, der Empfänger liest sie dort aus. Sender und Empfänger müssen sie deshalb **nicht** gleich haben. Geräte mit CR5 und CR8 verstehen einander problemlos.

Praktisch heißt das:

| CR | Fehlerkorrektur | Sendezeit |
|---|---|---|
| 5 | weniger | **kürzer** |
| 8 | mehr | länger |

Auf Repeatern ist **CR5** die bessere Wahl: Das spart rund **40 % Airtime** gegenüber CR8 – dasselbe Duty-Cycle-Budget reicht damit für deutlich mehr Pakete. Bei sehr schwachen Verbindungen kann CR8 einzelne Pakete retten, die sonst verloren gehen; im Regelbetrieb überwiegt der Sendezeitvorteil klar.

Mehr → [Funkeinstellungen](/netz/einstellungen)

## 4. Path Hash Mode

```
set path.hash.mode 1
```

MeshCore kennzeichnet Wegpunkte in den Paketen mit einem gekürzten Hash. Die Einstellung legt fest, wie lang der ist:

| Wert | Hash-Länge |
|---|---|
| 0 | 1 Byte |
| **1** | **2 Byte** |
| 2 | 3 Byte |

Mit einem Byte gibt es bei wachsendem Netz Kollisionen – zwei verschiedene Nodes bekommen denselben Hash, und die Wegfindung greift daneben. Zwei Byte machen das ausreichend unwahrscheinlich, ohne die Pakete spürbar zu verlängern.

Der Preis sind größere Pakete und damit weniger mögliche Hops:

| Hash-Länge | maximale Hops |
|---|---|
| 1 Byte | ca. 64 |
| **2 Byte** | **ca. 32** |
| 3 Byte | ca. 21 |

32 Hops sind in einem Netz unserer Größe reichlich – der Kollisionsschutz wiegt schwerer.

Repeater leiten Pakete mit 2 und 3 Byte, die von Companions kommen, ohne zusätzliche Einstellung weiter. Es gibt dafür nichts zu konfigurieren.

> **Auf Repeatern und Companions gleich setzen.** Es bringt nichts, wenn nur eine Seite mit 2 Byte arbeitet.
{.is-warning}

## 5. Owner Info

Die Owner Info ist das, was andere über deinen Repeater lesen, wenn sie ihn im Netz finden. Sie beantwortet: Was steht da, wie ist es aufgebaut, und wen erreiche ich damit.

Im österreichischen Netz hat sich dieses Format eingebürgert:

```
set owner.info 📌 Dach 12m|📻 RAK 4631|📡 5dBi|🔋 5,2 Ah 5W ☀️|🌐 Regions aktiv|✉ t.me/deinkontakt
```

Ein `|` wird zum Zeilenumbruch, du setzt also mehrere Zeilen in einem Befehl.

| Symbol | Was hineingehört |
|---|---|
| 📌 | **Standort und Höhe** – Dach, Balkon, Garten, Mast, dazu die Höhe |
| 📻 | **Endgerät** – RAK 4631, Heltec T114, SenseCAP Solar-Node, ThinkNode M6 … |
| 📡 | **Antenne** – Typ und Gewinn, z. B. 5 dBi |
| 🔋 | **Stromversorgung** – Akkukapazität und Panel, z. B. `5,2 Ah, 5W ☀️` = Solarbetrieb |
| 🌐 | **Regionen** – sind welche gesetzt? Siehe Punkt 11 |
| ✉ | **Erreichbarkeit** – wie erreicht man dich, Telegram, Mail, Rufzeichen |

Ohne Owner Info steht auf der Karte ein anonymer Node, den niemand zuordnen und bei Störungen niemand ansprechen kann.

## 6. Position

```
set lat 46.6030
set lon 13.6720
```

Ohne Position erscheint der Repeater nicht sinnvoll auf der [Karte](/netz/karte), und niemand kann einschätzen, welches Gebiet er abdeckt. Bei einem festen Standort gibt es keinen Grund, sie wegzulassen.

## 7. Advert-Intervalle

Zwei getrennte Einstellungen:

```
set advert.interval <Minuten>        # lokal, Zero-Hop
set flood.advert.interval <Stunden>  # netzweit, Flood
```

| Einstellung | Erlaubter Bereich | Bedeutung |
|---|---|---|
| `advert.interval` | 60–240 Minuten, oder 0 | nur direkte Nachbarn hören es |
| `flood.advert.interval` | 3–168 Stunden, **bei uns ≥ 47** | läuft durchs ganze Netz |

**Frisch geflashte Repeater senden alle 2 Minuten einen lokalen Advert**, damit man sie beim Aufbau findet. Sobald du das Intervall manuell setzt, schaltet die Firmware diesen Startmodus ab. Lass ihn nicht aus Versehen laufen – das ist Dauerfeuer.

Empfehlung für einen fertig aufgebauten Repeater:

```
set advert.interval 0
set flood.advert.interval 47
```

Der lokale Advert bringt an einem festen Standort wenig – aus. Beim Flood-Advert ist **47 Stunden die Untergrenze**, das ist zugleich die Werkseinstellung. Häufiger bringt nichts: Ein Repeater, der einmal bekannt ist, bleibt bekannt. Jeder Flood-Advert beschäftigt dagegen jeden Repeater im Netz.

> Jeder Flood-Advert beschäftigt **jeden** Repeater im Netz. Kurze Intervalle skalieren nicht.
{.is-warning}

## 8. Weiterleitung

```
set repeat on
```

Muss an sein, sonst ist es kein Repeater. `set repeat off` schaltet die Weiterleitung ab – nützlich zum Testen, nicht im Betrieb.

## 9. Sendeleistung

```
set tx 22
```

Angabe in dBm. 22 dBm sind rund 158 mW – die üblichen Module liefern das.

> Der rechtliche Grenzwert von 500 mW ist **e.r.p., also inklusive Antennengewinn**. Mit einer Richtantenne kann die Reserve schnell aufgebraucht sein → [Rechtliches](/recht)
{.is-warning}

## 10. Multi-Acks

```
set multi.acks 1
```

Sorgt dafür, dass Direktnachrichten **zweimal** bestätigt werden statt einmal. Geht die erste Bestätigung auf dem Rückweg verloren, kommt die zweite an – der Absender sieht dann korrekt, dass seine Nachricht angekommen ist, statt sie unnötig zu wiederholen.

> **Der Wert zählt die *zusätzlichen* ACKs, nicht die Gesamtzahl.**
>
> | Wert | ACKs gesamt |
> |---|---|
> | 0 | 1 (Werkseinstellung) |
> | **1** | **2** |
>
> Gültig sind nur 0 und 1. Ein `set multi.acks 2` wird zwar angenommen, beim nächsten Neustart aber auf 1 zurückgesetzt – die Firmware begrenzt den Wert beim Laden der Einstellungen.
{.is-warning}

Geprüft an `meshcore-dev/MeshCore`, Commit `03b6ef4` vom 28.07.2026: `getExtraAckTransmitCount()` liefert diesen Wert, und die offizielle CLI-Doku nennt als gültige Werte 0 und 1.

Nach dem Setzen einmal `get multi.acks` prüfen.

## 11. Regionen

Regionen begrenzen, wie weit geflutete Pakete laufen. Ein Paket mit dem Scope `at-ktn` wird von Repeatern weitergereicht, die diese Region erlauben – und von anderen verworfen. Das hält Kärntner Verkehr im Wesentlichen in Kärnten, statt ihn durch ganz Österreich zu schicken.

Ohne Regionen läuft jedes Flood-Paket bis zum Hop-Limit durchs ganze erreichbare Netz. In einem wachsenden Netz ist das die Hauptquelle unnötiger Sendezeit.

Verfügbar ab Firmware **1.10**.

### Region oder Scope?

Die beiden Begriffe werden gern verwechselt, sind aber zwei verschiedene Dinge:

| | |
|---|---|
| **Region** | Eigenschaft der **Infrastruktur**. Fest im Repeater hinterlegt und legt fest, welche Gebiete er durchlässt |
| **Scope** | Routing-Tag, der einem **Paket beim Senden** mitgegeben wird |

Der Repeater vergleicht den Scope eines ankommenden Pakets mit seinen Regionen und entscheidet danach, ob er es weiterreicht. Regionen konfigurierst du einmal am Gerät, Scopes entstehen bei jedem Paket neu.

### Welche Regionen für Kärnten

Ein Repeater in Kärnten hat üblicherweise diese Einträge, alle auf **Flood Allowed**:

| Region | Bedeutung |
|---|---|
| `*` | Pakete **ohne** Region-Scope |
| `at` | Österreich |
| `at-ktn` | Kärnten |
| `at-ktn-<bezirk>` | Bezirk, z. B. `at-ktn-wo` für Wolfsberg |
| `at-sued` | Süd-Verbund |

Am einfachsten geht das in der App unter **Manage Regions** – jeder Eintrag lässt sich einzeln auf „Flood Allowed" stellen.

### Über die CLI

Bestand ansehen:

```
region
region get at-ktn
```

Region anlegen und Fluten erlauben:

```
region put at-ktn at
region allowf at-ktn
region save
```

`region put <name> [parent]` legt an, der zweite Parameter ist die übergeordnete Region. Ohne Angabe hängt sie unter der Wildcard `*`.

Heimatregion und Standard-Scope für selbst erzeugte Pakete:

```
region home at-ktn-wo
region default at-ktn
```

> **`region save` nicht vergessen.** Änderungen gelten sonst nur bis zum nächsten Neustart.
{.is-warning}

Eine Region blockieren geht mit `region denyf <name>`. Auf der Wildcard `*` gesetzt bedeutet das: Pakete ohne Region-Scope werden verworfen.

---

## 12. Kontrolle

```
get name
get radio
get path.hash.mode
get advert.interval
get flood.advert.interval
get owner.info
```

Nach dem Setzen einmal alles zurücklesen. Tippfehler in der Frequenz fallen sonst erst auf, wenn wochenlang niemand den Repeater hört.

## Optional

```
set loop.detect moderate    # off | minimal | moderate | strict
set rxdelay <s>
set txdelay <faktor>
set radio.rxgain <n>
clock sync
```

`loop.detect` erkennt im Kreis laufende Pakete. Bei dichter werdendem Netz sinnvoll.


## Danach

- Auf der [Karte](/netz/karte) nachsehen, ob der Repeater auftaucht
- In [Repeater](/repeater) eintragen, wer ihn betreibt und was er abdeckt
- [Best Practises](/best-practises) lesen

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Rollen](/rollen) · [Repeater konfigurieren](/repeater/konfiguration) · [Observer](/observer) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

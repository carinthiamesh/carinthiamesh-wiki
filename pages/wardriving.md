# Wardriving

> **Für die Abdeckung in Kärnten gibt es einen einfacheren Weg: [CoreDrive RX](/coredrive).** Die App hört mit, wo du welchen Repeater empfängst, und die Karte des Netzes sammelt alles ein, ohne Observer in der Nähe und ohne Fremddienst. Diese Seite beschreibt die andere Richtung: senden und prüfen, ob man dich hört.
{.is-success}

> **Fahren und dabei messen, wie weit das Netz wirklich reicht.** Du nimmst dein Funkgerät ins Auto, das Handy sendet alle paar hundert Meter ein kurzes Signal, und am Ende steht auf einer Karte, wo Empfang war und wo nicht.
{.is-info}

Der Name kommt aus den Neunzigern, als Leute mit dem Laptop durch die Stadt fuhren und WLAN-Netze aufzeichneten. Gemeint ist heute dasselbe Prinzip: **messen statt schätzen.**

## Warum das etwas bringt

Die häufigste Frage im Netz ist: *Komme ich von dort aus rein?* Darauf gibt es bisher zwei Antworten, und beide sind unbefriedigend.

**Rechnen.** Der [`!sicht`-Befehl](/meshbot#funkstrecken-prüfen-sicht) legt eine Sichtlinie über das Geländemodell und sagt, ob ein Berg im Weg steht. Das ist nützlich, aber es rechnet auf dem **nackten Boden**. Wald, Häuser und Masten stehen nicht im Modell. „Frei" heißt dort: der Berg steht nicht im Weg — nicht: die Verbindung steht.

**Probieren.** Hinfahren, `!ping` tippen, schauen ob was zurückkommt. Ehrlich, aber mühsam, und das Ergebnis kennt nur der, der dort war.

Wardriving ist der dritte Weg: **Es misst die Wirklichkeit und schreibt sie für alle auf.** Nicht was das Höhenmodell erlaubt, sondern was durch Wald, Regen und Häuserzeilen tatsächlich ankommt — und zwar an tausend Punkten statt an einem.

Was man damit beantworten kann:

| Frage | Wie Wardriving sie beantwortet |
|---|---|
| **Wo sind die Löcher?** | Weiße Flecken auf der Karte sind ungemessen, rote sind gemessen und tot. Erst der Unterschied macht die Planung ehrlich |
| **Lohnt ein Repeater an diesem Punkt?** | Vorher hinfahren und messen, statt Hardware auf Verdacht auf einen Berg zu tragen |
| **Bringt die neue Antenne was?** | Dieselbe Strecke zweimal fahren, vorher und nachher |
| **Deckt der Repeater das ab, was er soll?** | Das Versprechen aus der [Repeaterliste](/repeater#repeater-im-carinthiamesh) gegen die Messung halten |
| **Ist das Tal versorgt oder nur die Straße?** | Auf 300 m genau, in der Detailansicht auf 100 m |

> **Für Nicht-Techniker in einem Satz:** Es ist wie eine Handy-Netzabdeckungskarte, nur dass sie niemand kauft — sie entsteht dadurch, dass Leute mit eingeschaltetem Gerät herumfahren.
{.is-info}

## Wie es abläuft

1. **Gerät koppeln.** Handy verbindet sich per Bluetooth mit dem Funkgerät
2. **Losfahren.** Die App schickt alle paar hundert Meter ein kurzes, verschlüsseltes Signal mit der GPS-Position ins Funknetz
3. **Repeater leiten weiter**, wie bei jeder anderen Nachricht auch
4. **Beobachter-Nodes hören mit** und melden jeden Empfang übers Internet an einen Server
5. **Karte färbt sich ein** — wenige Minuten später ist die Strecke sichtbar

Entscheidend ist Schritt 4. **Ohne Beobachter bleibt die Karte leer**, egal wie viel gefahren wird. Für Kärnten ist das erledigt — der Beobachter läuft, die Region [klu.meshmapper.net](https://klu.meshmapper.net/) steht seit dem 17. August 2026. [Wie es aufgesetzt ist](#wie-es-aufgesetzt-ist), weiter unten.

---

## Die zwei Apps

Es gibt zwei ernstzunehmende Wege, und sie lösen unterschiedliche Probleme.

| | **MeshMapper** | **Meshcore-Wardrive** |
|---|---|---|
| Plattform | Android, iOS, Web | nur Android |
| Karte | gemeinsame Community-Karte | eigene, lokal oder selbst gehostet |
| Braucht Internet | ja, für den Upload | nein, läuft offline |
| Braucht Beobachter im Gebiet | ja — **für Kärnten erledigt** | nein |
| Lizenz | proprietär, kostenlos | GPL-3.0, quelloffen |
| Reif? | im Betrieb, viele Regionen | Beta (1.0.42, Juli 2026) |
| Gut für | Erreichbarkeit im ganzen Netz prüfen | Blindzonen suchen, Standorte planen |

### MeshMapper

Der Community-Standard. [meshmapper.net](https://meshmapper.net/) zeigt eine gemeinsame Karte, aufgeteilt in Regionen mit eigener Adresse — Wien liegt auf `vie.meshmapper.net`, Linz auf `lnz.meshmapper.net`. Die Kennung ist der **IATA-Flughafencode** der Region.

- **Android:** [Play Store](https://play.google.com/store/apps/details?id=net.meshmapper.app)
- **iOS:** [App Store](https://apps.apple.com/us/app/meshmapper/id6758073991)
- **Web:** [mesh-map.pages.dev/wardrive](https://mesh-map.pages.dev/wardrive) (nur Chrome und Edge, Safari kann kein Web-Bluetooth)
- **Anleitung:** [wiki.meshmapper.net](https://wiki.meshmapper.net/), [Kurzeinstieg](https://mesh-map.pages.dev/howto)

Die App misst nicht nur, ob dein Signal ankam, sondern ob es **zurückkam**. Das ist der wichtige Unterschied: Ein Signal, das den Repeater erreicht, aber dessen Weiterleitung du nicht mehr hörst, ist keine Verbindung — es ist ein halber Draht.

#### Was die Farben auf der Karte bedeuten

Die Karte liegt in einem Raster von **300 × 300 m**, in der Detailansicht **100 × 100 m**. Liegen mehrere Messungen in einer Zelle, gewinnt die beste.

| Farbe | Kürzel | Bedeutung |
|---|---|---|
| **Grün** | BIDIR | Beide Richtungen bestätigt — hier funktioniert es wirklich |
| **Cyan** | DISC | Repeater hat auf eine gezielte Anfrage geantwortet |
| **Orange** | TX | Gesendet, aber keine Weiterleitung gehört — halber Draht |
| **Violett** | RX | Fremden Verkehr gehört, selbst nichts gesendet |
| **Grau** | DEAD | Repeater hat empfangen, aber nicht weitergeleitet |
| **Rot** | DROP | Nichts angekommen, kein Repeater hat reagiert |

Grün ist das Ziel. **Orange ist die interessanteste Farbe** — dort steht ein Repeater in Hörweite, aber die Verbindung trägt nicht zurück. Das ist meist ein Antennen- oder Aufstellungsproblem, kein Standortproblem, und oft billig zu beheben.

#### Betriebsarten

| Modus | Was er tut | Wann |
|---|---|---|
| **Hybrid** | wechselt zwischen gezielter Abfrage und Kanalnachricht, Mindestabstand 25 m, pausiert im Stehen | **Voreinstellung**, bester Kompromiss |
| **Passiv** | nur Nachbarschaftsabfragen ohne Hop, alle 30 s | **Wenn du das Netz nicht belasten willst** |
| **Trace** | pingt einen einzelnen Repeater gezielt an | Antennenausrichtung, einen Standort prüfen |
| **Manuell** | ein Ping auf Knopfdruck | schneller Test an einem Punkt |
| **Aktiv** | nur Kanalnachrichten alle 15–60 s | veraltet, Hybrid ist besser |

Hybrid braucht auf den Repeatern **Firmware 1.10 oder neuer**, einzelne Funktionen **1.14.0 oder neuer**.

### Meshcore-Wardrive

Der Gegenentwurf von [mintylinux auf GitHub](https://github.com/mintylinux/Meshcore-Wardrive-Android): eine Android-App, die alles lokal macht. GPS im Hintergrund, Anbindung ans Funkgerät per USB oder Bluetooth, Abdeckung wird auf einer OpenStreetMap-Karte zusammengefasst. Hochladen ist freiwillig, eine [eigene Karte](https://github.com/mintylinux/meshwar-map) kann man selbst betreiben.

**Der Vorteil: keine Abhängigkeit.** Kein Backend, kein fremder Server, keine Region, die erst freigeschaltet werden muss. Man installiert die APK, fährt los und hat am Abend eine Karte.

**Der Preis:** Die App arbeitet über die Nachbarschaftsabfrage. Sie zeigt, welcher Repeater von wo aus **hörbar** ist — sie beweist nicht, dass eine Nachricht durchs ganze Netz kommt. Für Standortsuche reicht das, für „ist Klagenfurt von hier erreichbar" nicht. Version 1.0.42 ist als Beta gekennzeichnet.

---

## Sendezeit: der ehrliche Haken

> **Wardriving flutet das Funknetz.** Jeder Ping im Hybrid- oder Aktiv-Modus wird von **jedem** Repeater weitergeleitet — genau wie eine normale Nachricht. Alle 25 Meter einer.
{.is-warning}

Das steht im Widerspruch zu der Regel, nach der bei uns sonst alles gebaut ist: [Sendezeit ist das knappste Gut](/meshbot#warum-der-bot-manchmal-schweigt). Der Bot antwortet höchstens zwölf Mal in zehn Minuten und schweigt lieber, als eine Absage zu funken. Ein Wardriver im Auto erzeugt in derselben Zeit ein Vielfaches davon.

Daraus folgt kein Verbot, aber ein paar Regeln:

- **Vorher auf `#at-ktn` ankündigen.** Wer eine Stunde lang das Netz belegt, sagt vorher Bescheid
- **Nicht zu mehreren gleichzeitig.** MeshMapper begrenzt das je Region selbst, aber Absprache ist billiger als eine technische Sperre
- **Passiv-Modus, wenn es nur um Repeater-Standorte geht.** Der flutet gar nicht
- **Nicht zur Hauptzeit.** Abends, wenn auf den Kanälen geredet wird, ist die schlechteste Zeit
- **Kurze Strecken, gezielt.** Eine Fahrt durchs verdächtige Tal bringt mehr als planloses Herumfahren

## Datenschutz

Was über Funk geht und was zum Server geht, ist nicht dasselbe:

- **Über Funk** läuft nur ein **anonymes Kürzel**, nicht deine Position. Wer mitlauscht, sieht nicht, wo du bist. Es gibt eine Einstellung „Broadcast My Coordinates", die das ändert — sie ist standardmäßig **aus**
- **Zum Server** gehen GPS-Position, Signalwerte und der **öffentliche Schlüssel deines Geräts** — eine dauerhafte, eindeutige Kennung. Verschlüsselt per HTTPS
- **Auf der Karte** erscheint deine Fahrt als Abdeckung, nicht als Bewegungsprofil mit Namen
- Bestenlisten kann man abschalten, eigene Daten im Portal löschen oder per Mail löschen lassen. Abdeckungsdaten bleiben sonst dauerhaft gespeichert

Wer das nicht will, nimmt Meshcore-Wardrive — dort verlässt nichts das Handy.

---

## Kärnten ist angemeldet

> **Seit 17. August 2026 gibt es die Region: [klu.meshmapper.net](https://klu.meshmapper.net/).** Der Beobachter meldet, die Kette steht. Was fehlt, ist jemand, der fährt.
{.is-success}

Die Karte füllt sich nicht von selbst. **Wardriving-Pings kommen aus der App, nicht vom Beobachter** — der hört nur zu. Solange niemand mit laufender App unterwegs ist, bleibt das Abdeckungsraster leer. Repeater-Marker tauchen dagegen von allein auf, weil der Beobachter auch den normalen Netzverkehr meldet.

**Für die erste Fahrt reicht:** App installieren, Companion-App trennen (MeshCore kann nur eine BLE-Verbindung), in der Wardriving-App koppeln, Hybrid-Modus, losfahren. Vorher auf `#at-ktn` kurz Bescheid sagen.

### Wer die Region betreut

| Admin | Kontakt |
|---|---|
| **OE8YML** | [t.me/oe8yml](https://t.me/oe8yml) · oe8yml@rednil.at |
| **JhoGraessl** | [t.me/JhoGraessl](https://t.me/JhoGraessl) |

An sie wenden, wenn etwas auf der Karte nicht stimmt. Regionsadmins können mehr, als man vermutet:

- **Repeater richtigstellen** — Position sperren, damit sie nicht wandert, Status setzen, doppelte Repeater-IDs auflösen, einen Standort von Hand eintragen, der sich nicht selbst meldet
- **Falsche Messungen löschen** — einzelne Pings oder alles einer Fahrt, etwa nach einem Test mit falscher Sendeleistung
- **Zahl gleichzeitiger Wardriver begrenzen**, damit sich niemand das Netz zustellt
- **Regionsgrenze, Kanäle und Hop-Byte-Länge** ändern
- **Sehen, ob die Observer melden** — online, veraltet oder weg

Wenn also ein Repeater an der falschen Stelle steht oder eine Fahrt Unsinn eingefärbt hat: nicht wegdiskutieren, sondern melden. Das ist in zwei Minuten korrigiert.

### Wie es aufgesetzt ist

Für alle, die einen zweiten Beobachter anbinden oder verstehen wollen, was da läuft.

**Region:** Code `KLU` — ein IATA-Code muss es sein, und Klagenfurt ist der einzige Flughafen im Land. Das Gebiet ist trotzdem **ganz Kärnten**, nicht bloß der Zentralraum: Die Grenze kam als GeoJSON aus der OpenStreetMap-Relation `ISO3166-2=AT-2` ins Formular, 923 Punkte, 9517 km². Mittelpunkt `46.77393, 13.91753`, der Flächenschwerpunkt des Landes. Dass eine Region ein ganzes Bundesland sein darf, zeigt Vorarlberg — das läuft unter `HOH`, dem Code des Flugfelds Hohenems.

**Beobachter:** Die passende Software lief schon. Der Container `meshcore-bridge`, der bei uns ohnehin lief, **ist** `meshcore-packet-capture`, also genau das Projekt, das MeshMapper als Beobachter dokumentiert. Er hing bereits am lokalen Mosquitto und an `mqtt.carinthiamesh.com`; MeshMapper kam als dritter Broker dazu. Die Software zählt die Broker ab `MQTT1` durch und bricht beim ersten fehlenden `PACKETCAPTURE_MQTT<n>_ENABLED` ab — **die Nummern müssen also lückenlos bleiben**.

| Einstellung | Wert |
|---|---|
| Server | `mqtt.meshmapper.net` |
| Port | `443` |
| Transport | WebSockets |
| TLS | ja, mit Zertifikatsprüfung |
| Anmeldung | MeshCore Auth Token |
| Token-Audience | `mqtt.meshmapper.net` |
| IATA | `KLU` |

**Es gibt nichts zu beantragen und keine Zugangsdaten zu holen.** Der Node signiert das Token selbst mit seinem Ed25519-Schlüssel („on-device signing"), Owner-Key und Mailadresse kommen aus den globalen `PACKETCAPTURE_OWNER_*`-Werten. Veröffentlicht wird unter `meshcore/KLU/<public_key>/packets`.

Angebunden ist derzeit **`AT-VL-Nötsch-ObsBot`**. Empfohlen sind zwei bis drei an verschiedenen Orten — Nötsch hört das Gailtal und nach Slowenien gut, den Zentralraum und das Lavanttal weniger. Wer einen zweiten Standort betreibt, nimmt denselben Block.

> **Reihenfolge, falls jemand das anderswo nachbaut:** Beobachter anbinden → prüfen, ob die Verbindung steht → dann erst die Region beantragen. Ein Antrag ohne bestätigte MQTT-Verbindung wird nach drei Tagen automatisch gelöscht.
{.is-info}

## Einen Standort für einen neuen Repeater finden

Dafür ist die zweite App gedacht, und der Grund liegt darin, dass sie **etwas anderes misst**. [CoreDrive RX](/coredrive#einen-standort-für-einen-neuen-repeater-finden) tut dasselbe und trägt das Ergebnis zusätzlich auf unsere gemeinsame Karte ein.

MeshMapper prüft, ob eine Nachricht durchs ganze Netz kommt. Dazu braucht es die volle Kette: Ping → Repeater → Beobachter → Internet → Karte. Meshcore-Wardrive fragt stattdessen nur: **Welchen Repeater höre ich von hier aus?** Das beantwortet das Gerät selbst, sofort, ohne dass irgendwer mithören muss. Deshalb braucht diese App keine Region, keinen Beobachter und kein Internet.

Und genau diese Frage ist die richtige, wenn ein Standort gesucht wird:

> **Ein neuer Repeater nützt nur, wenn er selbst das bestehende Netz erreicht.** Er muss ja irgendwo anhängen — ein Repeater, den niemand hört, versorgt niemanden.

In Hermagor steht kein Repeater. Fährt man dort mit der App herum, sieht man, an welchen Stellen man **trotzdem noch einen bestehenden** hört — etwa von einer Kuppe aus die Göriacher Alm. Das sind die Kandidaten: dort gibt es Anschluss ans Netz *und* Sicht ins Tal darunter. Wo nichts antwortet, kann man bauen was man will, es hängt an nichts.

[`!sicht`](/meshbot#funkstrecken-prüfen-sicht) rechnet dasselbe aus dem Höhenmodell — aber auf dem nackten Boden, ohne Wald und Häuser. Die App misst es stattdessen. Am besten beides: rechnen, welche Kuppen überhaupt in Frage kommen, dann hinfahren und nachmessen.

**Wo das gerade gebraucht wird:** In Feldkirchen und Hermagor steht kein einziger Repeater → [Lückenliste](/repeater#lücken)

## Zum Nachlesen und Anschauen

- [MeshMapper Wiki](https://wiki.meshmapper.net/) — die vollständige Dokumentation, inklusive Bildschirmfotos aller App-Ansichten
- [Betriebsarten im Detail](https://wiki.meshmapper.net/app_wardriving_modes/) · [Farben und Raster](https://wiki.meshmapper.net/visuals/) · [Datenschutz](https://wiki.meshmapper.net/privacy/)
- [MeshCore Wardriving — MeshMapper](https://www.youtube.com/watch?v=WlCpPShSOu8) (Video, englisch)
- [ESTMesh: Wardriving & MeshMapper](https://wiki.estmesh.ee/en/docs/meshcore/wardriving) — estnische Anleitung, gut gemacht, inklusive Sendeleistung und Sitzungsfreigabe
- [NodakMesh: MeshMapper Guide](https://nodakmesh.org/blog/meshmapper-wardriving-coverage-guide) · [Boston Mesh](https://bostonme.sh/docs/MeshCore/meshcore-wardrive/)
- [Meshcore-Wardrive auf GitHub](https://github.com/mintylinux/Meshcore-Wardrive-Android) · [MeshCore Ninja](https://meshcore.ninja/software/meshcore-wardrive/)

> **Bildschirmfotos fehlen hier noch.** Sinnvoll wären vier: die Kartenansicht mit eingefärbtem Raster, der Verbindungsbildschirm mit dem gekoppelten Gerät, die Betriebsart-Auswahl und eine gefahrene Strecke aus Kärnten. Die macht am besten, wer zuerst fährt — fremde Bildschirmfotos hier einzubinden wäre rechtlich unsauber und würde brechen, sobald die andere Seite etwas ändert.
{.is-warning}

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

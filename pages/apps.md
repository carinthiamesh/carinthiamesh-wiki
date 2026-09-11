# Apps fürs Handy

> Das Funkgerät kann alles außer bedienen. Dafür ist die App da: Sie zeigt Kontakte, Kanäle und Nachrichten, das Gerät macht den Funk. Verbunden sind die beiden per Bluetooth.
{.is-info}

Es gibt inzwischen **vier** ernstzunehmende Apps für MeshCore, und sie unterscheiden sich stärker, als man vermutet — in Lizenz, Plattform und dem, was sie an Werkzeugen mitbringen.

## Kurz gesagt

**Nimm die offizielle MeshCore-App.** Sie läuft auf allem, kann alles Wichtige, ist auf Deutsch und kostet nichts. Für den Einstieg gibt es keinen Grund für etwas anderes.

Die anderen drei sind Antworten auf besondere Wünsche:

- Du willst **quelloffen** → MeshCore Open
- Du hast ein **T-Deck oder T-Pager** und willst es ohne Handy betreiben → MeshOS
- Du bist auf **iOS** und hast Ärger mit Bluetooth oder brauchst Diagnosewerkzeuge → MeshCore One

## Die vier im Vergleich

| | **MeshCore** | **MeshCore Open** | **MeshOS** | **MeshCore One** |
|---|---|---|---|---|
| Wer | Liam Cottle | zjs81 | Andy Kirby | Avi0n |
| Rolle | **die offizielle App** | quelloffene Alternative | für Standalone-Geräte | iOS-Spezialist |
| Android | ja | ja | ja | **nein** |
| iOS | ja | ja | angekündigt | ja, ab iOS 18 |
| Rechner | macOS, Windows, Linux, Web | macOS, Windows, Linux, Web | — | iPadOS |
| Lizenz | proprietär | **MIT**, quelloffen | proprietär | **GPLv3**, quelloffen |
| Kosten | kostenlos | kostenlos | App kostenlos, Gerätelizenz 8 £ | kostenlos |
| Bezug | App Store, Play Store, Web | Play Store, GitHub, Obtainium | Play Store, APK | TestFlight, IPA |
| Anbindung | BLE, USB, WLAN | BLE, USB, TCP | BLE, WLAN, USB | BLE, WLAN |

> **Android-Nutzer haben drei Möglichkeiten, nicht vier.** MeshCore One ist ausschließlich für Apple-Geräte geschrieben, in Swift. Eine Android-Fassung ist nicht angekündigt und wäre eine komplette Neuentwicklung, kein Portieren.
{.is-warning}

## Die einzelnen

### MeshCore — die offizielle App

Der Maßstab, an dem sich die anderen messen. Läuft auf jeder Plattform, deutschsprachig, und bringt Werkzeuge mit, die über das Nachrichtenschreiben hinausgehen: Karten mit Abdeckungswerkzeugen, Sichtlinienanalyse, Auswertung der Telemetrie.

Sie ist **proprietär**, aber kostenlos nutzbar. Wer damit kein Problem hat, ist hier richtig aufgehoben.

**Bekannte Schwäche:** Auf iOS berichten Nutzer wiederholt von instabilen Bluetooth-Verbindungen, die stundenlang unbemerkt abreißen. Genau daran setzt MeshCore One an.

### MeshCore Open — quelloffen, sonst ähnlich

Ein Flutter-Client unter **MIT-Lizenz**, also die freieste der vier Lizenzen. Kann im Kern dasselbe — Nachrichten, Kanäle, Karten, Repeaterverwaltung, Pfadverfolgung — und läuft ebenfalls überall, inklusive Web.

Für alle, denen quelloffen wichtig ist: Der Quelltext liegt offen, man kann selbst bauen, und der Bezug geht über Play Store, GitHub oder Obtainium.

### MeshOS — für Geräte ohne Handy

Der andere Ansatz: MeshOS macht aus einem **LilyGO T-Deck oder T-Pager** ein eigenständiges Funkgerät mit Tastatur und Offline-Karten — kein Handy nötig. Die Android-App verwaltet daneben deine MeshCore-Geräte.

Zur Lizenz, weil dazu Falsches im Umlauf ist: **Die App ist seit Version 1.0.10 kostenlos**, ohne Lizenz, ohne Freischaltung. Die **8 £ gelten für die Gerätefirmware** auf T-Deck, T-Pager oder T-Display P4 — einmalig je Gerät, kein Abo.

Erwähnenswert außerdem: Sie kommt ohne Google-Dienste aus und zeigt als einzige die Multibyte-Pfade durchgehend an.

### MeshCore One — nur Apple, dafür mit Werkzeug

Ein junger, quelloffener iOS-Client unter **GPLv3**, erster Commit im Dezember 2025. Braucht iOS oder iPadOS 18.

Er nutzt den nativen Bluetooth-Stack von Apple statt einer plattformübergreifenden Zwischenschicht — das ist der Grund, warum ihn iOS-Nutzer mit Verbindungsproblemen ausprobieren. Dazu Werkzeuge, die sonst fehlen: ein Empfangsprotokoll, echte Fresnelzonen-Analyse und einen direkten Zugriff auf die Kommandozeile eines **Repeaters** – nicht auf die des eigenen Handgeräts, siehe [unten](#kommandozeile-nur-für-repeater-nicht-fürs-handgerät).

> **Fairerweise dazu:** Der Quelltext ist zu großen Teilen KI-erzeugt und hat keine öffentliche Sicherheitsprüfung durchlaufen. Das Projekt ist ein halbes Jahr alt. Wer es einsetzt, sollte das wissen.
{.is-warning}

## Kommandozeile: nur für Repeater, nicht fürs Handgerät

Eine Verwechslung, die im Kanal regelmäßig auftaucht: **Dein eigenes Handgerät hat keine Kommandozeile.**

Ein Companion spricht über USB und Bluetooth ein **binäres Protokoll** mit festen Befehlen – Namen setzen, Position setzen, Funkparameter setzen, Kontakt hinzufügen. Es gibt keine Textkonsole, in die man `set` tippen könnte. Deshalb scheitern PuTTY, `config.meshcore.io` und die `Console` im Flasher an einem Companion, und das ist **kein Defekt** → [Firmware flashen](/flashen)

Die Kommandozeile, die du in den Apps siehst, gehört einem **anderen** Gerät: einem Repeater oder Room Server, bei dem du dich mit dem Admin-Passwort anmeldest. Die Befehle laufen dann über Funk dorthin. Das ist die *Remote-Verwaltung*, und sie ist der Grund, warum man einen Repeater am Berg nicht abbauen muss, um ihn umzukonfigurieren → [Repeater Setup Guide](/repeater-setup)

| | Eigenes Handgerät | Fremder Repeater / Room Server |
|---|---|---|
| Kommandozeile | **nein**, Menüs in der App | **ja**, nach Login mit Admin-Passwort |
| Weg | Bluetooth oder USB, binäres Protokoll | über Funk |
| Was du einstellst | Name, Position, Funkparameter, Kontakte | alles über `set`, siehe Setup Guide |

**Alle vier Apps können diese Remote-Verwaltung**, unterschiedlich komfortabel. [MeshCore One](#meshcore-one-nur-apple-dafür-mit-werkzeug) wird dafür oft genannt, weil es den Zugriff am direktesten anbietet – gemeint ist aber auch dort der Repeater, nicht das Handgerät in der Hosentasche.

> **Ausnahme für Bastler:** Es gibt `meshcore-cli`, ein Kommandozeilenwerkzeug für den Rechner, das sich per BLE, USB oder TCP mit deinem Companion verbindet. Auch das ist keine Konsole *im* Gerät – das Werkzeug übersetzt seine eigenen Befehle in dasselbe binäre Protokoll. Für Repeater reicht es die entfernte Konsole durch.
{.is-info}

## Am Rechner statt am Handy

**Ja, zwei der vier laufen auch am Desktop** — die offizielle MeshCore-App und MeshCore Open, beide für **macOS, Windows und Linux**. MeshOS und MeshCore One nicht: Das eine ist Android, das andere Apple-mobil.

Dazu gibt es beide **im Browser**, ohne Installation: die offizielle unter [app.meshcore.nz](https://app.meshcore.nz/), MeshCore Open ebenfalls als Webfassung.

Der Haken liegt nicht bei der App, sondern beim Weg zum Gerät:

| Weg | Geht am Rechner | Voraussetzung |
|---|---|---|
| **USB** | am zuverlässigsten | Kabel, Companion-Firmware |
| **WLAN/TCP** | ja | Node im WLAN, Port 5000 → wie beim [Observer](/observer) |
| **Bluetooth** | je nach Rechner | eingebautes BLE, das der Rechner auch hergibt |

> **Im Browser geht Bluetooth und USB nur mit Chrome oder Edge.** Die dafür nötigen Schnittstellen des Browsers gibt es in Safari und Firefox nicht — dort bleibt die Webfassung ohne Verbindung zum Gerät. Das ist keine Eigenheit der App, sondern des Browsers.
{.is-warning}

**Wofür der Rechner sich lohnt:** längere Nachrichten tippen, Repeater über die Kommandozeile konfigurieren, Karten in Ruhe anschauen. Fürs Mitnehmen bleibt das Handy — der Node hängt ja am Funk, nicht am Bildschirm.

## Von einer App zur anderen wechseln

**Das meiste musst du gar nicht mitnehmen — es liegt im Gerät, nicht in der App.**

Die App ist nur die Oberfläche. Kontakte, Kanäle, die Identität deines Nodes samt Schlüssel und die Einstellungen stecken im Companion selbst. Koppelst du eine andere App an dasselbe Gerät, ist alles da → [Kontaktliste](/kontakte#wo-die-einstellung-wirklich-lebt)

| Was | Liegt wo | Beim Appwechsel |
|---|---|---|
| Kontakte, Kanäle, Schlüssel | **Gerät** | bleibt |
| Einstellungen wie Auto-Add | **Gerät** | bleibt |
| Gespeicherte Pfade je Kontakt | **Gerät** | bleibt |
| **Nachrichtenverlauf** | **App** | **weg** |

**Der Verlauf ist der wunde Punkt.** Er liegt in der Datenbank der jeweiligen App, und ein gemeinsames Austauschformat gibt es nicht. Die offizielle App kann ihre SQLite-Datenbank seit Version 1.43.0 als Datei ausgeben — gedacht zum Archivieren und für die Fehlersuche, **nicht** zum Einspielen in eine andere App.

Für den Weg **MeshCore → MeshCore One** gibt es dafür seit August 2026 ein Werkzeug aus dem CarinthiaMesh: [mc1migrator](/mc1migrator). Es rechnet die ausgegebene Datenbank in das Sicherungsformat von MeshCore One um, im Browser, ohne dass Daten irgendwo hochgeladen werden.

Für alle anderen Richtungen gilt weiterhin: alte App vorerst installiert lassen. Sie kann den Verlauf weiter anzeigen, auch ohne gekoppeltes Gerät.

**Einzelne Kontakte gehen doch von Hand.** MeshCore kennt dafür eine URI:

```
meshcore://<hex-kodiertes Advert-Paket>
```

Kontakt teilen, die Zeichenkette in die Zwischenablage, in der anderen App über „Add Contact from Clipboard" einlesen. Das funktioniert app-übergreifend, weil darin schlicht das Advert steckt — dieselbe Information, die auch über Funk kommt.

> **Vorher die alte App trennen.** Zwei Apps gleichzeitig am selben Gerät gehen nicht, es ist nur eine Bluetooth-Verbindung möglich. Wer das übersieht, hält die neue App für kaputt.
{.is-warning}

## Was die Wahl sonst noch beeinflusst

**Ein Gerät, eine Verbindung.** MeshCore verträgt **nur eine Bluetooth-Verbindung gleichzeitig**. Wer zwischen zwei Apps wechseln will, muss die eine trennen, bevor die andere koppelt. Das ist keine Macke der Apps, sondern der Firmware — und die häufigste Ursache dafür, dass eine App „nicht verbindet" → [Wardriving](/wardriving), wo dasselbe auftritt.

**Anbindung über WLAN oder USB** braucht eine Firmware, die das kann. Beim Companion-Build ist der TCP-Port 5000 offen — darüber hängt auch der [Observer](/observer). Auch hier gilt eine Grenze: Ein Companion nimmt **zwei** gleichzeitige TCP-Verbindungen an, mehr nicht.

**Apps ersetzen keine Rolle.** Welche App du nimmst, ändert nichts daran, ob dein Gerät Companion, Repeater oder Room Server ist — das entscheidet die Firmware → [Rollen](/rollen)

## Quellen

- [MeshCore-Companion-Apps im Überblick](https://mesh-sn.de/news/detail/meshcore-companion-apps-im-ueberblick-meshcore-meshos-und-meshcore-one-fuer-ios-und-android) — MeshCore Sachsen, 7. April 2026. Der ausführliche deutschsprachige Vergleich der drei Apps, auf dem diese Seite größtenteils beruht
- [Companion Apps](https://cascadiamesh.org/companion-apps/) — CascadiaMesh, führt MeshCore One als reinen iOS-Client
- [MeshCore Open auf GitHub](https://github.com/zjs81/meshcore-open) · [meshcoreopen.org](https://meshcoreopen.org/) — Lizenz MIT, Plattformen, Anbindungen
- [MeshOS](https://meshcore.co.uk/meshos.html) · [Releases](https://github.com/andymux/meshos-releases/releases) — Gerätelizenz 8 £; die App ist laut Anmerkung zu v1.0.10 kostenlos
- [MeshCore im Play Store](https://play.google.com/store/apps/details?id=com.liamcottle.meshcore.android) · [im App Store](https://apps.apple.com/us/app/meshcore/id6742354151)
- [Companion App 1.43.0](https://meshcore.at/en/news/app-1-43-0) — Datenbankausgabe zum Archivieren
- [Kontakte in MeshCore Open](https://meshcoreopen.org/docs/contacts/) — `meshcore://`-URI, Import über die Zwischenablage, Speicherung im Gerät

> **Der Vergleich von mesh-sn ist an einem Punkt überholt.** Er führt MeshOS als kostenpflichtig mit 8 £ und Version 0.4.3. Die Android-App ist seit v1.0.10 kostenlos, das Lizenzprodukt dafür gibt es im Shop nicht mehr; die 8 £ betreffen nur noch die Gerätefirmware. Stand dieser Seite: 22. August 2026.
{.is-info}

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

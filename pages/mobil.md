# Mobil und portabel

> Unterwegs funkt MeshCore nach denselben Regeln wie zu Hause. Was sich ändert, ist nicht die Physik, sondern der gespeicherte Weg zu deinen Kontakten.
{.is-info}

## Kurzantwort: ja, das geht

MeshCore ist für bewegliche Nutzung gebaut. Genau dafür gibt es die Rollentrennung: Fest stehen nur [Repeater](/repeater) und [Room Server](/room-server). Der [Companion](/companions), also dein Handgerät, darf sich bewegen, so viel er will.

Das ist ein Kernunterschied zu Meshtastic. Dort leitet jedes Gerät weiter, auch das in deiner Jackentasche. Bewegt sich ein solches Gerät, ändert sich die Wegführung für alle anderen mit. Bei MeshCore bleibt die Infrastruktur stehen, egal wo du gerade bist → [Rollen](/rollen)

## Warum es unterwegs trotzdem hakt

Der Stolperstein ist nicht die Abdeckung. Es ist der **gespeicherte Pfad**, den dein Gerät pro Kontakt merkt.

So läuft eine Unterhaltung ab:

1. Die erste Nachricht an einen neuen Kontakt geht als **Flood** durchs Netz. Jeder Repeater, der sie hört, gibt sie weiter.
2. Die Gegenstelle antwortet und schickt dabei mit, über welche Repeater deine Nachricht gelaufen ist.
3. Dein Gerät speichert diese Kette als Pfad zu diesem Kontakt.
4. Ab jetzt sendet es **direkt** über genau diese Repeater. Alle anderen ignorieren das Paket. Das spart Sendezeit im ganzen Netz und ist der Grund, warum MeshCore so sparsam ist.

Der Haken kommt beim Standortwechsel. Der gespeicherte Pfad beschreibt den Weg von deinem **alten** Standort aus. Stehst du zwanzig Kilometer weiter, hört der erste Repeater in der Kette dich nicht mehr. Die Nachricht geht ins Leere.

> Das Gerät merkt das nicht sofort. Es probiert den bekannten Weg, wartet auf eine Bestätigung, versucht es erneut. Erst nach mehreren Fehlversuchen fällt es auf Flood zurück und lernt den Weg neu.
>
> Laut MeshCore-FAQ schlägt eine Nachricht nach **drei Versuchen** fehl. Beim letzten Versuch setzt die App den Pfad zurück und sendet als Flood. Das ist die Werkseinstellung und lässt sich in den App-Einstellungen abschalten.
{.is-info}

**Merksatz:** Ein Teil der gefühlten Funklöcher ist kein Funkloch, sondern veralteter Routing-Zustand.

Das betrifft **nur Direktnachrichten** — Kanalnachrichten fluten immer und kennen keinen gespeicherten Pfad. Warum eine DM über mehrere Hops dadurch spürbar zäher wird, mit Zahlen → [Direktnachrichten](/kanaele#warum-sie-über-mehrere-hops-zäh-werden)

Kritisch wird das erst in der Kombination aus Bewegung und viel Verkehr. Wenn viele Nutzer gleichzeitig unterwegs sind und dabei laufend senden, brechen ständig Pfade, jeder Neuaufbau kostet einen Flood, und das Band füllt sich mit Kollisionen. Genau deshalb gilt MeshCore als schlechte Grundlage für Anwendungen, die permanent Positionsdaten senden. Für einzelne Wanderer oder Portabelbetrieb ist das kein Thema.

## Was du dagegen tust

**Nach einem größeren Standortwechsel den Pfad zurücksetzen.** In der App lässt sich der gespeicherte Pfad je Kontakt löschen. Danach sucht das Gerät beim nächsten Senden wieder von selbst. Das erspart dir die drei Fehlversuche.

<!-- TODO: Exakte Beschriftung für das Zurücksetzen des Pfads in MeshCore Android/iOS/Web und in MeshOS prüfen und hier eintragen. Aus der offiziellen Doku nicht belegbar, deshalb bewusst neutral beschrieben. -->

**Am neuen Standort einen Zero-Hop Advert senden.** Damit weiß die Nachbarschaft, dass du da bist. Einen Flood Advert nur dann, wenn du wirklich netzweit gefunden werden musst, denn der beschäftigt jeden Repeater in Kärnten → [Companions](/companions#adverts)

**Bei Fahrt bleibt häufiges Fluten unvermeidbar.** Wenn sich der erste erreichbare Repeater alle paar Minuten ändert, hilft kein Trick: Jeder neue Kontaktversuch kostet einen Flood durchs Netz. Das ist Sendezeit, die allen anderen fehlt. Also bewusst testen, nicht im Minutentakt, und lieber gezielt an ein paar Punkten anhalten als durchgehend senden → [Best Practises](/best-practises)

**Fußgängertempo und stationärer Portabelbetrieb sind unproblematisch.** Wer wandert, mit dem Rad unterwegs ist oder das Gerät am Gipfel auspackt und dort eine Stunde stehen bleibt, hat mit alledem kaum zu tun. Ein Pfad, der einmal passt, hält.

## Messen statt raten

Ping und Chat beantworten nur eine Frage: kommt an oder kommt nicht an. Für eine brauchbare Abdeckungsmessung ist das zu wenig, weil du nicht siehst, wie knapp es war.

### Pfadverfolgung statt Ping

MeshCore kann den Weg zu einem Ziel Hop für Hop verfolgen und liefert dabei den **SNR je Abschnitt**. Damit siehst du nicht nur, dass die Verbindung steht, sondern auch, welcher Repeater in der Kette die schwache Stelle ist. Das ist der Unterschied zwischen "geht" und "geht, aber der zweite Hop hängt an drei Dezibel".

<!-- TODO: Exakte Beschriftung der Pfadverfolgung in den Apps prüfen (MeshCore Android/iOS/Web, MeshOS). Auf Protokollebene existiert die Funktion, die Bezeichnung in der Oberfläche ist nicht belegt. -->

### Adverts passiv mitloggen

Der elegantere Weg: gar nichts senden, nur zuhören. Notiere für jedes empfangene Advert den Zeitstempel, das Prefix des Absenders und den SNR.

Das hat drei Vorteile:

- Es kostet **keine Sendezeit**, also kein Duty-Cycle-Problem
- Es stört niemanden, du kannst beliebig lange messen
- Du bekommst Werte von allen Repeatern, die dich erreichen, nicht nur von einem

Wer das automatisiert haben will, findet im [Observer](/observer) die fertige Variante für einen festen Standort.

### In Reserve denken, nicht in geht oder geht nicht

Ein SNR-Wert allein sagt wenig. Interessant ist der Abstand zur Grenze, ab der das Funkverfahren nichts mehr entschlüsseln kann. Bei **SF8** liegt diese Demodulationsgrenze bei etwa **-10 dB**.

Misst du also -3 dB, hast du rund 7 dB Reserve. Misst du +3,75 dB, sind es rund 14 dB. Mit dieser Zahl lassen sich Standorte und Routen miteinander vergleichen, auch wenn beide "funktionieren".

| Gemessener SNR | Reserve bei SF8 | Bewertung |
|---|---|---|
| +5 dB und mehr | 15 dB und mehr | stabil, verträgt Wetter und Bewegung |
| +3,75 dB | rund 14 dB | stabil |
| 0 dB | rund 10 dB | brauchbar, noch Luft nach unten |
| -3 dB | rund 7 dB | grenzwertig, einzelne Pakete fallen aus |
| -7 dB | rund 3 dB | sehr wackelig, nur bei Ruhe verlässlich |
| -10 dB | keine | Demodulationsgrenze |

> Diese Einteilung ist eine **Faustregel**, keine Messvorschrift. Die tatsächliche Grenze hängt von Hardware, Störumgebung und Paketlänge ab. Sie taugt zum Vergleichen, nicht zum Abnehmen.
{.is-warning}

Wer auf SF7 wechselt, verliert rund 2,5 dB Empfindlichkeit, die Grenze rückt also nach oben → [Funkeinstellungen](/netz/einstellungen)

### Mit GPS wird daraus eine Karte

Loggst du zusätzlich die **Position** mit, entsteht aus den Messwerten eine echte Abdeckungskarte: wo welcher Repeater mit welcher Reserve zu hören war. Das ist die Grundlage, um Löcher im Netz zu belegen statt zu vermuten. Die App dafür heißt [CoreDrive RX](/coredrive) und trägt alles auf unsere gemeinsame Karte ein.

Solche Rohdaten sind in der Telegram-Gruppe ausdrücklich willkommen, auch unaufbereitet. Lieber eine Textdatei mit Zeitstempeln als gar nichts → [Mitmachen](/mitmachen)

## Unbekannte Repeater in der App

Taucht in der App ein Eintrag wie `<Unbekannter Repeater 0e6c>` auf, ist das **normal und kein Fehler**.

Die Nachricht ist über einen Node gelaufen, dessen Advert dein Gerät nie empfangen hat. Bekannt ist dann nur das Prefix des öffentlichen Schlüssels, also weder Name noch Standort noch ein Pfad dorthin. Dein Gerät zeigt ehrlich an, was es weiß: dass da einer war.

Das löst sich von selbst, sobald ein Advert dieses Nodes bei dir ankommt oder du den Kontakt importierst. Dann wird daraus ein regulärer Eintrag mit Namen.

> **Bitte solche Prefixe in der Telegram-Gruppe posten.** So können wir zuordnen, was zum Kärntner Netz gehört und was aus Nachbarregionen hereinkommt. Gerade an den Rändern, Richtung Steiermark, Salzburg, Slowenien und Italien, ist das interessant → [Node-Karte](/netz/karte)

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

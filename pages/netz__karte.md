# Node-Karte

**[map.carinthiamesh.com](https://map.carinthiamesh.com/)** zeigt das Netz live: Nodes, Repeater, Kanäle und den Verkehr darauf.

## Was die Karte zeigt

- **Nodes** mit Position, Rolle und letzter Aktivität
- **Kanäle** und wie viel darauf läuft
- **Pfade und Hops** – über welche Repeater eine Nachricht gelaufen ist
- **Verlauf** – wann ein Node zuletzt gehört wurde

Nützlich vor allem für zwei Fragen: *Ist hier überhaupt Empfang?* und *Wo fehlt noch ein Repeater?*

## Wie ein Knoten auf die Karte kommt

Die Karte ist kein Verzeichnis, in das man sich einträgt. Sie zeigt, **was tatsächlich jemand gehört hat** — und zwar über diese Kette:

1. **Dein Gerät sendet etwas, das dich identifiziert.** Ein Advert reicht; es trägt deinen Schlüssel, deinen Namen und, falls gesetzt, deine Position.
2. **Repeater tragen es weiter**, gegebenenfalls über mehrere Zwischenstationen.
3. **Am Ende der Kette steht ein Observer** — ein Gerät, das alles Gehörte mitschreibt und an die Karte meldet. In Kärnten gibt es davon sechs, Stand 3. September — wer das gerade ist, steht unter [Wer gerade mitschreibt](/observer#wer-gerade-mitschreibt).

Was ein Observer ist und wie man einen betreibt → [Observer](/observer). Der dritte Punkt ist der entscheidende, und er wird oft falsch verstanden: **Du musst nicht in Reichweite eines Observers stehen.** Es genügt, dass dein Paket über Umwege bei einem ankommt. `AT-SP-Sachsenburg Rep.` im oberen Drautal wurde am 2. September von keinem Observer direkt empfangen und steht trotzdem mit aktuellem Zeitstempel auf der Karte — seine Adverts finden über die Kette im Tal ihren Weg.

### Was du sicherstellen solltest

**Die Funkeinstellungen.** Wer auf der falschen Frequenz sendet, wird von niemandem gehört und landet folglich auch nicht auf der Karte. Das ist mit Abstand die häufigste Ursache → [Funkeinstellungen](/netz/einstellungen)

**Ein Advert-Intervall.** Frisch geflashte Geräte senden anfangs alle zwei Minuten und danach unter Umständen gar nicht mehr. Ohne Advert kennt die Karte weder deinen Namen noch deine Position — du tauchst dann bestenfalls als namenloses Kürzel in einem Pfad auf. Einmal `set advert.interval` setzen genügt — am Repeater über die Konsole → [Repeater Setup Guide](/repeater-setup), am Handgerät in der App → [Companions](/companions)

**Einen Namen nach dem Schema.** `AT-<Bezirk>-<Ort>` sorgt dafür, dass du in den Kärntner Auswertungen auftauchst und nicht durch jeden Filter fällst → [Namensgebung](/best-practises#namensgebung)

**Regelmäßigkeit.** Die Karte hält einen Knoten **sieben Tage**. Wer länger nichts von sich hören lässt, verschwindet — auch wenn das Gerät weiter am Mast hängt.

Wer schon auf der Karte steht, ist in der [Repeaterliste](/repeater#repeater-im-carinthiamesh) mit Betreiber und Hardware nachgetragen — dort gehört ein neuer Standort auch hinein, denn das weiß die Karte nicht.

### Wenn du nicht auftauchst

Der Reihe nach: Funkeinstellungen prüfen, ein Advert von Hand auslösen, ein paar Minuten warten. Erscheinst du dann immer noch nicht, hört dich niemand — dann geht es nicht um die Karte, sondern um den Standort → [Kein Empfang?](/empfang) und [Verbindungen messen](/messen)

### Was die Zahlen neben deinem Knoten bedeuten

Weniger, als man denkt. Die Weiterleitungszahl der Karte vermischt zwei Dinge: wie viel du wirklich weitergetragen hast, und wie oft ein Observer dich direkt gehört hat. Wer neben einem Observer steht, sieht deshalb größer aus. Nachgerechnet steht das unter [Das Netz in Zahlen](/repeater-auswertung) — dort auch, welche Größen stattdessen etwas aussagen.

Verschwindet dein Knoten später wieder, meldet das die [Netzwache](/netzwache) — sie beobachtet dieselbe Karte und schlägt an, wenn ein etablierter Knoten über sechs Stunden still ist.

**Ein zusätzlicher Observer ist der wirksamste Beitrag zu einem schärferen Bild.** Sechs Stück für ganz Kärnten heißt: aus Klagenfurt, Villach, Hermagor, Völkermarkt und Feldkirchen hört niemand direkt mit. Wer einen dorthin stellt, wo keiner ist, verbessert das Bild für alle → [Observer einrichten](/observer)

## Was auf der Karte sichtbar ist

> Positionen, Node-Namen und der Inhalt offener Kanäle sind für jeden im Web einsehbar. Wenn du deine genaue Position nicht öffentlich haben willst, setze sie nicht — das Gerät funktioniert auch ohne, es fehlt dann nur der Punkt auf der Karte.
{.is-warning}

## Kanäle im Netz

Regelmäßig aktiv im österreichischen Netz: `Public`, `#austria`, `#test`, `#vienna`, `#bot`.

Unser Kärnten-Kanal ist **`#at-ktn`** → [Kanäle](/kanaele)

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

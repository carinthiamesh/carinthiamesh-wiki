# Kein Empfang? Der Reihe nach

> Diese Seite ist eine **Leiter**: der Reihe nach von oben nach unten abarbeiten. Bleib beim ersten Schritt stehen, der nicht sauber durchgeht, und behebe ihn dort. Alles danach wäre Folgefehler – und die Suche an der falschen Stelle kostet die meiste Zeit.
{.is-info}

Die häufigste Ursache ist nicht die Lage und nicht die Hardware. Es sind die Funkparameter. Deshalb stehen die ganz vorn — und die Lage, um die sich die meisten Diskussionen drehen, erst danach.

---

## Schritt 1 — Stimmen die Funkparameter?

Ein Node mit falschem Preset ist **taub, ohne eine einzige Fehlermeldung**. Er verbindet sich sauber mit der App, zeigt Batterie und Uptime, empfängt nur eben nie etwas.

Preset **EU/UK Narrow**, AT-weit:

| Parameter | Wert |
|---|---|
| Frequenz | **869.618 MHz** |
| Bandbreite | **62.5 kHz** |
| Spreading Factor | **SF8** |
| Coding Rate | **8** |

```
set radio 869.618,62.5,8,8
```

Frequenz, Bandbreite und Spreading Factor **müssen übereinstimmen**. Die Coding Rate nicht – sie steht im LoRa-Header, der Empfänger liest sie dort. Deshalb laufen Repeater mit CR5 problemlos neben CR8-Geräten.

**Der mit Abstand häufigste Fehler:** die alten Werkseinstellungen 869,525 MHz / 250 kHz / SF11. Wer die stehen lässt, hört im CarinthiaMesh nichts und wird von niemandem gehört.

Ebenfalls prüfen:

- **Antenne angeschraubt?** Ohne Antenne senden zerstört den Sendeverstärker – und ein beschädigter Verstärker erklärt jede spätere Suche.
- **Regionen freigeschaltet**, alle auf „Flood Allowed": `*` · `at` · `at-ktn` · `at-ktn-<bezirk>` · `at-sued` · `europe`. In der CLI nicht auf `region save` vergessen. Was das bewirkt → [Regionen](/netz/einstellungen#regionen)
- **Kanal** vorhanden und richtig geschrieben → [Kanäle](/kanaele)

Details auf [Funkeinstellungen](/netz/einstellungen).

---

## Schritt 2 — Hörst du überhaupt jemanden?

Adverts sind der billigste Test: Sie kommen von selbst, du musst nichts senden.

Schau in die Kontaktliste der App. Tauchen dort mit der Zeit Repeater und Companions auf?

- **Ja, Kontakte kommen rein.** Dann empfängst du – das Problem liegt beim Senden oder beim Pfad. Weiter mit Schritt 5.
- **Nein, über Stunden nichts.** Zurück zu Schritt 1. Ist das Preset nachweislich richtig, ist es eine Frage von Aufstellung und Lage: Schritt 3 und 4.

> **Geduld einplanen.** Ein eingerichteter Repeater sendet sein Flood-Advert frühestens alle **47 Stunden**. Frisch geflashte Geräte melden sich in den ersten Minuten deutlich öfter, das täuscht. Ein leerer Bildschirm nach zehn Minuten heißt noch nichts.
{.is-info}

Wer in der Nähe überhaupt sein könnte, steht auf der [Node-Karte](/netz/karte) und in der [Repeaterliste](/repeater#repeater-im-carinthiamesh). Fehlst **du selbst** dort, ist das ein eigener Fall mit eigener Reihenfolge → [Wie ein Knoten auf die Karte kommt](/netz/karte#wie-ein-knoten-auf-die-karte-kommt)

---

## Schritt 3 — Gerät, Antenne, Aufstellung

Bevor du auf Gelände und Entfernung schaust: Die ersten Meter entscheiden oft mehr als die letzten zehn Kilometer. Ein Node kann an einem guten Standort taub sein, weil er falsch liegt.

### Die Antenne selbst

- **Senkrecht.** Im Mesh wird vertikal polarisiert. Eine liegende oder halb umgeknickte Antenne passt nicht zur Gegenstelle – Kreuzpolarisation kostet in der Praxis gut und gern 15 bis 20 dB. Das ist mehr, als die meisten Standortverbesserungen je bringen.
- **Die richtige Antenne.** Eine 433-MHz-Antenne an einem 868-MHz-Gerät sieht identisch aus und funktioniert nicht. Und: Im Mesh sind die Anschlüsse **RP-SMA**, nicht SMA – ein SMA-Stecker lässt sich zwar aufdrehen, die Innenleiter treffen sich aber nicht.
- **Fest angeschraubt.** Handfest, nicht nur aufgesteckt. Ein loser Übergang dämpft, bevor irgendetwas anderes wirkt.
- **Kein Sendeversuch ohne Antenne.** Das zerstört den Sendeverstärker – danach empfängt das Gerät oft noch, wird aber nicht mehr gehört.

### Was rundherum steht

- **Metall im Nahfeld.** Alles Leitende näher als eine Viertelwellenlänge – bei 868 MHz rund **9 cm** – verstimmt die Antenne oder legt sie praktisch kurz. Blechschrank, Heizkörper, Fensterrahmen aus Alu, Serverrack, Autodach: alles Kandidaten.
- **Gehäuse und Halterung.** Schon ein Gehäuse verschiebt die Resonanz um einige MHz. Kritisch wird es bei Gehäusen mit Metallanteil oder wenn der Akku direkt an der Antenne liegt.
- **Der eigene Körper.** Die Hand über der Antenne oder das Gerät in der Hosentasche dämpft deutlich. Für Messungen: hinlegen, nicht halten.
- **Höhe über Grund.** Direkt auf dem Boden oder auf der Fensterbank im Erdgeschoss ist der ungünstigste Platz. Ein Meter höher ist manchmal der ganze Unterschied.

### Die Wand dazwischen

Nicht jede Wand ist gleich. Zwei Fälle sind unangenehm, weil sie harmlos aussehen:

- **Beschichtete Wärmeschutzverglasung.** Die hauchdünne Metallschicht macht das Fenster zum Spiegel für Funk: im Bereich um 868 MHz typisch **25 bis 30 dB Dämpfung** – mehr als so manche Ziegelwand ([Messwerte von Vitro Architectural Glass](https://www.vitroglazings.com/media/1l1k3zcc/tech_doc_151.pdf)). Ein Node hinter modernem Fenster ist funktechnisch drinnen, nicht draußen.
- **Alukaschierte Dämmung und Stahlbeton.** Dieselbe Wirkung, aus demselben Grund. Wer im Keller oder unter einem Blechdach steht, funkt gegen einen Faradaykäfig.

### Das Gerät selbst

- **Firmware.** Repeater sollten auf **1.14.1 oder neuer** laufen; 1.14.0 hatte einen Advert-Fehler.
- **Duty Cycle.** Ab Werk steht er oft auf 50 %. Auf den europäischen Wert setzen: `set dutycycle 10`. Ist das Kontingent aufgebraucht, hält das Gerät Sendungen zurück – das sieht aus wie Funkstille, ist aber die eingebaute Bremse.
- **Stromversorgung.** Ein billiges USB-Netzteil kann zwei Dinge gleichzeitig: das Grundrauschen anheben und bei jeder Sendung die Spannung einbrechen lassen. Zum Prüfen: an einem anderen Netzteil oder am Akku betreiben.
- **Zwei Nodes nebeneinander.** Sendet der eine, ist der andere für diese Zeit blind. Wer mehrere Geräte am selben Platz betreibt, sollte für Tests eines abschalten.

> **Prüfmethode für alles in diesem Schritt: eine Sache ändern, dann messen.** Antenne senkrecht stellen und erneut ein Advert abwarten. Node vom Blech wegnehmen und erneut. Wer drei Dinge gleichzeitig ändert, weiß hinterher nicht, welches geholfen hat.
{.is-info}

---

## Schritt 4 — Line of Sight, ehrlich gerechnet

LoRa auf 868 MHz braucht **Sichtverbindung**. Nicht „ungefähr in die Richtung", sondern eine freie erste Fresnelzone zwischen deiner Antenne und der des Repeaters.

Such dir auf der Karte den nächstgelegenen Repeater und prüfe die Strecke. Entscheidend sind dabei drei Werte, die gern geschönt werden:

- **Deine echte Antennenhöhe.** Nicht die Dachfirsthöhe, sondern wo das Gerät wirklich liegt.
- **Die echte Position.** Innen am Fenster ist etwas anderes als auf dem Balkongeländer.
- **Das Gelände dazwischen.** Ein Hügel 300 m vor dir wirkt stärker als ein Berg 10 km entfernt.

Kommt dabei „geht sich knapp aus" heraus, ist es in der Praxis meist ein Nein. Steht ein klares Hindernis im Weg, hilft kein Neustart und keine andere Firmware – dann brauchst du einen anderen Standort oder mehr Höhe.

**Rechnen lassen statt schätzen:** Der Bot kann die Strecke im Funknetz durchrechnen, ohne Handynetz und ohne Karte:

```
!sicht 46.603101,13.671223 46.67191,13.89025
Sicht 18.4km: FREI, Fresnel 100% (enger bei km17.5, 1347m)
```

Er meldet `FREI`, `KNAPP` oder `BLOCKIERT` samt der Stelle, an der es eng wird — und er rechnet die Fresnelzone und die Erdkrümmung mit, nicht bloß die Sichtlinie. Wald und Häuser kennt das Höhenmodell allerdings nicht: `FREI` heißt „der Berg steht nicht im Weg", nicht „die Verbindung steht". Einzelheiten unter [MeshBot](/meshbot#funkstrecken-prüfen-sicht).

---

## Schritt 5 — Die Praxisprobe

> Welches Werkzeug wofür taugt — Trace, Ping, `neighbors`, `tempradio` — steht auf [Verbindungen messen](/messen).
{.is-success}

Rechnen ersetzt keine Messung. Setz eine Nachricht auf einem Kanal ab oder schick eine DM an einen erreichbaren Kontakt und sieh dir an, was zurückkommt.

**Was du dabei liest:**

- **ACK oder kein ACK** – bei Direktnachrichten die klarste Antwort, die das Netz gibt.
- **SNR.** Als Faustregel liegt die Demodulationsgrenze bei SF8 um **-10 dB**. Was knapp darüber hereinkommt, bricht bei Regen, Laub oder einem Meter Standortunterschied weg. Reserve heißt: deutlich darüber.

**Pfad zurücksetzen, wenn es einmal ging und jetzt nicht mehr.** Das Gerät merkt sich den Weg zum Gegenüber. Stimmt der nicht mehr, scheitern die Versuche. Nach **drei Fehlversuchen** verwirft die Firmware den Pfad selbst und flutet beim letzten Versuch – dieses Verhalten lässt sich in den App-Einstellungen abschalten, dann musst du von Hand zurücksetzen.

**Und dann der Standorttest:** dieselbe Nachricht noch einmal, aber vom Balkon oder aus dem Garten statt vom Fensterbrett. Zwei Meter entscheiden am Rand einer Abdeckungszone öfter als jede Einstellung.

---

## Schritt 6 — „Die Heatmap sagt, es müsste gehen. Tut es aber nicht."

Eine Heatmap ist eine **Vorhersage, kein Messwert**. Sie kann aus mehreren Gründen danebenliegen – und sie tut es fast immer in dieselbe Richtung: zu optimistisch.

**a) Grobe Geländedaten.** Die meisten Werkzeuge rechnen mit 30 bis 90 m Rasterauflösung. Ein Felsgrat, eine Geländekante oder eine Häuserzeile ist darin schlicht unsichtbar. Die Karte sieht freie Sicht, wo real ein Hindernis steht.

**b) Vegetation fehlt im Modell.** Wald dämpft 868 MHz massiv, nasser Sommerwald am stärksten. Kein gängiges Werkzeug rechnet Bäume ein. Die grüne Fläche auf der Karte kann in echt grüner Wald sein – und der frisst das Signal.

**c) Das Modell kennt deinen Node nicht.** Die Heatmap nimmt eine ideale Antenne im Freien in Rechenhöhe an. Deine liegt auf der Fensterbank, hinter Wärmeschutzverglasung – die dämpft wie eine dünne Wand – mit halb umgeknickter Antenne. Das kostet schnell den gesamten Reserverahmen, den die Karte einkalkuliert.

**d) Randbereiche sind Glückssache.** Am äußeren Rand einer Abdeckungszone ist die Vorhersage per Definition knapp. Dort entscheiden Wetter, Jahreszeit und zwei Meter Standortunterschied über Empfang oder nicht.

**e) Lokales Störrauschen.** PV-Wechselrichter, LED-Netzteile und Powerline-Adapter im Haus heben das Grundrauschen. Das Signal kommt an, geht aber im eigenen Lärm unter. Davon weiß die Heatmap nichts.

### Was tun bei „Heatmap grün, kein Empfang"

Zurück zu **Schritt 4**: Line of Sight noch einmal rechnen, diesmal mit ehrlichen Werten – echte Antennenhöhe, Innenposition. Danach **Schritt 5**: Ping vom Balkon oder aus dem Garten statt vom Fensterbrett.

- **Wandert der Empfang mit dem Standort**, war es Punkt a bis c.
- **Bleibt er auch draußen weg**, ist es eine Abdeckungslücke. Bitte an KÄRNTEN FUNKT melden, mit Koordinaten.

Genau diese Meldungen machen unsere [Coverage Map](https://map.carinthiamesh.com/#/rx-coverage) besser als jede Vorhersage. Messen kannst du selbst: [CoreDrive RX](/coredrive).

---

> **Die Heatmap zeigt, wo Empfang möglich wäre. Die Coverage Map zeigt, wo er wirklich ist. Im Zweifel gewinnt immer die Messung.**
{.is-info}

---

## „Schattet mich der Hügel ab? Dann hoffe ich auf den anderen Berg"

Diese Frage kommt in jeder Variante vor: *Der Rücken zwischen mir und dem Standort verdeckt die Sicht – hilft mir dann vielleicht ein anderer Berg?* Die Antwort ist fast immer: **möglich, aber das entscheidet die Geometrie, nicht die Hoffnung.**

**Abschattung ist lokal.** Der Hügel 500 m vor dir verdeckt mehr Himmel als der Berg 20 km hinter ihm. Deshalb liegen Funkloch und Traumlage manchmal zwei Straßen auseinander. Und deshalb ist die Frage nie „bin ich abgedeckt", sondern immer „**von welchem Standort aus** bin ich abgedeckt".

**Eine Heatmap gilt für genau einen Standort.** Die Karte für einen Berg sagt nichts darüber, was von einem anderen aus sichtbar ist. Wer in der Karte eines Standorts im Schatten liegt, kann von einem zweiten glatt frei liegen — anderer Winkel, anderer Horizont. Die tatsächliche Abdeckung des Netzes ist die **Summe aller Standorte**, nicht die beste Einzelkarte.

So gehst du vor:

1. Auf der [Node-Karte](https://map.carinthiamesh.com/) und in der [Repeaterliste](/repeater#repeater-im-carinthiamesh) alle Standorte sammeln, die in Frage kommen — **nicht den nächsten, sondern den sichtbarsten**.
2. Für jeden einzeln die Sichtlinie prüfen (Schritt 4). Ein Standort, der weiter weg, aber frei ist, schlägt den nahen hinter dem Rücken.
3. Bleibt keiner übrig: Du sitzt in einer echten Abdeckungslücke. Melden, mit Koordinaten.

### Was passiert, wenn niemand in Sicht ist

Hier scheiden sich die Erwartungen, deshalb offen gesagt:

> **Das hier ist kein Mobilfunknetz.** Es gibt keinen Anbieter, der Funklöcher schließt, kein Serviceversprechen und keine Störungshotline. Jeder Repeater steht auf einem Dach, einem Mast oder einer Alm, weil eine Privatperson ihn dort hinaufgetragen, montiert, mit Strom versorgt und bezahlt hat. Abdeckung entsteht dort, wo jemand sie gebaut hat — sonst nirgends.
{.is-warning}

Das ist keine Absage, sondern die Einladung: Eine Lücke schließt sich, sobald jemand einen Standort beisteuert. Manchmal reicht dafür ein Gerät auf dem eigenen Dachboden, das nebenbei ein halbes Tal mitnimmt.

- Standort im Kopf? → [Repeater Setup Guide](/repeater-setup) und die Standort-Checkliste auf [Repeater](/repeater)
- Kein eigener Standort, aber Zeit oder Material? → [Mitmachen](/mitmachen)
- Lücke gemeldet, mehr geht gerade nicht? Auch gut. Genau daraus entsteht die Liste der Standorte, die uns fehlen.

Ob an deiner Ecke schon jemand baut, steht unter [Geplant und im Aufbau](/repeater#geplant-und-im-aufbau). Dort tragen sich Standorte ein, lange bevor sie auf der Karte auftauchen.

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

# Was die Empfangskarte zeigt

> **Das ist keine Abdeckungskarte, sondern die Spur der Leute, die gefahren sind.** Eine Zelle ohne Farbe heißt *dort wurde nichts aufgezeichnet*, nicht *dort geht nichts*, und auch nicht sicher *dort war niemand*: Die App schreibt nur alle 15 Sekunden einen Messpunkt, bei Landstraßentempo bleiben dazwischen Kacheln ohne Punkt ([Warum Lücken bleiben](/coredrive#die-kacheln-im-einzelnen)). Seit dem 24.10. markiert die Karte außerdem schraffiert, wo jemand **durchgefahren ist und nichts gehört hat**. Auch das ist kein Beweis für fehlenden Empfang. Diese Seite liest die Messungen von [CoreDrive RX](/coredrive) und sagt dazu, was sich daraus ableiten lässt und was nicht.
{.is-warning}

**Stand: 24. Oktober 2026, abends.** Grundlage ist die Gemeinschaftskarte [Mobile RX coverage](https://map.carinthiamesh.com/#/rx-coverage) im Kärntner Ausschnitt. Seit der ersten Fassung am 23.10. hat sich der Bestand **mehr als verdreifacht**. Die Messungen sind erst wenige Tage alt, die Zahlen unten werden mit jeder Fahrt anders.

## Auf einen Blick

| | 23.10. | 24.10. |
|---|---:|---:|
| Zellen mit mindestens einem Treffer (je ca. 150 m) | 537 | **1684** |
| Empfänge insgesamt | rund 1450 | **rund 4500** |
| Teilnehmer, die etwas beigetragen haben | 16 | **20** |
| Verschiedene Knoten gehört | 58 | **69** |
| Kärntner Repeater und Room Server (Bezirkskürzel, in 7 Tagen auf der Karte) | 58 | **56** |
| davon in mindestens einer Zelle gehört | 41 | **46** |
| Befahrene Zellen, in denen nichts ankam (schraffiert) | 157 am Vormittag | **954** |

**Die Fläche ist immer noch klein.** 1684 Zellen sind nachgerechnet rund 37 km² (eine Zelle misst rund 0,022 km²), am 23.10. waren es gut 11 km². Zum Vergleich: Kärnten hat knapp 9500 km². Das sind etwa 0,4 Prozent der Landesfläche.

**Die Fenster-Auswahl (24 Stunden bis 30 Tage) lieferte am 23.10. identische Zahlen.** Heute nicht erneut geprüft. Auf Unterschiede zwischen den Fenstern ist nichts zu bauen.

## Drei Dinge, die man vor dem Lesen wissen muss

**1. Die Farbe ist das *beste* Signal, das dort je gehört wurde.** Nicht das typische. Eine grüne Zelle heißt: *einmal* kam hier ein Paket mit gutem SNR an. Von 1684 Zellen sind **1514 grün (90 %)**, 138 orange und 32 rot. Das liest sich fast zu gut, und es liegt daran, dass der Bestwert zählt und dass Leute dort messen, wo sie ohnehin fahren, oft in der Nähe eines Repeaters.

**2. Ein Messwert ist ein Mensch mit einem Gerät an einem Ort.** Ob der Companion im Auto lag, in der Jackentasche oder auf dem Armaturenbrett, steht nicht dabei. Ein schlechter Wert nahe an einem Repeater (siehe unten, Klagenfurt-Nord) ist deshalb ein Hinweis, kein Befund.

Wie groß der Unterschied sein kann, zeigt ein Hinweis aus der Runde: Der Teilnehmer mit den meisten Zellen (rund 40 % der Karte) fuhr mit **Außenantenne**. Die übrigen Messungen entstanden **vermutlich im Auto bei geschlossenem Dach**, das ist aber nicht belegt. Die Karte weiß es nicht und kann Treffer und Lücken nicht nach Gerät trennen. Dadurch ist offen, wie viele schraffierte und schwache Zellen eine Frage der Antenne sind und nicht des Netzes. Das gilt besonders dort, wo es viele Lücken gibt (Jauntal, Rosental, Klagenfurt).

**3. „Nicht gehört" heißt nicht „defekt".** 10 der 56 Einträge haben keinen Treffer, drei davon sind `Preitenegg` unter drei Namen am selben Ort (vermutlich Reflash-Dubletten). Bei den meisten fuhr schlicht niemand nah genug vorbei. Und selbst wer daneben steht, hört einen Repeater nur, wenn dieser gerade ein Advert sendet. Mehr dazu unter *Nachfragen* weiter unten.

## Wo gemessen wurde

Die Messungen verteilen sich inzwischen breiter. Grob gerasterte Kästen, die Zahlen überlappen am Rand leicht:

| Gebiet | Zellen mit Treffer | davon 3 oder mehr Repeater | schraffierte Zellen |
|---|---:|---:|---:|
| Lavanttal und Koralpe | 368 | 58 | 123 |
| Raum Klagenfurt | 361 | 74 | 209 |
| Villach, Gerlitzen, Faaker See | 347 | 24 | 156 |
| Völkermarkt und Jauntal | 251 | 19 | 207 |
| Nötsch bis Villach West | 89 | 19 | 23 |
| Spittal, Möll- und Drautal | 84 | 13 | 0 |
| Feldkirchen bis St. Urban | 81 | 17 | 63 |
| Gailtal und Lesachtal | 28 | 1 | 2 |

Gestern stand das **Lavanttal** allein für ein Drittel der Zellen. Jetzt sind es gut ein Fünftel, weil Klagenfurt, Villach und das Jauntal dazugekommen sind. **Spittal und das Mölltal haben sich seit gestern praktisch nicht bewegt** (84 statt 83 Zellen). Das ist weiter eine Folge der Fahrten Einzelner, nicht der Lage. Wer die Karte liest, sollte sich vor jeder Aussage fragen, ob dort wirklich gute Lage herrscht oder nur gute Datenlage.

## Wo es richtig gut ist

Die Orte, an denen **mehrere Repeater gleichzeitig** zu hören waren, sind die interessanteste Gruppe, weil sie zeigen, wo ein Ausfall nichts macht. Von 1684 Zellen haben **217 (13 %) drei oder mehr** Repeater, **38 Zellen fünf oder mehr**. Der Anteil ist gleich geblieben, die Menge hat sich verdreifacht:

| Ort | Repeater gleichzeitig | bestes SNR |
|---|---:|---:|
| Klagenfurt West (Emmersdorf) | 10 | 14,0 dB |
| Klagenfurt (drei weitere Zellen) | je 7 | 6,5 bis 10,8 dB |
| Nötsch | 7 | 13,8 dB |
| Wolfsberg Süd | 6 | 14,3 dB |
| Spittal | 5 | 7,0 dB |

Dazu nach der Ortstabelle unten: **Villach, Spittal, Möllbrücke, Bleiburg, Ferlach und Arnoldstein** sind dicht belegt (viele Zellen, mehrere Repeater, SNR über 11 dB). Wer dort wohnt, hat nach dieser Messung Auswahl.

> **Klagenfurt ist ein Sonderfall.** Dort stehen mehrere Repeater dicht beieinander, was die Spitzenwerte oben erklärt. Dieselbe Karte zeigt am Stadtrand einige der schwächsten Zellen, siehe nächster Abschnitt.
{.is-info}

## Wo es dünn ist

Hier steht, **was die Messung stützt, nicht was sie beweist.** Alle Entfernungen sind Luftlinie zum nächsten bekannten Kärntner Repeater. Insgesamt gibt es **170 schwache Zellen** (bestes SNR unter −5 dB), das sind 10 %.

| Gebiet | Was die Messung zeigt | Lesart |
|---|---|---|
| **Klagenfurt Nord (Annabichl bis Wölfnitz)** | Im Raster um 46,65 N, 14,30 O allein 13 schwache Zellen, `Annabichl` 2,4 km. In einem Kasten um das Stadtgebiet sind 55 von 356 Zellen schwach | Hier ist die Datenlage dicht, und die Schwäche zeigt sich trotzdem. Entweder lokale Abschattung oder schlechte Bedingungen beim Messen. **Nachmessen** |
| **Villach Ost bis Föderlach** | 28 von 253 Zellen in einem Kasten südöstlich des Stadtkerns schwach (−6 bis −12 dB), `Föderlach` steht 1 bis 5 km entfernt | Gleiches Muster wie in Klagenfurt. Warum, sagt die Karte nicht: Gelände, Gebäude und die Lage des Companions im Fahrzeug sind nicht zu trennen |
| **Wolfsberg Ost (St. Ulrich bis Koralpenfuß)** | Zellen bei 46,72–46,76 N, 14,82–14,87 O, 4–7 km vom nächsten Repeater. Meist nur `V3` und `Koralpe`, SNR bis etwa −12 dB | Das Tal wird von den Höhen bedient, am Boden ist das Signal dünn |
| **Lavanttal zwischen Hattendorf und Wisperndorf** | Zellen bei 46,90–46,91 N, 14,75 O, 7–8 km vom nächsten Repeater, gehört nur über `Petzen` und `V3`, bis −12,5 dB | An der Grenze des Empfangs |
| **Hermagor** | Weiterhin eine Zelle im Umkreis, nur `Dobratsch`, −5,8 dB. Nächster Repeater `Waidegg` 11 km | Hermagor wird derzeit über Ferne gehört. Keine Aussage zu `Waidegg`: dort wurde nichts gemessen |
| **Oberdrauburg, Greifenburg** | je eine Zelle, beide nur `Leppner Alm` (−2,5 und −4,8 dB) | Es reicht, aber knapp. Zwei Zellen sind keine Aussage über das Drautal |

Werte unter etwa −10 dB liegen an der Grenze dessen, was SF8 noch entschlüsselt. Einzelne Zellen mit −12 oder −13 dB sind mit Vorsicht zu lesen.

## Wo nichts ankam, und wie laut es ist

Die Karte kennt zwei Ebenen, die die erste Fassung nicht kannte ([Was die Kacheln bedeuten](/coredrive#die-kacheln-im-einzelnen)).

**Befahren, aber nichts gehört (schraffiert).** 954 Zellen. Zusammen mit den 1684 Zellen mit Treffer sind das 2638 befahrene Zellen, **36 % davon ohne Empfang**. Am Vormittag waren es 21 %. Keine Zelle steht in beiden Gruppen.

| Gebiet | schraffiert | mit Treffer | nächster Repeater |
|---|---:|---:|---|
| Völkermarkt und Jauntal | 220 | 212 | `WNB` 4,5 bis 8 km, `Oberburg-HDK` 6 km |
| Klagenfurt Nord (Annabichl bis Wölfnitz) | 101 | 193 | `Annabichl` 2,4 km |
| Klagenfurt Süd (Viktring) | 79 | 107 | `Viktring` 1,8 bis 2,2 km |
| Villach Ost (Föderlach) | 79 | 64 | `Föderlach` 3 bis 7 km |
| Lavanttal Nord (Preitenegg) | 57 | 73 | 4 bis 6 km |
| Rosental (Gurnitz bis Matzen) | 50 | 12 | `Gurnitz` 5 bis 7 km |

Grob gerasterte Kästen, am Rand überlappend. Was daran auffällt:

- **Die Lücken liegen jetzt weiter vom nächsten Repeater als die Treffer.** Median 4,7 km bei den schraffierten, 3,5 km bei den Zellen mit Treffer. Am Vormittag war der Unterschied noch nicht da (2,9 gegen 2,8 km). Die Entfernung erklärt damit einen Teil, aber nicht alles: Viktring liegt nur knapp 2 km vom Repeater.
- **874 von 954 schraffierten Zellen haben genau einen Messpunkt** (92 %). Bei einem Punkt alle 15 Sekunden ist das der Normalfall, wer eine Kachel durchfährt, liefert meist nur einen. Ein einziger Moment ohne Advert reicht für die Schraffur. Das ist schwach.
- **Das Rosental ist am deutlichsten:** 50 schraffierte gegen 12 Zellen mit Treffer. Dort fuhr offenbar jemand, der kaum etwas hörte. Ob das Gelände ist oder der Zeitpunkt, kann die Karte nicht sagen.
- **Viktring und Klagenfurt Nord** sind auffällig, weil dort Repeater nah stehen und die Lücken trotzdem zahlreich sind. Das stützt die Frage, ob dort etwas im Weg steht. Es beantwortet sie nicht.

**Rauschen (Ebene Noise).** 1687 Zellen mit 2460 Messpunkten. **1244 davon sind rot (laut, 74 %), 124 grün (ruhig, 7 %).** Das bleibt einseitig. Zwei Gründe gleichzeitig sind möglich: Das Band ist in Kärnten tatsächlich laut, oder die Geräte messen im Auto und in der Tasche und heben das Rauschen selbst. Die Karte unterscheidet das nicht. Die Schwelle der Karte (-108 dBm) stammt aus den Daten des Entwicklers.

| Ort (Zellen im Umkreis 3 km) | Median der Zellenwerte |
|---|---:|
| Klagenfurt (119) | -111 dBm |
| Bad St. Leonhard (40) | -109 dBm |
| Wolfsberg (27) | -106 dBm |
| Hermagor (2) | -114 dBm |
| Völkermarkt (17) | -97 dBm |
| Villach (43) | -78 dBm |

**Die Werte um Villach und Völkermarkt sind auffällig und vermutlich kein Bandrauschen.** Ein Grundrauschen von -78 dBm wäre kaum vereinbar mit Empfang von 13 dB SNR in derselben Gegend. Wahrscheinlicher misst ein einzelnes Gerät oder eine einzelne Fahrt etwas anderes als die übrigen. Das ist eine Vermutung, geprüft ist es nicht. Bis dahin sind die Ortsmediane dort nicht zu gebrauchen.

**Das Rauschen erklärt die schwachen Signalzellen nicht.** Wo die Karte schwaches Signal zeigt, ist der Rauschmedian -105 dBm (84 Zellen mit Wert), bei den starken -103 dBm (649 Zellen). Die starken Zellen sind sogar etwas lauter.

> **Was daraus folgt:** Für Viktring, Klagenfurt Nord, Föderlach und das Jauntal ist **eine zweite Fahrt zu einer anderen Tageszeit und mit anderem Gerät** mehr wert als jede Deutung. Zeigt sie wieder Schraffur, ist das ein echter Hinweis. Wer dort wohnt oder vorbeikommt, hilft der Karte damit mehr als mit der Hauptstraße.
{.is-info}

## Zwei Drittel der Zellen hängen an einem einzigen Repeater

| Repeater gleichzeitig gehört | Zellen | Anteil |
|---|---:|---:|
| 1 | 1088 | 65 % |
| 2 | 378 | 22 % |
| 3 oder mehr | 217 | 13 % |

Das ist das größte Einzelergebnis dieser Seite, und es ist **zweideutig**:

- **Wahrscheinlich ist es schlichter als es klingt.** Ein Companion hört nur Adverts und Weitergeleitetes, die ihn in dem Moment erreichen. Dass er in einer Zelle nur einen Repeater erwischt hat, heißt nicht, dass dort nur einer erreichbar ist.
- **Trotzdem ist es ein Hinweis.** Wo über Dutzende Zellen hinweg immer derselbe Name steht (`Gerlitzen` in Villach Nord, `Wisperndorf` im Gebiet Wisperndorf, `Gailtal 1` im Lesachtal, `Leppner Alm` im Gebiet der Leppner Alm), ist das ein Gebiet, in dem jemand **einen** Repeater weiß und keine Alternative gemessen hat.

> **Das ist keine Rangliste der Repeater.** Die Zeile oben beschreibt Gebiete, nicht Geräte. Wer in einem Gebiet allein dasteht, hat keinen Fehler gemacht, sondern oft den besten Standort gewählt. Die Debatte, ob Standorte „gebraucht werden", ist auf [Das Netz in Zahlen](/repeater-auswertung) geführt und beantwortet.
{.is-info}

## Orte: wo es Messungen gibt, wo nicht

Entfernung der Ortsmitte (ungefähr) zur nächsten Messzelle und was im Umkreis von 3 km gehört wurde.

**Gut belegt:** zehn oder mehr Zellen, mindestens drei Repeater

| Ort | Zellen im Umkreis | bestes SNR | Repeater gehört |
|---|---:|---:|---:|
| Klagenfurt | 96 | 14,0 dB | 14 |
| Villach | 82 | 13,3 dB | 8 |
| Wolfsberg | 58 | 12,3 dB | 4 |
| Bad St. Leonhard | 41 | 13,3 dB | 4 |
| Bleiburg | 27 | 12,5 dB | 6 |
| Ferlach | 27 | 12,3 dB | 6 |
| Arnoldstein | 27 | 11,8 dB | 6 |
| Spittal | 17 | 13,3 dB | 9 |
| Paternion | 12 | 11,3 dB | 4 |
| Möllbrücke | 11 | 13,5 dB | 6 |
| Völkermarkt | 10 | 11,5 dB | 9 |
| Griffen | 10 | 12,8 dB | 3 |

**Dünn belegt:** weniger als zehn Zellen oder weniger als drei Repeater

| Ort | Zellen im Umkreis | bestes SNR | Repeater gehört |
|---|---:|---:|---:|
| Kötschach-Mauthen | 5 | 11,8 dB | 1 |
| St. Paul | 3 | 0 dB | 2 |
| St. Veit | 2 | 14,0 dB | 3 |
| Hermagor | 1 | −5,8 dB | 1 |
| Lienz | 1 | 12,5 dB | 1 |
| Greifenburg | 1 | −4,8 dB | 1 |
| Oberdrauburg | 1 | −2,5 dB | 1 |

**Nicht gemessen:** nichts im Umkreis von 3 km

Feldkirchen · Friesach · Gmünd · Obervellach · Althofen · Bad Kleinkirchheim · Millstatt · Radenthein · Gurk · Eberstein · Winklern · Heiligenblut · Weißensee · Bad Eisenkappel · Metnitz · Steuerberg

Das sind **16 von 35 geprüften Orten**, gestern waren es 19. Völkermarkt, Bleiburg und Ferlach sind dazugekommen. Bei Millstatt (Repeater in 3 km) und Feldkirchen (7 km) steht ein Repeater in der Nähe. Hier ist nicht gesagt, dass es fehlt, sondern dass **niemand nachgemessen hat**.

> **Lienz.** Die einzige Zelle dort stammt von einem Knoten ohne Namen, der in Lienz selbst gehört wurde (12,5 dB). Kein Kärntner Repeater ist dort zu hören. Das passt zum Stand unter [Der Weg nach Lienz](/repeater#der-weg-nach-lienz), ist aber kein neuer Befund.
{.is-info}

## Wohin als Nächstes fahren

Die Lückenliste ist das, was diese Auswertung am meisten hergibt. Die Reihenfolge ist eine Einschätzung (zuerst die Orte mit schon vorhandenen, aber widersprüchlichen Zellen, dann die ganz leeren), nicht berechnet:

1. **Zweite Fahrt, wo schraffiert:** Klagenfurt Nord und Süd (Viktring), Villach Ost (Föderlach), Jauntal und Rosental. Dort ist schon befahren, und die Karte fragt nach einer zweiten Fahrt zu anderer Tageszeit und mit anderem Gerät.
2. **Feldkirchen und Steuerberg.** Völlig leer, nächster Repeater 7 bis 9 km.
3. **Hermagor und das Gitschtal.** Eine Zelle, nur ferne Repeater gehört. Gleichzeitig der Ort, wo man sehen würde, ob `Waidegg` den Ort versorgt.
4. **Millstatt, Radenthein, Bad Kleinkirchheim.** Zusammen die größte leere Fläche südlich des Millstätter Sees. Ein Repeater steht in 3 bis 5 km.
5. **Gurktal: Gurk, Althofen, Friesach, Metnitz.** Nächster bekannter Repeater 11 bis 12 km. Das größte leere Gebiet im Norden.
6. **Mölltal oberhalb Obervellach bis Heiligenblut.** Nichts gemessen, nächster Repeater `Sachsenburg` 16 km und mehr.
7. **Bad Eisenkappel und die Karawankenseite.** Nichts im Umkreis, nächster Repeater `Gablern` 14,5 km.
8. **Lesachtal und Gailtal westlich Kötschach.** Wenige Zellen, alle bei einem einzigen Repeater.

**Was diese Seite nicht sagt:** an welchen dieser Orte ein neuer Repeater gebaut werden soll. Eine leere Karte ist ein Auftrag zu messen, nicht ein Bauauftrag. Erst die Fahrt zeigt, ob die Lücke echt ist. Wer einen Standort plant, rechnet ihn zusätzlich mit dem Geländemodell nach ([`!sicht`](/meshbot#funkstrecken-prüfen-sicht)) und fragt den Betreiber in der Nachbarschaft, bevor er etwas Neues setzt.

## Wie weit hört man wirklich?

Aus den Zellen lässt sich ablesen, **wie weit entfernt ein Knoten noch gehört wurde.** Das ist die interessanteste Größe, weil sie nichts mit der Fahrtroute zu tun hat. Aufgenommen sind nur Treffer mit −10 dB oder besser:

| Knoten | weitester Treffer | Wo | SNR dort |
|---|---:|---|---:|
| `Golica` (SI) | 72 km | Wolfsberg Süd | −3,5 dB |
| `Göriacher Alm` | 69 km | Klagenfurt Ost | **+4,8 dB** |
| `Gailtal 1` | 68 km | Villach Süd | **+1,8 dB** |
| `Goldeck` | 60 km | Rosental West | −3,5 dB |
| `Petzen` | 54 km | Raum St. Urban | −6,3 dB |

**Die fett gesetzten Werte sind ungewöhnlich, aber plausibel.** Ein SNR im Plusbereich auf fast 70 km kommt sonst kaum vor, und es sind nicht die einzigen: `Matzen` zeigt bei 48 km +3,5 dB und `V3` bei 44 km +5,5 dB. Die Messfahrt fand bei **Regenwetter** statt, und der Teilnehmer, der sie gefahren ist, hält die Werte für stimmig. Feuchte Luft kann die Reichweite deutlich anheben. Ein Beleg ist das nicht: Andere Ursachen (falsche Zuordnung des Absenders über die kurze Kennung, Ortsfehler am Handy) sind nicht ausgeschlossen. **Als Rekord oder Planungsgröße taugen die Werte trotzdem nicht**, weil sie vom Wetter abhängen und bei trockener Lage nicht wiederkommen müssen.

Alle anderen Treffer liegen zwischen −3,5 und −7 dB und damit knapp an der Grenze, die bei SF8 etwa −10 dB beträgt. Sie sind **keine Dauerverbindung**, sondern Momente, in denen die Ausbreitung und die Position zusammenpassten. Als Plan für eine Funkstrecke taugen sie nicht. Die Entfernungen beruhen auf der Position, die der Repeater selbst meldet. Diese Seite hat sie nicht gegen Pfade geprüft, es ist also eine Behauptung.

## Nachfragen

Bei drei Repeatern stand jemand **in der Nähe** und hörte andere Knoten, aber nicht sie:

| Repeater | nächste Zelle | dort gehört stattdessen |
|---|---:|---|
| `AT-SP-Sachsenburg Rep.` | 0,1 km | `Sachsenburg 2` |
| `AT-K-Wölfnitz` | 0,6 km | `Emmersdorf`, `Matzen` |
| `AT-K-Annabichl` | 1,1 km (17 Zellen innerhalb 1,5 km) | `Matzen` |

**Das ist eine Frage an die Betreiber, kein Befund.** Ein Companion hört einen Repeater von selbst nur, wenn dieser in dem Moment ein Advert sendet. Die App kann zwar per Node-Discover nachfragen, ob das die jeweilige Fahrt getan hat, steht in der Karte nicht. Nach dem Aufbau läuft meist nur noch das Flood-Advert alle 47 Stunden ([Best Practises](/best-practises#advert-intervalle-an-festen-nodes)). Wer kurz daneben vorbeifährt, hört ihn deshalb oft nicht. Ein Hinweis wird es erst, wenn mehrere Fahrten vorbei sind und nie etwas ankommt. Dann lohnt der Blick in die [Funkeinstellungen](/netz/einstellungen) des Repeaters.

`Gablern` stand gestern noch in dieser Liste und ist inzwischen gehört worden. Das zeigt, wie schnell sich so ein Eintrag erledigt.

## Was fehlt, um mehr daraus zu ziehen

- **Mehr Teilnehmer.** 20 Beiträger, und die drei fleißigsten kommen zusammen auf rund zwei Drittel der Zellenbeiträge (Überlappung nicht abgezogen). Ein einziger neuer Fahrer in Feldkirchen ändert die Karte dort von leer auf belegt.
- **Eine Aufschlüsselung nach Zeit.** Mit nur wenigen Tagen Daten lässt sich nicht sagen, ob ein Repeater am Dienstag besser ging als am Samstag.
- **Der Typ des Companions und die Antenne.** Außenantenne gegen Auto innen verändert das SNR um mehrere dB. Die Karte weiß es nicht. Ein Feld "Antenne: außen/innen" in der App würde die Zahlen erst vergleichbar machen.
- **Eine Gegenrichtung.** CoreDrive hört nur. Ob dein Companion dort auch *gehört* würde, sagt es nicht → [CoreDrive RX](/coredrive#wo-alle-ergebnisse-zusammenlaufen).

Wer mitmessen will: [CoreDrive RX](/coredrive) beschreibt, wie. Und **den Fahrtplan oben kann jede Person als Vorlage nehmen.** Eine Hausrunde in einem der leeren Orte bringt der Karte mehr als dieselbe Hauptstraße ein drittes Mal.

## Korrekturen

- **24.10.2026, abends:** Die Seite ist auf den Stand von 1684 Zellen gebracht, vorher standen 537 (23.10.) und 598 (24.10. vormittags). Drei Aussagen haben sich dabei geändert. (1) „Die Lücken liegen nicht weiter vom nächsten Repeater als die Treffer" galt am Vormittag (2,9 gegen 2,8 km) und gilt nicht mehr: heute 4,7 gegen 3,5 km. (2) Die weitesten Treffer der ersten Fassung (54 km) sind überholt. Neue Werte reichen bis 72 km, zwei davon mit positivem SNR. Der Fahrer meldet Regenwetter und hält die Werte für stimmig; sie bleiben wetterabhängig und sind kein Rekord. (3) `Gablern` steht nicht mehr unter *Nachfragen*, weil es inzwischen gehört wurde. Außerdem sind die Gebietskästen neu gelegt, die Zahlen der Gebietstabelle sind mit denen von gestern nicht vergleichbar.
- **24.10.2026, später:** "Ohne Kachel heißt: niemand war da" stimmte auch dann nicht. Die App zeichnet alle 15 Sekunden einen Punkt auf, bei 80 km/h sind das 330 m, mehr als zwei Kachelbreiten. Auf einer gefahrenen Strecke bleiben deshalb Kacheln ganz leer. Aufgefallen ist das bei der Fahrt Nötsch–Hermagor.
- **24.10.2026:** Die Seite schrieb "leer heißt: niemand war da". Das stimmt nur für Zellen ganz ohne Kachel. Die Karte kennt seit Kurzem schraffierte Zellen für "befahren, nichts empfangen" und eine Ebene für das Grundrauschen. Beides ist jetzt oben nachgetragen, die Erklärung steht auf [CoreDrive RX](/coredrive#die-kacheln-im-einzelnen).
- **23.10.2026, am selben Abend:** Die Fläche aller Zellen stand zuerst mit rund 20 km² da, nachgerechnet sind es gut 11 km². Die Zeile zu `Lorenziberg` (−12 dB) in der Reichweitentabelle ist gestrichen, weil sie unter der Demodulationsgrenze liegt und nicht zur Aussage "knapp an der Grenze" passte. Die Deutung "Stadtrand, wenig Sichtlinie" bei den schwachen Zellen um Villach war geraten und ist durch den Hinweis ersetzt, dass die Karte die Ursache nicht trennt.

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

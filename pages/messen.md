# Verbindungen messen: Trace, Ping und Nachbarn

> Drei Werkzeuge, drei verschiedene Fragen. **Trace** zeigt den Weg mit SNR pro Hop. **Ping** sagt nur, ob überhaupt etwas ankommt. **Neighbors** zeigt, wen ein Repeater selbst hört — und ist das einzige davon, das ohne Companion im Pfad auskommt.
{.is-info}

Alles hier ist am Quellcode geprüft, Stand August 2026.

---

## Trace: Quellenrouting mit Messschreiber

Ein MeshCore-Trace ist **kein traceroute**. Es gibt keine Session, keine Retries, keinen Stack dahinter.

**Was tatsächlich passiert** (`Mesh.cpp`):

- Ein **einzelnes Paket** startet beim Companion. Der komplette Pfad — hin **und** zurück — steckt vorkodiert in der Nutzlast
- Jeder Repeater prüft, ob er an der Reihe ist (`isHashMatch` auf seine Position im Pfad), und **hängt seinen gemessenen SNR an**: `pkt->path[pkt->path_len++] = (int8_t)(pkt->getSNR()*4)` — SNR in Viertel-dB
- Ist der kodierte Pfad abgearbeitet, gilt das Paket als angekommen
- Der Repeater **führt nichts aus**. Er leitet weiter und schreibt mit

Die nächste Analogie aus der IP-Welt ist ein Ping mit *Strict Source Route* und *Record Route*, nicht traceroute über SSH.

### Was daraus praktisch folgt

| | |
|---|---|
| **Die erste Meile ist immer Teil der Messung** | Couch → Repeater hängt mit im Pfad. Das Segment Repeater → Ziel lässt sich aus den Hop-Werten herauslesen, aber nie isoliert messen |
| **Die erste Meile ist Single Point of Failure** | Wackelt Couch → Repeater, scheitert der ganze Trace — auch wenn Repeater → Ziel perfekt steht |
| **Zustandslos** | Ein Paket, keine Wiederholung. Geht es verloren, gibt es kein Ergebnis, und man weiß nicht, welcher Hop es geschluckt hat. Herausfinden lässt sich das nur durch schrittweises Verkürzen des Pfads |
| **Der Rückweg muss mit angegeben werden** | Es gibt keine Verbindung, über die eine Antwort einfach zurückfließt. Deshalb tippt man in der App Hin- **und** Rückweg |

Das ist kein Designfehler, sondern die richtige Wahl für 868 MHz: **ein Trace = genau ein Paket auf der Luftschnittstelle**. Eine interaktive Session wäre bei Sendezeitbegrenzung und Duty Cycle nicht vertretbar.

### In der App

Kontaktliste → Kontakt öffnen → **drei Punkte rechts oben** → Trace bzw. Ping.

> **Bei einer Remote-Anmeldung am Repeater fehlt dieses Menü** — dort steht nur „Pfad zurücksetzen". Zum Tracen und Pingen darf man **nicht** am Repeater angemeldet sein. Das Remote-Login ist ein eigener Modus: einzelne Kommandopakete mit Antwort, keine Session.
{.is-warning}

---

## Warum man nicht vom Repeater aus tracen kann

Das ist die Frage, an der sich die Diskussion regelmäßig aufhängt: *Wie messe ich die Strecke Repeater → Villach, ohne dass mein Handgerät im Pfad hängt?*

**Antwort: mit Bordmitteln gar nicht.** Die Repeater-Firmware hat **kein `trace` und kein `ping`**. Das ist die vollständige Befehlsliste (`CommonCLI.cpp`):

```
advert            advert.zerohop    board             clear stats
clkreboot         clock             clock sync        erase
get <key>         gps               gps advert        gps off
gps on            gps setloc        gps sync          log
log erase         log start         log stop          neighbors
neighbor.remove   password          poweroff          powersaving
powersaving on    powersaving off   reboot            region
sensor list       sensor get        sensor set        set <key>
shutdown          start ota         tempradio         time
ver
```

Der Companion ist immer der Auslöser. Ein Repeater misst nichts aktiv — er kann nur berichten, **was er ohnehin gehört hat**. Und genau dafür gibt es `neighbors`.

---

## `neighbors`: was der Repeater selbst hört

Der nützlichste Befehl für die Frage „wie steht mein Standort da", und er läuft **ohne Companion im Pfad**.

Ausgabeformat pro Zeile, aus `formatNeighborsReply()`:

```
<4 Byte Pubkey hex>:<Sekunden her>:<SNR>
```

- Sortiert **neueste zuerst**
- **Die Antwort ist auf rund 134 Zeichen gekürzt.** Es passen also nur die jüngsten Einträge hinein — wer eine vollständige Liste erwartet, wird enttäuscht
- Ohne Einträge kommt `-none-`

Einzelnen Eintrag löschen: `neighbor.remove <pubkey-hex>`

Damit beantwortet man Fragen wie „hört mein Repeater den Nachbarort überhaupt" sauber und ohne die eigene erste Meile zu messen.

---

## `advert` und `advert.zerohop`

| Befehl | Wirkung |
|---|---|
| `advert` | **Flood-Advert** — wird vom ganzen Netz weitergereicht |
| `advert.zerohop` | Advert, das **nicht weitergeleitet** wird — nur direkte Nachbarn hören es |

Für Reichweitentests der ersten Meile ist `advert.zerohop` das saubere Werkzeug: Wer es hört, hört den Repeater **direkt**, ohne Umweg über andere.

---

## `tempradio`: Funkparameter gefahrlos testen

```
tempradio <freq> <bw> <sf> <cr> <minuten>
```

Setzt die Funkparameter **vorübergehend** und fällt nach der angegebenen Zeit von selbst zurück. Genau dafür gemacht, einen anderen Preset auszuprobieren, ohne sich auszusperren.

Zulässige Bereiche: Frequenz 150–2500 MHz, Bandbreite 7–500 kHz, SF 5–12, CR 5–8, Zeit größer null.

Beispiel — zehn Minuten mit breiterer Bandbreite testen:

```
tempradio 869.618 250 8 8 10
```

Bleibt die Verbindung auf 250 kHz stehen und auf 62,5 kHz nicht, liegt es am Frequenzversatz des Senders und nicht an der Konfiguration. Das ist der entscheidende Test bei Geräten mit **SX1276 ohne TCXO** — siehe [Geräteliste](/geraeteliste).

---

## Die Uhr: `clock`, `time` und die Falle `clkreboot`

| Befehl | Wirkung |
|---|---|
| `clock` | zeigt Datum und Uhrzeit |
| `clock sync` | übernimmt die Zeit aus dem Kommandopaket des Companions |
| `time <epoch>` | setzt die Zeit auf Unix-Sekunden |
| `clkreboot` | **setzt die Uhr auf den 15. Mai 2024 zurück** und startet neu |

> **Die Uhr kann nicht zurückgestellt werden.** `time` und `clock sync` antworten mit `ERR: clock cannot go backwards`. Wer zurück muss, kommt nur über `clkreboot` dorthin — und landet dann auf dem 15. Mai 2024.
{.is-warning}

**Warum das wichtig ist:** Adverts tragen den Zeitstempel der Uhr des Senders, und der Empfänger verwirft jedes Advert, das **nicht neuer** ist als das zuletzt gespeicherte — als Replay-Schutz, stillschweigend. Ein Repeater mit falsch stehender oder zurückgesetzter Uhr wird dadurch für alle unsichtbar, die ihn schon einmal gesehen haben.

**Warum die Uhr überhaupt springt:** Die nRF52-Geräte (RAK, T114, Xiao) haben keine batteriegepufferte Uhr, sie zählen die Zeit per Software mit. Nach einem Neustart, etwa bei leerem Akku oder einem Spannungseinbruch, ist sie weg. Die Abweichung im laufenden Betrieb ist dagegen klein. Ein bis zwei Minuten sind für das Weiterleiten unerheblich, nur ein **Rücksprung** schadet. Die Zeit zu verlieren ist deshalb ein Hinweis auf einen Neustart. Seit Firmware **v1.18.0** bleibt die Uhrzeit über Neustarts erhalten. Wie weit das bei einem völligen Spannungsverlust trägt, haben wir nicht geprüft.

**Echtzeituhr nachrüsten:** Aus der Gruppe wird berichtet, dass ein Modul mit **DS3231** am I²C (günstig als Zehnerpack mit Knopfzelle zu haben) den Verlust der Zeit verhindert. Beim Start wird es erkannt, wenn es richtig angelötet ist, und die Zeit muss einmal gestellt werden. Das ist ein Erfahrungsbericht und bei uns nicht geprüft. Wie lange die Knopfzelle hält, ist offen.

### Meldung `cannot go backwards`: was tun?

`clock sync` stellt die Uhr nur vor, nie zurück. Kommt die Meldung, ist die Uhr des Repeaters **gleich oder weiter** als die Zeit des Geräts, von dem du synchronisierst. Zwei Möglichkeiten:

1. **Dein Companion geht nach** (Neustart, Handy ohne automatische Zeit). Das ist der häufigere Fall. Den Companion korrigieren, am Repeater ändert sich nichts.
2. **Der Repeater geht vor.** Wahrscheinlich wurde er früher von einem Gerät mit zu weit vorne stehender Uhr synchronisiert.

So prüfst du es:

1. Am Repeater `clock` lesen. Die Anzeige ist UTC (Kärnten: Winter +1 Stunde, Sommer +2).
2. Mit einer verlässlichen UTC-Zeit vergleichen.
3. Geht nur dein Gerät falsch: dort korrigieren, fertig.
4. Geht der Repeater nur wenige Minuten vor: **so lassen**. Für das Weiterleiten spielt das keine Rolle.
5. Geht er um Stunden oder mehr vor, hilft nur der Weg über `clkreboot`:

```
clkreboot          setzt auf 15.05.2024 und startet neu
(neu anmelden)
clock sync         übernimmt die Zeit vom Companion
clock              kontrollieren
```

**Die eigene Uhr vorher prüfen:** `clock sync` übernimmt die Zeit des Companions, auch wenn sie falsch ist. Steht sie zu weit vorn, ist der Repeater danach wieder zu weit vorn.

**Bis zum `clock sync` steht der Repeater auf 2024** und ist für alle unsichtbar, die ihn kennen. Er leitet weiter, nur seine Adverts werden verworfen. Deshalb gleich hinterher synchronisieren.

**Auch nach dem Synchronisieren bleibt er eine Weile unsichtbar,** und zwar so lange, wie die Uhr vorging. Geräte, die in der Zeit ein Advert von ihm gesehen haben, haben sich den späteren Zeitstempel gemerkt und verwerfen alle Adverts mit kleineren, bis die echte Zeit ihn eingeholt hat. Bei einem Tag Vorlauf ist das ein Tag. Wer nicht warten will, löscht den Kontakt in der App und nimmt ihn neu auf.

> **Praxisbericht vom 28.10.2026:** Ein Repeater zeigte den 29.10., obwohl erst der 28.10. war, und `clock sync` antwortete mit `cannot go backwards`. Nach `clkreboot` und `clock sync` stand die Uhr wieder richtig. Dass die Adverts danach bei den Geräten wieder ankamen, ist nicht geprüft.
{.is-info}

Steht bei einem Kontakt in der App ein Advert vom **15. Mai 2024**, ist das keine Zufallszahl, sondern genau dieser Rücksetzwert. Fehlersuche dazu → [Kein Empfang?](/empfang)

### Stand der Uhren im Netz (28.10.2026)

Aus den Adverts der Karte gerechnet, ohne einen Funkruf: Zeitstempel im Advert minus Empfangszeit am Observer. Fenster 27.10. 03:00 bis 28.10. 11:10 UTC. **52 von 76 Repeatern hatten in der Zeit ein Advert, 36 davon stimmten, 14 lagen grob daneben.** Die übrigen 24 sind ungeprüft, nicht in Ordnung.

| Abweichung | Repeater |
|---|---|
| rund −810 bis −895 Tage (Stand Mai 2024, Rücksetzwert von `clkreboot`) | `AT-VI-Dobratsch`, `AT-VL-Nötsch-KF-Spare-`, `AT-VI-Goritschach`, `AT-VL-Oberthörl`, `AT-VI-KF-Test-01`, `AT-SP-Pusarnitz`, `AT-VI-KFHQ` |
| rund −240 Tage (Stand Februar 2026) | `AT-WO-St.Andrä`, `AT-WO-Preitenegg-RP`, `AT-KL-Lambichl` |
| rund +28 Stunden | `AT-VL-Nötsch`, `AT-K-Waldy-SolarRepeate`, `AT-SP-MillstätterAlm`, `AT-WO-V3` |

- **`AT-VI-Dobratsch`** wurde am 28.10. um 07:20 UTC zurückgesetzt, `clock sync` folgte. Das letzte Advert im Fenster stammt noch von vor der Synchronisation, der Wert ist also überholt.
- Zwei Knoten sind im Fenster gesprungen, also korrigiert oder neu gestartet worden: `AT-WO-Klippitzthörl-PV` (heute richtig, zuvor rund 2,4 Jahre nach) und `AT-SP-Sachsenburg Room`.
- **Vier Repeater mit denselben +28 Stunden** deuten auf eine gemeinsame Quelle hin, etwa ein Gerät, von dem sie gestellt wurden. Das ist eine Vermutung, belegt ist es nicht.
- Ein Wert um −240 Tage ist kein `clkreboot`-Rücksetzwert. Was ihn auslöst, ist nicht geklärt.

**Was zu tun ist:** `clock` am Repeater lesen, bei falscher Zeit nach dem Ablauf oben vorgehen. Die Zahlen sind gerechnet, nicht am Gerät gemessen, und ein Wert aus einem einzelnen Advert kann schon überholt sein.

---

## Was man womit misst

| Frage | Werkzeug |
|---|---|
| Kommt überhaupt etwas an? | Ping |
| Welchen Weg nimmt es, und wie gut ist jeder Hop? | Trace |
| Wen hört mein Repeater direkt? | `neighbors` am Repeater |
| Wer hört meinen Repeater direkt? | `advert.zerohop`, dann bei den anderen nachsehen |
| Liegt es am Preset oder an der Hardware? | `tempradio` mit breiterer Bandbreite |
| Warum sieht mich niemand mehr? | `clock` prüfen |

Verwandte Seiten: [Kein Empfang?](/empfang) · [Repeater Setup Guide](/repeater-setup) · [Node-Karte](/netz/karte) · [Mobil und portabel](/mobil)

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

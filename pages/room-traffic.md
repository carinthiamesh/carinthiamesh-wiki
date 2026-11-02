# Room-Traffic

> **Was los ist auf den Kärntner Room Servern, gezählt aus der Sicht der Observer.** Gezählt werden Pakete nach Typ und Hash-Byte, **nie Inhalte** und nie einzelne Clients. Was ein Room Server ist, steht unter [Room Server](/room-server).
{.is-info}

## Stand 2. November 2026, 17:25 UTC

Ausgewertet sind die letzten 24 Stunden, 6.618 Pakete von allen sechs Observern. Die Karte führt in Kärnten **fünf Room Server**.

| Raum | Hash | Andere Knoten mit gleichem Byte | Nachrichten an den Raum | Nachrichten vom Raum | Anmeldungen und Abfragen | Adverts |
|---|---|---:|---:|---:|---:|---:|
| `AT-LV8-ADL864-Spittal R` | 17 | 3 | 2 | 3 | 83 | 1 |
| `AT-SV-Room-Server` | 95 | 1 | 4 | 3 | 6 | 1 |
| `AT-K-S_G_K Room` | e7 | 3 | 0 | 0 | 2 | 1 |
| `AT-SP-Sachsenburg Room` | 21 | 5 | 0 | 0 | 13 | 1 |
| `AT-VL-DobratschEcho📢` | 20 | 4 | 0 | 1 | 21 | 0 |

- **Nachrichten** sind Pakete vom Typ `TXT_MSG` an den Raum oder von ihm. Ein Raum schickt jeden Beitrag **einzeln an jeden angemeldeten Client**, deshalb zeigt „vom Raum" Sendezeit und nicht die Zahl der Beiträge.
- **Anmeldungen und Abfragen** fasst die Typen `REQ`, `ANON_REQ`, `RESPONSE` und `PATH` zusammen. Dass dahinter überwiegend Anmeldungen und Statusabfragen stehen und keine Beiträge, ist eine Vermutung aus den Typen.
- **Adverts:** ein Raum meldet sich selten selbst. Ein Advert in 24 Stunden ist der Normalfall.

## Was daraus folgt

- **Es ist wenig los.** Im ganzen Netz laufen in 24 Stunden 431 Nachrichten dieses Typs bei den Observern durch. Auf die fünf Räume entfallen davon höchstens 13, weniger als ein Prozent.
- **Geschrieben wird in zwei Räumen:** `AT-LV8-ADL864-Spittal R` und `AT-SV-Room-Server`. In den anderen drei ist in diesen 24 Stunden keine Nachricht durchgelaufen, nur Anmeldungen und Abfragen.
- **Der meiste Verkehr rund um die Räume sind Anmeldungen, nicht Beiträge:** beim Spittaler Raum 83 gegen 5.

## Was die Zahlen nicht sagen

- **Ein Byte ist kein Name.** Das Ziel eines Pakets steht nur als ein Byte im Paket, und ein Byte teilen sich mehrere Geräte. Die Spalte *Andere Knoten mit gleichem Byte* zählt die Kollisionen in der Karte, Companions eingeschlossen. Bei `AT-SP-Sachsenburg Room` (fünf andere) kann ein Teil der Zahlen von anderen Geräten stammen. **Jede Zahl ist eine obere Grenze.**
- **Nur die Observer-Sicht.** Was kein Observer hört, fehlt. Ein Raum im Tal ohne Observer in Reichweite wirkt stiller, als er ist — dieselbe Falle wie beim Weiterleitungszähler auf [Das Netz in Zahlen](/repeater-auswertung).
- **Ein Tag ist kein Trend.** Es ist eine Momentaufnahme. Wer wissen will, ob ein Raum genutzt wird, braucht mehrere Wochen.
- **Inhalte bleiben verschlossen.** Weder gelesen noch gezählt: wer was schreibt.

## Korrektur

> Auf [Repeater](/repeater) steht bei `AT-SP-Sachsenburg Room` „124 Weiterleitungen in 24 h". Das ist der Zähler der Karte, er misst die **Nähe zum Observer** und nicht die Nutzung des Raums. Die Nutzung steht in der Tabelle oben: keine Nachricht in 24 Stunden.
{.is-warning}

*Gerechnet aus der Observer-Sicht, 24 h, ein Byte als Ziel-Hash. Gemessen wurde nur mit Lesen, es wurde nichts gesendet.*

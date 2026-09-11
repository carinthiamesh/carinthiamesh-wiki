**Der Spiegel hängt seit heute an einer anderen Quelle.**

Bisher: MQTT vom eigenen Broker, an dem **ein** Observer hängt (Nötsch). Jetzt: die API von map.carinthiamesh.com, alle 20 s abgefragt — dort zahlen mehrere Observer ein. Was Nötsch nicht hört, kam vorher gar nicht an.

Was das kostet: bis zu 20 s Verzögerung statt sofort, und der Spiegel hängt an einem Dienst, den wir nicht selbst betreiben. Fällt die Karte aus, steht er — es gibt bewusst keinen automatischen Rückfall. Umschalten geht über eine Zeile in der .env (`QUELLE=http|mqtt`).

**Entschlüsselt wird weiterhin selbst.** Die Karte liefert bei manchen Kanälen fertigen Klartext mit, aber `#oeradio` kennt sie nicht — sie hat den Schlüssel nicht. Wir nehmen deshalb nur das Rohpaket und entschlüsseln mit unseren eigenen Schlüsseln. Hätten wir ihr Textfeld genommen, wäre #oeradio still geblieben, ohne dass es jemandem aufgefallen wäre.

Zwei Dinge, die beim Umbau aufgefallen sind:

**1. Der Paket-Hash war zwischen den Quellen unvereinbar.** Der Observer schreibt ihn groß, die Karte klein. Beim Umschalten hätte deshalb jede Nachricht im Aufbewahrungsfenster eine zweite Zeile bekommen und wäre noch einmal gepostet worden. Beim Umstellen hat die Angleichung 33 Zeilen gefunden — die hättet ihr sonst alle doppelt gesehen.

**2. Die Karte hört ganz Österreich.** Im Testlauf kamen in gut zwei Minuten sieben neue Knoten: Neufeld im Burgenland, Ludersdorf, Graz-St. Peter, keiner aus Kärnten. Über den eigenen Observer fiel das nie an, der hört nur die Nachbarschaft. Es gibt jetzt einen Filter auf das Namensschema `AT-<Bezirk>-`, sonst wäre der Knoten-Kanal eine bundesländerübergreifende Liste.

**Neu dazu:** Die Netzwache meldet ab sofort auch nach Discord — Ausfälle, Rückkehr und den Wochenbericht am Montag früh. Bisher lief das nur ins Log.

Code: <https://github.com/achildrenmile/meshdiscord> und <https://github.com/achildrenmile/meshfeed>

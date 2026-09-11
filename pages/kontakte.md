# Kontaktliste

> **„Meine Kontaktliste ist voll — 350. Passt das?"** Ja, das passt. 350 ist keine krumme Zufallszahl, sondern die Obergrenze der Firmware. Und es gibt einen Schalter, mit dem die Liste gar nicht erst zuläuft.
{.is-info}

## Warum sie überhaupt vollläuft

Jeder Knoten meldet sich regelmäßig mit einem **Advert** — Repeater, Companions, Räume, Sensoren. Steht die App auf „alles übernehmen", wandert jeder gehörte Knoten in die Kontaktliste. Über Wochen kommt so das halbe Netz zusammen, ohne dass man je mit einem davon geschrieben hätte.

Auf der [Karte](https://map.carinthiamesh.com/) stehen derzeit rund **710 Knoten**. Wer gut hört, füllt die 350 Plätze also zwangsläufig.

| | |
|---|---|
| Kontakte | **350** |
| Kanäle | **40** |

Diese Werte kommen aus der Firmware und sind pro Gerät festgelegt (`MAX_CONTACTS`, `MAX_GROUP_CHANNELS`). Sie gelten für die verbreiteten Companion-Builds — Heltec V3, RAK4631, XIAO nRF52. Ändern lassen sie sich nur durch Neuübersetzen der Firmware, nicht in der App.

## Was die Einstellungen tun

In der MeshCore-App: **Einstellungen → Contact Settings**.

![Contact Settings in der MeshCore-App: Auto Add Selected mit abgewähltem „Auto Add Repeaters"](/app-contact-settings.jpg =360x)

| Einstellung | Bedeutung |
|---|---|
| **Auto Add All** | Jeder gehörte Advert wird Kontakt. Bequem, füllt die Liste am schnellsten |
| **Auto Add Selected** | Nur die darunter angehakten Arten wandern hinein |
| **Auto Add Chat Users** | Companions, also Menschen mit Handgerät |
| **Auto Add Repeaters** | Repeater. Der größte Posten, siehe unten |
| **Auto Add Room Servers** | Räume → [Room Server](/room-server) |
| **Auto Add Sensors** | Sensorknoten |
| **Overwrite Oldest** | Ist die Liste voll, fliegt der **älteste nicht favorisierte** Kontakt raus. Ohne diesen Haken nimmt das Gerät gar keinen neuen mehr auf |
| **Auto Add Max Hops** | Nur Knoten aufnehmen, deren Advert höchstens so viele Hops gelaufen ist. Leer = keine Grenze |
| **Pull To Refresh** | Nur Bedienung: Liste durch Herunterziehen neu laden |

## Empfehlung fürs CarinthiaMesh

**Auto Add Selected**, und darin:

- **Chat Users an** — die willst du erreichen können
- **Repeaters aus** — der Punkt, um den es hier geht
- **Room Servers an** — es gibt vier in Kärnten, die stören nicht
- **Sensors an** — ebenfalls wenige
- **Overwrite Oldest an** — sonst steht die Liste bei 350 und nimmt nichts Neues mehr auf, auch keinen Menschen
- **Max Hops**: leer lassen oder `3`. Wer im Zentralraum wohnt und alles bis zum letzten Hop einsammelt, hat den halben Süden in der Liste

Genau so steht es auf dem Bild oben.

> **Favoriten sind geschützt.** `Overwrite Oldest` wirft nur nicht-favorisierte Kontakte hinaus. Wen du wirklich brauchst, markierst du als Favorit — dann bleibt er, egal wie voll es wird.
{.is-success}

## Warum Repeater raus dürfen

**Für den normalen Betrieb braucht man sie nicht in der Kontaktliste.** Kanalnachrichten laufen über die Kanäle, nicht über Kontakte, und die Weiterleitung durch einen Repeater passiert ohnehin — er muss dich nicht kennen und du ihn nicht.

Repeater sind zugleich der größte Posten: Sie senden Adverts zuverlässig und weit, und in Kärnten sind es [35 Stück](/repeater#repeater-im-carinthiamesh) plus die Nachbarn aus Slowenien und der Steiermark.

**Wofür du einen Repeater als Kontakt doch brauchst:**

- **Admin-Login** am eigenen Repeater — Konfiguration über die App
- **Direktnachricht** an einen Repeater, etwa `!sicht`-artige Abfragen oder Telemetrie
- **Pfad-Hashes lesen:** Im „Set Path"-Fenster zeigt die App `<Unknown Repeater d733>`, solange der Kontakt fehlt. Wer nur wissen will, wer das ist, fragt den Bot: `!pfad d733` → [MeshBot](/meshbot#unbekannten-repeater-auflösen-pfad). Dafür braucht es den Kontakt nicht → [Pfad-Hashes auflösen](/repeater#pfad-hashes-auflösen)

Alle drei Fälle betreffen einzelne, bekannte Geräte. Die trägt man **von Hand** ein, statt automatisch alle einzusammeln.

## Aufräumen, wenn sie schon voll ist

Der Schalter wirkt nur auf **neue** Adverts — was drin ist, bleibt drin. Zum Aufräumen:

1. `Auto Add Repeaters` abschalten, sonst kommen sie sofort wieder
2. In der Kontaktliste die Repeater löschen. Erkennbar am Namensschema `AT-<Bezirk>-<Name>` und am Symbol der App
3. Die eigenen Geräte und die wichtigsten Gegenstellen als **Favorit** markieren
4. `Overwrite Oldest` anhaken — dann regelt sich der Rest von selbst

> **Löschen ist folgenlos.** Ein gelöschter Kontakt verschwindet nur aus deiner Liste. Der Knoten funkt weiter, seine Pakete laufen weiter über die Repeater, und beim nächsten Advert könntest du ihn jederzeit wieder aufnehmen.
{.is-info}

## Wo die Einstellung wirklich lebt

Die App ist nur die Oberfläche — gespeichert wird im **Companion-Gerät**. Dort liegen zwei Werte: ein Hauptschalter für „alles automatisch" und eine Bitmaske, welche Arten aufgenommen werden. Die App setzt beide über das Companion-Protokoll.

Praktische Folge: **Die Einstellung hängt am Gerät, nicht am Handy.** Wer sein Handgerät mit einem anderen Telefon verbindet, findet dieselbe Konfiguration vor. Wer ein zweites Gerät in Betrieb nimmt, muss sie dort erneut setzen.

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

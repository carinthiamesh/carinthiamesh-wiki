# meshinfra — aus der Infrastruktur ins Netz senden

> Ein Server schickt eine Nachricht ins MeshCore-Netz. Ein `mosquitto_pub` auf ein MQTT-Topic genügt – oder ein Textfeld im Browser. Dahinter hängt derselbe Node, der vielleicht schon als [Observer](/observer) mithört.
{.is-info}

Der [Observer](/observer) hört zu und meldet, was er hört. meshinfra ist die Gegenrichtung: Meldungen aus der eigenen IT – Monitoring, Alarme, ein neuer Beitrag auf der Vereinsseite – gehen als Funknachricht ins Netz. Beides läuft **am selben Node gleichzeitig**, ohne dass am Observer-Aufbau etwas geändert wird.

Wer schon einen Observer betreibt, ist zwei Container davon entfernt.

## So sieht das aus

![Kanalverlauf auf #kf: der Node AT-VL-Nötsch-Observer sendet Meldungen, die letzte mit dem Zusatz „(sent by meshinfra)"](/meshinfra-sendefenster-kf.png =360x)

Ein Observer-Node, der ganz normal im Kanal auftaucht. Die letzte Meldung trägt den Zusatz **`(sent by meshinfra)`** – daran erkennt man, dass sie nicht in dem Moment jemand getippt hat.

## Was damit geht

Die Schnittstelle ist **MQTT**. Alles, was auf ein Topic schreiben kann, kann ins Netz senden – ohne eine Zeile MeshCore-Code.

### Wege hinein

| Weg | Wie | Wofür |
|---|---|---|
| **Sendefenster** | Browser, `http://<Stack-Host>:8080` | von Hand tippen, ohne Terminal |
| **Shell / Cron** | `mosquitto_pub` | Skripte, Backup-Meldungen, Tagesreport |
| **Monitoring** | Webhook oder MQTT-Ausgang | Zabbix, Uptime Kuma, Grafana Alerting, Prometheus Alertmanager |
| **Home Assistant** | MQTT-Integration, `mqtt.publish` | Automationen, Sensoren, Türklingel |
| **Node-RED** | MQTT-out-Node | alles zusammenklicken, ohne Code |
| **Eigener Code** | jede MQTT-Bibliothek | Python, Go, Node, PHP – ein Publish genügt |
| **CMS / Blog** | Hook beim Veröffentlichen | neuer Beitrag → Ankündigung mit Link ins Netz |
| **AI-Agent** | Publish auf `meshinfra/tx/chan` | siehe unten |

### AI-Agent als Absender

Ein Agent braucht keine Sonderanbindung – er ruft dieselbe Zeile auf wie jedes Skript. Praktisch heißt das: Ein Agent, der ohnehin ein Deployment überwacht, einen Text schreibt oder Logs auswertet, kann das Ergebnis als Funknachricht rausschicken.

Zwei Dinge sind dabei nicht verhandelbar:

> **Der Agent bekommt kein eigenes Rate-Limit und keinen eigenen Kanal für sich.** Er liefert über dasselbe `infra`-Konto ein, geht durch dasselbe Gate und ist an dasselbe Stundenkontingent gebunden wie alles andere. Das ist Absicht: Ein Agent, der in einer Schleife hängt, kostet dann Kontingent – nicht das Band.
>
> **Was ein Agent schreibt, geht als Funknachricht an Menschen.** 140 Zeichen, kein Zurückholen, kein Löschen. Auf den eigenen Automatik-Kanal, nicht auf den Gemeinschaftskanal.
{.is-warning}

### Die Gegenrichtung: zuhören

Weil dasselbe Werkzeug beides kann, landet auch **Empfangenes** auf MQTT – Kanalnachrichten, Direktnachrichten, Verbindungsereignisse, Batteriestand, Adverts, Traceroutes, Telemetrie, Kontakte.

```bash
mosquitto_sub -h <Stack-Host> -u infra -P "$MQTT_PASS" -t 'meshinfra/#' -v
```

Damit lässt sich die andere Richtung bauen: eine Nachricht im Netz löst etwas in der Infrastruktur aus. Ein Schlüsselwort schaltet eine Automation, eine Direktnachricht fragt einen Status ab, ein Agent antwortet.

> Das ist ein anderes Kaliber als Senden. Wer aus einer Funknachricht heraus etwas auslöst, baut eine **unauthentifizierte Fernsteuerung** – Kanalnachrichten kann jeder senden, der den Kanal hat, und bei Hash-Kanälen ist das jeder, der den Namen errät. Wenn überhaupt, dann über Direktnachrichten von bekannten Kontakten und mit einer Whitelist auf deiner Seite.
{.is-danger}

### Was der Node sonst noch kann

Über dieselbe Verbindung gehen mehr als Nachrichten – Gerätestatus abfragen, Batteriestand, Advert senden, Traceroute, Telemetrie anfordern, Namen setzen, An- und Abmeldung an einem Repeater. Nützlich, um den eigenen Node aus dem Monitoring heraus zu beobachten, statt ihn in der App nachzuschauen.

Die vollständige Liste der Kommandos und ihrer Payloads steht im [Repo](https://github.com/achildrenmile/meshinfra#kommandos--schreibt-nur-das-gate-acl).

> `send_advert` kostet Sendezeit und wird vom ganzen Netz gehört. Nicht in eine Schleife hängen.
{.is-warning}

## Wie das zusammenhängt

```
Alert / Monitoring / Beitrag
        │  mosquitto_pub -t meshinfra/tx/chan -m "..."
        ▼
┌───────────────────────────────────────────────────────────┐
│ Stack-Host                                                │
│                                                           │
│   mosquitto ── ACL trennt Einlieferung von Ausführung      │
│      │                                                    │
│      │ meshinfra/tx/#                                     │
│      ▼                                                    │
│   ratelimit ── max N/Stunde, Rest verworfen + geloggt      │
│      │                                                    │
│      │ meshinfra/command/send_chan_msg                     │
│      ▼                                                    │
│   meshcore-mqtt ── 15 s Sendeabstand (eingebaut)           │
└──────┬────────────────────────────────────────────────────┘
       │ TCP 5000 (Companion)
       ▼
   Heltec V3  ──────────────►  868 MHz Mesh
       ▲
       │ zweite, unabhängige TCP-Verbindung
   Observer-Host: meshcore-packet-capture (unverändert)
```

## Der Node trägt zwei Verbindungen

Das ist der Punkt, an dem das Ganze steht oder fällt – und er ist erprobt:

> Ein Companion-Node nimmt **zwei gleichzeitige TCP-Clients** auf Port 5000. Observer-Bridge und meshinfra laufen nebeneinander, auf getrennten Hosts, mit getrennten Brokern und getrennten Topic-Prefixen.
>
> Eine **dritte** Verbindung ist nicht mehr unauffällig: der laufende Bridge-Container quittiert das gelegentlich mit `health check failed, attempting recovery` und fängt sich binnen einer Sekunde wieder. Abfragen also sparsam, nicht im Dauerbetrieb.
{.is-info}

Am Observer-Stack wird **nichts** geändert. Kein Reflash, keine neue Firmware, keine andere Konfiguration am Node – außer einem zusätzlichen Kanal, siehe unten.

Bricht der Observer nach dem Start von meshinfra ab und liefert keine Pakete mehr, dann trägt der Node die zweite Verbindung nicht. Das ist ein Grund, den Aufbau neu zu bewerten, und keiner, es mit Reconnect-Schleifen zu übertünchen.

## Warum ein Observer trotzdem ein Observer bleibt

Die Rolle „Observer" beschreibt den **Stack**, nicht das Gerät. Der Node ist und bleibt ein Companion – und ein Companion kann senden. Was ihn zum Observer macht, ist die Bridge daneben, die Gehörtes an den Analyzer meldet.

Zwei Dinge bleiben davon unberührt:

- **Der Observer selbst leitet weiterhin nichts weiter.** Weiterleiten machen nur [Repeater](/repeater).
- **An den Analyzer gehen weiterhin nur echte Empfangsereignisse.** Keine synthetischen Pakete, keine erfundenen Adverts. Das ist eine Bedingung des Betreibers und gilt unverändert → [Observer](/observer)

Was meshinfra sendet, geht **über Funk** ins Netz und wird dort ganz normal von allen gehört – auch vom eigenen Observer. Das ist kein Sonderweg an der Luftschnittstelle vorbei.

## Senden

### Sendefenster — der bequeme Weg

**`http://<Stack-Host>:8080`** — Kanal auswählen, Text einfügen, senden.

Zeigt den Zeichenzähler, das Restkontingent der Stunde, den Verbindungszustand des Nodes und die zuletzt verworfene Nachricht.

Das Sendefenster ist **kein Sonderweg**: Es liefert auf dasselbe Topic ein wie ein Kommando von Hand und geht durch dasselbe Rate-Limit. Die Broker-Zugangsdaten bleiben im Container, der Browser bekommt sie nie zu sehen.

Zu lange Nachrichten werden **abgelehnt statt gekürzt**. Beim Ankündigen eines Beitrags fiele sonst genau der Link am Ende weg.

> Kein Login. Wer im LAN ist, kann senden. Soll nur der Stack-Host selbst zugreifen: `WEBUI_BIND=127.0.0.1`.
{.is-warning}

### Von Hand oder aus einem Skript

```bash
# Kanalnachricht, Standardkanal aus .env
mosquitto_pub -h <Stack-Host> -u infra -P "$MQTT_PASS" \
  -t meshinfra/tx/chan -m "Backup fehlgeschlagen"

# Kanal explizit
mosquitto_pub -h <Stack-Host> -u infra -P "$MQTT_PASS" \
  -t meshinfra/tx/chan -m '{"channel":1,"message":"Backup fehlgeschlagen"}'

# Direktnachricht — Empfänger muss in der Kontaktliste des Nodes stehen
mosquitto_pub -h <Stack-Host> -u infra -P "$MQTT_PASS" \
  -t meshinfra/tx/direct -m '{"destination":"<Kontakt>","message":"Test"}'
```

Bei `tx/direct` ist `destination` Pflicht, Klartext ohne JSON wird verworfen.

## Es gibt keine Erfolgsmeldung

Darauf sollte man sich einstellen, bevor man Alarme daran hängt:

> **Kein Bestätigungs-Topic.** Ob ein Kommando durchging, steht nur im Containerlog. Das Status-Topic trägt den Verbindungszustand zum Node, nicht das Schicksal einzelner Nachrichten.
{.is-warning}

```bash
docker compose logs -f meshcore-mqtt | grep -E "successful|failed"
```

Wer Zustellung sicher wissen muss, baut das oben drauf – oder nimmt für Kritisches einen zweiten Weg.

## Sendezeit: zwei Bremsen

| | Was | Wirkung |
|---|---|---|
| eingebaut | 15 s Sendeabstand | **Abstand** zwischen zwei Sendungen |
| eigener Layer | `RATE_LIMIT_PER_HOUR` | **Menge** pro rollender Stunde |

Der Abstand allein deckelt die Menge nicht – ein Alarmsturm läuft dort ungebremst durch, nur langsamer. Deshalb der zweite Layer. Was darüber hinausgeht, wird **verworfen statt gepuffert** und gemeldet.

Das ist keine Bequemlichkeit, sondern die Bedingung, unter der wir das Band nutzen: 10 % Sendezeitanteil pro Gerät und Stunde → [Rechtliches](/recht) · [Best Practises](/best-practises)

**Die 15 Sekunden nicht runterdrehen.** Und `set dutycycle 10` gilt am Node genauso wie überall sonst.

### Warum das Limit nicht umgehbar ist

Drei getrennte Broker-Konten statt einem. Die ACL gibt dem einliefernden Konto Schreibrecht **nur** auf die `tx/`-Topics; auf die Kommando-Topics darf allein das Gate schreiben. Ein Publish direkt auf ein Kommando-Topic wird vom Broker stillschweigend verworfen – `mosquitto_pub` meldet trotzdem Erfolg, angekommen ist nichts.

Wer nur das Rate-Limit als Konfigurationswert baut, umgeht es beim ersten Debugging selbst. Als Rechtemodell nicht.

## Welcher Kanal wofür

Die Trennlinie läuft nicht zwischen *Mensch* und *Maschine*, sondern zwischen **wiederkehrend** und **einmal relevant**:

| Was | Wohin |
|---|---|
| Alarme, Monitoring, alles Wiederkehrende | **eigener Kanal** |
| Neuigkeiten, die alle hören sollen – ein neuer Beitrag, eine Ankündigung | Gemeinschaftskanal, z. B. `#kf` |

Ein Alarmsturm auf dem Gemeinschaftskanal ist genau die Sorte Verkehr, gegen die das ganze Sendezeit-Kapitel geschrieben ist. Eine Nachricht, die alle angeht, gehört dagegen dorthin, wo alle mitlesen – auch wenn sie technisch über meshinfra rausgeht.

Kanalbelegung am Node, Beispiel:

| Slot | Name | Wofür |
|---|---|---|
| 0 | `Public` | Gemeinschaftskanal – **kein** Dauerverkehr |
| 2 | eigener Kanal | Alarme und Meldungen aus der Infrastruktur |

## Automatisiertes markieren

> **Was nicht in dem Moment ein Mensch getippt hat, wird als solches gekennzeichnet.** Ein Zusatz wie `(sent by meshinfra)` am Ende der Nachricht genügt.
{.is-warning}

Das kostet ein paar Zeichen und erspart die Frage, ob am anderen Ende gerade jemand sitzt. Wer auf eine Maschinennachricht antwortet, soll wissen, dass er das tut.

Gilt für alles, was ein Skript, ein Monitoring oder ein Agent absetzt – unabhängig vom Kanal. Eine Ankündigung, die jemand von Hand ins Sendefenster tippt, braucht die Kennzeichnung nicht.

Bei 140 Zeichen Nutzlast zählt der Zusatz mit. Deshalb kurz halten und den Link nicht ans Ende einer Nachricht setzen, die knapp wird – zu lange Nachrichten werden abgelehnt, nicht gekürzt.

> **Hash-Kanäle sind nicht privat.** Bei Namen mit `#` ist das Secret die ersten 16 Byte von `sha256(name)`, inklusive des `#`. Wer den Namen kennt oder errät, liest mit. Nichts darüber senden, was nicht mitgelesen werden darf → [Kanäle](/kanaele)
>
> Die Kehrseite ist bequem: Ein zweites Gerät braucht keinen Schlüsselaustausch, derselbe Name genügt.
{.is-warning}

Kanäle lassen sich über MQTT **nicht abfragen oder setzen** – die Kanalauswahl im Sendefenster wird von Hand gepflegt, das Setzen läuft direkt über die MeshCore-Bibliothek.

## Umgangsformen

- **Wiederkehrendes auf den eigenen Kanal.** Alarme, Monitoring, Statusmeldungen.
- **Neuigkeiten dorthin, wo alle mitlesen** – selten, relevant, mit Bezug zum Kanal. Dieselben Maßstäbe wie für eine Nachricht aus der App.
- **Automatisiertes kennzeichnen.** Siehe oben.
- **Nichts weiterleiten, was aus einem anderen Funknetz kommt.** Das Netz über einen Server zu überbrücken ist ausdrücklich nicht gewollt.

## Fallstricke

| Symptom | Ursache | Abhilfe |
|---|---|---|
| `mosquitto_pub` meldet Erfolg, nichts passiert | ACL greift – falsches Konto oder falsches Topic | mit dem Einliefer-Konto auf `tx/`, nicht auf `command/` |
| Gar nichts kommt an, keine Fehlermeldung | Topic-Prefix in `.env` geändert, ACL nicht | Mosquitto interpoliert keine Variablen – Prefix in der ACL nachziehen |
| Kommando kurz nach Neustart verpufft | 5 s Startup-Grace-Period | kurz warten |
| Nach jedem Neustart geht dieselbe Nachricht raus | irgendwo `retain=true` auf einem Kommando-Topic | Retain muss aus bleiben; retained Kommando mit leerer Payload löschen |
| Passwort sieht richtig aus, wird nicht akzeptiert | Quoting-Falle in `.env` | keine Anführungszeichen, kein `#`, kein `$` im Wert – Passwörter rein alphanumerisch |
| Observer liefert nach dem Start nichts mehr | Node verträgt die zweite Verbindung nicht | Aufbau neu bewerten, nicht mit Reconnect-Schleifen übertünchen |

Die Quoting-Falle hat in diesem Projekt zweimal zugeschlagen – einmal am Node beim WLAN-Passwort, einmal beim Broker. Nach dem Start prüfen, dass der Container den vollständigen String sieht.

## Bevor du anfängst

- Ein **Observer** ist keine Voraussetzung, aber der bequemste Ausgangspunkt: Node und Firmware sind dann schon fertig → [Observer, Teil A](/observer#teil-a-node-vorbereiten)
- Der Broker bleibt **LAN-intern**. Keine Exposition nach außen.
- `.env` und die Passwortdatei gehören **nicht** ins Git.

---

# Weiterführend

- [meshinfra](https://github.com/achildrenmile/meshinfra) – der Stack, vollständige Referenz. `ARCHITECTURE.md` erklärt Sende- und Empfangsweg, Rechtemodell und Airtime-Budget
- [meshcore-mqtt](https://github.com/ipnet-mesh/meshcore-mqtt) – die MQTT-Anbindung darunter
- [carinthiameshobserver](https://github.com/achildrenmile/carinthiameshobserver) – der Observer-Stack
- [Observer einrichten](/observer) · [Kanäle](/kanaele) · [Best Practises](/best-practises) · [Rechtliches](/recht)

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

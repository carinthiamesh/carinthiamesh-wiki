# Observer einrichten

> Ein Observer ist ein Node, der mithört und jedes gehörte Paket an den Analyzer meldet. Er leitet nichts weiter – das machen nur Repeater – und an den Analyzer gehen ausschließlich echte Empfangsereignisse.
{.is-info}

> **Alternative ohne Raspberry Pi / Docker:** Mit der eigenständigen Firmware **[CarinthiaMesh Observer](/carinthiamesh-observer)** läuft ein Heltec V3 oder Seeed XIAO ESP32-S3 direkt per WLAN/MQTT als Observer — inklusive aktiver Repeater-Health-Checks, Web-UI und OLED-Dashboard.
{.is-success}

Die Rolle beschreibt den **Stack**, nicht das Gerät: Der Node läuft mit Companion-Firmware und könnte senden. Zum Observer macht ihn die Bridge daneben. Wer denselben Node auch als Sende-Endpunkt nutzen will, findet den Weg unter [meshinfra](/meshinfra) – der Observer-Aufbau bleibt dabei unverändert.

Aus den Meldungen vieler Observer entsteht die Netzkarte: Wer hat welches Paket mit welchem SNR gehört, über wie viele Hops, aus welcher Richtung. Ein einzelner Observer sieht einen Ausschnitt, zehn sehen das Netz. Deshalb lohnt es sich, einen beizusteuern – besonders aus Gegenden, aus denen bisher niemand meldet.

## Wer gerade mitschreibt

Stand 21. September 2026, 12:00. **Sechs Observer** melden ans Netz, alle sechs aktiv — jeder hat in der letzten Stunde Pakete geliefert, und in den letzten 24 Stunden hat keiner eine einzige Stunde ausgelassen:

| Observer | Gegend | seit | Pakete 24 h | letzte Stunde | Pakete gesamt |
|---|---|---|---:|---:|---:|
| `AT-SP-GaSt-Observer` | Spittal, 46.80 / 13.49 | 02.09. | 11.048 | 482 | 213.753 |
| `AT-VL-Nötsch-ObsBot` | Gailtal, 46.59 / 13.62 | 07.08. | 7.887 | 371 | 344.673 |
| `AT-WO-Observer` | Lavanttal | 08.07. | 6.727 | 287 | 524.731 |
| `AT-SP-oe8dle-Observer` | Spittal | 07.08. | 3.108 | 132 | 87.741 |
| `AT-KL-WFR-Observer` | Lambichl, 46.58 / 14.28 | 03.09. | 3.047 | 123 | 41.003 |
| `AT-SV-Observer` | Knappenberg | 12.08. | 2.616 | 125 | 342.885 |

> **Korrektur an dieser Tabelle.** Bis zum 5. September stand die letzte Spalte hier als „Pakete 24 h" – tatsächlich war es die **Gesamtzahl seit dem ersten Tag**. Das ist nicht dasselbe und stellt die Liste auf den Kopf: Nach der Gesamtzahl führt `AT-WO-Observer` mit weitem Abstand, weil er seit Juli läuft. In den letzten 24 Stunden liegt der erst drei Wochen alte `AT-SP-GaSt-Observer` deutlich darüber. Beide Spalten stehen jetzt da, die Sortierung folgt den 24 Stunden.
{.is-warning}

**Die sechs zusammen haben in 24 Stunden 34.433 Empfänge gemeldet — es waren aber nur 3.981 verschiedene Pakete.** Jedes Paket wird also im Schnitt rund neunmal registriert, weil es über mehrere Hops läuft und dabei von jedem Observer in Hörweite jedes Mal neu gehört wird. Wer die Spalte „Pakete 24 h" als Verkehrsaufkommen liest, liest sie falsch: Sie zählt **Empfangsereignisse**, nicht Nachrichten → [Das Netz in Zahlen](/repeater-auswertung)

**Der jüngste hört am meisten, und der Abstand ist gewachsen.** `AT-SP-GaSt-Observer` läuft seit dem 2. September und liegt mit 11.048 Paketen in 24 Stunden weiter vor allen anderen — gegenüber dem älteren Spittaler Observer das Dreieinhalbfache. Woran das liegt, sagen die Daten nicht: `AT-SP-oe8dle-Observer` meldet keine Position, ein Vergleich der Standorte ist damit nicht möglich. Zwei im selben Bezirk sind trotzdem kein Widerspruch — was ein Observer hört, entscheidet seine Lage und nicht sein Alter.

**`AT-SV-Observer` hat sich mehr als halbiert** — 6.343 Pakete in 24 Stunden am 6. September, 2.616 am 21. September, damit vom vierten auf den letzten Platz. **Ein Ausfall ist es nicht:** In den 24 Stunden vor dem Abgleich hat er in jeder einzelnen Stunde gemeldet, zwischen 51 und 153 Paketen. Er hört weniger, er hört nicht seltener. **Auffällig ist, was am selben Standort passiert ist:** Der Repeater `AT-SV-Knappenberg-PV` ist im selben Zeitraum von 2338 auf 54 Weiterleitungen in 24 Stunden gefallen und taucht in keinem aufgelösten Paketpfad mehr auf → [Repeaterliste](/repeater#technischer-stand). Ob beides zusammenhängt, lässt sich aus den Daten nicht sagen. Wer in Knappenberg etwas umgestellt hat: kurze Meldung auf `#at-ktn`.

**Der Apostroph im Namen ist weg.** Der Lambichler Observer hieß bis zum 4. September `AT'KL-WFR-Observer` und fiel damit aus jeder Auswertung, die nach `AT-<Bezirk>-` filtert. Jetzt steht er richtig da. Das ist die Art Kleinigkeit, die man nur findet, wenn jemand die Liste durchsieht.

**Ein Observer kann ausfallen, ohne dass es jemandem auffällt.** `AT-SP-oe8dle-Observer` war am 3. September für rund sechs Stunden still, Ende August schon einmal zwei Tage. Solange nur einer eine Gegend abdeckt, verschwindet sie in dieser Zeit aus allen Zahlen, ohne dass im Funk irgendetwas passiert wäre. Seit dem 2. September hat Spittal einen zweiten — genau deshalb.

### Wo noch keiner steht

Nach den Namen der bisherigen sechs sind **Klagenfurt Stadt, Villach, Hermagor, Völkermarkt und Feldkirchen** ohne eigenen Observer. Das heißt nicht, dass von dort nichts ankommt — Pakete finden über Repeaterketten ihren Weg. Es heißt, dass aus diesen Gegenden **niemand direkt hört**, und genau das verzerrt jede Zahl: Wer neben einem Observer steht, sieht auf der Karte groß aus, wer keinen in Reichweite hat, klein → [Das Netz in Zahlen](/repeater-auswertung)

Ein Observer aus einer dieser Gegenden ist deshalb der wirksamste Beitrag, den man gerade leisten kann — wirksamer als ein weiterer Repeater dort, wo schon drei stehen.

## Schritt 0 — Zugang anfragen

Bevor du irgendetwas flashst: **Zugangsdaten besorgen.** Alles andere kannst du vorbereiten, ohne sie läuft am Ende aber nichts.

Schreib an **[OE8YML](https://t.me/oe8yml)** (oe8yml@rednil.at) oder frag in der [Telegram-Gruppe](https://t.me/+iG58z0aZ6u5iZWM0). Damit dein Zugang gleich passt, schick mit:

| Angabe | Beispiel | wofür |
|---|---|---|
| **Node-Name** nach AT-Schema | `AT-FE-Gerlitzen-Observer` | daran hängt der Zugang, ein Zugang je Node |
| **Standort** in Dezimalgrad | `46.6947, 13.9186` | damit klar ist, welche Ecke du abdeckst |
| **Owner Public Key** | 64 Hexzeichen aus der App | ordnet die Meldungen dir zu, nicht nur dem Gerät |

Zurück bekommst du **Benutzername und Passwort** für `mqtt.carinthiamesh.com`. Für MeshMapper brauchst du nichts anzufragen — dort meldet sich der Node selbst an.

> **Sag dazu, wo dein Node stehen wird.** Aus einer Gegend, aus der schon zwei melden, bringt ein dritter wenig; aus einer, aus der noch niemand meldet, sehr viel. Das lässt sich vorher abklären, statt hinterher festzustellen, dass die Ecke längst abgedeckt ist → [Karte](https://map.carinthiamesh.com/)
{.is-info}

Danach die Teile der Reihe nach abarbeiten. Rechne mit **ein bis zwei Stunden**, wenn nichts klemmt.

> **Für die Wardriving-Karte brauchst du gar nichts anzufragen.** `mqtt.meshmapper.net` verlangt keine Zugangsdaten und keine Freischaltung — der Node signiert sein Token selbst. Ein Observer kann also an beiden Karten hängen, an unserer und an [klu.meshmapper.net](https://klu.meshmapper.net/). Die Einstellungen dafür stehen weiter unten unter [Dritter Broker: MeshMapper](#dritter-broker-meshmapper).
{.is-info}

## Zwei Wege — such dir einen aus

Beide sind erprobt. Der Unterschied liegt nur darin, wie die Bridge läuft und wie der Node angebunden ist.

| | **Weg 1: Docker** | **Weg 2: Systemdienst** |
|---|---|---|
| **Nimm den, wenn** | du schon einen Server mit Docker betreibst | du ein Gerät übrig hast, auf dem sonst nichts läuft |
| **Node hängt** | im WLAN, per TCP erreichbar | per USB am selben Rechner |
| **Aufwand** | `.env` ausfüllen, zwei Container starten | ein Installer, Assistent durchklicken |
| **Lokaler MQTT-Spiegel** | ja | nein |
| **Erprobt mit** | Heltec V3, Linux-Host | Heltec V4, Raspberry Pi |
| **Anleitung** | [Teil A](#teil-a-node-vorbereiten) → [Teil B](#teil-b-bridge-aufsetzen-weg-1-docker) → [Teil C](#teil-c-funktionstest) | [Teil A](#teil-a-node-vorbereiten) (ohne A2/A3) → [Variante ohne Docker](#variante-ohne-docker-als-systemdienst-weg-2) |

**Teil A ist für beide gleich** – der Node muss so oder so geflasht und eingestellt sein.

> **Es gibt noch einen dritten Weg, den wir nicht selbst gegangen sind.** Manche Firmware meldet direkt an MQTT, ohne Companion und ohne Bridge daneben — dann wird ein bestehender **Repeater oder Room Server** selbst zum Observer. In Kärnten laufen zwei so: `AT-SP-9872-SAPPL-REP` und `AT-KL-WFR-RS`, beide mit einem `letsmesh.net-dev`-Build. **`AT-KL-WFR-RS` ist seit August aus unserer Karte gefallen** — was nichts darüber sagt, ob er noch an letsmesh.net meldet; unsere Karte kennt ihn nur über Funk. Sie melden nicht an unseren Broker, sondern an **letsmesh.net** — und tauchen trotzdem auf der Abdeckungskarte auf, weil MeshMapper aus beiden Brokern liest und die Daten entdoppelt. Wie das eingerichtet wird, steht bei [MeshMapper](https://wiki.meshmapper.net/mqtt-main/), dort auch Varianten für Home Assistant und PyMC. Wenn du es zum Laufen bringst: **bitte hier ergänzen.**
{.is-info}

Wenn du dich nicht entscheiden kannst: Docker, wenn ohnehin ein Server läuft. Sonst der Systemdienst, das ist der kürzere Weg.

Von oben nach unten abarbeiten, dann läuft es.

## Was du brauchst

| | |
|---|---|
| **Node** | Heltec WiFi LoRa 32 V3, **868-MHz-Variante** |
| **Host für die Bridge** | Irgendetwas mit Docker, ~150 MB RAM. Ein vorhandener Server genügt |
| **WLAN** | 2,4 GHz am Standort des Nodes |
| **Zugangsdaten** | Benutzer und Passwort für den Broker – siehe [Schritt 0](#schritt-0-zugang-anfragen) |

Zu den Zugangsdaten: Es gibt **pro Node einen eigenen Zugang**, keinen gemeinsamen Account. Nur so lässt sich später zuordnen, wer was meldet, und im Bedarfsfall einzeln sperren.

Ein eigenes Gerät nur für den Observer brauchst du nicht. Der Node hängt im WLAN, die Bridge läuft auf etwas, das ohnehin schon durchläuft.

> **Getestet ist genau eine Kombination:** Heltec V3 als Node, Linux-Host mit Docker für die Bridge. Diese Anleitung beschreibt deshalb nur die.
>
> Beides ist der Sache nach nicht zwingend. Als Node sollte jedes Gerät taugen, auf dem eine Companion-Firmware mit WLAN und TCP-Server läuft. Und die Bridge ist ein Docker-Image – sie sollte überall laufen, wo Docker läuft: NAS, Mac, Windows, Mini-PC, VPS. **Ausprobiert haben wir das nicht.**
>
> Bereits gemeldet: **Heltec V4 per USB an einem Raspberry Pi**, ohne Docker – siehe unten.
>
> Wenn du es mit anderer Hardware oder auf einem anderen Host zum Laufen bringst: **bitte hier ergänzen.** Dann steht beim nächsten nicht mehr „sollte gehen", sondern was tatsächlich funktioniert.
{.is-info}

> **Antenne vor dem ersten Einschalten anschrauben.** Senden ohne Antenne zerstört den Sendeverstärker.
{.is-danger}

---

# Teil A — Node vorbereiten

## A1. Firmware flashen

Wir nutzen **meshcomod** mit der Build-Umgebung `Heltec_v3_companion_radio_usb_tcp`.

Die Rolle ist **Companion**, und das ist eine bewusste Wahl: Nur der Companion hat den TCP-Client-Port, über den die Bridge strukturierte Paketereignisse bekommt. Ein Repeater hat den nicht.

1. Fertiges Release von den [meshcomod-Releases auf GitHub](https://github.com/ALLFATHER-BV/meshcomod/releases) laden. Selbst bauen ist nicht nötig
2. Die **merged**-Datei für die richtige Build-Umgebung nehmen – sie schreibt ab `0x0`. Sie heißt nach dem Muster:
   `Heltec_v3_companion_radio_usb_tcp-v<version>-<commit>-merged.bin`
3. In **Chrome oder Edge** (Web Serial) auf [flasher.meshcore.io](https://flasher.meshcore.io) gehen
4. **Custom Firmware** wählen und die `.bin` hochladen
5. Flashen

> **`flasher.meshcomod.com` ist derzeit nicht erreichbar** (Stand 8. August 2026 – die Domain löst auf, aber der Server antwortet weder auf Port 443 noch 80). Deshalb der Weg über den offiziellen MeshCore-Flasher, der Custom Firmware unterstützt: `.bin` für ESP32-Geräte, `.zip` für nRF52.
{.is-warning}

**Board wird nicht erkannt:** BOOT gedrückt halten, RESET kurz drücken, BOOT loslassen. Taucht es auch dann nirgends auf, liegt es am Kabel oder am USB-Seriell-Treiber – der Heltec V3 hängt an einem CP2102, den Windows nicht mehr von selbst mitbringt → [Wenn das Board nicht erkannt wird](/flashen#wenn-das-board-nicht-erkannt-wird)

**Display bleibt nach dem Flashen schwarz:** Es war die app-only-Datei statt der merged. Nochmal mit der richtigen Datei flashen.

## A2. WLAN einrichten

> **Es gibt keine serielle Textkonsole.** Companion-Builds legen auf USB das binäre Companion-Protokoll, kein Textprotokoll. PuTTY, `config.meshcore.io` und die Konsole im Flasher scheitern deshalb alle – das ist erwartetes Verhalten und kein Defekt. Nicht dort suchen.
{.is-warning}

Konfiguriert wird über den **Meshcomod-Chat-Kontakt** in der MeshCore-App. Der ist ab Werk favorisiert und steht unten in der Kontaktliste. Befehle dort laufen lokal am Gerät und gehen **nicht** über LoRa.

Node per Bluetooth koppeln, Meshcomod-Kontakt öffnen, dann der Reihe nach:

```
help
wifi scan
wifi use <n>
wifi set pwd DeinPasswort
wifi apply
wifi status
```

`<n>` ist die Nummer aus der Liste, die `wifi scan` ausgibt.

Erwartet bei `wifi status`: `connected=1` und eine IP-Adresse.

**Die Falle, die hier wirklich zuschlägt:** das WLAN-Passwort **ohne Anführungszeichen** setzen.

```
richtig:  wifi set pwd MeinPasswort123
falsch:   wifi set pwd "MeinPasswort123"
```

Mit Quotes werden diese wörtlich Teil des Passworts, und `wifi status` meldet dauerhaft `connected=0`. Anführungszeichen nur, wenn das Passwort selbst Leerzeichen enthält.

Zwei weitere Kleinigkeiten:

- **Nur 2,4 GHz.** Eine 5-GHz-only-SSID sieht der Node nicht
- Der erste `help`-Aufruf in einem frischen Chat antwortet manchmal nicht – einfach nochmal senden
- Beim ersten BLE-Verbindungsversuch einmal trennen und neu verbinden

## A3. IP festnageln

IP am Netzwerk-Tab des Displays ablesen oder aus `wifi status`.

Dann im Router eine **DHCP-Reservierung** auf diese IP setzen. Das ist **nicht optional** – ohne sie zeigt die Bridge-Konfiguration nach dem nächsten Lease-Wechsel ins Leere.

Der TCP-Port ist **5000**.

## A4. Node-Einstellungen in der App

**Name** nach AT-Schema:

```
AT-<Bezirkskennzeichen>-<Name>
```

Bezirkskennzeichen sind die Kfz-Kürzel: K, KL, VI, VL, FE, HE, SV, SP, VK, WO.

**Position** in Dezimalgrad eintragen, sonst erscheint der Observer nicht sinnvoll auf der Karte.

**Radio-Preset** – Preset **EU/UK Narrow**:

| Parameter | Wert |
|---|---|
| Frequenz | **869.618 MHz** |
| Bandbreite | **62.5 kHz** |
| Spreading Factor | **SF8** |
| Coding Rate | **8** |

In der CLI-Kurzform:

```
set radio 869.618,62.5,8,8
```

> **Das Preset muss exakt stimmen.** Weicht ein einziger Wert ab, ist der Node taub: Die Bridge verbindet sich sauber, meldet keinen Fehler – und liefert nie ein Paket. Das ist die mit Abstand häufigste Ursache für einen Observer, der „läuft", aber nichts sieht.
{.is-danger}

Quelle: [meshcore.at](https://meshcore.at/). Siehe auch [Funkeinstellungen](/netz/einstellungen).

**Duty Cycle** auf den europäischen Wert – ab Werk steht er auf 50 %:

```
set dutycycle 10
```

**Owner Info** setzen, damit man den Observer zuordnen kann:

```
set owner.info 📌 Standort|📻 Gerät|📡 Antenne|🌐 Regions aktiv|✉ deine Erreichbarkeit
```

**Regionen** freischalten – in der App unter *Manage Regions*, alle auf „Flood Allowed":

`*` · `at` · `at-ktn` · `at-ktn-<bezirk>` · `at-sued` · `europe`

### Regionen prüfen mit CoreScope

Problem: Ein Repeater ohne freigeschaltete Region sieht auf der Karte gesund aus. CoreScope hat dafür die Seite *Scope audit*. Sie stellt die konfigurierten und die beobachteten Scopes je Repeater nebeneinander.

Die Seite der **konfigurierten** Scopes bleibt leer, solange sie niemand beim Repeater abfragt. Das geht auf zwei Wegen:

- über einen ESP32-Observer mit der Neighbour-Report-Firmware (`set mqtt.neighbors on`)
- über die App [CoreDrive RX](/coredrive) in Reichweite des Repeaters

Was ein Scope ist und was `*` bedeutet → [Regionen](/netz/einstellungen#regionen)

Beides ausführlich erklärt auf [Repeater Setup Guide](/repeater-setup).

---

# Teil B — Bridge aufsetzen (Weg 1: Docker)

Läuft auf dem Docker-Host. Zwei Container: die Bridge und ein lokaler Mosquitto als Spiegel. Die Befehle unten sind für Linux geschrieben.

## B1. Repo holen

```bash
git clone https://github.com/achildrenmile/carinthiameshobserver.git
cd carinthiameshobserver/stack
```

## B2. Konfiguration anlegen

```bash
cp .env.example .env
chmod 600 .env
```

`.env` öffnen. Diese Werte sind für carinthiamesh bei allen gleich:

```bash
MESHCORE_TCP_HOST=<IP-deines-Nodes>
MESHCORE_TCP_PORT=5000

OWNER_PUBLIC_KEY=<dein Owner Public Key>

CARINTHIA_ENABLED=true
CARINTHIA_HOST=mqtt.carinthiamesh.com
CARINTHIA_PORT=443
CARINTHIA_TRANSPORT=websockets
CARINTHIA_TLS=true
CARINTHIA_TLS_VERIFY=true
CARINTHIA_IATA=KLU

CARINTHIA_USER=<vom Betreiber>
CARINTHIA_PASS=<vom Betreiber>
```

Daraus ergibt sich das Topic `meshcore/KLU/<PUBLIC_KEY>/packets`. Den Public Key des **Nodes** liest die Bridge selbst aus – nicht von Hand setzen.

> **`OWNER_PUBLIC_KEY` ist etwas anderes** und muss von Hand hinein: Er sagt, **wem** der Observer gehört, und hängt die Meldungen an dich als Person statt nur an ein Gerät. 64 Hexzeichen. Fehlt er, läuft alles trotzdem — die Zuordnung fehlt dann eben. Ein falsches Format wird in den Logs als `Invalid owner public key format` gemeldet und stillschweigend weggelassen.
{.is-info}

> **Quoting-Regel, an der die meisten scheitern:** Werte ohne Anführungszeichen und ohne Escaping schreiben. Docker Compose nimmt den Rest der Zeile wörtlich.
>
> ```bash
> richtig:  CARINTHIA_PASS=BeispielPasswort]mit"Sonderzeichen?
> falsch:   CARINTHIA_PASS="BeispielPasswort]mit\"Sonderzeichen?"
> ```
>
> `]`, `"`, `?`, `!`, `&` und Leerzeichen sind unproblematisch. Zwei Zeichen nicht: **`#`** leitet einen Kommentar ein, der Rest der Zeile verschwindet. **`$`** löst Compose-Interpolation aus. Enthält dein Passwort eines davon, lass es dir vom Betreiber ändern.
{.is-warning}

### Dritter Broker: MeshMapper

Für die [Wardriving-Karte](/wardriving) meldet der Observer zusätzlich an MeshMapper. Das ist kein Ersatz für carinthiamesh, sondern kommt daneben — **MeshMapper kann sich die Daten nicht von unserem Broker holen**, jeder Observer muss selbst dorthin melden.

```bash
MESHMAPPER_ENABLED=true
MESHMAPPER_HOST=mqtt.meshmapper.net
MESHMAPPER_PORT=443
MESHMAPPER_TRANSPORT=websockets
MESHMAPPER_TLS=true
MESHMAPPER_TLS_VERIFY=true
MESHMAPPER_IATA=KLU
```

**Hier gibt es keine Zugangsdaten zu erfragen.** Der Node signiert sein Anmeldetoken selbst mit seinem Ed25519-Schlüssel — in den Logs steht dann `Using JWT authentication [aud: mqtt.meshmapper.net]`. Der Owner Public Key von oben wird mitgeschickt.

> **Die Broker-Nummern müssen lückenlos sein.** Die Bridge sucht ab `MQTT1` aufwärts und hört beim ersten fehlenden `PACKETCAPTURE_MQTT<n>_ENABLED` auf. Wer MQTT2 auslässt und gleich MQTT3 einträgt, hat einen Broker, der nie verbunden wird — ohne Fehlermeldung.
{.is-warning}

**Freigeschaltet werden musst du dafür nicht.** Es gibt keinen Antrag und keine Warteliste: Der Node meldet sich mit seinem eigenen Token an, und der IATA-Code im Topic — `meshcore/KLU/<PUBLIC_KEY>/packets` — ordnet ihn der Kärntner Region zu. Steht dort ein anderer Code, landen deine Daten in einer fremden Region, nicht bei uns.

Ob du angekommen bist, siehst du auf [klu.meshmapper.net](https://klu.meshmapper.net/): Die Region listet ihre Observer mit Namen, den ersten sechs Zeichen des Public Key und dem Broker, über den sie melden — **MM** für MeshMapper, **LM** für letsmesh.net.

> **MeshMapper liest aus zwei Brokern.** Wer schon an `letsmesh.net` meldet, taucht in der Region auf, ohne hier irgendetwas einzurichten — genau so sind zwei unserer drei Observer dazugekommen. Doppelte Meldungen desselben Pakets werden zusammengeführt, es schadet also nichts, an beide zu melden.
{.is-info}

## B3. Host-Ports prüfen

```bash
for p in 1883 9001; do
  ss -ltn "sport = :$p" | grep -q LISTEN && echo "$p BELEGT" || echo "$p frei"
done
```

Belegt? In `.env` ausweichen:

```
MOSQUITTO_HOST_PORT=1884
MOSQUITTO_WS_HOST_PORT=9002
```

Das betrifft nur die Ports nach außen. Container-intern bleibt alles auf 1883/9001.

## B4. Passwort für den lokalen Broker erzeugen

Nur alphanumerisch, siehe Quoting-Regel:

```bash
tr -dc 'A-Za-z0-9' </dev/urandom | head -c 32; echo
```

Ergebnis in `.env` als `LOCAL_MQTT_PASS` eintragen.

## B5. Passwortdatei für Mosquitto anlegen

```bash
cd config/mosquitto

docker run --rm --user $(id -u):$(id -g) -v "$PWD":/work eclipse-mosquitto:2 \
  mosquitto_passwd -c -b /work/passwd meshbridge '<DEIN_PASSWORT>'

docker run --rm -v "$PWD":/work alpine:3 \
  sh -c 'chown 1883:1883 /work/passwd && chmod 600 /work/passwd'

cd ../..
```

Der zweite Befehl setzt Eigentümer **1883** – die UID, unter der Mosquitto im Container läuft. Ohne das kann er die Datei nicht lesen und startet nicht.

## B6. Mosquitto starten

Zuerst allein, damit ein Fehler eindeutig zuzuordnen ist:

```bash
docker compose up -d mosquitto
docker compose ps
```

Erwartet: `healthy`.

## B7. Bridge starten

```bash
docker compose up -d bridge
docker compose logs -f bridge
```

Erwartet:

```
Connecting via TCP to 192.168.1.50:5000
Connected to: {'public_key': '…', 'name': 'AT-KL-Dein-Node', 'radio_freq': 869.618, …}
Connected to local-mosquitto at mosquitto:1883 (transport=tcp, tls=False)
Connected to carinthiamesh at mqtt.carinthiamesh.com:443 (transport=websockets, tls=True)
Connected to meshmapper at mqtt.meshmapper.net:443 (transport=websockets, tls=True)
Connected to 3 MQTT broker(s)
```

**Sieh dir die Zeile `Connected to:` genau an.** Sie zeigt die tatsächlichen Radio-Einstellungen des Nodes. Steht dort nicht `869.618`, stimmt das Preset nicht – zurück zu A4, bevor du weitermachst.

## B8. Passwort im Container verifizieren

Der am häufigsten übersprungene Schritt:

```bash
docker compose exec bridge printenv PACKETCAPTURE_MQTT2_PASSWORD | od -c
```

`od -c` zeigt jedes Byte einzeln. Zeichenweise mit dem Sollwert vergleichen. Tauchen am Anfang oder Ende `"` auf, die nicht hingehören, ist die Quoting-Falle zugeschnappt.

## B9. Alles zusammen

```bash
docker compose up -d
docker compose ps
```

Zwei Services, beide `healthy`.

---

# Variante ohne Docker, als Systemdienst (Weg 2)

> **Zweiter erprobter Weg**, beigetragen von **Dominik Leitner** (07.08.2026). Er läuft auf einem Raspberry Pi, auf dem sonst nichts läuft, mit einem **Heltec V4 per USB**. Wenn du ein Gerät übrig hast, ist das der kürzere Weg – der Installer des Projekts erledigt fast alles.
{.is-info}

Statt Teil B. Teil A (Node vorbereiten) gilt weiter – mit einem Unterschied: Hängt der Node **per USB** am Rechner, brauchst du **kein WLAN am Node**. Die Schritte A2 und A3 entfallen dann, A1 und A4 bleiben.

## Verbindungsart

| Aufbau | Verbindungsart |
|---|---|
| Node im WLAN, Bridge auf einem anderen Host | `tcp`, Port 5000 |
| Node per USB am selben Rechner | `serial` |

> Das widerspricht **nicht** dem Hinweis aus A2, dass es keine serielle Textkonsole gibt. Über USB läuft das binäre Companion-Protokoll – genau das, was die Bridge spricht. Ein Terminalprogramm zeigt deshalb Zeichensalat, die Bridge nicht.
{.is-info}

## Installation

Den Installer des Projekts herunterladen und ausführen. Diese Form empfiehlt das Skript selbst – `curl | sudo bash` lehnt es ab, weil dann die Rückfragen des Assistenten keine Eingaben mehr bekommen:

```bash
tmp=$(mktemp) \
  && curl -fsSL https://raw.githubusercontent.com/agessaman/meshcore-packet-capture/main/install.sh -o "$tmp" \
  && sudo bash "$tmp"; rm -f "$tmp"
```

Der Installer legt ein Python-venv an, installiert das Paket und richtet einen systemd-Dienst ein.

Im **Assistenten**:

- Als Installationsart **System Service** wählen, nicht Docker
- Als Verbindungsart **serial** (USB) bzw. **tcp** (WLAN)
- Broker-Daten eintragen – dieselben wie in B2: `mqtt.carinthiamesh.com`, Port `443`, WebSockets, TLS an, IATA `KLU`, dazu deine Zugangsdaten vom Betreiber
- Als zweiten Broker `mqtt.meshmapper.net` anlegen, Port `443`, WebSockets, TLS an, IATA `KLU`, Anmeldung über **MeshCore Auth Token** mit Audience `mqtt.meshmapper.net` – dort keine Zugangsdaten eintragen

Danach einmal neu starten:

```bash
sudo reboot
```

## Prüfen

```bash
systemctl status meshcore-packet-capture
journalctl -u meshcore-packet-capture -f
```

Erwartet werden dieselben Zeilen wie in Teil C – `Connected to:` mit `'radio_freq': 869.618`, danach `Connected to MQTT broker`.

Die Prüfschritte aus Teil C gelten sinngemäß, nur mit anderen Befehlen:

| Teil C sagt | Ohne Docker |
|---|---|
| `docker compose logs bridge` | `journalctl -u meshcore-packet-capture -f` |
| `docker compose ps` | `systemctl status meshcore-packet-capture` |
| `docker compose up -d` | `sudo systemctl restart meshcore-packet-capture` |

**C1** (Node erreichbar) entfällt bei USB-Anschluss. **C3** (lokale Pakete) ebenfalls – bei dieser Variante gibt es keinen lokalen Mosquitto. Wer den Spiegel und den Anschlusspunkt für Grafana oder Node-RED will, nimmt den Docker-Weg aus Teil B.

## Zwei Anmerkungen zum Bericht

- **`nvm` bzw. Node.js wird nicht gebraucht.** Der Installer ist reines Python – venv, pip, systemd. Im Skript kommt weder `node` noch `npm` vor. Der Schritt schadet nicht, ist aber überflüssig
- Der Installer holt sich standardmäßig die **neueste veröffentlichte Version**. Wer eine feste Version will, pinnt sie mit `--tag`

---

# Teil C — Funktionstest

> Der Reihe nach. **Bei einem Fehlschlag dort stehen bleiben und die Ursache beheben**, nicht zum nächsten Schritt weitergehen – alles danach wäre Folgefehler.
{.is-warning}

## C1. Ist der Node erreichbar?

```bash
timeout 2 bash -c 'echo > /dev/tcp/<IP-deines-Nodes>/5000' && echo "erreichbar" || echo "NICHT erreichbar"
```

IP unbekannt? Subnetz absuchen:

```bash
for i in $(seq 1 254); do
  (timeout 1 bash -c "echo > /dev/tcp/192.168.1.$i/5000" 2>/dev/null \
     && echo "Port 5000 offen: 192.168.1.$i") &
done; wait
```

Melden sich mehrere Hosts: Companions machen zusätzlich Port **8765** auf. Wer beides offen hat, ist der Node. Gebraucht wird 8765 nicht, es ist nur ein gutes Erkennungsmerkmal.

## C2. Hat sich die Bridge verbunden?

```bash
docker compose logs bridge | grep "Connected to:"
```

Erwartet: eine Zeile mit Public Key, Node-Namen und `'radio_freq': 869.618`.

## C3. Kommen lokal Pakete an?

```bash
docker compose exec mosquitto sh -c \
  'mosquitto_sub -h 127.0.0.1 -t "#" -v -u "$MOSQ_USER" -P "$MOSQ_PASS"'
```

Erwartet: laufend Zeilen wie

```
meshcore/KLU/A1B2…/packets {"origin":"AT-KL-Dein-Node","type":"PACKET","SNR":"12.5","RSSI":"-48",…}
```

Kommt nichts? Erst in die Bridge-Logs sehen. Steht dort `Captured packet`, liegt es am Broker. Steht dort nichts, hört der Node nichts – dann ist das Radio-Preset dran, nicht die Software.

Bei ruhigem Netz kann es dauern. Geduld ist hier billiger als Fehlersuche.

## C4. Steht der Upstream?

```bash
docker compose logs bridge | grep -i carinthia
```

Erwartet – **beide** Zeilen:

```
Connected to carinthiamesh at mqtt.carinthiamesh.com:443 (transport=websockets, tls=True)
Connected to MQTT broker: carinthiamesh
```

Die erste heißt nur „Socket steht". Die zweite kommt aus dem Connect-Callback und bedeutet: Der Broker hat CONNACK ohne Fehler geschickt, die Authentifizierung ist akzeptiert.

`Connection Refused: not authorised` → Passwort. Zurück zu B8.

## C5. Geht es an alle Broker?

```bash
docker compose logs bridge | grep "Captured packet"
```

```
📦 Captured packet #1: F type 4, 126 bytes, SNR: 13.25, RSSI: -48, hash: 2837…  (MQTT: 3/3)
```

`(MQTT: 3/3)` heißt: an alle drei publiziert — lokaler Mosquitto, carinthiamesh, MeshMapper. Steht dort `2/3`, hat einer abgelehnt. Welcher, sagt `docker compose logs bridge | grep -i "Connected to MQTT broker"`.

Ohne MeshMapper sind es entsprechend `2/2`.

## C6. Bist du auf der Karte sichtbar?

Auf [map.carinthiamesh.com](https://map.carinthiamesh.com/) nach deinem Node-Namen suchen.

> `last_seen` steigt nur, wenn Funkverkehr hereinkommt. Bei ruhigem Netz bleibt der Wert stehen, ohne dass etwas kaputt ist. Immer gegen die Bridge-Logs gegenprüfen.
{.is-info}

## C7. Übersteht es einen Neustart?

```bash
docker compose down
docker compose up -d
sleep 30
docker compose ps
docker compose logs bridge | grep "Connected to MQTT broker"
```

Beide Broker müssen wieder auftauchen. Erst dann ist der Observer fertig.

---

# Wenn etwas nicht geht

| Symptom | Ursache | Behebung |
|---|---|---|
| `wifi status` meldet dauerhaft `connected=0` | Passwort mit Anführungszeichen gesetzt | `wifi set pwd` ohne Quotes wiederholen, dann `wifi apply` |
| WLAN wird bei `wifi scan` nicht gefunden | 5-GHz-only-SSID | 2,4 GHz aktivieren |
| Display bleibt nach dem Flashen schwarz | app-only-Datei statt merged geflasht | Mit der merged-Datei neu flashen |
| Board wird vom Flasher nicht erkannt | Bootloader-Modus fehlt | BOOT halten, RESET kurz, BOOT loslassen |
| Board taucht am Rechner gar nicht auf | Ladekabel oder fehlender USB-Seriell-Treiber | [Wenn das Board nicht erkannt wird](/flashen#wenn-das-board-nicht-erkannt-wird) |
| `flasher.meshcomod.com` lädt nicht | Server offline | Über [flasher.meshcore.io](https://flasher.meshcore.io) → Custom Firmware flashen, Datei von den GitHub-Releases |
| Serielle Konsole antwortet nicht | Companion-Builds haben keine Textkonsole | Kein Defekt. Über den Meshcomod-Chat-Kontakt konfigurieren |
| `Connection refused` zum Node | Node nicht im WLAN, IP gewandert | DHCP-Reservierung prüfen, dann C1 |
| Bridge verbindet, aber **nie** ein Paket | Radio-Preset am Node falsch | Werte in der `Connected to:`-Zeile gegen A4 halten. Am Node korrigieren |
| Pakete nur sehr selten | HF-Lage | Antenne, Standort, Höhe. Keine Softwarefrage |
| `Failed to connect to any MQTT broker` | kein Broker erreichbar | Reihenfolge: erst `mosquitto` `healthy`, dann `bridge` |
| TLS-Handshake scheitert | Systemzeit falsch | Zuerst `timedatectl` – eine falsche Uhr erzeugt Zertifikatsfehler, die keine sind. Danach `openssl s_client -connect mqtt.carinthiamesh.com:443` |
| `Connection Refused: not authorised` (Upstream) | Passwort abgeschnitten oder mit Quotes | `docker compose exec bridge printenv PACKETCAPTURE_MQTT2_PASSWORD \| od -c` |
| `Connection Refused: not authorised` (lokal) | `.env` passt nicht zu `passwd` | Benutzer neu setzen, dann `docker compose up -d` – **nicht** `restart`, das liest die `.env` nicht neu |
| mosquitto startet nicht, `Error opening password file` | `passwd` gehört nicht UID 1883 | `chown`-Befehl aus B5 wiederholen |
| `passwd` ist plötzlich ein Verzeichnis | Bind-Mount zeigte auf eine nicht existierende Datei | Verzeichnis löschen, Datei nach B5 neu erzeugen |
| Nur MQTT1 verbindet | Lücke in der Broker-Nummerierung | Lückenlos ab 1 nummerieren, jeder Slot braucht `_ENABLED` |
| Node nicht auf der Karte | falscher IATA-Code | Topic beim Mitlesen gegen `meshcore/KLU/<PUBKEY>/packets` halten |
| `Failed to enable TCP keepalive` | Socket lässt die Option nicht setzen | Kosmetisch. Auto-Reconnect greift trotzdem |

**Wenn nichts offensichtlich ist:** von unten nach oben durch die Kette aus Teil C. Der erste Fehler zählt, alles danach ist Folge. Und Logs lesen statt raten: `docker compose logs bridge | head -50` zeigt die komplette Startsequenz.

---

# Betrieb

```bash
docker compose ps                    # Status
docker compose logs -f bridge        # mitlesen
docker compose pull && docker compose up -d   # aktualisieren
```

Der lokale Mosquitto ist dein Spiegel: Dieselben Pakete liegen unabhängig vom Upstream bei dir, als Anschlusspunkt für Grafana, Node-RED oder eigene Skripte. Er läuft ohne TLS – **nicht ins Internet exponieren**.

> Keine synthetischen Pakete oder Adverts an den Upstream schicken. Der Analyzer-Betreiber behält sich vor, Zugänge zu sperren, wenn Daten oder APIs zum Überbrücken getrennter Funknetze benutzt werden.
{.is-danger}

Das betrifft den Weg **zum Analyzer**. Echte Funknachrichten über denselben Node zu senden ist etwas anderes und ausdrücklich in Ordnung – sie gehen über die Luftschnittstelle und werden ganz normal von allen gehört, auch vom eigenen Observer.

## Denselben Node zum Senden nutzen

Ein Companion-Node nimmt **zwei gleichzeitige TCP-Clients** auf Port 5000. Neben der Observer-Bridge kann ein zweiter Stack laufen, der aus der eigenen IT heraus Nachrichten ins Netz schickt – Monitoring, Alarme, Ankündigungen. Am Observer-Aufbau ändert sich dabei nichts: anderer Host, anderer Broker, anderer Topic-Prefix, kein Reflash.

Teil A dieser Anleitung gilt unverändert weiter, der Rest steht auf einer eigenen Seite → [meshinfra](/meshinfra)

---

# Weiterführend

- [carinthiameshobserver](https://github.com/achildrenmile/carinthiameshobserver) – der Docker-Stack, vollständige Referenz mit Architektur und Begründungen
- [meshcomod](https://github.com/ALLFATHER-BV/meshcomod) – die Firmware, [Releases](https://github.com/ALLFATHER-BV/meshcomod/releases)
- [flasher.meshcore.io](https://flasher.meshcore.io) – Web-Flasher, kann Custom Firmware
- [meshcore-packet-capture](https://github.com/agessaman/meshcore-packet-capture) – die Bridge
- [meshcore.at](https://meshcore.at/) – Preset und Doku für Österreich
- [Funkeinstellungen](/netz/einstellungen) · [Rollen](/rollen) · [Node-Karte](/netz/karte)

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

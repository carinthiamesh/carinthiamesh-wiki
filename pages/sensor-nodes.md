# Sensor-Nodes: Beispiele zum Nachbauen

> Vier Beispiele für eigenständige MeshCore-Sensoren — Tür, Wasser, Klima, Taster — mit Stückliste, Schaltplan, Firmware und Anleitung. **Status: kompiliert und simuliert, noch nicht auf Hardware getestet.**
{.is-warning}

Das Projekt [carinthiamesh-sensor-nodes](https://github.com/achildrenmile/carinthiamesh-sensor-nodes) sammelt Beispiele für Sensor- und Aktor-Nodes im MeshCore-Netz. Sie bauen auf der offiziellen Vorlage `simple_sensor` von MeshCore auf. Ein Sensor am **Repeater** steht dagegen unter [Sensoren am Repeater](/sensoren).

## Die Beispiele

| Beispiel | Hardware | Was es macht |
|---|---|---|
| [button-sensor](https://github.com/achildrenmile/carinthiamesh-sensor-nodes/tree/main/examples/button-sensor) | Heltec V3, 4 Taster, LED, Buzzer | Tastendruck als Direktnachricht, LED und Buzzer per Admin-Befehl |
| [door-sensor](https://github.com/achildrenmile/carinthiamesh-sensor-nodes/tree/main/examples/door-sensor) | Heltec V3, Reed-Kontakt | Tür oder Fenster auf/zu als Alert |
| [leak-sensor](https://github.com/achildrenmile/carinthiamesh-sensor-nodes/tree/main/examples/leak-sensor) | Heltec V3, Wassersensor-Modul | Wasser erkannt: Alert mit hoher Priorität bis zum ACK |
| [climate-sensor](https://github.com/achildrenmile/carinthiamesh-sensor-nodes/tree/main/examples/climate-sensor) | Heltec V3, BME280 | Temperatur, Feuchte, Druck als Telemetrie; Alerts bei Frost und hoher Feuchte |

Builds gibt es außerdem für **RAK4631** und **XIAO nRF52840** (mit Wio-SX1262). Auch sie sind nur kompiliert, nicht an Hardware geprüft.

**Einstieg:** [Getting Started](https://github.com/achildrenmile/carinthiamesh-sensor-nodes#getting-started-schritt-für-schritt) — für alle, die noch nie eine Firmware gebaut haben: PC, USB-Datenkabel, rund eine Stunde, der erste Build dauert 5 bis 15 Minuten. Danach die `anleitung.md` des gewählten Beispiels.

## Der Simulator im Browser

[Simulator öffnen](https://achildrenmile.github.io/carinthiamesh-sensor-nodes/) — Taster klicken, Tür öffnen, Wasser anlegen, Temperatur verstellen, dazu ein simuliertes Handy mit Funkprotokoll. Wählbar sind Beispiel und Board (Heltec V3, RAK4631, XIAO nRF52840), optional mit Repeater und Paketverlust.

| | |
|---|---|
| **Läuft echt** | der Beispielcode (`main.cpp`) und der MeshCore-Kern (Stand 81dbae5, v1.18.0), als WebAssembly kompiliert |
| **Nachgebaut** | Funk, Handy, Sensoren und das Board |
| **Nicht geprüft** | das Verhalten auf echter Hardware: Verdrahtung, Pegel, Prellen echter Kontakte, Reichweite, Chip-Verhalten |

Das sind **keine echten Firmware-Binaries**. Was der Simulator lädt, lässt sich nicht flashen; die echte Firmware baut man wie im Getting Started mit PlatformIO. Ein grüner Lauf heißt: Die Logik tut, was sie soll.

## Beispiel ändern und ausprobieren

Im Browser selbst kompilieren geht nicht. Emception wurde getestet und ist mit rund 4 Minuten und 60 bis 70 MB zu aufwendig. Stattdessen:

1. Repository klonen und `scripts/sim-dev.sh door-sensor` ausführen. Es richtet MeshCore und Emscripten einmalig ein und öffnet den Simulator lokal.
2. `examples/door-sensor/firmware/main.cpp` ändern und speichern. Das Skript baut neu (rund 15 Sekunden), die Seite lädt nach.

Dieselbe Datei bringst du später mit PlatformIO auf das Board. Alternativ das Repository in GitHub Codespaces öffnen; diese Konfiguration ist noch nicht in einem echten Codespace ausprobiert. Details: [sim/README.md](https://github.com/achildrenmile/carinthiamesh-sensor-nodes/blob/main/sim/README.md#beispiel-ändern-und-neu-bauen).

## Zwei Hinweise zu MeshCore

Beim Aufbau der Simulation sind zwei Dinge im MeshCore-Stand 81dbae5 aufgefallen. **Beide wurden nur in der Simulation gesehen, nicht auf Hardware.**

- **Luftfeuchte:** `SensorMesh::getRelativeHumidity()` liest falsch. CayenneLPP schreibt den Wert mit 1 Byte, die Größe wird mit 2 Byte gerechnet; der Wert ist Unsinn und der nächste Eintrag (Luftdruck) verrutscht. Das `climate-sensor`-Beispiel nutzt deshalb einen eigenen Leser.
- **Doppelter Alert:** Der erste High-Priority-Alert kann doppelt ankommen, wenn er per Flood geschickt wird, weil `SensorMesh` den ACK in der Pfad-Rückmeldung nicht auswertet.

## Woher die Ideen stammen

Die Beispiele sind eigene Aufbauten auf der offiziellen Vorlage und orientieren sich an Ideen aus der Community. Es wurde kein Code kopiert, die Projekte sind nur verlinkt. Die Liste samt Lizenzen steht in [COMMUNITY.md](https://github.com/achildrenmile/carinthiamesh-sensor-nodes/blob/main/COMMUNITY.md): die Vorlage `simple_sensor` (Scott Powell, Liam Cottle), der MeshCore-Blog [Sensor Node Intro](https://blog.meshcore.io/2026/09/14/sensor-intro), [meshcore-sensor-net](https://github.com/bertrik/meshcore-sensor-net) (bertrik), [Sensor Data Over MeshCore](https://gaggl.com/blogs/2026-08-23-sensor-telemetry-over-meshcore/) (Leo Gaggl), [RoadNode](https://github.com/mcfitz2/RoadNode) (mcfitz2) und [MeshCore-simple-sensor](https://github.com/edgecollective/MeshCore-simple-sensor) (edgecollective). Die Liste stammt aus einer Websuche am 3. November 2026; nicht jedes Projekt wurde im Detail geprüft.

## Mitmachen

Wer ein Beispiel auf echter Hardware aufgebaut hat, meldet das Ergebnis über die Issue-Vorlage **„Hardware-Testbericht"** im [Repository](https://github.com/achildrenmile/carinthiamesh-sensor-nodes/issues/new/choose) — auch, wenn es nicht funktioniert hat. Neue Beispiele und Pull Requests sind willkommen; was ein Beispiel mitbringen muss, steht im Abschnitt *Mitmachen* der README.

---

[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

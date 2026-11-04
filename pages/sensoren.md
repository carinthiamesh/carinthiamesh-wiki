# Sensoren am Repeater

> Ein Repeater steht ohnehin schon oben, hat Strom und funkt regelmäßig. Ein Sensor für ein paar Euro macht daraus zusätzlich eine Messstation — ohne zweites Gerät, ohne zweiten Standort, ohne nennenswerten Mehrverbrauch.
{.is-info}

Ein eigenständiger Sensor-Node ohne Repeater, mit Beispielen zum Nachbauen und einem Simulator: [Sensor-Nodes](/sensor-nodes).

Diese Seite ist zum Mitpflegen. Wer etwas ausprobiert hat, trägt das Ergebnis ein — besonders die Dinge, die **nicht** funktioniert haben.

## Was MeshCore unterstützt

Direkt aus dem Quellcode gelesen (`src/helpers/sensors/EnvironmentSensorManager.cpp`), nicht aus Foren:

| Kategorie | Unterstützte Chips |
|---|---|
| **Umwelt** | BME680, BME280, BMP280, AHTX0, SHT4x |
| **Infrarot-Temperatur** | MLX90614 |
| **Strom und Spannung** | INA219, INA226, INA3221 |
| **Bodenfeuchte** | RAK12035 (eigener Treiber) |

Der **I²C-Bus wird beim Start abgesucht**. Was erkannt wird, meldet sich von selbst — es gibt nichts zu konfigurieren und keinen eigenen Firmware-Build. Die Werte gehen als Cayenne LPP über die normale Telemetrie.

Wichtig: Der Sensor-Manager steckt **auch in der Repeater-Firmware**, nicht nur in der Sensor-Rolle. Dein Repeater bleibt also Repeater und liefert die Messwerte nebenbei mit.

## Der SenseCAP Solar Node P1 ist dafür vorbereitet

Im Gehäuse sitzt ein **XIAO nRF52840 Plus** mit einem **4-poligen Grove-Port** (I²C, GPIO oder UART). Genau diesen Bus sucht MeshCore ab. Praktisch: Deckel auf, Grove-Kabel anstecken, Deckel zu.

Bei anderer Hardware genauso möglich, nur ohne fertigen Stecker — Heltec V3/V4, RAK4631, XIAO-Boards und Station G2 haben alle Sensorunterstützung in ihren Firmware-Varianten.

---

# Anleitung

## 1. Sensor auswählen

Was am Repeater wirklich Sinn ergibt, steht weiter unten. Kurzfassung: **INA226 für Solarstandorte**, **BME280 für die Gehäusetemperatur**.

## 2. Anschließen

Vier Leitungen, mehr nicht:

| Sensor | Node |
|---|---|
| VCC | **3,3 V** |
| GND | GND |
| SDA | SDA |
| SCL | SCL |

Am P1 liegt das alles am Grove-Port an. Wer ein Grove-Kabel aufschneidet, hat die Steckerseite fertig und spart sich das teurere Grove-Modul.

> **Nicht 5 V.** Die Sensoren laufen mit 3,3 V, genau wie der Node.
{.is-warning}

## 3. Einbauen

- **Sensor im Gehäuse** misst das Gehäuse — für Akkutemperatur und Ladefenster ist genau das gewollt
- **Sensor außen** misst das Wetter, braucht aber Wetterschutz und eine zweite Kabeldurchführung. **Durchführung nach unten**, sonst läuft Wasser hinein
- Kabel kurz halten. I²C ist für zentimeter gedacht, nicht für Meter

## 4. Neu starten und prüfen

Nach dem Neustart sucht die Firmware den Bus ab. In der CLI:

```
get pwrmgt.support
```

Ein erkannter Sensor taucht anschließend in der Telemetrie auf.

## 5. Werte abfragen

In der MeshCore-App: **Discover nodes → Discover sensors**, den Node hinzufügen, mit Passwort anmelden, **Telemetrie anfordern**.

Was du bekommst, hängt von den Rechten ab:

| Recht | Was sichtbar ist |
|---|---|
| Gast | aktuelle Werte |
| `PERM_ACL_READ_ONLY` | zusätzlich Min, Mittel, Max über die Zeit |
| Admin | Alarme und Schwellwerte setzen |

Das Telemetrieintervall liegt üblicherweise bei 30 bis 60 Minuten. Kürzer heißt frischere Daten und mehr Stromverbrauch.

---

# Fertig kaufen

Steckfertig, aber deutlich teurer.

| Modul | Misst | Preis |
|---|---|---|
| **Grove BME280** | Temperatur, Feuchte, Druck | ~21 € |
| **Grove SHT4x** | Temperatur, Feuchte (genauer) | ~10–15 € |
| **RAK1901** (SHTC3) | Temperatur, Feuchte | ~5 € |
| **RAK1902** | Luftdruck | ~5 € |
| **RAK12023 + RAK12035** | Bodenfeuchte | ~17 € |

# Selber bauen

| Modul | Misst | Preis |
|---|---|---|
| **GY-BME280 Breakout** | Temperatur, Feuchte, Druck | ~3–6 € |
| **BMP280 Breakout** | Temperatur, Druck | ~3 € |
| **INA226 Modul** | Strom, Spannung, Leistung | ~6 € |
| **INA219 Modul** | Strom, Spannung | ~3 € |
| **Grove-auf-Jumper-Kabel** | Verbindung | ~2–3 € |

**Derselbe BME280 kostet als Grove-Modul rund 21 € und als Breakout 4 €.** Der Aufpreis ist reine Steckverbindung. Preise Stand 15. August 2026.

---

# Was am Repeater Sinn ergibt

## Strommessung — der nützlichste Sensor

Ein **INA226** oder **INA3221** am Solarknoten misst Panel- und Akkustrom. Damit beantwortest du die Frage, um die sich der ganze Abschnitt [Darf man einen Akku unter null Grad laden?](/repeater#darf-man-einen-akku-unter-null-grad-laden) dreht: Lädt das Panel im Winter tatsächlich nach, und wie viel?

Bisher steht dort eine Rechnung mit Felddaten aus Calgary. Für rund 6 € hättest du eigene Zahlen vom eigenen Berg — und im Zweifel merkst du ein sterbendes Panel, bevor der Node ausfällt.

## Gehäusetemperatur

Ein **BME280 im Gehäuse** misst nicht das Wetter, sondern den Kasten. Genau das ist die interessante Größe: Das kritische Ladefenster beginnt bei 0 °C, und im Gehäuse ist es wärmer als draußen. Der Sensor belegt oder widerlegt, dass dieser Effekt reicht.

## Wetterdaten für andere

Der Sensor muss dafür **nach draußen**, mit Strahlungsschutz und dichter Durchführung. Deutlich mehr Aufwand — dafür hat der Standort dann einen Nutzen über das Funknetz hinaus.

## Was am Repeater nichts verloren hat

Bodenfeuchte, Luftgüte, Infrarot-Temperatur: nette Spielereien, aber dafür baut man einen eigenen Sensornode, keinen Repeater um.

---

# Stolpersteine

| Problem | Was dahintersteckt |
|---|---|
| Sensor wird nicht erkannt | Verkabelung SDA/SCL vertauscht, oder Modul braucht 5 V |
| Zwei gleiche Chips am Bus | Gleiche I²C-Adresse. Manche Module haben Lötbrücken zum Umstellen |
| INA219 und BMP280 gemeinsam | Funktioniert, war [Issue #1200](https://github.com/meshcore-dev/MeshCore/issues/1200), inzwischen geschlossen |
| Werte plausibel, aber zu warm | Sensor sitzt neben Elektronik oder in der Sonne |
| Gehäuse nicht mehr dicht | Zweite Durchführung ohne Verschraubung. Nach unten führen, Zugentlastung nicht vergessen |

---

# Videoanleitungen

> **Einbetten geht in diesem Wiki nicht** — `<iframe>` wird beim Rendern entfernt. Deshalb als Links. Wer das ändern will, braucht Admin-Rechte für die HTML-Freigabe im Editor.
{.is-info}

## MeshCore auf dem SenseCAP Solar Node einrichten

| Video | Kanal | Inhalt |
|---|---|---|
| [How To Flash & Configure Meshcore for Repeaters](https://www.youtube.com/watch?v=8rEf-Nz6y8Y) | LDSPrepper | Flashen und Konfigurieren in rund fünf Minuten |
| [Setting Up A Meshcore Repeater — P1-Pro Solar Node](https://www.youtube.com/watch?v=2homIpp4O0o) | Ham Radio Tube | Kompletter Aufbau, vom Auspacken bis zum laufenden Repeater |
| [MeshCore on the SenseCAP Solar Node](https://www.youtube.com/watch?v=KVC1-aeUAfQ) | Radiohyperactivity | Flashen, Firmware-Update und Montage |

## Antenne und Innenleben

| Video | Kanal | Inhalt |
|---|---|---|
| [Flashing MeshCore and Upgrading the Antenna](https://www.youtube.com/watch?v=JjCTcMju1w8) | Broken Signal | Antennentausch — die mitgelieferte 2-dBi-Antenne ist der schwächste Teil des Geräts |
| [SenseCAP P1 Pro: Ultimate Setup Guide](https://www.youtube.com/watch?v=Zn0th3sQUFA) | LoraMeshDevices | Ausführlicher Aufbau inklusive Akkubestückung |
| [P1 Pro als Repeater getestet](https://www.youtube.com/watch?v=gmLsc3VB05k) | Valleytech | Praxistest im Betrieb |

## Sensor anschließen

| Video | Kanal | Inhalt |
|---|---|---|
| [Weather telemetry with a BME280](https://www.youtube.com/watch?v=VXRbyFbLYg4) | JD | Verkabelung und Telemetrie, gezeigt an Meshtastic auf einem Heltec V3 — die vier Leitungen sind bei MeshCore dieselben |

---

# Weiterführend

- [Get Started with MeshCore on SenseCAP Solar Node](https://wiki.seeedstudio.com/get_started_with_meshcore_solar_node/) — Seeed Studio Wiki
- [MeshCore Sensor firmware — weather data over the mesh](https://rflab.io/guides/meshcore-sensor-firmware.html) — RF Lab
- [Meshcore Seeed Solar: Upgrade, Teardown, and Flash Guide](https://www.lorameshdevices.com/blog/meshcore/meshcore-seeed-solar-upgrade-teardown-and-flash-guide.html) — mit Bildern vom Innenleben
- [EnvironmentSensorManager.cpp](https://github.com/meshcore-dev/MeshCore/blob/main/src/helpers/sensors/EnvironmentSensorManager.cpp) — die Liste der unterstützten Chips im Original

Verwandte Seiten: [Repeater](/repeater) · [Geräteliste 2026](/geraeteliste) · [Rollen](/rollen#sensor-die-rolle-die-nicht-chattet) · [Repeater Setup Guide](/repeater-setup)

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

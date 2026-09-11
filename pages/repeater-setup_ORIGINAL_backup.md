# Repeater Setup Guide

> Hier ist die kompakte Übersicht für die Repeater-Einrichtung. Ideal als Vorlage für neue Nodes, etwa oben auf der Koralpe oder generell im Netz.
{.is-info}


## 1. Namensgebung
Saubere Zuordnung nach dem Schema: `LAND-BEZIRK-NAME` (Bezirk = KFZ-Kennzeichen)
*Beispiel:* `AT-WO-Koralpe`

## 2. Funk-Einstellungen
Für stabilen Betrieb in den AT-Regionen:
- **Preset:** EU/UK Narrow
- **Frequenz:** 869.618 MHz
- **Bandbreite:** 62.5 kHz
- **Spreading Factor:** 8
- **Coding Rate:** 8 oder 5
> CR5 wird über CR8 bevorzugt da dies ca 40% Airtime spart.
{.is-info}
## 3. Firmware, Advertising und Multi-Byte
- **Firmware:** Unbedingt `1.14.1+` nutzen. Verarbeitet neben 1-Byte nun auch 2/3-Byte Pakete ohne extra Konfig (bis zu ~21-64 Hops möglich).
- **Advertising:** Halt die AirTime sauber.
  - Auto Advert (Zero Hop): `0` (Aus)
  - Auto Advert (Flood): `>= 47 Stunden`
  
- **Multibyte:** Auch am Repeater sollte man mindestens 2-Byte verwenden um die Identifikation einfacher zu machen und Kollisionen zu verhindern. gemacht werden kann das mittels den Befehl `set path.hash.mode 1` über die CLI

## 4. Besitzer Info (Owner Info)
Kurz und knackig im Profil hinterlegen, damit die Community weiß, was Sache ist (Beispiel):
<kbd>📌 Hausdach 5m 
📻 RAK 4631 
📡 5dBi 
🔋 5,2 Ah, 5W 🌞
🌐 Regions (Aktiv) 
✉ t.me/dein_handle</kbd>

+ 📌 Beschreibt den Montageort und Höhe über dem Boden 
+ 📻 Beschriebt die verwendete Hardware
+ 📡 Beschreibt die Antenne bzw. ihren Gain
+ 🔋 Beschriebt die Akkukapazität und die 🌞 mit Watt die Solarleistung
+ 🌐 Bestätigt das die Regionen eingetragen und Aktiv sind
+ ✉ Beschreibt deine Kontaktlöglichleit. Kann auch E-Mail, Discod oder sonstiges sein


## 5. Regions vs. Scopes
- **Region:** Infrastruktur-Eigenschaft. Fest im Repeater als Tag hinterlegt (definiert erlaubte Gebiete).
- **Scope:** Flexibler Routing-Tag, der beim Senden der Pakete mitgegeben wird.

### Regionen

für uns in Kärnten sind folgende Regionen wichtig:

<kbd>*
at
at-ktn
at-ktn-(Bezirk nach KFZ-Kennzeichen)
at-sued</kbd>

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Rollen](/rollen) · [Repeater konfigurieren](/repeater/konfiguration) · [Observer](/observer) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

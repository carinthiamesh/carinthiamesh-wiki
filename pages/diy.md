# DIY

> Gehäuse, Deckel, Halterungen, Antennen: Was im Netz draußen hängt, ist zu einem guten Teil selbst gebaut oder gedruckt. Hier sammeln wir, was bei uns **tatsächlich im Einsatz** ist — mit dem, was man beim Nachbauen wissen muss.
{.is-info}

Bisher sind das Druckteile. Selbstbau-Antennen, Masthalterungen und Umbauten gehören genauso hierher.

## Druckteile

### Stealth Solar Repeater — Flachpanel-Gehäuse

**[Modell auf Printables](https://www.printables.com/model/1817333-lorameshtasticmeshcore-solar-node)**

Solarrepeater für den Dauerbetrieb im Freien. Zwei Epoxy-Panels liegen **flächenbündig im Deckel**, von außen sieht das Ganze aus wie eine dunkle Platte — keine Schrauben auf der Panelfläche, keine Leuchten. Für alpine Standorte gedacht, an denen ein Gerät nicht auffallen soll.

| | |
|---|---|
| Maße | 122 × 138 × 36 mm, druckt ohne Stützen auf 180 × 180 |
| Material | **ASA oder PETG**, dunkel. PLA sackt in der Sommersonne durch |
| Druck | 0,2 mm Schichten, 4 Perimeter, 25–40 % Füllung. Wanne offen nach oben, Deckel flach nach unten |
| Elektronik | XIAO nRF52840 + Wio-SX1262, CN3065 Laderegler |
| Akku | 4× 18650 im Inline-Halter, 1S4P ≈ 43 Wh |
| Panels | 2× ZW 110 × 60 mm (6 V / 1 W), **parallel** verdrahtet |
| Antenne | SMA-Einbaubuchse, 6,5 mm Durchbruch, u.FL-Pigtail |

**Parametrisch:** Das Python-Skript liegt beim Modell. Anderer Akkuhalter, andere Panelgröße, SMA an anderer Stelle — Parameter ändern, neu erzeugen, fertig (`trimesh` + `manifold3d`).

#### Wasserdicht wird es nicht, dicht genug schon

Die Panels werden mit MS-Polymer (Sikaflex, Fix All) in die Vertiefungen geklebt — das ist **Abdichtung und Befestigung in einem**. Deckel mit dünner Dichtraupe auf den Wannenrand, vier M3 in gedruckte Dome.

Der Rest ist Montage: **Wand mit Schalter und SMA nach unten**, Ablaufloch am tiefsten Punkt, Trockenmittel hinein.

> **Nicht hermetisch abdichten wollen.** „Oben dicht, unten Ablauf" übersteht Frost- und Nebelwechsel deutlich besser als eine vollständig vergossene Kiste.
{.is-warning}

#### Strombilanz

2× 1 Wp nominal ergeben real 1,2–1,4 W Spitze, übers Jahr gemittelt **3–6 Wh pro Tag** auf 46° Nord. Ein MeshCore-Repeater auf dem nRF52840 zieht 10–15 mA, also rund 1,3 Wh am Tag. Die Rechnung geht mit Reserve auf, und 43 Wh Puffer tragen über mehrere dunkle Wochen.

> **Zum Laden bei Frost:** Bei diesen winzigen Ladeströmen (~0,03 C) ist Solarladen unter null Grad in der Praxis üblich und kostet vor allem Lebensdauer, nicht Sicherheit. Wer auf Nummer sicher geht: Halter dämmen (5 mm XPS) oder den TEMP-Pin des CN3065 mit einem 10-kΩ-NTC an den Zellen belegen. Vier gleiche Zellen nehmen und vor dem Einsetzen auf dieselbe Spannung bringen — **1S4P!** Ausführlich → [Akku unter null Grad](/repeater#darf-man-einen-akku-unter-null-grad-laden)
{.is-info}

---

## Was hier noch fehlt

Alles andere, was bei uns selbst entsteht: Rohrdeckel, Mastschellen, Gehäuse für Handgeräte, Panelhalter — und alles, was nicht aus dem Drucker kommt, aber trotzdem selbst gebaut ist.

**Was hilft:** Link auf das Modell, Material, ob es Stützen braucht, und der eine Satz, den man beim ersten Druck gerne gewusst hätte. Ein Foto vom montierten Teil ist mehr wert als drei Absätze Text. Eintragen direkt im Wiki oder über die [Telegram-Gruppe](/mitmachen).

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

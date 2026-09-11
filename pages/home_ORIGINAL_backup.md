# Wilkommen im CarinthiaMesh Wiki!

>  Hier findest du eine Zusammenfassung unseres Wissens über Meshcore
{.is-info}


## Themen

+ [Companions](/companions)
+ [Repeater](/repeater)
+ [Best Practises](/best-practises)
+ [Geräte](/geraete)

## Aber das Wichtigste zuerst: Was überhaupt ist MeshCore?

**Was ist es?**
Ein Open-Source-Protokoll für dezentrale Off-Grid-Kommunikation über LoRa (868 MHz). Es entstand Ende 2024 als strukturierte, effizientere Alternative zu Meshtastic.

**Was kann es (und was macht es anders)?**
* **Intelligentes Routing:** Anstatt wie Meshtastic jede Nachricht stumpf an alle zu fluten ("Managed Flood"), merkt sich MeshCore den besten Funkpfad zwischen zwei Nodes und nutzt künftig nur diesen. Das reduziert Netzwerkmüll und Air-Time massiv.
* **Strenge Node-Rollen:** Es gibt keine "Alles-Könner-Firmware". Beim Flashen bekommt die Hardware einen dedizierten Job (z.B. reiner *Repeater*, *Companion Node* oder *Room Server*). Das macht das Setup extrem performant und stabil.
* **Aktives Adverting:** Nodes spammen nicht permanent Pings in den Äther, um ihre Existenz zu beweisen. Man muss sie gezielt per "Advert" im Netz bekannt machen.

**TL;DR:**
Meshtastic ist für chaotische, spontane Ad-Hoc-Netze. MeshCore ist das Werkzeug für saubere, statische Infrastrukturen – perfekt für durchdachte Deployments wie euren Repeater am Speikkogel, wo Netz-Effizienz und saubere Duty-Cycles zählen.























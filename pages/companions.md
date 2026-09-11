# Companions

> Der Companion ist dein Handgerät: Es sendet und empfängt, aber es leitet nichts weiter. Für alle, die einfach mitfunken wollen, ist das die richtige Rolle.
{.is-info}

## Was ein Companion macht

Das Gerät übernimmt den Funkteil, dein Handy die Bedienung. Verbunden sind die beiden per Bluetooth. Die App zeigt Kontakte, Kanäle und Nachrichten – gesendet wird über LoRa, ohne Handynetz und ohne Internet.

Ist das Handy nicht gekoppelt, empfängt das Gerät trotzdem weiter und puffert. Beim nächsten Verbinden kommen die Nachrichten in die App.

## Einrichten

1. Gerät mit der Rolle **Companion** flashen → [Schnellstart](/schnellstart)
2. Funkparameter setzen → [Funkeinstellungen](/netz/einstellungen)
3. App installieren und per Bluetooth koppeln
4. Namen vergeben

### App-Auswahl

Es gibt vier Apps. **Nimm die offizielle MeshCore-App**, wenn du keinen Grund für etwas anderes hast — [Android](https://play.google.com/store/apps/details?id=com.liamcottle.meshcore.android), [iOS](https://apps.apple.com/us/app/meshcore/id6742354151), [Web](https://app.meshcore.nz/).

Die Unterschiede zu MeshCore Open, MeshOS und MeshCore One stehen im Vergleich → [Apps fürs Handy](/apps)

Beide sprechen dasselbe Netz. Nimm, was dir taugt.

### Namensgebung

Der Name ist für alle im Netz sichtbar. Bei einem Handgerät bist du **frei** – Rufzeichen, Vorname, Spitzname. Nur fest verbaute Geräte wie [Repeater](/repeater-setup) und [Room Server](/room-server) folgen dem Schema `AT-<Bezirk>-<Name>`.

Was nicht hilft: Standardnamen wie `Heltec V3`. Davon stehen mehrere auf der Karte.


## Empfohlene Einstellungen

```
set dutycycle 10
```

**Duty Cycle auf den europäischen Wert.** Ab Werk steht die eingebaute Sendezeit-Bremse auf 50 % – dem Fünffachen des Erlaubten → [Best Practises](/best-practises)

```
set path.hash.mode 1
```

**2 Byte Path-Hash**, genau wie auf den Repeatern. Wenn nur eine Seite das setzt, bringt es nichts → [Funkeinstellungen](/netz/einstellungen)

```
set multi.acks 1
```

**Doppelte Bestätigung bei Direktnachrichten.** Diese Einstellung gehört auf den Companion, nicht auf den Repeater: Die Bestätigung sendet immer das **Zielgerät** einer Nachricht – und das ist bei einer normalen Direktnachricht dein Handgerät.

Geht die erste Bestätigung auf dem Rückweg verloren, kommt die zweite an. Der Absender sieht dann, dass seine Nachricht angekommen ist, statt sie unnötig zu wiederholen.

Der Wert zählt die *zusätzlichen* ACKs – gültig sind nur `0` und `1`. Eine `2` wird beim nächsten Neustart auf 1 zurückgesetzt.

## Kanäle und Direktnachrichten

**Kanäle** sind Gruppenchats. Wer den Schlüssel hat, liest mit. Der Kanal `Public` ist überall vorkonfiguriert und aktuell unser Treffpunkt. Es gibt drei verschiedene Arten von Kanälen, die sich darin unterscheiden, wer mitlesen kann → [Kanäle](/kanaele)

**Direktnachrichten** gehen an einen einzelnen Kontakt und sind Ende-zu-Ende verschlüsselt. Damit MeshCore weiß, wie es jemanden erreicht, muss der Kontakt zuerst bekannt sein – das passiert über einen Advert.

> Der Schlüssel eines öffentlichen Kanals ist öffentlich. Jeder in Funkreichweite liest mit und kann unter beliebigem Namen senden. Behandle so einen Kanal wie ein offenes Funkgespräch.
{.is-warning}

## Adverts

Ein **Advert** ist die Meldung „es gibt mich". MeshCore sendet die nicht dauernd von selbst – du löst sie aus.

- **Zero-Hop Advert** – nur die direkte Nachbarschaft hört dich. Der Normalfall.
- **Flood Advert** – läuft durchs ganze Netz. Braucht Sendezeit von allen Repeatern. Sparsam einsetzen.

Faustregel: Nach dem Einschalten am neuen Standort einmal Zero-Hop. Flood nur, wenn du wirklich netzweit gefunden werden musst.

## Unterwegs

Dein Companion darf sich bewegen, dafür ist er da. Nur merkt sich das Gerät pro Kontakt den Funkweg, und der stimmt nach einem größeren Standortwechsel nicht mehr. Was dann zu tun ist, und wie man Abdeckung sinnvoll misst, steht auf [Mobil und portabel](/mobil).

## Wenn nichts ankommt

1. **Funkparameter** – alle vier Werte? Das ist in neun von zehn Fällen die Ursache.
2. **Antenne** angeschraubt? Nie ohne Antenne senden.
3. **Standort** – LoRa braucht Sicht. Keller nein, Fenster besser, draußen am besten.
4. **Repeater in Reichweite?** → [Node-Karte](https://map.carinthiamesh.com/)
5. **Advert** gesendet, damit dich andere kennen?
6. **Standort gewechselt?** Dann kann ein veralteter Pfad die Ursache sein → [Mobil und portabel](/mobil)

---

<!-- navbar -->
[Start](/) · [Schnellstart](/schnellstart) · [Rollen](/rollen) · [Firmware flashen](/flashen) · [Funkeinstellungen](/netz/einstellungen) · [Kanäle](/kanaele) · [Geräte](/geraete) · [Repeater](/repeater) · [Repeaterliste](/repeater#repeater-im-carinthiamesh) · [Repeater Setup Guide](/repeater-setup) · [Observer](/observer) · [meshinfra](/meshinfra) · [MeshBot](/meshbot) · [Karte](/netz/karte) · [FAQ](/faq) · [Glossar](/glossar) · [Mitmachen](/mitmachen) · [Alle Themen](/t)

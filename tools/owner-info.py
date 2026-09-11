#!/usr/bin/env python3
"""
Holt die Owner Info von allen Kärntner Repeatern und gibt eine Markdown-Tabelle
für die Repeaterliste im Wiki aus.

    pip install meshcore
    ./owner-info.py --tcp 192.168.1.50
    ./owner-info.py --serial /dev/ttyUSB0
    ./owner-info.py --tcp 192.168.1.50 --probe      # Rohdaten statt Tabelle

UNGETESTET. Geschrieben ohne Funkzugang, gegen die Doku von meshcore_py und den
Firmware-Quellcode. Erwarte, dass der erste Lauf nicht auf Anhieb sitzt --
deshalb --probe, das dumpt die Antwort roh.

Wie es funktioniert:
  1. Login als Gast mit leerem Passwort  (Thomas' Empfehlung, s. /repeater-setup)
  2. Binaerrequest REQ_TYPE_GET_OWNER_INFO = 0x07
  3. Antwort kommt als BINARY_RESPONSE zurueck

Wichtig: Das erzeugt Funkverkehr. 23 Repeater = 23 Logins + 23 Requests + Antworten.
Deshalb DELAY zwischen den Abfragen. Nicht im Minutentakt laufen lassen.
"""

import argparse, asyncio, json, re, sys, urllib.request

REQ_TYPE_GET_OWNER_INFO = 0x07
KTN = ["K", "KL", "VI", "VL", "FE", "HE", "SV", "SP", "VK", "WO"]
DELAY = 8.0        # Sekunden zwischen zwei Repeatern -- Airtime schonen
TIMEOUT = 25.0     # Sekunden auf eine Antwort warten
MAP_API = "https://map.carinthiamesh.com/api/nodes?limit=1000"


def bezirk(name):
    m = re.match(r"(?i)at-([a-z]{1,2})-", name or "")
    return m.group(1).upper() if m else None


def kaernten_repeater():
    """Sollnamen aus der Karten-API -- damit wir wissen, wen wir suchen."""
    with urllib.request.urlopen(MAP_API, timeout=30) as r:
        nodes = json.load(r)["nodes"]
    reps = [n for n in nodes if n["role"] == "repeater" and bezirk(n["name"]) in KTN]
    reps.sort(key=lambda n: (KTN.index(bezirk(n["name"])), n["name"]))
    return reps


def decode(payload):
    """BINARY_RESPONSE -> lesbarer Text. Form der Antwort ist unsicher."""
    data = payload.get("data") if isinstance(payload, dict) else payload
    if isinstance(data, str):
        try:
            data = bytes.fromhex(data)
        except ValueError:
            return data
    if isinstance(data, (bytes, bytearray)):
        # fuehrendes Typ-Byte abschneiden, falls vorhanden
        raw = bytes(data)
        if raw[:1] == bytes([REQ_TYPE_GET_OWNER_INFO]):
            raw = raw[1:]
        return raw.decode("utf-8", errors="replace").strip("\x00").strip()
    return str(data)


async def fetch_one(mc, contact, probe):
    from meshcore import EventType
    name = contact.get("adv_name") or contact.get("name") or "?"

    login = await mc.commands.send_login(contact, "")
    if getattr(login, "type", None) == EventType.ERROR:
        return None, f"Login abgelehnt ({login.payload})"
    await asyncio.sleep(1.5)

    sent = await mc.commands.send_binary_req(contact, bytes([REQ_TYPE_GET_OWNER_INFO]))
    if getattr(sent, "type", None) == EventType.ERROR:
        return None, f"Request fehlgeschlagen ({sent.payload})"

    ev = await mc.wait_for_event(EventType.BINARY_RESPONSE, timeout=TIMEOUT)
    if ev is None:
        return None, "keine Antwort (Timeout)"
    if probe:
        print(f"\n--- {name} RAW ---\n{ev.payload!r}\n", file=sys.stderr)
    return decode(ev.payload), None


async def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--tcp", metavar="HOST", help="Companion im WLAN, Port 5000")
    g.add_argument("--serial", metavar="DEV", help="Companion per USB")
    ap.add_argument("--probe", action="store_true", help="Rohantworten nach stderr")
    ap.add_argument("--only", metavar="NAME", help="nur diesen Node abfragen")
    args = ap.parse_args()

    from meshcore import MeshCore

    soll = kaernten_repeater()
    print(f"# {len(soll)} Kärntner Repeater laut Karte", file=sys.stderr)

    mc = (await MeshCore.create_tcp(args.tcp, 5000) if args.tcp
          else await MeshCore.create_serial(args.serial))
    try:
        res = await mc.commands.get_contacts()
        contacts = res.payload or {}
        by_name = {(c.get("adv_name") or c.get("name")): c for c in contacts.values()}
        print(f"# {len(by_name)} Kontakte am Node bekannt", file=sys.stderr)

        rows, fehlt = [], []
        for n in soll:
            name = n["name"]
            if args.only and args.only not in name:
                continue
            c = by_name.get(name)
            if not c:
                fehlt.append(name)
                continue
            info, err = await fetch_one(mc, c, args.probe)
            rows.append((name, bezirk(name), info or f"– {err}"))
            print(f"# {name}: {'ok' if info else err}", file=sys.stderr)
            await asyncio.sleep(DELAY)

        print("\n| Name | Bezirk | Owner Info |")
        print("|---|---|---|")
        for name, bez, info in rows:
            print(f"| `{name}` | {bez} | {info.replace(chr(10), ' · ').replace('|', '\\|')} |")

        if fehlt:
            print("\n<!-- Nicht in der Kontaktliste des Nodes, daher nicht abgefragt:",
                  ", ".join(fehlt), "-->")
    finally:
        await mc.disconnect()


if __name__ == "__main__":
    asyncio.run(main())

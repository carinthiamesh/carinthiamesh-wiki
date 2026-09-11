"""Kaerntner Landesgrenze aus der OSM-Relation als GeoJSON.

Overpass liefert die Grenze als Haufen unsortierter Wege. Ein Polygon braucht
sie aneinandergereiht und geschlossen — genau das macht dieses Skript.
Quelle: OpenStreetMap, ODbL.
"""

import json
import sys


def ringe(rel: dict) -> list[list[tuple[float, float]]]:
    """Wegstuecke zu geschlossenen Ringen zusammenlegen."""
    offen = []
    for m in rel.get("members", []):
        if m.get("role") not in ("outer", ""):
            continue
        geo = m.get("geometry") or []
        if len(geo) > 1:
            offen.append([(round(p["lon"], 6), round(p["lat"], 6)) for p in geo])

    fertig = []
    while offen:
        kette = offen.pop(0)
        wuchs = True
        while wuchs and kette[0] != kette[-1]:
            wuchs = False
            for i, k in enumerate(offen):
                if k[0] == kette[-1]:
                    kette += k[1:]; offen.pop(i); wuchs = True; break
                if k[-1] == kette[-1]:
                    kette += k[::-1][1:]; offen.pop(i); wuchs = True; break
                if k[-1] == kette[0]:
                    kette = k[:-1] + kette; offen.pop(i); wuchs = True; break
                if k[0] == kette[0]:
                    kette = k[::-1][:-1] + kette; offen.pop(i); wuchs = True; break
        if kette[0] == kette[-1] and len(kette) > 3:
            fertig.append(kette)
    return fertig


def flaeche(ring) -> float:
    """Betrag der Gauss-Flaeche, nur zum Sortieren."""
    s = sum(ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1]
            for i in range(len(ring) - 1))
    return abs(s) / 2


def main(quelle: str, ziel: str) -> None:
    rel = json.load(open(quelle, encoding="utf-8"))["elements"][0]
    rs = sorted(ringe(rel), key=flaeche, reverse=True)
    print(f"{len(rs)} geschlossene Ringe, groesster mit {len(rs[0])} Punkten", file=sys.stderr)

    gj = {"type": "FeatureCollection", "features": [{
        "type": "Feature",
        "properties": {"name": "Kärnten", "iso": "AT-2",
                       "quelle": "OpenStreetMap (ODbL), Relation ISO3166-2=AT-2"},
        "geometry": {"type": "Polygon", "coordinates": [[list(p) for p in rs[0]]]},
    }]}
    with open(ziel, "w", encoding="utf-8") as fh:
        json.dump(gj, fh, ensure_ascii=False)
        fh.write("\n")

    lons = [p[0] for p in rs[0]]; lats = [p[1] for p in rs[0]]
    print(f"Bounding-Box: {min(lats):.4f},{min(lons):.4f} bis {max(lats):.4f},{max(lons):.4f}",
          file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

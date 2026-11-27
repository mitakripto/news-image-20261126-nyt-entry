"""Dot-matrix world map with numbered pins for stories 1–15.

Land is sampled from a public country-outline dataset
(data/countries.geo.json, 180 features): a grid of dots is tested
against the country polygons and a dot is drawn wherever a point
falls on land.  Pins sit at the story locations, nudged a little
where cities cluster so the numbers stay readable.
"""

import json
import os

from draw import F, SS

HERE = os.path.dirname(os.path.abspath(__file__))
LON0, LON1 = -180.0, 180.0
LAT0, LAT1 = 82.0, -58.0          # top, bottom (Antarctica cropped)
LAND = (110, 122, 143)
WHITE = (250, 248, 242)

# (number, lon, lat, region) — stories 1–15 in page order (v5)
PINS = [
    (1, -74.6, 41.6, "N. AMERICA"),     # New York (Macy's parade)
    (2, 5.5, 50.2, "EUROPE"),           # Brussels (EU summit)
    (3, 30.5, 50.4, "EUROPE"),          # Kyiv (Russian strikes)
    (4, 52.5, 36.8, "MIDDLE EAST"),     # Tehran (Iran warning)
    (5, 34.8, 33.8, "MIDDLE EAST"),     # Gaza
    (6, 25.5, -1.5, "AFRICA"),          # DR Congo (Ebola)
    (7, -71.4, 38.6, "ASIA"),           # Brooklyn (Huawei trial)
    (8, 38.2, 31.2, "MIDDLE EAST"),     # Jerusalem (Netanyahu trial)
    (9, 124.6, 40.6, "ASIA"),           # Pyongyang (Kim)
    (10, -3.7, 40.4, "EUROPE"),         # Madrid (Spain votes)
    (11, 128.6, 36.2, "ASIA"),          # Seoul (Bank of Korea)
    (12, 114.2, 22.3, "ASIA"),          # Hong Kong (fire anniversary)
    (13, 37.6, 55.8, "EUROPE"),         # Moscow (leaked losses)
    (14, 159.9, -9.4, "OCEANIA"),       # Honiara (security treaty)
    (15, 106.8, -6.2, "ASIA"),          # Jakarta (gold mine flood)
]

CAPTION = ("1 New York · 2 Brussels · 3 Kyiv · 4 Tehran · 5 Gaza · "
           "6 DR Congo · 7 Brooklyn · 8 Jerusalem · 9 Pyongyang · "
           "10 Madrid · 11 Seoul · 12 Hong Kong · 13 Moscow · "
           "14 Honiara · 15 Jakarta")

_rings = None


def _load_rings():
    """Outer ring of every country polygon, with its bounding box."""
    global _rings
    if _rings is not None:
        return _rings
    with open(os.path.join(HERE, "data", "countries.geo.json")) as fh:
        data = json.load(fh)
    rings = []
    for feat in data["features"]:
        geom = feat["geometry"]
        if geom is None:
            continue
        polys = (geom["coordinates"] if geom["type"] == "MultiPolygon"
                 else [geom["coordinates"]])
        for poly in polys:
            ring = poly[0]
            xs = [pt[0] for pt in ring]
            ys = [pt[1] for pt in ring]
            rings.append(((min(xs), min(ys), max(xs), max(ys)), ring))
    _rings = rings
    return rings


def _on_land(lon, lat, rings):
    for (x0, y0, x1, y1), ring in rings:
        if not (x0 <= lon <= x1 and y0 <= lat <= y1):
            continue
        inside = False
        j = len(ring) - 1
        for i in range(len(ring)):
            xi, yi = ring[i]
            xj, yj = ring[j]
            if (yi > lat) != (yj > lat):
                x_cross = (xj - xi) * (lat - yi) / (yj - yi) + xi
                if lon < x_cross:
                    inside = not inside
            j = i
        if inside:
            return True
    return False


def draw_map(p, x, y, w, h, region_colors):
    """Draw the framed dot map inside the rect (x, y, w, h)."""
    rings = _load_rings()
    d = p.d
    d.rectangle([x * SS, y * SS, (x + w) * SS, (y + h) * SS],
                outline=(17, 17, 17), width=2)
    cols = 108
    rows = int(cols * h / w)      # square dot pitch; spans are matched
    sx, sy = w / cols, h / rows
    r = 1.45
    for row in range(rows):
        lat = LAT0 - (row + 0.5) * (LAT0 - LAT1) / rows
        cy = y + (row + 0.5) * sy
        for col in range(cols):
            lon = LON0 + (col + 0.5) * (LON1 - LON0) / cols
            if _on_land(lon, lat, rings):
                cx = x + (col + 0.5) * sx
                d.ellipse([(cx - r) * SS, (cy - r) * SS,
                           (cx + r) * SS, (cy + r) * SS], fill=LAND)
    for num, lon, lat, region in PINS:
        cx = x + (lon - LON0) / (LON1 - LON0) * w
        cy = y + (LAT0 - lat) / (LAT0 - LAT1) * h
        pr = 5.9
        d.ellipse([(cx - pr) * SS, (cy - pr) * SS, (cx + pr) * SS,
                   (cy + pr) * SS], fill=region_colors[region],
                  outline=WHITE, width=2)
        f = F("sans_b", 7 if num < 10 else 6.1)
        p.text(cx, cy + 0.4, str(num), f, WHITE, anchor="mm")

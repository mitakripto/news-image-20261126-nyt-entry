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

# (number, lon, lat, region) — stories 1–15 in page order (v6)
PINS = [
    (1, -74.6, 41.6, "N. AMERICA"),     # New York (Macy's parade)
    (2, 3.0, 51.6, "EUROPE"),           # Brussels (EU summit)
    (3, 47.9, 29.4, "MIDDLE EAST"),     # Kuwait City (drone attack)
    (4, 34.3, 31.5, "MIDDLE EAST"),     # Gaza (strikes)
    (5, 29.5, 1.8, "AFRICA"),           # DR Congo, Ituri (Ebola)
    (6, 30.7, 46.5, "EUROPE"),          # Odesa (grain ships)
    (7, 123.5, 41.5, "ASIA"),           # Pyongyang (Kim)
    (8, -3.7, 40.4, "EUROPE"),          # Madrid (Spain votes)
    (9, 129.5, 35.0, "ASIA"),           # Seoul (Bank of Korea)
    (10, 106.8, -6.6, "ASIA"),          # Bogor (gold mine flood)
    (11, 12.0, 48.6, "EUROPE"),         # Frankfurt (ECB)
    (12, 114.2, 22.3, "ASIA"),          # Hong Kong (fire anniversary)
    (13, 4.5, 37.5, "EUROPE"),          # Ibiza (tanker)
    (14, -66.9, 10.5, "S. AMERICA"),    # Caracas (Venezuela)
    (15, -5.5, 53.8, "EUROPE"),         # London (net migration)
]

CAPTION = ("1 New York · 2 Brussels · 3 Kuwait City · 4 Gaza · "
           "5 DR Congo · 6 Odesa · 7 Pyongyang · 8 Madrid · "
           "9 Seoul · 10 Bogor · 11 Frankfurt · 12 Hong Kong · "
           "13 Ibiza · 14 Caracas · 15 London")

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

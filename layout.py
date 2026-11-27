"""Assemble the front page: folio, nameplate, heroes, cards, briefs."""

from draw import Page, F, INK, SOFT
import content

ML, MR = 26, 998          # margins; content width 972
CX = 512                  # page centre

# Restrained broadsheet palette: deep ink colours, never bright.
NAVY = (22, 41, 77)
BURGUNDY = (122, 31, 31)
OCHRE = (150, 108, 30)

REGION_COLORS = {
    "N. AMERICA": (47, 77, 125),
    "EUROPE": (88, 74, 122),
    "ASIA": (156, 66, 33),
    "MIDDLE EAST": (125, 100, 32),
    "AFRICA": (71, 107, 47),
    "OCEANIA": (31, 111, 107),
    "S. AMERICA": (125, 47, 77),
    "SCIENCE": (85, 95, 110),
}

# Variant switches, overridden by build_variants.py for the Swiss set.
BRIEFS_MODE = "squares"        # "squares" (map + 2 cols) | "labels"
NAMEPLATE_DARK = False         # navy band behind the nameplate
HEADLINE_FONT = "disp_black"   # lead headline face
RAIL_FONT = "disp_bold"        # rail headline face


def folio(p):
    p.line(ML, 13, MR, 1.6)
    f = F("serif", 10.5)
    p.tracked_left(ML, 19, "", f, 0.4)
    p.tracked(CX, 19, "THURSDAY, NOVEMBER 26, 2026",
              F("serif_b", 10.5), 0.5, NAVY)
    p.tracked_right(MR, 19, "ONE PAGE · 45 STORIES", f, 0.4)
    p.line(ML, 36, MR, 0.8)


def nameplate(p):
    paper_col = (250, 248, 242)
    if NAMEPLATE_DARK:
        p.d.rectangle([ML * 2, 38 * 2, MR * 2, 112 * 2], fill=NAVY)
    slogan_col = paper_col if NAMEPLATE_DARK else NAVY
    body_col = paper_col if NAMEPLATE_DARK else INK
    late_col = (232, 201, 138) if NAMEPLATE_DARK else BURGUNDY
    # slogan box, left of the nameplate
    bx0, bx1, by0, by1 = ML, 176, 46, 110
    p.d.rectangle([bx0 * 2, by0 * 2, bx1 * 2, by1 * 2], outline=slogan_col,
                  width=2)
    fi = F("serif_i", 13.5)
    for i, ln in enumerate(["“All the News", "That’s Fit", "to Print”"]):
        p.text((bx0 + bx1) / 2, 55 + i * 17, ln, fi, body_col, anchor="ma")
    # edition box, right of the nameplate
    ex0, ex1 = 848, MR
    p.d.rectangle([ex0 * 2, by0 * 2, ex1 * 2, by1 * 2],
                  outline=paper_col if NAMEPLATE_DARK else BURGUNDY,
                  width=2)
    p.tracked((ex0 + ex1) / 2, 55, "LATE EDITION", F("sans_b", 10.5), 0.8,
              late_col)
    fe = F("serif_i", 11.5)
    p.text((ex0 + ex1) / 2, 73, "The whole day’s news,", fe, body_col,
           anchor="ma")
    p.text((ex0 + ex1) / 2, 88, "set in one page.", fe, body_col,
           anchor="ma")
    # the nameplate itself, fitted between the boxes
    size = 88
    while p.text_w("The World in One Page", F("blackletter", size)) > 640:
        size -= 2
    p.text(CX, 40, "The World in One Page", F("blackletter", size),
           paper_col if NAMEPLATE_DARK else NAVY, anchor="ma")
    # the classic thick-and-thin double rule, in colour
    p.line(ML, 116, MR, 3.4, NAVY)
    p.line(ML, 121.5, MR, 0.9, OCHRE)


def subfolio(p):
    f = F("serif", 9.3)
    p.tracked_left(ML, 130, "THURSDAY, NOVEMBER 26, 2026", f, 0.3)
    p.tracked(CX + 16, 130,
              "N. AMERICA 5 · EUROPE 11 · ASIA 9 · MIDDLE EAST 6 · "
              "AFRICA 8 · OCEANIA 3 · S. AMERICA 2 · SCIENCE 1",
              F("serif_b", 9.3), 0.3, NAVY)
    p.tracked_right(MR, 130, "PRESS TIME 13:00 UTC", f, 0.3)
    p.line(ML, 146, MR, 0.8)


def lead_story(p, y):
    h = content.HERO_LEAD
    p.tracked(331, y, h["kicker"], F("sans_b", 10.5), 1.2, NAVY)
    y = p.headline(331, y + 15, h["headline"], HEADLINE_FONT, 606, 34,
                   max_lines=3)
    y += 2
    fd = F("serif_i", 13.5)
    for ln in p.wrap(h["deck"], fd, 580):
        p.text(331, y, ln, fd, anchor="ma")
        y += 17.5
    y += 3
    p.tracked(331, y, h["byline"], F("serif", 9), 0.8, SOFT)
    y += 16
    p.line(271, y, 391, 0.8)
    y += 7
    fb = F("serif", 11.3)
    col_w, gap = 194, 12
    bottom = y
    for i, col in enumerate(h["cols"]):
        end = p.flow(ML + i * (col_w + gap), y, col, fb, col_w, 13.5,
                     justify=True)
        bottom = max(bottom, end)
    return bottom


def rail_story(p, y):
    h = content.HERO_RAIL
    x0, x1 = 664, MR
    w = x1 - x0
    p.tracked_left(x0, y, h["kicker"], F("sans_b", 10.5), 1.2, BURGUNDY)
    size, lines = p.fit_lines(h["headline"], RAIL_FONT, w, 23, 4)
    fh = F(RAIL_FONT, size)
    yy = y + 15
    for ln in lines:
        p.text(x0, yy, ln, fh)
        yy += size * 1.07
    yy += 3
    yy = p.flow(x0, yy, h["body"], F("serif", 11.3), w, 13.4,
                justify=True)
    yy += 8
    p.text((x0 + x1) / 2, yy, h["pull"], F("serif_i", 13), BURGUNDY,
           anchor="ma")
    yy += 30
    p.line(x0, yy, x1, 0.8, NAVY)
    yy += 7
    p.tracked((x0 + x1) / 2, yy, "THE DAY IN NUMBERS", F("sans_b", 9.5),
              1.1, NAVY)
    yy += 15
    nums = ("€2 trillion — the budget on the table  ·  €45bn — "
            "Ukraine loan at stake  ·  100 — years of the Macy’s "
            "parade  ·  12,000+ — Ebola cases  ·  500,000 — Russian "
            "troops lost, leaked data says")
    yy = p.flow(x0, yy, nums, F("serif", 10.3), w, 12.8, justify=True)
    return yy + 4


def band_story(p, y):
    h = content.HERO_BAND
    p.headline(CX, y, h["headline"], "disp_bold", 940, 25, max_lines=1)
    y += 31
    fd = F("serif_i", 12.5)
    for ln in p.wrap(h["deck"], fd, 900):
        p.text(CX, y, ln, fd, anchor="ma")
        y += 16
    return y + 4


def section_head(p, y, left, right):
    p.tracked_left(ML, y, left, F("sans_b", 10), 1.0, NAVY)
    p.tracked_right(MR, y, right, F("sans_b", 10), 1.0, BURGUNDY)
    p.line(ML, y + 15, MR, 1.1)
    p.line(ML, y + 17.5, MR, 0.5)
    return y + 24


def cards(p, y):
    x0s = [ML + i * 246.5 for i in range(4)]
    col_w = 232
    for row in range(3):
        row_bottom = y
        for c in range(4):
            region, head, body = content.CARDS[row * 4 + c]
            x = x0s[c]
            yy = y
            p.tracked_left(x, yy, region, F("sans_b", 8), 0.9,
                           REGION_COLORS[region])
            yy += 11.5
            size, lines = p.fit_lines(head, "serif_b", col_w, 13, 2,
                                      minimum=10.5)
            fh = F("serif_b", size)
            for ln in lines:
                p.text(x, yy, ln, fh)
                yy += size * 1.12
            yy = p.flow(x, yy + 1.5, body, F("serif", 9.9), col_w,
                        11.2)
            row_bottom = max(row_bottom, yy)
            if c:
                p.vline(x - 7.25, y - 3, y + 52, 0.6)
        y = row_bottom + 3
        if row < 2:
            p.line(ML, y, MR, 0.6)
            y += 6
    return y


def briefs_map(p, y):
    """Bottom band: a dot-matrix world map with pins for stories
    1–15 on the left; the one-line briefs in two columns on the
    right, each with a small square in its region colour."""
    import mapdraw
    # -- map panel ------------------------------------------------------
    p.tracked_left(ML, y, "WHERE THE NEWS HAPPENED", F("sans_b", 9.5),
                   1.0, NAVY)
    map_y = y + 16
    mapdraw.draw_map(p, ML, map_y, 444, 118, REGION_COLORS)
    cap_y = p.flow(ML, map_y + 124, mapdraw.CAPTION, F("serif", 8.3),
                   444, 10.5)
    panel_bottom = cap_y
    # -- briefs ----------------------------------------------------------
    half = (len(content.BRIEFS) + 1) // 2
    cols = [content.BRIEFS[:half], content.BRIEFS[half:]]
    x0s = [486, 749]
    col_w = 249
    pitch = 11.0
    bottom = y
    for ci, col in enumerate(cols):
        yy = y
        for region, head in col:
            color = REGION_COLORS[region]
            p.d.rectangle([x0s[ci] * 2, (yy + 2.6) * 2,
                           (x0s[ci] + 5) * 2, (yy + 7.6) * 2],
                          fill=color)
            size = 9.2
            while size > 8.1 and p.text_w(head, F("serif", size)) > col_w - 11:
                size -= 0.15
            p.text(x0s[ci] + 10, yy, head, F("serif", size))
            yy += pitch
        bottom = max(bottom, yy)
    p.vline(478, y - 2, bottom - 4, 0.6)
    p.vline(741, y - 2, bottom - 4, 0.6)
    return max(bottom, panel_bottom)


def briefs_labels(p, y, pitch=12.4):
    """News-summary index across the full width, no map: one line
    per story — a small-caps region label, then the headline,
    shrunk per item so it never wraps."""
    cols = [content.BRIEFS[i * 13:(i + 1) * 13] for i in range(3)]
    x0s = [ML, 352, 678]
    col_w = 310
    bottom = y
    for ci, col in enumerate(cols):
        yy = y
        for region, head in col:
            lab = F("sans_b", 7.4)
            lab_w = sum(p.text_w(ch, lab) for ch in region) \
                + 0.7 * len(region)
            size = 10.1
            while size > 8.4 and lab_w + 5 \
                    + p.text_w(head, F("serif", size)) > col_w:
                size -= 0.3
            p.tracked_left(x0s[ci], yy + 1.6, region, lab, 0.7,
                           REGION_COLORS[region])
            p.text(x0s[ci] + lab_w + 5, yy, head, F("serif", size))
            yy += pitch
        bottom = max(bottom, yy)
        if ci:
            p.vline(x0s[ci] - 13, y - 2, bottom - 6, 0.6)
    return bottom


def date_check(p, y):
    """A bordered box naming the wrong-day stories left out."""
    lines = p.wrap(content.DATE_CHECK, F("serif", 9.2), MR - ML - 24)
    box_h = 24 + len(lines) * 12.2 + 7
    p.d.rectangle([ML * 2, y * 2, MR * 2, (y + box_h) * 2],
                  outline=BURGUNDY, width=2)
    p.tracked_left(ML + 12, y + 7, "DATE CHECK — LEFT OUT ON PURPOSE",
                   F("sans_b", 8.6), 0.9, BURGUNDY)
    yy = y + 22
    for ln in lines:
        p.text(ML + 12, yy, ln, F("serif", 9.2))
        yy += 12.2
    return y + box_h


def footer(p):
    y = 986
    p.line(ML, y, MR, 1.6)
    p.line(ML, y + 3.5, MR, 0.7)
    f = F("serif", 8.6)
    p.text(CX, y + 8,
           "Continued on Page 1 — there is no other page.   ·   Every "
           "story on this page happened, or was first reported, on "
           "Thursday 26 November 2026.   ·   Sources: OneTurn News day "
           "page (887 headlines), Open Chronicle, Morning Briefing "
           "#228, Inshorts, wire reports. Claims are attributed, not "
           "stated as fact.", f, anchor="ma")
    p.text(CX, y + 20,
           "Wrong-day stories are named in the date check above; "
           "none is printed here as Thursday’s news.",
           F("serif_i", 8.2), anchor="ma")


def build(p=None):
    if p is None:
        p = Page()
    folio(p)
    nameplate(p)
    subfolio(p)

    y = 152
    lead_bottom = lead_story(p, y)
    rail_bottom = rail_story(p, y)
    top_bottom = max(lead_bottom, rail_bottom)
    p.vline(650, y - 2, top_bottom, 0.7)

    y = top_bottom + 7
    p.line(ML, y, MR, 0.9)
    y = band_story(p, y + 7)

    p.line(ML, y, MR, 2.2)
    p.line(ML, y + 4, MR, 0.7)
    y += 10
    y = section_head(p, y, "TWELVE MORE STORIES", "THE CARDS")
    y = cards(p, y + 2)
    y = section_head(p, y + 4, "NEWS SUMMARY", "THIRTY MORE STORIES")
    if BRIEFS_MODE == "labels":
        fill = max(12.4, (978 - (y + 2)) / 13)
        briefs_labels(p, y + 2, pitch=fill)
    else:
        bottom = briefs_map(p, y + 2)
        date_check(p, bottom + 6)

    footer(p)
    return p.finish()

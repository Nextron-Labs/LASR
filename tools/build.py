#!/usr/bin/env python3
"""Build the LASR graphics and generated Markdown sections from model/lasr.toml.

Usage:
    python3 tools/build.py            build everything, render PNGs if rsvg-convert is installed
    python3 tools/build.py --no-png   skip PNG rendering
    python3 tools/build.py --check    only check the pages against the model

Writes:
    poster/lasr-poster-{dark,light}.svg (+ .png at 2x), portrait
    poster/lasr-poster-landscape-{dark,light}.svg (+ .png at 2x)
    layers/<id>/banner-{dark,light}.svg
    site/social-card.png, the preview image for links to the map
    generated sections in README.md, strategies/*.md and workshop/blank-matrix.md, between <!-- lasr:begin X --> and <!-- lasr:end X -->

Needs only the Python standard library (3.11+). PNG rendering uses rsvg-convert (librsvg).
"""
import html
import pathlib
import re
import shutil
import subprocess
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODEL = tomllib.loads((ROOT / "model" / "lasr.toml").read_text(encoding="utf-8"))
META, LAYERS, STRATEGIES = MODEL["meta"], MODEL["layer"], MODEL["strategy"]
STRAT = {s["id"]: s for s in STRATEGIES}

SANS = "Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SF Mono', Menlo, Consolas, monospace"

THEMES = {
    "dark": dict(bg="#07080a", card="#0d1013", stroke="#252a30", text="#e8eaec", body="#c3c8cc",
                 muted="#8d959c", on_color="#07080a", tint=0.10),
    "light": dict(bg="#ffffff", card="#f6f7f9", stroke="#dde2e6", text="#111417", body="#3d454c",
                  muted="#5b636a", on_color="#ffffff", tint=0.07),
}

# ---------------------------------------------------------------------------
# Text measurement (Helvetica metrics, per 1000 em). Good enough for wrapping.
# ---------------------------------------------------------------------------

def _metrics(lower, upper, extra):
    table = {c: int(w) for c, w in zip("abcdefghijklmnopqrstuvwxyz", lower.split())}
    table.update({c: int(w) for c, w in zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", upper.split())})
    table.update({c: 556 for c in "0123456789"})
    table.update(extra)
    return table


REGULAR = _metrics(
    "556 556 500 556 556 278 556 556 222 222 500 222 833 556 556 556 556 333 500 278 556 500 722 500 500 500",
    "667 667 722 722 667 611 778 722 278 500 667 556 833 722 778 667 778 722 667 611 722 667 944 667 667 611",
    {" ": 278, ",": 278, ".": 278, ":": 278, ";": 278, "-": 333, "&": 667, "(": 333, ")": 333, "/": 278,
     "'": 191, "?": 556, "!": 278, "·": 278, "–": 556, "—": 1000, "’": 222})
BOLD = _metrics(
    "556 611 556 611 556 333 611 611 278 278 556 278 889 611 611 611 611 389 556 333 611 556 778 556 556 500",
    "722 722 722 722 667 611 778 722 278 556 722 611 833 722 778 667 778 722 667 611 722 667 944 667 667 611",
    {" ": 278, ",": 278, ".": 278, ":": 333, ";": 333, "-": 333, "&": 722, "(": 333, ")": 333, "/": 278,
     "'": 238, "?": 611, "!": 333, "·": 278, "–": 556, "—": 1000, "’": 278})


def width(s, size, bold=False):
    table = BOLD if bold else REGULAR
    return sum(table.get(c, 556) for c in s) / 1000 * size * 1.04  # Helvetica Neue runs a little wider


def wrap(s, size, max_w, bold=False):
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if not cur or width(trial, size, bold) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    # avoid a single word alone on the last line
    if len(lines) > 1 and " " not in lines[-1]:
        head, _, moved = lines[-2].rpartition(" ")
        if head and width(f"{moved} {lines[-1]}", size, bold) <= max_w:
            lines[-2], lines[-1] = head, f"{moved} {lines[-1]}"
    return lines


def text(x, y, s, size, fill, family=SANS, weight=400, anchor="start", ls=0):
    extra = f' letter-spacing="{ls}"' if ls else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{extra}>{html.escape(s)}</text>')


def text_block(x, mid, lines, size, lh, fill, weight=400):
    """Lines vertically centred on mid. Returns svg elements."""
    cap = 0.72 * size
    top = mid - ((len(lines) - 1) * lh + cap) / 2
    return [text(x, top + cap + i * lh, line, size, fill, weight=weight) for i, line in enumerate(lines)]


def mono_label(x, y, s, fill, size=15, anchor="start"):
    return text(x, y, s.upper(), size, fill, family=MONO, anchor=anchor, ls=1.6)


# ---------------------------------------------------------------------------
# Icons: layer icons in a 48 box, strategy glyphs in a 24 box. Stroke only.
# ---------------------------------------------------------------------------

LAYER_ICONS = {
    "knowledge": '<path d="M24 12 C19 8 11 7 5 9 V39 C11 37 19 38 24 42 C29 38 37 37 43 39 V9 C37 7 29 8 24 12 Z M24 12 V42"/>',
    "data": '<ellipse cx="24" cy="11" rx="16" ry="5"/>'
            '<path d="M8 11 V37 C8 40 15 42 24 42 C33 42 40 40 40 37 V11 M8 24 C8 27 15 29 24 29 C33 29 40 27 40 24"/>',
    "management": '<path d="M12 6 V42 M24 6 V42 M36 6 V42"/>'
                  '<circle cx="12" cy="30" r="5" fill="{fill}"/><circle cx="24" cy="14" r="5" fill="{fill}"/>'
                  '<circle cx="36" cy="25" r="5" fill="{fill}"/>',
    "trust": '<g transform="rotate(-35 24 24)"><rect x="3" y="17" width="25" height="14" rx="7"/>'
             '<rect x="20" y="17" width="25" height="14" rx="7"/></g>',
    "execution": '<rect x="5" y="8" width="38" height="32" rx="3"/><path d="M13 19 L19 24 L13 29 M23 31 H33"/>',
    "os": '<rect x="12" y="12" width="24" height="24" rx="3"/><rect x="19" y="19" width="10" height="10" rx="1" fill="{fill}"/>'
          '<path d="M18 5 V12 M24 5 V12 M30 5 V12 M18 36 V43 M24 36 V43 M30 36 V43'
          ' M5 18 H12 M5 24 H12 M5 30 H12 M36 18 H43 M36 24 H43 M36 30 H43"/>',
    "identity": '<circle cx="24" cy="16" r="8"/><path d="M9 42 C9 32 16 27 24 27 C32 27 39 32 39 42"/>',
    "application": '<rect x="7" y="7" width="14" height="14" rx="2"/><rect x="27" y="7" width="14" height="14" rx="2"/>'
                   '<rect x="7" y="27" width="14" height="14" rx="2"/><rect x="27" y="27" width="14" height="14" rx="2"/>',
    "network": '<circle cx="10" cy="12" r="5"/><circle cx="38" cy="12" r="5"/><circle cx="24" cy="37" r="5"/>'
               '<path d="M15 12 H33 M12.5 16.5 L21.5 32.5 M35.5 16.5 L26.5 32.5"/>',
}

STRATEGY_GLYPHS = {
    "eliminate": '<path d="M5 5 L19 19 M19 5 L5 19"/>',
    "restrict": '<rect x="3" y="3" width="18" height="18" rx="2"/><rect x="3" y="3" width="9" height="9" fill="{stroke}"/>',
    "isolate": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M12 3 V21"/>',
    "choke-points": '<path d="M3 4 L12 12 L3 20 M3 12 H21"/>',
    "substitute": '<path d="M4 8 H19 M15 4 L19 8 L15 12 M20 16 H5 M9 12 L5 16 L9 20"/>',
    "limit-time": '<circle cx="12" cy="12" r="9"/><path d="M12 7 V12 L16 14.5"/>',
}


def icon(layer_id, x, y, size, stroke, fill):
    s = size / 48
    body = LAYER_ICONS[layer_id].replace("{fill}", fill)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})" fill="none" stroke="{stroke}" '
            f'stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">{body}</g>')


def glyph(strategy_id, x, y, size, stroke):
    s = size / 24
    body = STRATEGY_GLYPHS[strategy_id].replace("{stroke}", stroke)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})" fill="none" stroke="{stroke}" '
            f'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{body}</g>')


def svg_open(w, h, title, desc):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-labelledby="title desc">',
            f'<title id="title">{html.escape(title)}</title>',
            f'<desc id="desc">{html.escape(desc)}</desc>']


# ---------------------------------------------------------------------------
# Poster
# ---------------------------------------------------------------------------

PW = 1600
M = 80                       # outer margin
COL_NAME, COL_Q, COL_COV, COL_EX = 212, 486, 840, 1206
W_NAME, W_Q, W_COV, W_EX = 250, 330, 330, 300
TAB = 104
ROW_MIN, ROW_GAP = 132, 12


def poster(theme):
    th = THEMES[theme]
    rows = []
    for layer in LAYERS:
        name = wrap(layer["name"], 30, W_NAME, bold=True)
        question = wrap(layer["question"], 24, W_Q)
        covers = wrap(layer["covers"], 19, W_COV)
        need = max((len(name) - 1) * 35 + 22, (len(question) - 1) * 31 + 17,
                   (len(covers) - 1) * 26 + 14, 2 * 34 + 15)
        rows.append((layer, name, question, covers, max(ROW_MIN, need + 44)))

    head_top = 56
    table_top = 392
    rows_h = sum(r[4] for r in rows) + ROW_GAP * (len(rows) - 1)
    natural = table_top + rows_h + 62 + 252 + 68 + 58
    height = round(PW * 2 ** 0.5)  # A-series portrait
    if natural < height:  # give the spare room to the rows
        extra = (height - natural) / len(rows)
        rows = [r[:4] + (r[4] + extra,) for r in rows]
        rows_h += extra * len(rows)
    else:
        height = round(natural)
    strat_top = table_top + rows_h + 62
    foot_top = strat_top + 252

    desc = (f"{META['name']}, {META['title']}: {len(LAYERS)} layers from "
            f"{LAYERS[0]['name']} at the top to {LAYERS[-1]['name']} at the bottom, each with its own color, "
            "its question, what it covers and three example reductions, and six strategies: "
            + ", ".join(f"{s['name']} ({s['prompt']})" for s in STRATEGIES) + ".")
    p = svg_open(PW, height, f"{META['name']} - {META['title']}", desc)
    p.append(f'<rect width="{PW}" height="{height}" fill="{th["bg"]}"/>')

    # rainbow mark, red to violet, and status chip
    for i, layer in enumerate(reversed(LAYERS)):
        p.append(f'<rect x="{M + i * 36}" y="{head_top}" width="30" height="8" fill="{layer["color"][theme]}"/>')
    chip = META["status"].upper()
    cw = len(chip) * 15 * 0.6 + len(chip) * 1.6 + 36
    p.append(f'<rect x="{PW - M - cw:.1f}" y="{head_top - 14}" width="{cw:.1f}" height="38" rx="19" fill="none" '
             f'stroke="{th["muted"]}" stroke-width="1.5"/>')
    p.append(mono_label(PW - M - cw / 2, head_top + 10, chip, th["muted"], anchor="middle"))

    # title block
    p.append(text(M, 196, META["name"], 124, th["text"], weight=700))
    tx = M + width(META["name"], 124, bold=True) + 40
    p.append(text(tx, 150, META["title"], 44, th["text"], weight=700))
    p.append(text(tx, 194, META["subtitle"], 26, th["muted"]))
    p.append(text(M, 282, META["intro"], 25, th["body"]))
    p.append(text(M, 318, META["start"], 25, th["body"]))

    # column headers
    hy = table_top - 26
    for x, label in ((M, "Layer"), (COL_Q, "Question"), (COL_COV, "What it covers"), (COL_EX, "Example reductions")):
        p.append(mono_label(x, hy, label, th["muted"]))

    y = table_top
    for layer, name, question, covers, rh in rows:
        col = layer["color"][theme]
        mid = y + rh / 2
        p.append(f'<rect x="{M}" y="{y}" width="{PW - 2 * M}" height="{rh}" rx="6" fill="{th["card"]}"/>')
        p.append(f'<rect x="{M}" y="{y}" width="{PW - 2 * M}" height="{rh}" rx="6" fill="{col}" '
                 f'fill-opacity="{th["tint"]}" stroke="{col}" stroke-opacity="0.35"/>')
        p.append(f'<path d="M{M + 6} {y} H{M + TAB} V{y + rh} H{M + 6} Q{M} {y + rh} {M} {y + rh - 6} '
                 f'V{y + 6} Q{M} {y} {M + 6} {y} Z" fill="{col}"/>')
        p.append(icon(layer["id"], M + (TAB - 52) / 2, mid - 26, 52, th["on_color"], col))
        p += text_block(COL_NAME, mid, name, 30, 35, col, weight=700)
        p += text_block(COL_Q, mid, question, 24, 31, th["text"])
        p += text_block(COL_COV, mid, covers, 19, 26, th["muted"])
        ex_top = mid - 34
        for i, sid in enumerate(layer["poster"]):
            cy = ex_top + i * 34
            p.append(glyph(sid, COL_EX, cy - 10, 20, col))
            p.append(text(COL_EX + 34, cy + 7, layer["ideas"][sid], 20, th["body"]))
        y += rh + ROW_GAP

    # strategies
    p.append(mono_label(M, strat_top, "Six questions for every layer", th["muted"]))
    cell_w = (PW - 2 * M) / 3
    for i, s in enumerate(STRATEGIES):
        cx = M + (i % 3) * cell_w
        cy = strat_top + 34 + (i // 3) * 112
        p.append(glyph(s["id"], cx, cy, 28, th["text"]))
        p.append(text(cx + 46, cy + 23, s["name"], 25, th["text"], weight=700))
        for j, line in enumerate(wrap(s["prompt"], 19, cell_w - 80)):
            p.append(text(cx + 46, cy + 54 + j * 25, line, 19, th["muted"]))

    # footer
    p.append(f'<line x1="{M}" y1="{foot_top}" x2="{PW - M}" y2="{foot_top}" stroke="{th["stroke"]}"/>')
    p.append(text(M, foot_top + 40, META["note"], 19, th["body"]))
    p.append(text(M, foot_top + 68, META["name_note"], 19, th["muted"]))
    p.append(text(PW - M, foot_top + 40, META["disclaimer"], 16, th["muted"], anchor="end"))
    p.append(text(PW - M, foot_top + 68, f"{META['repo']} · {META['date']}", 16, th["muted"], family=MONO,
                  anchor="end"))
    p.append("</svg>")
    return "\n".join(p) + "\n"


# ---------------------------------------------------------------------------
# Poster, landscape: the layer table on the left, a sidebar on the right
# ---------------------------------------------------------------------------

LW, LH = round(1600 * 2 ** 0.5), 1600     # A-series landscape, same scale as the portrait
L_MAIN_R = 1620                           # right edge of the layer table
L_SIDE_X = 1700                           # left edge of the sidebar
L_COL_NAME, L_COL_Q, L_COL_COV, L_COL_EX = 212, 490, 840, 1232
L_W_NAME, L_W_Q, L_W_COV = 250, 320, 360
L_TABLE_TOP, L_TABLE_BOTTOM = 282, 1500


def lines_at(x, top, lines, size, lh, fill, weight=400):
    """Lines from a top edge. Returns svg elements and the top edge below the block."""
    cap = 0.72 * size
    out = [text(x, top + cap + i * lh, line, size, fill, weight=weight) for i, line in enumerate(lines)]
    return out, top + cap + (len(lines) - 1) * lh


def poster_landscape(theme):
    th = THEMES[theme]
    side_w = LW - M - L_SIDE_X
    rows = []
    for layer in LAYERS:
        name = wrap(layer["name"], 30, L_W_NAME, bold=True)
        question = wrap(layer["question"], 24, L_W_Q)
        covers = wrap(layer["covers"], 19, L_W_COV)
        need = max((len(name) - 1) * 35 + 22, (len(question) - 1) * 31 + 17,
                   (len(covers) - 1) * 26 + 14, 2 * 34 + 15)
        rows.append((layer, name, question, covers, need + 36))

    avail = L_TABLE_BOTTOM - L_TABLE_TOP - ROW_GAP * (len(rows) - 1)
    natural = sum(r[4] for r in rows)
    height = LH
    if natural <= avail:  # give the spare room to the rows
        extra = (avail - natural) / len(rows)
        rows = [r[:4] + (r[4] + extra,) for r in rows]
        table_bottom = L_TABLE_BOTTOM
    else:
        height = round(LH + natural - avail)
        table_bottom = L_TABLE_BOTTOM + natural - avail

    desc = (f"{META['name']}, {META['title']}, landscape: {len(LAYERS)} layers from "
            f"{LAYERS[0]['name']} at the top to {LAYERS[-1]['name']} at the bottom, each with its own color, "
            "its question, what it covers and three example reductions, and six strategies: "
            + ", ".join(f"{s['name']} ({s['prompt']})" for s in STRATEGIES) + ".")
    p = svg_open(LW, height, f"{META['name']} - {META['title']}", desc)
    p.append(f'<rect width="{LW}" height="{height}" fill="{th["bg"]}"/>')

    # rainbow mark, red to violet, and status chip
    head_top = 56
    for i, layer in enumerate(reversed(LAYERS)):
        p.append(f'<rect x="{M + i * 36}" y="{head_top}" width="30" height="8" fill="{layer["color"][theme]}"/>')
    chip = META["status"].upper()
    cw = len(chip) * 15 * 0.6 + len(chip) * 1.6 + 36
    p.append(f'<rect x="{LW - M - cw:.1f}" y="{head_top - 14}" width="{cw:.1f}" height="38" rx="19" fill="none" '
             f'stroke="{th["muted"]}" stroke-width="1.5"/>')
    p.append(mono_label(LW - M - cw / 2, head_top + 10, chip, th["muted"], anchor="middle"))

    # title block
    p.append(text(M, 196, META["name"], 124, th["text"], weight=700))
    tx = M + width(META["name"], 124, bold=True) + 40
    p.append(text(tx, 150, META["title"], 44, th["text"], weight=700))
    p.append(text(tx, 194, META["subtitle"], 26, th["muted"]))

    # column headers and layer rows
    hy = L_TABLE_TOP - 26
    for x, label in ((M, "Layer"), (L_COL_Q, "Question"), (L_COL_COV, "What it covers"),
                     (L_COL_EX, "Example reductions")):
        p.append(mono_label(x, hy, label, th["muted"]))
    y = L_TABLE_TOP
    row_w = L_MAIN_R - M
    for layer, name, question, covers, rh in rows:
        col = layer["color"][theme]
        mid = y + rh / 2
        p.append(f'<rect x="{M}" y="{y:.1f}" width="{row_w}" height="{rh:.1f}" rx="6" fill="{th["card"]}"/>')
        p.append(f'<rect x="{M}" y="{y:.1f}" width="{row_w}" height="{rh:.1f}" rx="6" fill="{col}" '
                 f'fill-opacity="{th["tint"]}" stroke="{col}" stroke-opacity="0.35"/>')
        p.append(f'<path d="M{M + 6} {y:.1f} H{M + TAB} V{y + rh:.1f} H{M + 6} Q{M} {y + rh:.1f} {M} {y + rh - 6:.1f} '
                 f'V{y + 6:.1f} Q{M} {y:.1f} {M + 6} {y:.1f} Z" fill="{col}"/>')
        p.append(icon(layer["id"], M + (TAB - 52) / 2, mid - 26, 52, th["on_color"], col))
        p += text_block(L_COL_NAME, mid, name, 30, 35, col, weight=700)
        p += text_block(L_COL_Q, mid, question, 24, 31, th["text"])
        p += text_block(L_COL_COV, mid, covers, 19, 26, th["muted"])
        ex_top = mid - 34
        for i, sid in enumerate(layer["poster"]):
            cy = ex_top + i * 34
            p.append(glyph(sid, L_COL_EX, cy - 10, 20, col))
            p.append(text(L_COL_EX + 34, cy + 7, layer["ideas"][sid], 20, th["body"]))
        y += rh + ROW_GAP

    # sidebar: how to use it, the six questions, and the reading note
    sx = L_SIDE_X
    p.append(mono_label(sx, hy, "How to use it", th["muted"]))
    els, top = lines_at(sx, L_TABLE_TOP, wrap(META["intro"], 23, side_w), 23, 31, th["text"])
    p += els
    els, top = lines_at(sx, top + 26, wrap(META["start"], 21, side_w), 21, 29, th["body"])
    p += els

    note = wrap(META["note"], 19, side_w - 48)
    name_note = wrap(META["name_note"], 18, side_w - 48)
    box_h = 26 + (len(note) - 1) * 26 + 14 + 22 + (len(name_note) - 1) * 24 + 13 + 26 + 4
    box_top = table_bottom - box_h

    # the six questions share the room between the reading text and the note box
    top += 64
    p.append(mono_label(sx, top, "Six questions for every layer", th["muted"]))
    top += 34
    prompts = [wrap(s["prompt"], 20, side_w - 50) for s in STRATEGIES]
    item_h = [40 + 0.72 * 20 + (len(pl) - 1) * 27 for pl in prompts]
    gap = (box_top - 48 - top - sum(item_h)) / (len(STRATEGIES) - 1)
    if gap < 24:
        print(f"warning: landscape {theme} sidebar is tight (gap {gap:.0f})")
    gap = min(max(gap, 24), 80)
    for s, pl, ih in zip(STRATEGIES, prompts, item_h):
        p.append(glyph(s["id"], sx, top, 30, th["text"]))
        p.append(text(sx + 50, top + 24, s["name"], 27, th["text"], weight=700))
        p += lines_at(sx + 50, top + 40, pl, 20, 27, th["muted"])[0]
        top += ih + gap

    p.append(f'<rect x="{sx}" y="{box_top:.1f}" width="{side_w}" height="{box_h:.1f}" rx="6" fill="{th["card"]}" '
             f'stroke="{th["stroke"]}"/>')
    els, nb = lines_at(sx + 24, box_top + 26, note, 19, 26, th["body"])
    p += els
    els, _ = lines_at(sx + 24, nb + 22, name_note, 18, 24, th["muted"])
    p += els

    # footer
    foot = height - 70
    p.append(f'<line x1="{M}" y1="{foot}" x2="{LW - M}" y2="{foot}" stroke="{th["stroke"]}"/>')
    p.append(text(M, foot + 38, META["disclaimer"], 16, th["muted"]))
    p.append(text(LW - M, foot + 38, f"{META['repo']} · {META['date']}", 16, th["muted"], family=MONO,
                  anchor="end"))
    p.append("</svg>")
    return "\n".join(p) + "\n"


# ---------------------------------------------------------------------------
# Layer banners for the repository pages
# ---------------------------------------------------------------------------

BW, BH = 1600, 220


def banner(layer, theme):
    th = THEMES[theme]
    col = layer["color"][theme]
    p = svg_open(BW, BH, f"{layer['name']}: {layer['question']}",
                 f"LASR layer {layer['name']}. Question: {layer['question']}")
    p.append(f'<rect width="{BW}" height="{BH}" rx="10" fill="{th["card"]}"/>')
    p.append(f'<rect width="{BW}" height="{BH}" rx="10" fill="{col}" fill-opacity="{th["tint"]}"/>')
    p.append(f'<path d="M10 0 H200 V{BH} H10 Q0 {BH} 0 {BH - 10} V10 Q0 0 10 0 Z" fill="{col}"/>')
    p.append(icon(layer["id"], 100 - 50, BH / 2 - 50, 100, th["on_color"], col))
    p.append(text(244, 104, layer["name"], 60, col, weight=700))
    p.append(text(244, 162, layer["question"], 34, th["text"]))
    # position in the stack
    n = len(LAYERS)
    bar_h, gap = 14, 4
    top = (BH - (n * bar_h + (n - 1) * gap)) / 2
    for i, other in enumerate(LAYERS):
        op = 1 if other is layer else 0.22
        p.append(f'<rect x="{BW - 110}" y="{top + i * (bar_h + gap):.1f}" width="60" height="{bar_h}" rx="2" '
                 f'fill="{other["color"][theme]}" fill-opacity="{op}"/>')
    p.append("</svg>")
    return "\n".join(p) + "\n"


# ---------------------------------------------------------------------------
# Social card: the preview image for links to the interactive map
# ---------------------------------------------------------------------------

def social_card():
    th, w, h, x = THEMES["dark"], 1200, 630, 72
    p = svg_open(w, h, f"{META['name']}: {META['title']}", "Preview image for the interactive map")
    p.append(f'<rect width="{w}" height="{h}" fill="{th["bg"]}"/>')
    p.append(text(x - 6, 258, META["name"], 190, th["text"], weight=700, ls=-6))
    for i, line in enumerate(wrap(META["title"], 44, 520, bold=True)):
        p.append(text(x, 338 + i * 54, line, 44, th["text"], weight=700))
    p.append(text(x, 452, META["subtitle"], 25, th["body"]))
    p.append(mono_label(x, 560, f"{len(LAYERS)} layers · {len(STRATEGIES)} strategies · one map", th["muted"], 17))
    bx, bw, gap = 660, w - 660, 6
    bh = (h - gap * (len(LAYERS) - 1)) / len(LAYERS)
    for i, layer in enumerate(LAYERS):
        y = i * (bh + gap)
        p.append(f'<rect x="{bx}" y="{y:.1f}" width="{bw}" height="{bh:.1f}" fill="{layer["color"]["dark"]}"/>')
        p.append(icon(layer["id"], bx + 26, y + bh / 2 - 19, 38, th["on_color"], layer["color"]["dark"]))
        p.append(text(bx + 88, y + bh / 2 + 10, layer["name"], 29, th["on_color"], weight=700))
    p.append("</svg>")
    return "\n".join(p) + "\n"


# ---------------------------------------------------------------------------
# Generated Markdown
# ---------------------------------------------------------------------------

def layer_link(layer, prefix=""):
    return f"[{layer['name']}]({prefix}layers/{layer['id']}/README.md)"


def strategy_link(s, prefix=""):
    return f"[{s['name']}]({prefix}strategies/{s['id']}.md)"


def md_layers():
    rows = ["| Layer | Question | What it covers |", "|---|---|---|"]
    rows += [f"| {layer_link(l)} | {l['question']} | {l['covers']} |" for l in LAYERS]
    return "\n".join(rows)


def md_strategies():
    rows = ["| Strategy | Workshop question |", "|---|---|"]
    rows += [f"| {strategy_link(s)} | {s['prompt']} |" for s in STRATEGIES]
    return "\n".join(rows)


def md_matrix():
    head = "| Layer | " + " | ".join(strategy_link(s) for s in STRATEGIES) + " |"
    rows = [head, "|---" * (len(STRATEGIES) + 1) + "|"]
    for l in LAYERS:
        cells = [f"[{l['ideas'][s['id']]}](layers/{l['id']}/README.md#{s['id']})" for s in STRATEGIES]
        rows.append(f"| **{l['name']}** | " + " | ".join(cells) + " |")
    return "\n".join(rows)


def md_across(s):
    rows = ["| Layer | Example idea |", "|---|---|"]
    rows += [f"| {layer_link(l, '../')} | [{l['ideas'][s['id']]}](../layers/{l['id']}/README.md#{s['id']}) |"
             for l in LAYERS]
    return "\n".join(rows)


def md_blank():
    head = "| Layer | " + " | ".join(s["name"] for s in STRATEGIES) + " |"
    rows = [head, "|---" * (len(STRATEGIES) + 1) + "|"]
    rows += [f"| **{l['name']}** |" + " &nbsp; |" * len(STRATEGIES) for l in LAYERS]
    return "\n".join(rows)


def replace_section(path, key, content):
    src = path.read_text(encoding="utf-8")
    pat = re.compile(rf"(<!-- lasr:begin {key} -->\n).*?(<!-- lasr:end {key} -->)", re.S)
    if not pat.search(src):
        print(f"warning: no '{key}' markers in {path.relative_to(ROOT)}")
        return
    new = pat.sub(lambda m: m.group(1) + content + "\n" + m.group(2), src)
    if new != src:
        path.write_text(new, encoding="utf-8")


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

def check():
    problems = []
    for l in LAYERS:
        page = ROOT / "layers" / l["id"] / "README.md"
        if not page.exists():
            problems.append(f"missing {page.relative_to(ROOT)}")
            continue
        src = page.read_text(encoding="utf-8")
        for s in STRATEGIES:
            if f"### {s['name']}" not in src:
                problems.append(f"{page.relative_to(ROOT)}: no heading '### {s['name']}'")
            if l["ideas"][s["id"]] not in src:
                problems.append(f"{page.relative_to(ROOT)}: idea '{l['ideas'][s['id']]}' not mentioned")
        for sid in l["poster"]:
            if sid not in STRAT:
                problems.append(f"model: layer {l['id']} poster names unknown strategy {sid}")
    for s in STRATEGIES:
        page = ROOT / "strategies" / f"{s['id']}.md"
        if not page.exists():
            problems.append(f"missing {page.relative_to(ROOT)}")
    for p in problems:
        print(f"check: {p}")
    return not problems


# ---------------------------------------------------------------------------

def render_png(svg_path):
    png = svg_path.with_suffix(".png")
    subprocess.run(["rsvg-convert", "-z", "2", "-o", str(png), str(svg_path)], check=True)


def main(argv):
    if "--check" in argv:
        return 0 if check() else 1
    want_png = "--no-png" not in argv and shutil.which("rsvg-convert")
    if "--no-png" not in argv and not want_png:
        print("note: rsvg-convert not found, skipping PNG rendering")

    out = ROOT / "poster"
    out.mkdir(exist_ok=True)
    for theme in THEMES:
        for svg, content in ((out / f"lasr-poster-{theme}.svg", poster(theme)),
                             (out / f"lasr-poster-landscape-{theme}.svg", poster_landscape(theme))):
            svg.write_text(content, encoding="utf-8")
            if want_png:
                render_png(svg)
        for layer in LAYERS:
            d = ROOT / "layers" / layer["id"]
            d.mkdir(parents=True, exist_ok=True)
            (d / f"banner-{theme}.svg").write_text(banner(layer, theme), encoding="utf-8")

    if want_png:
        subprocess.run(["rsvg-convert", "-o", str(ROOT / "site" / "social-card.png")],
                       input=social_card().encode("utf-8"), check=True)

    readme = ROOT / "README.md"
    replace_section(readme, "layers", md_layers())
    replace_section(readme, "strategies", md_strategies())
    replace_section(readme, "matrix", md_matrix())
    for s in STRATEGIES:
        page = ROOT / "strategies" / f"{s['id']}.md"
        if page.exists():
            replace_section(page, "across", md_across(s))
    replace_section(ROOT / "workshop" / "blank-matrix.md", "blank", md_blank())
    ok = check()
    print("built poster, banners and generated sections" + ("" if ok else " (with check warnings)"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

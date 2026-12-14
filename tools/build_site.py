#!/usr/bin/env python3
"""Generate site/data.js for the interactive LASR map from model/lasr.toml and model/measures/.

Usage:
    python3 tools/build_site.py             build site/data.js for publishing
    python3 tools/build_site.py --preview   also include cases whose source hasn't confirmed yet
    python3 tools/build_site.py --check     validate the measures without writing anything
    python3 tools/build_site.py --bundle    also write dist/lasr-map.html, the whole site in one file
                                            that opens from disk, for sharing before the site is public

A case marked `confirm = true` is left out of the published site until its source agrees.
Don't commit such a case: git history keeps it even after the line is deleted.

Standard library only. Reuses the model, icons and colors from tools/build.py.
"""
import base64
import datetime
import json
import os
import pathlib
import shutil
import re
import sys
import tomllib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build  # noqa: E402  (reuses model, icons and themes)

ROOT = build.ROOT
MEASURE_DIR = ROOT / "model" / "measures"
SHARED = tomllib.loads((MEASURE_DIR / "_shared.toml").read_text(encoding="utf-8"))
OUT = ROOT / "site" / "data.js"
TEMPLATE = ROOT / "workshop" / "lasr-workshop-template.xlsx"
BUNDLE = ROOT / "dist" / "lasr-map.html"
XLSX_TYPE = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"


def load_measures(errors):
    """Read model/measures/<layer>.toml. Each file holds the measures whose main cell is on that layer."""
    out = []
    for path in sorted(MEASURE_DIR.glob("*.toml")):
        if path.name.startswith("_"):
            continue
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as e:
            errors.append(f"{path.name}: {e}")
            continue
        for m in data.get("measure", []):
            if m.get("layer") != path.stem:
                errors.append(f"{path.name}: {m.get('id', '?')} has layer {m.get('layer')}, expected {path.stem}")
            out.append(m)
    return out

EFFORT = ("low", "medium", "high")
TIME = ("days", "weeks", "months")
REQUIRED = ("id", "title", "layer", "strategy", "summary", "removes", "remains", "owner")
SCENARIOS = ("ransomware", "data theft", "initial access", "lateral movement", "privilege escalation",
             "supply chain", "persistence", "extortion", "fraud")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def layer_icon(layer_id):
    body = build.LAYER_ICONS[layer_id].replace('fill="{fill}"', 'style="fill:var(--c)"')
    return (f'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3.2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')


def strategy_glyph(strategy_id):
    body = build.STRATEGY_GLYPHS[strategy_id].replace("{stroke}", "currentColor")
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')


def collect(preview=False):
    """Validate the model and the measures. Returns (data, errors, info).

    data is what the site and the workshop template use. info counts ideas and measures and lists
    the measures whose case was left out because its source hasn't confirmed it yet.
    """
    unconfirmed = []
    layers = {l["id"]: l for l in build.LAYERS}
    strategies = {s["id"]: s for s in build.STRATEGIES}
    starting = [{"id": slug(p), "name": p} for p in build.META["perspectives"]]
    start_ids = {p["id"] for p in starting}
    criteria = SHARED.get("criterion", [])
    crit_ids = {c["id"] for c in criteria}
    owners = set(SHARED.get("owners", []))

    errors = []
    detailed = load_measures(errors)
    detailed_cells = {(m.get("layer"), m.get("strategy")) for m in detailed if m.get("details_idea")}
    measures = []
    # Every idea from the reference matrix becomes a short entry on the map.
    for l in build.LAYERS:
        for s in build.STRATEGIES:
            if (l["id"], s["id"]) in detailed_cells:
                continue  # a detailed measure expands this idea
            measures.append({
                "id": f"idea-{l['id']}-{s['id']}", "title": l["ideas"][s["id"]], "layer": l["id"],
                "strategy": s["id"], "idea": True, "link": f"layers/{l['id']}/README.md#{s['id']}",
            })
    seen = {m["id"] for m in measures}
    idea_count = len(measures)
    per_cell_idea = {}
    for m in detailed:
        where = m.get("id", "?")
        for key in REQUIRED:
            if not m.get(key):
                errors.append(f"{where}: missing {key}")
        if m.get("id") in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(m.get("id"))
        if m.get("layer") not in layers:
            errors.append(f"{where}: unknown layer {m.get('layer')}")
        if m.get("strategy") not in strategies:
            errors.append(f"{where}: unknown strategy {m.get('strategy')}")
        for pair in m.get("also", []):
            if len(pair) != 2 or pair[0] not in layers or pair[1] not in strategies:
                errors.append(f"{where}: bad also entry {pair}")
        routes = m.get("routes_around")
        if not isinstance(routes, list) or sum(1 for r in routes if isinstance(r, str) and r.strip()) < 2:
            errors.append(f"{where}: routes_around must list at least two routes")
        for c in m.get("leverage", []):
            if c not in crit_ids:
                errors.append(f"{where}: unknown criterion {c}")
        for p in m.get("starting_points", []):
            if p not in start_ids:
                errors.append(f"{where}: unknown starting point {p}")
        if m.get("effort") and m["effort"] not in EFFORT:
            errors.append(f"{where}: effort must be one of {EFFORT}")
        if m.get("time_to_effect") and m["time_to_effect"] not in TIME:
            errors.append(f"{where}: time_to_effect must be one of {TIME}")
        if m.get("link") and not (ROOT / m["link"].split("#")[0]).exists():
            errors.append(f"{where}: link target {m['link']} does not exist")
        if m.get("owner") and m["owner"] not in owners:
            errors.append(f"{where}: owner '{m['owner']}' is not in _shared.toml")
        if m.get("details_idea"):
            key = (m.get("layer"), m.get("strategy"))
            if key in per_cell_idea:
                errors.append(f"{where}: {per_cell_idea[key]} already details the idea of this cell")
            per_cell_idea[key] = where
        case = m.get("case")
        if case and not (case.get("text") and case.get("source")):
            errors.append(f"{where}: case needs text and source")
        if case and not isinstance(case.get("confirm", False), bool):
            errors.append(f"{where}: case confirm must be true or false")
        m = dict(m)
        if case and case.get("confirm") is True:
            unconfirmed.append(where)
            if not preview:
                del m["case"]
        # High leverage: at least two criteria, and at least one of them says what the measure does
        # to the attacker (removes a class or holds against persistence), not only how broad or fast it is.
        lev = set(m.get("leverage", []))
        m["high_leverage"] = len(lev) >= 2 and bool(lev & {"removes-class", "holds-under-pressure"})
        if m.get("details_idea") and m.get("layer") in layers and m.get("strategy") in strategies:
            m["idea_title"] = layers[m["layer"]]["ideas"][m["strategy"]]
        for tag in m.get("scenarios", []):
            if tag not in SCENARIOS:
                errors.append(f"{where}: unknown scenario '{tag}', use one of {SCENARIOS}")
        measures.append(m)

    data = {
        "meta": {k: build.META[k] for k in ("name", "title", "subtitle", "status", "date", "repo",
                                            "intro", "start", "note", "name_note", "disclaimer")},
        "repoUrl": f"https://{build.META['repo']}/blob/main/",
        "startingPoints": starting,
        "scenarios": list(SCENARIOS),
        "criteria": criteria,
        "strategies": [{"id": s["id"], "name": s["name"], "prompt": s["prompt"],
                        "glyph": strategy_glyph(s["id"])} for s in build.STRATEGIES],
        "layers": [{"id": l["id"], "name": l["name"], "question": l["question"], "covers": l["covers"],
                    "color": l["color"], "icon": layer_icon(l["id"])} for l in build.LAYERS],
        "measures": measures,
    }
    info = {"ideas": idea_count, "detailed": len(detailed), "unconfirmed": unconfirmed}
    return data, errors, info


def inline_script(code):
    # Keep the code from ending the <script> element early.
    return re.sub(r"</(script)", r"<\\/\1", code, flags=re.I).replace("<!--", "<\\!--")


def write_bundle(data_js):
    """Write the site as one HTML file: styles, data, code and the workshop template inlined."""
    site = OUT.parent
    html = (site / "index.html").read_text(encoding="utf-8")

    def put(old, new):
        nonlocal html
        if html.count(old) != 1:
            raise SystemExit(f"--bundle: expected {old!r} once in site/index.html")
        html = html.replace(old, new)

    put('<link rel="stylesheet" href="style.css">',
        "<style>\n" + (site / "style.css").read_text(encoding="utf-8") + "</style>")
    put('<script src="data.js"></script>', "<script>\n" + inline_script(data_js) + "</script>")
    put('<script src="app.js"></script>',
        "<script>\n" + inline_script((site / "app.js").read_text(encoding="utf-8")) + "</script>")
    put('<span class="pill">Working draft</span>',
        f'<span class="pill">Preview · {datetime.date.today().isoformat()}</span>')
    if TEMPLATE.exists():
        xlsx = base64.b64encode(TEMPLATE.read_bytes()).decode("ascii")
        put('href="lasr-workshop-template.xlsx" download>',
            f'href="data:{XLSX_TYPE};base64,{xlsx}" download="{TEMPLATE.name}">')
    BUNDLE.parent.mkdir(exist_ok=True)
    BUNDLE.write_text(html, encoding="utf-8")
    print(f"wrote {BUNDLE.relative_to(ROOT)} ({BUNDLE.stat().st_size // 1024} KB): opens from disk, no server needed")


def main(argv):
    preview = "--preview" in argv
    if preview and "--bundle" in argv:
        # The bundle is for sharing: it must never carry cases whose source hasn't agreed.
        print("--bundle can't be combined with --preview", file=sys.stderr)
        return 2
    data, errors, info = collect(preview)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if "--check" in argv:
        print(f"ok: {info['detailed']} measures valid")
        return 0

    data_js = ("// Generated by tools/build_site.py from model/. Do not edit.\nwindow.LASR = "
               + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(data_js, encoding="utf-8")
    picks = sum(1 for m in data["measures"] if m.get("high_leverage"))
    print(f"wrote {OUT.relative_to(ROOT)}: {info['ideas']} ideas without details, {info['detailed']} measures, "
          f"{picks} high leverage" + (" (preview: includes unconfirmed cases)" if preview else ""))
    if TEMPLATE.exists():
        # The site offers the workshop template for download next to the map.
        shutil.copy2(TEMPLATE, OUT.parent / TEMPLATE.name)
    if info["unconfirmed"] and not preview:
        prefix = "::warning::" if os.environ.get("GITHUB_ACTIONS") else "note: "
        for where in info["unconfirmed"]:
            print(f"{prefix}left out the unconfirmed case of {where}; its text is still in model/measures/")
    if "--bundle" in argv:
        write_bundle(data_js)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

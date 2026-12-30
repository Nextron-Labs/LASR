#!/usr/bin/env python3
"""Generate the LASR workshop template, workshop/lasr-workshop-template.xlsx, from the model and the measures.

Usage: python3 tools/build_workshop.py

Needs openpyxl (pip install openpyxl). Everything else in the repository needs only the standard library,
so the generated workbook is committed: people who download it need nothing.

The workbook has these sheets:
  Start here   what the template is for and how to use it in a workshop
  Scope        the frame of the workshop: scope, starting access, required business capability
  Map          the nine layers and six strategies in the LASR colors, with the measures per cell and a
               count of the workshop's tasks per cell
  Tasks        one row per change the group decides on: owner, target date, status, how to check it
  Measures     every measure from model/measures/, for reference and copying
  Lists        hidden: the values behind the drop-down lists
"""
import datetime
import math
import pathlib
import sys

try:
    from openpyxl import Workbook
    from openpyxl.formatting.rule import CellIsRule, FormulaRule
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.datavalidation import DataValidation
except ImportError:
    sys.exit("tools/build_workshop.py needs openpyxl: pip install openpyxl")

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build  # noqa: E402
import build_site  # noqa: E402

ROOT = build.ROOT
OUT = ROOT / "workshop" / "lasr-workshop-template.xlsx"
REPO_URL = f"https://{build.META['repo']}"
SITE_URL = "https://labs.nextron-systems.com/LASR/"

FONT = "Arial"
TEXT = "1F2329"
MUTED = "6B7280"
INPUT = "FFF6D5"      # light yellow: cells people fill in
HEADER = "24272D"
GRID = "D9DCE1"
EXAMPLE = "F3F4F6"

FIRST_TASK, LAST_TASK = 6, 305   # row 5 holds the example, which isn't counted
STATUS = ["Proposed", "Decided", "In progress", "Done", "Dropped"]
OUR_PICK = "★ High leverage here"
PRIORITY = [OUR_PICK, "Normal", "Later"]


# ---------- helpers ----------

def hex6(color):
    return color.lstrip("#").upper()


def tint(color, share):
    """Mix a color with white. share is the part of the color, 0..1."""
    c = hex6(color)
    rgb = [int(c[i:i + 2], 16) for i in (0, 2, 4)]
    return "".join(f"{round(255 - (255 - v) * share):02X}" for v in rgb)


def on_color(color):
    """Black or white text, whichever contrasts more with the fill."""
    c = hex6(color)

    def lin(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(int(c[i:i + 2], 16)) for i in (0, 2, 4))
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return "FFFFFF" if 1.05 / (lum + 0.05) >= (lum + 0.05) / 0.05 else "111111"


def font(size=10, bold=False, italic=False, color=TEXT, underline=None):
    return Font(name=FONT, size=size, bold=bold, italic=italic, color=color, underline=underline)


def fill(color):
    return PatternFill("solid", start_color=hex6(color), end_color=hex6(color))


def lines_needed(text, width_chars):
    return sum(max(1, math.ceil(len(part) / max(width_chars, 1))) for part in str(text).split("\n"))


THIN = Side(style="thin", color=GRID)
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
GAP = Side(style="medium", color="FFFFFF")
GAP_BOX = Border(left=GAP, right=GAP, top=GAP, bottom=GAP)
WRAP_TOP = Alignment(wrap_text=True, vertical="top")
WRAP_CENTER = Alignment(wrap_text=True, vertical="center")


def title_rows(ws, title, hint, span):
    ws.row_dimensions[1].height = 30
    ws["A1"] = title
    ws["A1"].font = font(18, bold=True)
    ws["A1"].alignment = Alignment(vertical="center")
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=span)
    ws["A2"] = hint
    ws["A2"].font = font(10, color=MUTED)
    ws["A2"].alignment = WRAP_TOP
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=span)
    ws.row_dimensions[2].height = 30


def header_row(ws, row, labels, widths):
    for col, (label, width) in enumerate(zip(labels, widths), start=1):
        c = ws.cell(row=row, column=col, value=label)
        c.font = font(10, bold=True, color="FFFFFF")
        c.fill = fill(HEADER)
        c.alignment = WRAP_CENTER
        c.border = BOX
        ws.column_dimensions[get_column_letter(col)].width = width
    ws.row_dimensions[row].height = 30


def landscape(ws, title_rows_ref=None):
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    if title_rows_ref:
        ws.print_title_rows = title_rows_ref


# ---------- sheets ----------

def sheet_start(wb, data):
    ws = wb.active
    ws.title = "Start here"
    ws.sheet_properties.tabColor = hex6(build.LAYERS[0]["color"]["light"])
    ws.sheet_view.showGridLines = False
    cols = len(build.LAYERS)
    for col in range(1, cols + 1):
        ws.column_dimensions[get_column_letter(col)].width = 12
    width_chars = 12 * cols
    row = 1
    for col, layer in enumerate(build.LAYERS, start=1):   # the rainbow from the poster
        ws.cell(row=row, column=col).fill = fill(layer["color"]["light"])
    ws.row_dimensions[row].height = 6

    def text(value, size=10, bold=False, color=TEXT, gap_before=0, height=None):
        nonlocal row
        row += 1 + gap_before
        c = ws.cell(row=row, column=1, value=value)
        c.font = font(size, bold=bold, color=color)
        c.alignment = WRAP_TOP
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=cols)
        ws.row_dimensions[row].height = height or max(size * 1.6, lines_needed(value, width_chars * 1.05) * size * 1.45 + 4)
        return c

    def item(head, body):
        text(head, bold=True, gap_before=0, height=16)
        text(body)

    m = build.META
    text("LASR workshop template", size=20, bold=True, gap_before=1, height=32)
    text(f"{m['title']} · {m['subtitle']}", size=11, color=MUTED)
    text(f"{m['status']} · {m['date']} · {m['repo']}", size=9, color=MUTED)

    text("What this is", size=12, bold=True, gap_before=1)
    text("A starting point for a LASR workshop, so the group doesn't begin with a blank sheet. It holds the LASR map with "
         "its layers, strategies and colors, the measures to draw from, and a task list for the changes you decide on: "
         "who is responsible, by when, and how you'll check the result.")

    text("How to use it", size=12, bold=True, gap_before=1)
    steps = [
        ("Set the frame", "Fill in the Scope sheet: one system, one starting access and the business capability it has to provide."),
        ("Walk the map", "Go through the layers on the Map sheet and ask each strategy's question. The ★ picks and the other "
                         "measures are prompts, not a checklist. Empty cells are fine."),
        ("Look up details", "The Measures sheet and the interactive map say what a measure removes, what remains, the ways "
                            "around it and how to verify it."),
        ("Write down tasks", "Put each change you decide on in a row of the Tasks sheet: a task name, layer and strategy, the "
                             "LASR measure it builds on if any, who is responsible, a target date and how you'll check it."),
        ("Choose a few", f"Mark the tasks with the most leverage in your environment as \"{OUR_PICK}\". The Map counts the "
                         "tasks per cell, so gaps and clusters show at a glance."),
        ("Check the result", "After each change, test again from the same starting access and note before and after."),
    ]
    for i, (head, body) in enumerate(steps, start=1):
        item(f"{i}. {head}", body)

    text("The sheets", size=12, bold=True, gap_before=1)
    for line in [
        "Scope: the frame of the workshop.",
        "Map: the nine layers and six strategies with the measures in each cell, and the number of your tasks per cell.",
        "Tasks: your decisions, with owner, target date, status and how you'll check them.",
        "Measures: all measures from the LASR repository, for reference and copying.",
    ]:
        text(line)

    text("What to fill in", size=12, bold=True, gap_before=1)
    text("Cells with a light yellow background are for your input. Everything else comes from the LASR model and is "
         "regenerated with each release. The example row on the Tasks sheet shows the format and isn't counted.")
    text("To bring in a shortlist from the interactive map, export it as CSV, then copy its rows into the Tasks sheet, "
         "starting at column B.")
    row += 1
    legend = ws.cell(row=row, column=1, value="Your input")
    legend.fill = fill(INPUT)
    legend.font = font(9)
    legend.border = BOX

    text("High leverage", size=12, bold=True, gap_before=1)
    text("A ★ marks a measure that meets at least two of these four criteria, at least one of them Removes a class or "
         "Holds against persistence. It is the maintainers' recommendation, not "
         "a measurement or a ranking. Check it from your own starting access.")
    for crit in data["criteria"]:
        item(crit["name"], crit["text"])

    text("More", size=12, bold=True, gap_before=1)
    for label, url in [("Interactive map", SITE_URL), ("Repository, with the poster and the workshop guide", REPO_URL)]:
        c = text(f"{label}: {url}")
        c.hyperlink = url
        c.font = font(10, color="1B6FC2", underline="single")
    text("LASR is a working draft and published under the MIT License.", size=9, color=MUTED)
    ws.print_area = f"A1:{get_column_letter(cols)}{row}"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True


def sheet_scope(wb, data):
    ws = wb.create_sheet("Scope")
    ws.sheet_properties.tabColor = hex6(build.LAYERS[2]["color"]["light"])
    ws.sheet_view.showGridLines = False
    title_rows(ws, "Scope", "Agree on this before you start. It frames every cell of the map.", 3)
    ws.column_dimensions["A"].width = 30
    ws.column_dimensions["B"].width = 60
    ws.column_dimensions["C"].width = 60
    fields = [
        ("Workshop", "Name or topic of the session.", 1, None),
        ("Date", "", 1, "date"),
        ("Facilitator", "", 1, None),
        ("Participants", "Roles matter more than names: security, administration, development, incident response, "
                         "and the people who decide what gets done.", 3, None),
        ("Scope", "One system, application or environment, not the whole organization.", 3, None),
        ("Starting access", "Whose view do we take? With network access, look at outbound connections as well.", 1, "start"),
        ("Required business capability", "What does this system have to do, and for whom? Everything else is a "
                                         "candidate for reduction.", 3, None),
        ("Scenario (optional)", "For example ransomware or data theft. It helps to filter the interactive map.", 1, "scenario"),
        ("Notes", "", 3, None),
    ]
    dv_start = DataValidation(type="list", formula1="=Lists!$D$2:$D$6", allow_blank=True)
    dv_scen = DataValidation(type="list", formula1=f"=Lists!$E$2:$E${1 + len(data['scenarios'])}", allow_blank=True)
    dv_date = DataValidation(type="date", operator="greaterThan", formula1="DATE(2020,1,1)", allow_blank=True)
    for dv in (dv_start, dv_scen, dv_date):
        ws.add_data_validation(dv)
    for i, (label, hint, lines, kind) in enumerate(fields):
        r = 4 + i
        a = ws.cell(row=r, column=1, value=label)
        a.font = font(10, bold=True)
        a.alignment = WRAP_TOP
        b = ws.cell(row=r, column=2)
        b.fill = fill(INPUT)
        b.border = BOX
        b.font = font(10)
        b.alignment = WRAP_TOP
        c = ws.cell(row=r, column=3, value=hint)
        c.font = font(9, color=MUTED)
        c.alignment = WRAP_TOP
        ws.row_dimensions[r].height = max(lines * 15 + 6, lines_needed(hint, 66) * 12 + 6)
        if kind == "date":
            b.number_format = "yyyy-mm-dd"
            dv_date.add(b.coordinate)
        elif kind == "start":
            dv_start.add(b.coordinate)
        elif kind == "scenario":
            dv_scen.add(b.coordinate)
    landscape(ws)


def sheet_map(wb, data):
    """One block of rows per layer: one measure per row in each strategy column, then a row with the task count."""
    ws = wb.create_sheet("Map")
    ws.sheet_properties.tabColor = hex6(build.LAYERS[4]["color"]["light"])
    ws.sheet_view.showGridLines = False
    span = 1 + len(build.STRATEGIES)
    title_rows(ws, "LASR map",
               "★ high-leverage pick · ○ measure · – idea from the reference matrix. The last row of each layer counts "
               "the tasks you've written down for that cell on the Tasks sheet.", span - 2)
    rng = (f"Tasks!$C${FIRST_TASK}:$C${LAST_TASK}", f"Tasks!$D${FIRST_TASK}:$D${LAST_TASK}",
           f"Tasks!$G${FIRST_TASK}:$G${LAST_TASK}", f"Tasks!$B${FIRST_TASK}:$B${LAST_TASK}")
    total = ws.cell(row=2, column=span - 1,
                    value=f'="Tasks so far: "&COUNTA({rng[3]})&" · "&COUNTIF({rng[2]},"{OUR_PICK}")&" ★ here"')
    total.font = font(10, bold=True)
    total.alignment = Alignment(horizontal="right", vertical="top")
    ws.merge_cells(start_row=2, start_column=span - 1, end_row=2, end_column=span)

    col_width = 34
    ws.column_dimensions["A"].width = 30
    corner = ws.cell(row=4, column=1, value="Layer")
    corner.font = font(9, bold=True, color=MUTED)
    corner.alignment = Alignment(vertical="bottom")
    for col, s in enumerate(build.STRATEGIES, start=2):
        ws.column_dimensions[get_column_letter(col)].width = col_width
        name = ws.cell(row=4, column=col, value=s["name"])
        name.font = font(11, bold=True)
        prompt = ws.cell(row=5, column=col, value=s["prompt"])
        prompt.font = font(9, color=MUTED)
        for c in (name, prompt):
            c.fill = fill("EEF0F3")
            c.alignment = WRAP_TOP
        name.border = Border(left=GAP, right=GAP, top=GAP)
        prompt.border = Border(left=GAP, right=GAP, bottom=GAP)
    ws.row_dimensions[4].height = 18
    ws.row_dimensions[5].height = 28

    rank = lambda m: 0 if m.get("high_leverage") else (2 if m.get("idea") else 1)  # noqa: E731
    row = 6
    for layer in build.LAYERS:
        color = layer["color"]["light"]
        cells = {s["id"]: sorted((m for m in data["measures"]
                                  if m["layer"] == layer["id"] and m["strategy"] == s["id"]), key=rank)
                 for s in build.STRATEGIES}
        n_items = max(2, max(len(v) for v in cells.values()))
        first, count_row = row, row + n_items
        heights = [16] * n_items

        for r in range(first, count_row + 1):   # the layer column: name, question, then color only
            c = ws.cell(row=r, column=1)
            c.fill = fill(color)
            c.border = Border(left=GAP, right=GAP, top=GAP if r == first else None,
                              bottom=GAP if r == count_row else None)
        head = ws.cell(row=first, column=1, value=layer["name"])
        head.font = font(12, bold=True, color=on_color(color))
        head.alignment = WRAP_TOP
        question = ws.cell(row=first + 1, column=1, value=layer["question"])
        question.font = font(9, color=on_color(color))
        question.alignment = WRAP_TOP

        for col, s in enumerate(build.STRATEGIES, start=2):
            items = cells[s["id"]]
            for i in range(n_items):
                r = first + i
                c = ws.cell(row=r, column=col)
                c.fill = fill(tint(color, 0.12))
                c.alignment = WRAP_TOP
                c.border = Border(left=GAP, right=GAP, top=GAP if i == 0 else None)
                if i < len(items):
                    m = items[i]
                    if m.get("high_leverage"):
                        c.value = "★ " + m["title"]
                        c.font = font(10, bold=True)
                        c.fill = fill(tint(color, 0.30))
                    elif m.get("idea"):
                        c.value = "– " + m["title"]
                        c.font = font(10, italic=True, color=MUTED)
                    else:
                        c.value = "○ " + m["title"]
                        c.font = font(10)
                    heights[i] = max(heights[i], lines_needed(c.value, col_width * 1.08) * 13 + 4)

            crit = f'{rng[0]},"{layer["name"]}",{rng[1]},"{s["name"]}"'
            n = f"COUNTIFS({crit})"
            stars = f'COUNTIFS({crit},{rng[2]},"{OUR_PICK}")'
            count = ws.cell(row=count_row, column=col,
                            value=f'=IF({n}=0,"",{n}&IF({n}=1," task"," tasks")&IF({stars}>0," · "&{stars}&" ★ here",""))')
            count.font = font(9, color=MUTED)
            count.fill = fill(tint(color, 0.12))
            count.alignment = Alignment(vertical="center")
            count.border = Border(left=GAP, right=GAP, bottom=GAP)

        for i, h in enumerate(heights):
            ws.row_dimensions[first + i].height = h
        ws.row_dimensions[first + 1].height = max(heights[1], lines_needed(layer["question"], 32) * 12 + 4)
        ws.row_dimensions[count_row].height = 18
        ws.conditional_formatting.add(
            f"B{count_row}:{get_column_letter(span)}{count_row}",
            FormulaRule(formula=[f"LEN(B{count_row})>0"], font=Font(name=FONT, bold=True, color=TEXT),
                        fill=fill(tint(color, 0.45))))
        row = count_row + 1
    ws.freeze_panes = "B6"
    landscape(ws, "4:5")
    ws.page_setup.fitToHeight = 1   # the whole map on one page, like the poster


def sheet_tasks(wb, data, n_measures):
    ws = wb.create_sheet("Tasks")
    ws.sheet_properties.tabColor = hex6(build.LAYERS[7]["color"]["light"])
    labels = ["#", "Task", "Layer", "Strategy", "Based on LASR measure", "LASR ★", "Our priority", "Responsible",
              "Team", "Target date", "Status", "How we check it (before and after)", "Comment"]
    widths = [5, 42, 22, 15, 38, 8, 21, 20, 20, 13, 13, 40, 40]
    title_rows(ws, "Tasks", "One row per change the group decides on. Pick layer and strategy from the lists, and the "
                            "LASR measure it builds on if there is one. The Map sheet counts the tasks per cell.", 9)
    header_row(ws, 4, labels, widths)

    last_measure = 1 + n_measures
    star = (lambda r: f'=IF(E{r}="","",IFERROR(IF(INDEX(Measures!$D$2:$D${last_measure},'
                      f'MATCH(E{r},Measures!$C$2:$C${last_measure},0))="★","★",""),""))')
    example = ["e.g.", "SSH to Linux servers only through the jump host", "Network & Service", "Choke Points",
               "SSH only through a jump host", star(5), OUR_PICK, "A. Example", "Network team",
               datetime.date(2027, 1, 29), "Decided",
               "From the client network, count the hosts that answer on port 22: before and after.",
               "Example row: it shows the format and isn't counted. Replace or delete it."]
    for col, value in enumerate(example, start=1):
        c = ws.cell(row=5, column=col, value=value)
        c.font = font(10, italic=True, color=MUTED)
        c.fill = fill(EXAMPLE)
        c.border = BOX
        c.alignment = WRAP_TOP
    ws.cell(row=5, column=10).number_format = "yyyy-mm-dd"
    ws.cell(row=5, column=6).alignment = Alignment(horizontal="center", vertical="top")
    ws.row_dimensions[5].height = 42

    for r in range(FIRST_TASK, LAST_TASK + 1):
        for col in range(1, len(labels) + 1):
            c = ws.cell(row=r, column=col)
            c.border = BOX
            c.font = font(10)
            c.alignment = WRAP_TOP
            if col not in (1, 6):
                c.fill = fill(INPUT)
        ws.cell(row=r, column=1, value=f'=IF(B{r}="","",ROW()-{FIRST_TASK - 1})').font = font(9, color=MUTED)
        f = ws.cell(row=r, column=6, value=star(r))
        f.alignment = Alignment(horizontal="center", vertical="top")
        f.font = font(11, bold=True, color="B88300")
        ws.cell(row=r, column=10).number_format = "yyyy-mm-dd"

    lists = [
        (3, f"=Lists!$A$2:$A${1 + len(build.LAYERS)}", True),
        (4, f"=Lists!$B$2:$B${1 + len(build.STRATEGIES)}", True),
        (5, f"=Measures!$C$2:$C${last_measure}", False),
        (7, f"=Lists!$F$2:$F${1 + len(PRIORITY)}", True),
        (11, f"=Lists!$C$2:$C${1 + len(STATUS)}", True),
    ]
    for col, source, strict in lists:
        dv = DataValidation(type="list", formula1=source, allow_blank=True, showErrorMessage=strict)
        if strict:
            dv.error = "Please pick a value from the list."
        ws.add_data_validation(dv)
        letter = get_column_letter(col)
        dv.add(f"{letter}5:{letter}{LAST_TASK}")
    dv_date = DataValidation(type="date", operator="greaterThan", formula1="DATE(2020,1,1)", allow_blank=True,
                             showErrorMessage=True, error="Please enter a date, for example 2027-01-29.")
    ws.add_data_validation(dv_date)
    dv_date.add(f"J5:J{LAST_TASK}")

    for layer in build.LAYERS:   # the layer cell takes the layer's color
        color = layer["color"]["light"]
        ws.conditional_formatting.add(
            f"C5:C{LAST_TASK}",
            CellIsRule(operator="equal", formula=[f'"{layer["name"]}"'], fill=fill(color),
                       font=Font(name=FONT, bold=True, color=on_color(color))))
    ws.conditional_formatting.add(f"A{FIRST_TASK}:M{LAST_TASK}",
                                  FormulaRule(formula=[f'$K{FIRST_TASK}="Done"'], fill=fill("E3F4E8")))
    ws.conditional_formatting.add(f"A{FIRST_TASK}:M{LAST_TASK}",
                                  FormulaRule(formula=[f'$K{FIRST_TASK}="Dropped"'],
                                              font=Font(name=FONT, color="9CA3AF", strike=True)))
    ws.conditional_formatting.add(f"G{FIRST_TASK}:G{LAST_TASK}",
                                  CellIsRule(operator="equal", formula=[f'"{OUR_PICK}"'],
                                             font=Font(name=FONT, bold=True, color=TEXT)))
    ws.freeze_panes = "C5"
    ws.auto_filter.ref = f"A4:M{LAST_TASK}"
    landscape(ws, "4:4")


def sheet_measures(wb, data):
    ws = wb.create_sheet("Measures")
    ws.sheet_properties.tabColor = hex6(build.LAYERS[6]["color"]["light"])
    labels = ["Layer", "Strategy", "Measure", "LASR ★", "Criteria met", "Summary", "What it removes", "What remains",
              "Ways around it", "How to verify", "Usually done by", "Typical effort", "Time to effect", "Details"]
    widths = [20, 14, 40, 8, 26, 50, 44, 44, 44, 44, 22, 10, 10, 10]
    header_row(ws, 1, labels, widths)
    layers = {l["id"]: l for l in build.LAYERS}
    strategies = {s["id"]: s for s in build.STRATEGIES}
    crit = {c["id"]: c["name"] for c in data["criteria"]}
    layer_pos = {l["id"]: i for i, l in enumerate(build.LAYERS)}
    strategy_pos = {s["id"]: i for i, s in enumerate(build.STRATEGIES)}
    rows = sorted(data["measures"], key=lambda m: (
        layer_pos[m["layer"]], strategy_pos[m["strategy"]],
        0 if m.get("high_leverage") else (2 if m.get("idea") else 1), m["title"]))
    for r, m in enumerate(rows, start=2):
        layer = layers[m["layer"]]
        values = [
            layer["name"], strategies[m["strategy"]]["name"], m["title"], "★" if m.get("high_leverage") else "",
            "; ".join(crit[c] for c in m.get("leverage", [])),
            "Idea from the reference matrix. The layer page explains it." if m.get("idea") else m.get("summary", ""),
            m.get("removes", ""), m.get("remains", ""),
            "\n".join("• " + x for x in m.get("routes_around", [])),
            "\n".join("• " + x for x in m.get("verify", [])),
            m.get("owner", ""), (m.get("effort") or "").capitalize(), (m.get("time_to_effect") or "").capitalize(),
            "Open",
        ]
        for col, value in enumerate(values, start=1):
            c = ws.cell(row=r, column=col, value=value)
            c.font = font(9, italic=bool(m.get("idea")) and col == 3)
            c.alignment = WRAP_TOP
            c.border = BOX
        color = layer["color"]["light"]
        ws.cell(row=r, column=1).fill = fill(color)
        ws.cell(row=r, column=1).font = font(9, bold=True, color=on_color(color))
        ws.cell(row=r, column=3).font = font(9, bold=bool(m.get("high_leverage")), italic=bool(m.get("idea")))
        star = ws.cell(row=r, column=4)
        star.font = font(11, bold=True, color=hex6(color))
        star.alignment = Alignment(horizontal="center", vertical="top")
        link = ws.cell(row=r, column=14)
        link.hyperlink = f"{SITE_URL}#m={m['id']}"
        link.font = font(9, color="1B6FC2", underline="single")
        height = max(lines_needed(v, w * 1.3) for v, w in zip(values, widths) if isinstance(v, str)) * 11.5 + 4
        ws.row_dimensions[r].height = max(24, min(height, 220))
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = f"A1:N{1 + len(rows)}"
    landscape(ws, "1:1")
    return len(rows)


def sheet_lists(wb, data):
    ws = wb.create_sheet("Lists")
    columns = [
        ("Layers", [l["name"] for l in build.LAYERS]),
        ("Strategies", [s["name"] for s in build.STRATEGIES]),
        ("Status", STATUS),
        ("Starting access", [p["name"] for p in data["startingPoints"]]),
        ("Scenario", [s.capitalize() for s in data["scenarios"]]),
        ("Priority", PRIORITY),
    ]
    for col, (head, values) in enumerate(columns, start=1):
        ws.cell(row=1, column=col, value=head).font = font(10, bold=True)
        for r, v in enumerate(values, start=2):
            ws.cell(row=r, column=col, value=v).font = font(10)
        ws.column_dimensions[get_column_letter(col)].width = 30
    ws.sheet_state = "hidden"


def main():
    data, errors, _ = build_site.collect(preview=False)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    wb = Workbook()
    wb.properties.creator = "LASR"
    wb.properties.title = "LASR workshop template"
    wb.calculation.fullCalcOnLoad = True
    sheet_start(wb, data)
    sheet_scope(wb, data)
    sheet_map(wb, data)
    tasks_index = len(wb.sheetnames)
    n = sheet_measures(wb, data)
    sheet_tasks(wb, data, n)
    wb.move_sheet("Tasks", offset=tasks_index - wb.sheetnames.index("Tasks"))
    sheet_lists(wb, data)
    OUT.parent.mkdir(exist_ok=True)
    wb.save(OUT)
    print(f"wrote {OUT.relative_to(ROOT)}: {n} measures and ideas, {LAST_TASK - FIRST_TASK + 1} task rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())

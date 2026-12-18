from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from build import VOCAB, PHRASES, GRAMMAR, UNITS

F = "Arial"
HEAD = PatternFill("solid", fgColor="2340C9")
FLAG = PatternFill("solid", fgColor="FFF3B0")
thin = Side(style="thin", color="D5DBF3")
wb = Workbook()

# ---- How to edit ----
ws = wb.active; ws.title = "How to edit"
rows = [
 ("Self-Study Space: content sheet", None),
 ("This sheet is the website's content. When it's connected, the site reads these tabs, so editing a row here changes what students see.", None),
 ("", None),
 ("Rules", "h"),
 ("• Keep the tab names and the header row exactly as they are. The website looks for them.", None),
 ("• One row = one flashcard (Vocabulary, Phrases) or one grammar section (Grammar). Add new rows at the bottom of a tab.", None),
 ("• ID: any unique code. Keep the pattern: V2-41, P3-12, G5-10 (letter + unit + number). Never reuse an old ID, because students' progress is saved by ID.", None),
 ("• Unit: a number (2, 3, 4, 5…). If a word family is taught in more than one unit, list them all, e.g. 4, 5. The card then shows in each of those units, and only once when a student picks both. To add a new unit, also add it to the Units tab.", None),
 ("• Level: Standard or Advanced. Advanced rows only show when a student turns on the Advanced filter.", None),
 ("• Line breaks inside a cell (Ctrl+Enter in Google Sheets) become separate lines on the card.", None),
 ("• Review note: for you only. The website ignores it. Yellow rows are ones Claude changed or drafted: check them, then clear the note.", None),
 ("", None),
 ("Vocabulary tab", "h"),
 ("Word family: one form per line, written as  word (pos) /IPA/ - meaning   (a dash with a space on each side before the meaning). IPA and meaning are optional.", None),
 ("Notes: collocations and usage, one per line, same format.", None),
 ("", None),
 ("Phrases tab", "h"),
 ("Phrase: one line per phrase. If Meaning has the same number of lines, each meaning is shown under its phrase; otherwise the meaning is shown once for the whole card.", None),
 ("Example: optional, one sentence per line.", None),
 ("", None),
 ("Grammar tab: formatting inside Content", "h"),
 ("- text   → bullet point", None),
 ("* text   → short item in a compact list (good for verb lists)", None),
 ("E.g.: text   → example (indented, italic).   → text  → result of an example", None),
 ("`formula`   → highlighted formula, e.g. `S + will + V0`", None),
 ("**text**   → bold. A line that is only **text** becomes a small heading.", None),
 ("> text   → yellow note box", None),
 ("| a | b | c |   → table row (the first row is the header). Put each row on its own line.", None),
 ("Rows with the same Unit and Topic are shown together as one topic, in the order they appear.", None),
]
for i, (t, kind) in enumerate(rows, 1):
    c = ws.cell(row=i, column=1, value=t)
    c.font = Font(name=F, size=16 if i == 1 else 11, bold=(i == 1 or kind == "h"), color="2340C9" if kind == "h" else "141A33")
    c.alignment = Alignment(wrap_text=True, vertical="top")
ws.column_dimensions["A"].width = 120

def sheet(title, headers, widths, data, level_col, unit_col):
    s = wb.create_sheet(title)
    s.append(headers)
    for j, w in enumerate(widths, 1):
        s.column_dimensions[s.cell(row=1, column=j).column_letter].width = w
        h = s.cell(row=1, column=j)
        h.font = Font(name=F, bold=True, color="FFFFFF"); h.fill = HEAD
        h.alignment = Alignment(vertical="center", wrap_text=True)
    for r in data:
        s.append(r)
        row = s.max_row
        flagged = bool(r[-1])
        for j in range(1, len(headers) + 1):
            c = s.cell(row=row, column=j)
            c.font = Font(name=F, size=10, color="9A3412" if (j == len(headers)) else "141A33")
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = Border(bottom=thin)
            if flagged: c.fill = FLAG
    s.freeze_panes = "C2"
    s.auto_filter.ref = s.dimensions
    n = s.max_row + 500
    dv = DataValidation(type="list", formula1='"Standard,Advanced"', allow_blank=True)
    dv.add(f"{level_col}2:{level_col}{n}"); s.add_data_validation(dv)
    for row in s.iter_rows(min_row=2, min_col=2, max_col=2):
        for c in row: c.number_format = "@"   # keep "4, 5" as text
    return s

sheet("Vocabulary", ["ID", "Unit", "Word", "Part of speech", "IPA", "Meaning", "Word family", "Notes", "Level", "Review note"],
      [8, 6, 22, 10, 24, 32, 60, 40, 11, 40],
      [[r["id"], ", ".join(map(str, r["units"])), r["word"], r["pos"], r["ipa"], r["meaning"], r["family"], r["notes"], r["level"], r["review"]] for r in VOCAB], "I", "B")
sheet("Phrases", ["ID", "Unit", "Phrase", "Meaning", "Example", "Level", "Review note"],
      [8, 6, 46, 46, 50, 11, 40],
      [[r["id"], str(r["unit"]), r["phrase"], r["meaning"], r["example"], r["level"], r["review"]] for r in PHRASES if not r["hidden"]], "F", "B")
sheet("Grammar", ["ID", "Unit", "Topic", "Section", "Content", "Level", "Review note"],
      [8, 6, 28, 28, 90, 11, 50],
      [[r["id"], str(r["unit"]), r["topic"], r["heading"], r["content"], r["level"], r["review"]] for r in GRAMMAR], "F", "B")
u = wb.create_sheet("Units"); u.append(["Unit", "Title"])
for x in UNITS: u.append([x["n"], x["title"]])
for c in u[1]: c.font = Font(name=F, bold=True, color="FFFFFF"); c.fill = HEAD
for row in u.iter_rows(min_row=2):
    for c in row: c.font = Font(name=F)
u.column_dimensions["B"].width = 34

out = "/home/claude/sss/Self-Study Space - Content.xlsx"
wb.save(out)
flag = {k: sum(1 for r in v if r["review"]) for k, v in (("vocab", VOCAB), ("phrases", PHRASES), ("grammar", GRAMMAR))}
drafts = sum(1 for r in PHRASES if "drafted" in r["review"].lower()) + sum(1 for r in VOCAB if "drafted" in r["review"].lower())
print(out, flag, "rows with drafted meanings:", drafts)


# ---------------- Private teacher workbook: class list + progress ----------------
tw = Workbook()
h = tw.active; h.title = "How to use"
notes = [
 ("Self-Study Space: class list and progress (PRIVATE)", "t"),
 ("Keep this file private. Do not publish it or share it with students: it holds their emails.", "w"),
 ("", None),
 ("Students tab", "h"),
 ("• One row per student. Only emails listed here can enter the website.", None),
 ("• Email: exactly what the student will type (capital letters don't matter).", None),
 ("• Class: for your own sorting. Students don't type it.", None),
 ("• Active: Yes = can enter. No = blocked (their past progress is kept). Use this instead of deleting a row.", None),
 ("• The first row is an example: replace it with a real student.", None),
 ("", None),
 ("Progress tab", "h"),
 ("• Filled in automatically by the website once it's connected. Don't type in it.", None),
]
for i, (t, k) in enumerate(notes, 1):
    c = h.cell(row=i, column=1, value=t)
    c.font = Font(name=F, size=16 if k == "t" else 11, bold=k in ("t", "h", "w"), color={"h": "2340C9", "w": "B4421D"}.get(k, "141A33"))
    c.alignment = Alignment(wrap_text=True, vertical="top")
h.column_dimensions["A"].width = 110

st = tw.create_sheet("Students")
st.append(["Name", "Email", "Class", "Active", "Note"])
st.append(["Nguyễn Minh Anh", "minhanh.example@gmail.com", "10A1", "Yes", "Example row: replace with a real student"])
for j, w in enumerate([28, 36, 10, 10, 40], 1):
    st.column_dimensions[st.cell(row=1, column=j).column_letter].width = w
    c = st.cell(row=1, column=j); c.font = Font(name=F, bold=True, color="FFFFFF"); c.fill = HEAD
for c in st[2]: c.font = Font(name=F, italic=True, color="4A5482"); c.fill = FLAG
dv = DataValidation(type="list", formula1='"Yes,No"', allow_blank=True); dv.add("D2:D600"); st.add_data_validation(dv)
st.freeze_panes = "A2"

pr = tw.create_sheet("Progress")
pr.append(["Time", "Email", "Name", "Class", "Mode", "Units", "Activity", "Result", "Details"])
for j, w in enumerate([18, 30, 24, 8, 10, 10, 26, 14, 50], 1):
    pr.column_dimensions[pr.cell(row=1, column=j).column_letter].width = w
    c = pr.cell(row=1, column=j); c.font = Font(name=F, bold=True, color="FFFFFF"); c.fill = HEAD
pr.freeze_panes = "A2"
tw.save("/home/claude/sss/Self-Study Space - Teacher.xlsx")
print("teacher workbook saved")

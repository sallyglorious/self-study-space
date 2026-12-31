# Self-Study Space

Self-practice website for Global Success 10 (Units 2–6):

- **Review mode**: vocabulary and phrase flashcards and grammar notes (Units 2–6).
- **Practice mode**: question types I–XI for Units 2–5, with tips in Vietnamese ("Cách làm bài") and an explanation for every answer. Reading comprehension (IX, X) shows tips only; its passages are kept for Exam mode (`source/practice/exam_reserve.json`). Two reference pages open from the tips: *How to form a word* and *Phrasal verbs & idioms*.
- Game and Exam modes are coming.

How it is built:

- **The website** is `index.html`, published with GitHub Pages.
- **Sign-in and progress** use the Apps Script in `apps-script/Code.gs`, which runs inside the teacher's private Google Sheet (Students, Progress and Saved tabs). Student emails are never stored in this repository.
- **Content source** is in `source/`. `build.py` turns the `content_*.py` files, the diagrams in `source/diagrams/`, the practice files in `source/practice/` and `template.html` into the page. `config.json` holds the Apps Script web-app URL.

Practice questions:

- Question types and tips: `practice/sections.py`. Reference pages: `practice/refs.py`.
- Units 2–4 and the Unit 5 extras are written in `practice/banks/*.txt` (format explained at the top of `practice/bankdsl.py`). Unit 5's first bank is `practice/practice_u5_base.json`.
- `python3 practice/merge_banks.py` (run inside `practice/`) checks every question, removes duplicates across units, gives each question its ID and writes `practice_u2.json` … `practice_u5.json`. Then run `python3 build.py`.
- Question IDs are how student progress is saved, so new questions go at the **end** of a bank file and existing ones are not deleted or reordered.

Colours: #104874 for content, #cf373d for notes and important points, #f8d339 for headings.

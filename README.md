# Self-Study Space

Self-practice website for Global Success 10 (Units 2–5):

- **Review mode**: vocabulary and phrase flashcards and grammar notes (Units 2–5).
- **Practice mode**: question types I–XI with tips in Vietnamese ("Cách làm bài") and an explanation for every answer (Unit 5 so far). Two reference pages open from the tips: *How to form a word* and *Phrasal verbs & idioms*.
- Game and Exam modes are coming.

How it is built:

- **The website** is `index.html`, published with GitHub Pages.
- **Sign-in and progress** use the Apps Script in `apps-script/Code.gs`, which runs inside the teacher's private Google Sheet (Students, Progress and Saved tabs). Student emails are never stored in this repository.
- **Content source** is in `source/`. `build.py` turns the `content_*.py` files, the practice files in `source/practice/` (question types and tips in `sections.py`, reference pages in `refs.py`, questions in `practice_u5.json`) and `template.html` into the page. `config.json` holds the Apps Script web-app URL.

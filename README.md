# Self-Study Space

Self-practice website for Global Success 10 (Units 2–5): Review mode with vocabulary and phrase flashcards and grammar notes. Practice, Game and Exam modes are coming.

- **The website** is `index.html`, published with GitHub Pages.
- **Sign-in and progress** use the Apps Script in `apps-script/Code.gs`, which runs inside the teacher's private Google Sheet (Students, Progress and Saved tabs). Student emails are never stored in this repository.
- **Content source** is in `source/`. `build.py` turns the `content_*.py` files and `template.html` into the page. `config.json` holds the Apps Script web-app URL.

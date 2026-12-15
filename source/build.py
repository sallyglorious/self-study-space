"""Build content.json and index.html (content embedded) from the content_*.py files."""
import json, collections
from content_vocab import VOCAB
from content_phrases import PHRASES
from content_grammar import GRAMMAR

UNITS = [
    dict(n=2, title="Humans and the Environment"),
    dict(n=3, title="Music"),
    dict(n=4, title="For a Better Community"),
    dict(n=5, title="Inventions"),
]

def assign_ids(rows, prefix):
    count = collections.Counter()
    for r in rows:
        count[r["unit"]] += 1
        r["id"] = f"{prefix}{r['unit']}-{count[r['unit']]:02d}"
    return rows

assign_ids(VOCAB, "V")
assign_ids(PHRASES, "P")
assign_ids(GRAMMAR, "G")

def public(rows, keys):
    return [{k: r[k] for k in keys} for r in rows]

content = dict(
    units=UNITS,
    vocab=public(VOCAB, ["id", "unit", "units", "word", "pos", "ipa", "meaning", "family", "notes", "level"]),
    phrases=public(PHRASES, ["id", "unit", "units", "phrase", "meaning", "example", "level"]),
    grammar=public(GRAMMAR, ["id", "unit", "units", "topic", "heading", "content", "level"]),
)

if __name__ == "__main__":
    with open("content.json", "w", encoding="utf-8") as f:
        json.dump(content, f, ensure_ascii=False, indent=1)
    blob = json.dumps(content, ensure_ascii=False).replace("</", "<\\/")
    tpl = open("template.html", encoding="utf-8").read()
    for k in ("/*CONTENT*/", "/*ENDPOINT*/", "/*SAMPLES*/"): assert k in tpl, k
    cfg = json.load(open("config.json", encoding="utf-8"))
    def render(endpoint, samples):
        return (tpl.replace("/*CONTENT*/", blob).replace("/*ENDPOINT*/", endpoint)
                   .replace("/*SAMPLES*/", json.dumps(samples)))
    # Preview (Claude artifact): sample emails, no endpoint
    open("index.html", "w", encoding="utf-8").write(render("", cfg["preview_emails"]))
    # Live site (GitHub Pages): real endpoint, no sample emails
    open("live.html", "w", encoding="utf-8").write(render(cfg["endpoint"], []))
    for k in ("vocab", "phrases", "grammar"):
        by = collections.Counter(u for r in content[k] for u in r["units"])
        print(k, len(content[k]), dict(sorted(by.items())))

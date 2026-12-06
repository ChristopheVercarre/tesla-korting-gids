"""Publish the static site and derive its machine-readable answers from the visible guide."""

import json
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "site"
OUTPUT = ROOT / "dist"


class GuideText(HTMLParser):
    """Collect headings, paragraphs, steps and FAQ entries, retaining inline text."""

    def __init__(self, path):
        super().__init__()
        self.blocks = []
        self.tag = None
        self.parts = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag in {"h1", "h2", "h3", "p", "li", "dt", "dd"}:
            self.tag = tag
            self.parts = []

    def handle_data(self, data):
        if self.tag:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "span" and self.tag == "h1":
            self.parts.append(" ")
        if tag == self.tag:
            self.blocks.append((tag, " ".join("".join(self.parts).split())))
            self.tag = None

    def markdown(self):
        prefixes = {"h1": "# ", "h2": "## ", "h3": "### ", "dt": "### ", "li": "- "}
        return "\n\n".join(prefixes.get(tag, "") + value for tag, value in self.blocks)


def build():
    home = GuideText(SOURCE / "index.html")
    about = GuideText(SOURCE / "about/index.html")
    entries = [(tag, value) for tag, value in home.blocks if tag in {"dt", "dd"}]
    if not entries or [tag for tag, _ in entries] != ["dt", "dd"] * (len(entries) // 2):
        raise ValueError("Each FAQ question must have one visible answer.")
    faqs = [
        {"question": question, "answer": answer}
        for (_, question), (_, answer) in zip(entries[::2], entries[1::2])
    ]

    html = (SOURCE / "index.html").read_text(encoding="utf-8")
    schema = re.search(r'<script type="application/ld\+json" id="guide-schema">(.*?)</script>', html, re.S)
    if not schema:
        raise ValueError("The homepage must include the guide-schema script.")
    data = json.loads(schema[1])
    graph = {node["@type"]: node for node in data["@graph"]}
    page = graph["WebPage"]
    page["@type"] = ["WebPage", "FAQPage"]
    page["mainEntity"] = [
        {"@type": "Question", "name": item["question"],
         "acceptedAnswer": {"@type": "Answer", "text": item["answer"]}}
        for item in faqs
    ]
    linked_data = json.dumps(data, ensure_ascii=False, indent=2).replace("<", r"\u003c")
    html = html[:schema.start(1)] + "\n" + linked_data + "\n    " + html[schema.end(1):]

    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    shutil.copytree(SOURCE, OUTPUT, ignore=shutil.ignore_patterns(".hallmark"))
    (OUTPUT / "index.html").write_text(html, encoding="utf-8")
    ai = OUTPUT / "ai"
    ai.mkdir()
    summary = {k: graph["WebSite"][k] for k in ("name", "url", "description", "inLanguage")}
    summary.update(publisher=graph["Person"]["name"], updated=page["dateModified"], sources=page["citation"])
    for filename, doc in [("summary.json", summary), ("faq.json", {"faqs": faqs})]:
        (ai / filename).write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sources = "\n".join("- " + url for url in page["citation"])
    full = f"{home.markdown()}\n\n{about.markdown()}\n\n## Bronnen\n\n{sources}\n"
    (OUTPUT / "llms-full.txt").write_text(full, encoding="utf-8")


if __name__ == "__main__":
    build()

"""Render the full CV and the resume PDFs from _data/cv.yaml and _bibliography/papers.bib.

The resume is industry focused: it uses the headline, summary, social networks,
design overrides, and resume-only sections from the top-level `resume` block, then shows
RESUME_SECTIONS in that order, keeping only entries tagged `resume`. In those, any
`resume_` field replaces the field of the same name, and highlights are dropped
unless the entry has `resume_highlights`. Papers go in the order of their
`resume = {N}` field in papers.bib.

Usage: python scripts/render_cv.py OUTPUT_DIR [extra rendercv args]
"""

import subprocess
import sys
from pathlib import Path

import bibtexparser
from bibtexparser.middlewares import (
    LatexDecodingMiddleware,
    MonthIntMiddleware,
    SeparateCoAuthors,
    SplitNameParts,
)
from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parent.parent
ME = "Sina\u00a0Abdipoor"
RESUME_SECTIONS = [
    "Highlights",
    "Experience",
    "Education",
    "Skills",
    "Projects",
    "Publications",
    "Awards",
    "Talks",
    "Certificates",
]


def publication(entry):
    fields = {key: field.value for key, field in entry.fields_dict.items()}
    # Non-breaking spaces keep each name on one line.
    authors = ["\u00a0".join(a.first + a.last).replace(" ", "\u00a0") for a in fields["author"]]
    item = {
        "title": fields["title"],
        "authors": [f"**{a}**" if a == ME else a for a in authors],
        "journal": fields.get("journal") or fields["booktitle"],
        "date": f"{fields['year']}-{fields['month']:02d}" if "month" in fields else int(fields["year"]),
        "type": entry.entry_type,
    }
    # RenderCV shows one link per entry, so prefer the DOI.
    if "doi" in fields:
        item["doi"] = fields["doi"]
    elif "pdf" in fields:
        item["url"] = fields["pdf"]
    if "note" in fields:
        item["summary"] = fields["note"]
    if "resume" in fields:
        item["tags"] = "resume"
        item["resume_rank"] = int(fields["resume"])
    return item


def publications():
    library = bibtexparser.parse_file(
        ROOT / "_bibliography" / "papers.bib",
        append_middleware=[
            LatexDecodingMiddleware(),
            MonthIntMiddleware(True),
            SeparateCoAuthors(),
            SplitNameParts(),
        ],
    )
    items = [publication(entry) for entry in library.entries]
    return sorted(items, key=lambda item: str(item["date"]), reverse=True)


def grant(entry):
    """Writes a grant's fields as the CV shows them: "Scheme, Role" and "Project. Funder, amount. Lead."
    The website shows the same fields as a card."""
    entry = dict(entry)
    if "role" in entry:
        entry["name"] += ", " + entry.pop("role")
    funder = ", ".join(entry.pop(k) for k in ("funder", "amount") if k in entry)
    parts = [entry.pop("project", None), funder, entry.pop("lead", None), entry.get("summary")]
    entry["summary"] = ". ".join(p for p in parts if p).removesuffix(".") + "."
    return entry


def cv_entry(entry):
    if not isinstance(entry, dict):
        return entry
    return {key: value for key, value in entry.items() if not key.startswith("resume_") and key != "type"}


def resume_entry(entry):
    entry = {key: value for key, value in entry.items() if key not in ("highlights", "resume_rank", "type")}
    for key in [k for k in entry if k.startswith("resume_")]:
        entry[key.removeprefix("resume_")] = entry.pop(key)
    return entry


def resume_sections(sections, resume):
    # The CV splits experience into three sections. The resume merges them.
    sections = dict(sections)
    sections["Experience"] = sorted(
        sections["Academic Positions"] + sections["Professional Experience"] + sections["Service and Leadership"],
        key=lambda e: str(e["start_date"]),
        reverse=True,
    )
    sections["Publications"] = sorted(sections["Publications"], key=lambda e: e.get("resume_rank", 0))
    kept = {"Summary": [resume["summary"]]}
    for name in RESUME_SECTIONS:
        if name in resume["sections"]:
            kept[name] = resume["sections"][name]
            continue
        kept["Selected Publications" if name == "Publications" else name] = [
            resume_entry(e)
            for e in sections[name]
            if isinstance(e, dict) and "resume" in e.get("tags", "")
        ]
    return kept


def render(data, path, extra_args):
    with path.open("w") as f:
        YAML().dump(data, f)
    subprocess.run(
        ["rendercv", "render", str(path), "--pdf-path", str(path.with_suffix(".pdf")),
         "--typst-path", str(path.with_suffix(".typ")), "-nomd", "-nohtml", "-nopng", *extra_args],
        check=True,
    )


def main():
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    extra_args = sys.argv[2:]

    cv = YAML().load(ROOT / "_data" / "cv.yaml")
    resume = cv.pop("resume")
    sections = cv["cv"]["sections"]
    sections["Publications"] = publications()
    cv["cv"]["sections"] = {}
    for name, entries in sections.items():
        if name == "Publications":
            # The CV lists journal articles and conference papers separately.
            cv["cv"]["sections"]["Journal Articles"] = [cv_entry(e) for e in entries if e["type"] == "article"]
            cv["cv"]["sections"]["Conference Papers"] = [cv_entry(e) for e in entries if e["type"] != "article"]
        elif name == "Research Grants":
            cv["cv"]["sections"][name] = [cv_entry(grant(e)) for e in entries]
        else:
            cv["cv"]["sections"][name] = [cv_entry(e) for e in entries]
    render(cv, out / "cv.yaml", extra_args)

    cv["cv"]["headline"] = resume["headline"]
    cv["cv"]["social_networks"] = [s for s in cv["cv"]["social_networks"] if s["network"] in resume["networks"]]
    cv["cv"]["sections"] = resume_sections(sections, resume)
    for key, overrides in resume["design"].items():
        cv["design"][key].update(overrides)
    cv["settings"] = {"pdf_title": "NAME - Resume"}
    render(cv, out / "resume.yaml", extra_args)


if __name__ == "__main__":
    main()

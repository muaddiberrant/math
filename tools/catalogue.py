"""Build the public catalogue and manuscript pages from catalogue.json."""
import json
import re
from pathlib import Path

data = json.loads(Path("catalogue.json").read_text())
papers = data["papers"]
families = data["families"]
root = "https://github.com/muaddiberrant/math/blob/"
lean_record = Path("lean/README.md").read_text()
statuses = {row.split(".lean")[0][3:]: row.split("|")[-2].strip()
            for row in lean_record.splitlines() if row.startswith("| [") and ".lean]" in row}


def save(path, sections):
    Path(path).write_text("\n\n".join(filter(None, sections)) + "\n")


def folder(pid):
    return "preprints/" + papers[pid]["directory"] + "/"


def evidence(p, prefix):
    items = []
    if p["lean"]:
        groups = {}
        for name in p["lean"]:
            groups.setdefault(statuses[name], []).append(
                f"[{name}]({prefix}lean/STATEMENTS.md#{name.lower()})")
        scope = "Earlier inputs only" if p["report"] else "Selected statements"
        items.append(f"**Lean** · {scope} · [Reproduction]({prefix}lean/README.md)")
        for status, links in groups.items():
            items.append(status + " · " + ", ".join(links))
    else:
        items.append("No associated Lean proof.")
    if p["checks"]:
        links = [f"[{f}]({prefix}checks/{f})" for f in p["checks"]]
        items.append(f"[Finite checks and commands]({prefix}checks/README.md) · " + ", ".join(links))
    elif p["report"]:
        items.append("Full certificate unavailable.")
    return "\n".join("- " + item for item in items)


contents = ["# Research catalogue",
            "[Archive](README.md) · [Title index](preprints/README.md) · [Prints](prints/README.md) · [Revision history](HISTORY.md) · [Path index](MIGRATION.md)",
            "Titles open the published PDF. Each permanent identifier links to a record with build instructions and edition history. Dates refer to first publication here and revisions stated in the source.",
            "Lean labels describe the [recorded checks](lean/README.md) for individual statements. Finite calculations cover only the indicated cases. The Agoh–Giuga conjecture remains open."]
index = ["# Manuscripts", "[Full catalogue with abstracts](../CONTENTS.md) · [Earlier filenames](../MIGRATION.md)"]
snapshot = "a347a402064950cbcd173db1357399e6ba37aea8"
migration = ["# Path migration", "Each former path opens its archived file at the [last release with loose files](https://github.com/muaddiberrant/math/tree/a347a402064950cbcd173db1357399e6ba37aea8). Replace old bookmarks on main with the canonical links below. Earlier source formats and figures accompany their manuscripts under `archive/`.",
             "| Work | Original path | Canonical path |\n|---|---|---|"]
back = {"lean": [], "checks": []}
toc = []
seen = set()
for family, intro in families.items():
    entries = [i for i in papers if papers[i]["family"] == family]
    toc.append(f"- [{family}](#{family.lower().replace(' ', '-')}) ({len(entries)})")
    contents.extend(["## " + family, intro])
    alias = {"Logarithmic connections": "p-adic-differential-equations",
             "Cyclotomic rings and Frobenius": "congruences-and-prime-products",
             "Lattices and cyclic symmetry": "lattices-and-symmetries",
             "Prime factors and divisibility": "prime-factors-and-counting"}.get(family)
    if alias:
        index.append(f'<a name="{alias}"></a>')
    index.append("## " + family)
    for pid in entries:
        p = papers[pid]
        path = folder(pid)
        assert re.fullmatch(r"M\d{4,}", pid) and path not in seen
        seen.add(path)
        assert path.endswith(p["published"] + "/")
        title = p["title"]
        old = p.get("legacy")
        tex = Path(path + "build/main.tex").read_text()
        full = re.search(r"^\\title(?:\[.*?\])?\{(.+)\}", tex, re.M)[1]
        assert " ".join(full.replace("\\\\", " ").replace("--", "–").split()) == title
        assert "\\date{" + p["edition"] + "}" in tex
        kind = "Computational report" if p["report"] else "Preprint"
        edition = kind + " · " + p["edition"]
        record = path + "README.md"
        index.append(f"[{pid}](../{record}) · [{title}](../{path}paper.pdf)")
        related = " · ".join(f"[{i}](#{i.lower()})" for i in p["related"])
        contents.extend([f"### {pid}", f"**[{title}]({path}paper.pdf)**",
                         edition, p["abstract"] + " " + p["result"], p["note"],
                         f"[{pid} record and build]({record}) · [LaTeX]({path}build/main.tex)" + (f" · Related {related}" if related else ""),
                         f"**Print** · [Self-contained edition]({p['print']}README.md)" if p.get("print") else "",
                         evidence(p, "")])
        for key in back:
            if p[key]:
                back[key].append(f"- [{pid} · {title}](../{record}) — " + ", ".join(p[key]))
        editions = []
        if old:
            files = [("pdf", "paper.pdf"), ("tex", "build/main.tex")]
            for ext in ("typ", "md"):
                target = "archive/source." + ext
                if Path(path + target).exists():
                    files.append((ext, target))
                    editions.append(f"[Earlier .{ext} source]({target})")
            if Path(path + "archive/cover.svg").exists():
                files.append(("svg", "archive/cover.svg"))
                editions.append("[Earlier figure](archive/cover.svg)")
            for ext, target in files:
                basename = "cover" if ext == "svg" else old
                src = f"preprints/{basename}.{ext}"
                dest = path + target
                assert Path(dest).is_file(), dest
                migration.append(f"| [{pid}]({record}) | [{src}]({root}{snapshot}/{src}) | [{dest}]({dest}) |")
            editions.extend(f"[{sha[:8]}]({root}{sha}/preprints/{old}.pdf)" for sha in p["history"])
        editions.extend(f"[{sha[:8]}]({root}{sha}/{path}paper.pdf)" for sha in p.get("versions", []))
        companions = "\n".join(f"- [{i} · {papers[i]['title']}](../../{folder(i)}README.md)"
                               for i in p["related"])
        save(record, [f"# [{title}](paper.pdf)",
                      f"[{pid}](../../CONTENTS.md#{pid.lower()}) · {edition}",
                      f"**{family}** · {intro}", "## Abstract", p["abstract"],
                      p["result"], p["note"],
                      f"A self-contained edition is available as a [print](../../{p['print']}README.md)." if p.get("print") else "",
                      "## Verification", evidence(p, "../../"),
                      "## Related work" if companions else "", companions,
                      "## Manuscript files",
                      "[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)",
                      "The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory" + (" (TikZ required)" if "tikz" in tex else ""),
                      "```sh\ncd build\nlatexmk -pdf -halt-on-error main.tex\n```",
                      "## Archived files" if editions else "",
                      "PDF snapshots include presentation changes. Only revisions stated above count as manuscript revisions." if editions else "",
                      " · ".join(editions)])
for item in Path("preprints").iterdir():
    if item.name != "README.md":
        assert item.is_dir() and str(item) + "/" in seen, item
assert len(seen) == len(papers)
contents.insert(4, "\n".join(toc))
save("CONTENTS.md", contents)
index.extend(["## Building the preprints",
              "From a manuscript directory run `cd build && latexmk -pdf -halt-on-error main.tex` with TeX Live. Each identifier links to detailed instructions."])
save("preprints/README.md", index)
save("MIGRATION.md", migration[:2] + ["\n".join(migration[2:])])
for key, rows in back.items():
    name = key + "/README.md"
    original = Path(name).read_text().split("\n## Manuscript records")[0].rstrip()
    save(name, [original, "## Manuscript records", "\n".join(rows)])

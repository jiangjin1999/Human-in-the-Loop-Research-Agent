#!/usr/bin/env python3
"""Render the explicit research path in 5-plan/README.md without scanning studies."""

import argparse
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

TEMPLATE = Path(__file__).resolve().parents[1] / "assets/project-template/5-plan/overview.html"
SLOT = '<script id="research-path" type="application/json">'
BLOCK = re.compile(r"^<!-- overview (en|zh-CN|ja) (\S+) -->\n(.*?)^<!-- /overview -->$", re.M | re.S)
NODE = re.compile(r"^### ([IPE][1-9]\d*) · (.+)$")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
TRIAL = re.compile(r"(Setting|Method|Main)(?: (S[1-9]\d*(?:/S[1-9]\d*)*))?")


ROUTES = re.compile(r"^<!-- routes (en|zh-CN|ja) (\S+) -->\n(.*?)^<!-- /routes -->$", re.M | re.S)
BRANCH = re.compile(r"[RM][1-9]\d*")


def read_routes(body, nodes, focus):
    """Keep method decomposition separate from the chronology of approvals and trials."""
    records = {node["id"] for node in nodes}
    branches = {}
    lines = [line.strip() for line in body.splitlines() if line.strip()]
    if not lines or len(lines) % 3:
        raise ValueError("Each route or step needs a heading, a summary and a discussion question")
    for i in range(0, len(lines), 3):
        heading, summary, question = lines[i:i + 3]
        if not heading.startswith("- ") or not question.startswith("> "):
            raise ValueError(f"Check route entry: {heading}")
        fields = heading[2:].split(" · ")
        if len(fields) < 5:
            raise ValueError(f"Expected ID, parent, title, status and references: {heading}")
        key, parent, *parts, status, refs = fields
        title = " · ".join(parts)
        if not BRANCH.fullmatch(key) or key in branches or not title.strip(" ·") or not status.strip():
            raise ValueError(f"Invalid or duplicate route or step: {key}")
        if key.startswith("R"):
            if parent not in records or not parent.startswith("I"):
                raise ValueError(f"{key}: a complete route starts at an idea")
        elif parent not in branches:
            raise ValueError(f"{key}: a step belongs to a preceding route or step")
        links = [ref.strip() for ref in refs.split(",")]
        if len(set(links)) != len(links) or any(
            ref not in records or not ref.startswith(("P", "E")) for ref in links
        ):
            raise ValueError(f"{key}: reference existing plans or attempts once each")
        branches[key] = dict(id=key, parent=parent, title=title, status=status,
                             refs=links, summary=summary, question=question[2:])
    if focus != "-" and focus not in branches:
        raise ValueError(f"Unknown route focus: {focus}")
    return list(branches.values())


def evidence(line, directory):
    """Validate paths without opening any linked document or reserved outcome."""
    links = LINK.findall(line)
    if not links or LINK.sub("", line).strip():
        raise ValueError(f"Expected local Markdown evidence links, got {line!r}")
    for _, url in links:
        target = urlsplit(url)
        path = unquote(target.path)
        if (target.scheme or target.netloc or not path or target.query or "\\" in url
                or Path(path).is_absolute() or any(ord(c) < 32 for c in url)):
            raise ValueError(f"Expected a project-relative evidence link, got {url!r}")
        file = (directory / path).resolve()
        if not file.is_relative_to(directory.parent) or not file.is_file():
            raise ValueError(f"Missing evidence or link outside project: {url}")
    return links


def comparison(rows):
    if not rows:
        return []
    cells = [[value.strip() for value in row.strip("|").split("|")] for row in rows]
    if (len(cells) < 3 or not 2 <= len(cells[0]) <= 4
            or any(not r.startswith("|") or not r.endswith("|") for r in rows)
            or any(len(row) != len(cells[0]) for row in cells)
            or not all(re.fullmatch(r":?-{3,}:?", c) for c in cells[1])):
        raise ValueError("Expected a short Markdown table with 2 to 4 columns")
    return [cells[0], *cells[2:]]


def parse_node(lines, known, directory):
    heading = NODE.fullmatch(lines[0])
    if not heading or len(lines) < 7:
        raise ValueError(f"Incomplete node: {lines[0]}")
    key, title = heading.groups()
    when, parents, status, *extra = lines[1].strip("*").split(" · ")
    purpose = setting = ""
    if extra:
        match = TRIAL.fullmatch(extra[0])
        if len(extra) != 1 or not key.startswith("E") or not match:
            raise ValueError(f"{key}: only experiments accept Setting, Method or Main and optional S numbers")
        purpose, setting = match.groups(default="")
        ids = setting.split("/")
        if len(ids) != len(set(ids)):
            raise ValueError(f"{key}: repeated setting version")
    date.fromisoformat(when)
    refs = [] if parents == "-" else [s.strip() for s in parents.split(",")]
    if key in known or not status or len(set(refs)) != len(refs) or any(p not in known for p in refs):
        raise ValueError(f"{key}: check ID, status and preceding nodes")
    if key.startswith("I") and any(not p.startswith("I") for p in refs):
        raise ValueError(f"{key}: a question may refine an earlier question")
    if key.startswith("P") and not refs:
        raise ValueError(f"{key}: identify the question, plan or experiment behind this plan")
    if key.startswith("E") and (len(refs) != 1 or not refs[0].startswith("P")):
        raise ValueError(f"{key}: identify one plan for this experiment")
    if not (lines[3].startswith("- ") and lines[4].startswith("- ") and lines[-2].startswith("> ")):
        raise ValueError(f"{key}: supply two bullets and a discussion question")
    return dict(id=key, title=title, date=when, parents=refs, status=status,
                purpose=purpose, setting=setting, summary=lines[2], basis=lines[3][2:], result=lines[4][2:],
                table=comparison(lines[5:-2]), question=lines[-2][2:],
                links=evidence(lines[-1], directory))


def read_index(index):
    raw = index.read_text(encoding="utf-8")
    versions = {}
    for lang, current, body in BLOCK.findall(raw):
        if lang in versions:
            raise ValueError(f"Duplicate overview language: {lang}")
        lines = [line.strip() for line in body.splitlines() if line.strip()]
        if len(lines) < 2 or not lines[0].startswith("## "):
            raise ValueError("Give the overview a heading and one-line takeaway")
        starts = [i for i, line in enumerate(lines) if line.startswith("### ")] + [len(lines)]
        if starts[0] != 2:
            raise ValueError("Use one line for the takeaway, then ### for each node")
        nodes = {}
        for start, stop in zip(starts, starts[1:]):
            node = parse_node(lines[start:stop], nodes, index.parent)
            nodes[node["id"]] = node
        if current not in nodes and (nodes or current != "-"):
            raise ValueError(f"Unknown current node: {current}")
        versions[lang] = dict(title=lines[0][3:], summary=lines[1], current=current,
                              nodes=list(nodes.values()))
    if not versions or len(versions) != raw.count("<!-- overview ") or len(versions) != raw.count("<!-- /overview -->"):
        raise ValueError("Check the overview markers in the plan index")
    blocks = ROUTES.findall(raw)
    if len(blocks) != raw.count("<!-- routes ") or len(blocks) != raw.count("<!-- /routes -->"):
        raise ValueError("Check the route markers in the plan index")
    for lang, focus, body in blocks:
        if lang not in versions or "routes" in versions[lang]:
            raise ValueError(f"Missing overview or duplicate routes for {lang}")
        edition = versions[lang]
        edition["routes"] = read_routes(body, edition["nodes"], focus)
        edition["focus"] = focus

    def route_signature(edition):
        return (edition.get("focus"), tuple(
            (r["id"], r["parent"], tuple(r["refs"])) for r in edition.get("routes", [])
        ))

    # Optional translations must describe the same research path.
    def signature(node):
        return (node["id"], node["date"], tuple(node["parents"]), node["purpose"],
                node["setting"], tuple(url for _, url in node["links"]))

    shapes = {(v["current"], tuple(map(signature, v["nodes"])), route_signature(v))
              for v in versions.values()}
    if len(shapes) != 1:
        raise ValueError("Translations disagree on routes, nodes, dates, parents, purposes, settings or evidence")
    return versions


def render(index):
    """Return the checked page without writing to the project."""
    versions = read_index(index)
    payload = json.dumps(versions, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    template = TEMPLATE.read_text(encoding="utf-8")
    prefix, slot, rest = template.partition(SLOT)
    if not slot or "</script>" not in rest:
        raise ValueError("Missing overview template slot")
    return prefix + slot + payload + rest[rest.index("</script>"):]


def build(root, check=False):
    directory = root.resolve() / "5-plan"
    output = directory / "overview.html"
    html = render(directory / "README.md")
    if output.is_symlink():
        raise ValueError("Refusing to replace a linked overview")
    if output.exists():
        previous = output.read_text(encoding="utf-8")
        if previous == html:
            return
        if SLOT not in previous:
            raise ValueError(f"Existing page is not a generated overview: {output}")
    if check:
        raise ValueError(f"Missing or stale overview: {output}")
    output.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("project", type=Path, nargs="?", default=Path.cwd())
    cli.add_argument("--check", action="store_true", help="Report a missing or stale view without writing")
    args = cli.parse_args()
    try:
        build(args.project, args.check)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))

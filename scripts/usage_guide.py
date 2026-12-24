#!/usr/bin/env python3
"""Build the usage guide: docs/usage-guide.html plus docs/usage-guide.pdf.

Reads every SKILL.md in the tree and reports what is actually inside it: the
sections present, the references and tests that exist beside it, its length,
its permission class, and whether using it needs a decision from the owner.

Usage:  python3 scripts/usage_guide.py [--html-only]
"""
import html
import json
import os
import re
import subprocess
import sys
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SKILLS = os.path.join(ROOT, "skills")
REG = json.load(open(os.path.join(ROOT, "registry", "skills.json"), encoding="utf-8"))
BY_PATH = {e["path"]: e for e in REG["skills"]}

DECISIONS = {
    "R2": "Runs with write access to the user's systems; confirm the target and the rollback before starting.",
    "R3": "Can spend, publish or change an account; the owner decides, per action.",
}


def parse(path):
    text = open(path, encoding="utf-8").read()
    fm = {}
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            k = re.match(r"^([a-z_]+):\s*(.*)$", line)
            if k:
                fm[k.group(1)] = k.group(2).strip().strip('"')
            k2 = re.match(r"^\s{2}([a-z_]+):\s*(.*)$", line)
            if k2:
                fm["meta_" + k2.group(1)] = k2.group(2).strip().strip('"')
    body = text[m.end():] if m else text

    def section(title):
        pat = re.compile(r"^##\s+" + re.escape(title) + r"\s*$(.*?)(?=^##\s|\Z)", re.M | re.S)
        s = pat.search(body)
        if not s:
            return []
        out = []
        for line in s.group(1).splitlines():
            line = line.strip()
            if line.startswith(("- ", "* ")):
                out.append(line[2:].strip())
            elif re.match(r"^\d+\.\s", line):
                out.append(re.sub(r"^\d+\.\s", "", line))
        return out

    return fm, body, {
        "when": section("When to use"),
        "not": section("When not to use"),
        "limits": section("Limitations"),
    }


def collect():
    rows = []
    for base, dirs, files in os.walk(SKILLS):
        if "SKILL.md" not in files:
            continue
        path = os.path.join(base, "SKILL.md")
        rel = os.path.relpath(path, ROOT)
        fm, body, sec = parse(path)
        refdir = os.path.join(base, "references")
        refs = sorted(os.listdir(refdir)) if os.path.isdir(refdir) else []
        tests = os.path.exists(os.path.join(base, "tests", "cases.md"))
        limits = os.path.exists(os.path.join(base, "LIMITS.md"))
        entry = BY_PATH.get(rel, {})
        headings = re.findall(r"^##\s+(.+)$", body, re.M)
        rows.append({
            "path": rel, "name": fm.get("name") or os.path.basename(base),
            "desc": fm.get("description", ""),
            "category": fm.get("meta_category") or entry.get("category", ""),
            "pclass": fm.get("meta_permission_class") or entry.get("permission_class", ""),
            "requires": entry.get("requires", []),
            "words": len(body.split()), "headings": headings,
            "refs": refs, "tests": tests, "limits": limits,
            "when": sec["when"], "not": sec["not"], "lim": sec["limits"],
            "registered": bool(entry),
        })
    return sorted(rows, key=lambda r: (r["category"], r["name"]))


def esc(s):
    return html.escape(s, quote=False)


def build(rows):
    today = date.today().isoformat()
    cats = {}
    for r in rows:
        cats.setdefault(r["category"] or "uncategorised", []).append(r)
    decision_skills = [r for r in rows if "R2" in r["pclass"] or "R3" in r["pclass"]]
    p = []
    p.append(f"""<!doctype html><html><head><meta charset="utf-8"><title>Universal Agentic Skills - usage guide</title>
<style>
@page {{ size: A4; margin: 18mm 16mm 18mm 16mm; }}
body {{ font-family: Georgia, 'Times New Roman', serif; color: #1a1a1a; font-size: 10.5pt; line-height: 1.45; }}
h1 {{ font-size: 26pt; margin: 0 0 4mm; letter-spacing: -0.01em; }}
h2 {{ font-size: 15pt; margin: 9mm 0 3mm; border-bottom: 1.2pt solid #1a1a1a; padding-bottom: 1.5mm; }}
h3 {{ font-size: 11.5pt; margin: 6mm 0 1.5mm; }}
.kicker {{ font-size: 9pt; letter-spacing: .12em; text-transform: uppercase; color: #555; }}
.lead {{ font-size: 12pt; }}
.small {{ font-size: 9pt; color: #444; }}
table {{ width: 100%; border-collapse: collapse; margin: 3mm 0; font-size: 9pt; table-layout: fixed; }}
td:first-child, th:first-child {{ width: 27%; }}
td:nth-child(2), th:nth-child(2) {{ width: 13%; }}
td:last-child, th:last-child {{ width: 11%; }}
th, td {{ text-align: left; vertical-align: top; border-bottom: .5pt solid #bbb; padding: 1.6mm 2mm; }}
th {{ background: #f1efe9; font-size: 8.5pt; text-transform: uppercase; letter-spacing: .06em; }}
.skill {{ page-break-inside: avoid; margin: 0 0 5mm; padding: 0 0 3mm; border-bottom: .5pt solid #ddd; }}
.tag {{ display: inline-block; font-size: 8pt; letter-spacing: .06em; text-transform: uppercase; border: .5pt solid #666; padding: 0 1.5mm; margin-right: 2mm; }}
.warn {{ background: #fbf3e6; border-left: 2.5pt solid #b07a1e; padding: 2mm 3mm; margin: 2mm 0; }}
code {{ font-family: 'DejaVu Sans Mono', monospace; font-size: 8.2pt; overflow-wrap: anywhere; }}
ul {{ margin: 1mm 0 2mm 4mm; padding: 0; }}
li {{ margin: 0 0 .8mm; }}
.cover {{ page-break-after: always; }}
</style></head><body>""")
    p.append(f"""<div class="cover">
<p class="kicker">Universal Agentic Skills</p>
<h1>Usage guide</h1>
<p class="lead">Every skill in this library: what is actually inside it, when to reach for it, where it applies, and where a decision belongs to the owner.</p>
<p class="small">Generated {today} from the tree itself: {len(rows)} skills across {len(cats)} categories, {sum(1 for r in rows if r['tests'])} with test cases, {sum(1 for r in rows if r['limits'])} with a limits file. Regenerate with <code>python3 scripts/usage_guide.py</code> after any change to the skill set.</p>
<h2>How to use this guide</h2>
<ol>
<li><b>Route first.</b> Search the catalogue below for the situation, or run <code>python3 scripts/router.py "your request"</code>. Pick at most five skills.</li>
<li><b>Read the SKILL.md, not this page, before acting.</b> This guide says what a skill is for; the skill carries the procedure and its acceptance checks.</li>
<li><b>Check the decision box.</b> A skill marked R2 or R3, or one that needs a paid account, a GPU, a licence call or a publish, stops for the owner before it runs.</li>
<li><b>Verify with the skill's own checks</b>, not with the fact that it ran.</li>
</ol>
<h2>Where a decision belongs to the owner</h2>
<table><tr><th>Decision</th><th>Where it comes up</th></tr>
<tr><td>Spending money or credits</td><td>Any GPU runtime, paid API, paid stock or paid tool named in a skill's prerequisites.</td></tr>
<tr><td>Publishing anything</td><td>Every push to a public repository, every share, every post; the licence line in this repository stays as it is.</td></tr>
<tr><td>Account changes</td><td>Signing in, adding keys, changing settings on an account that is not the agent's own.</td></tr>
<tr><td>Licence calls</td><td>Any source whose licence is unknown or non-commercial, and any output built on it.</td></tr>
<tr><td>Risky desktop or repository actions</td><td>The skills marked R2 and R3, listed with their reason in the catalogue.</td></tr>
</table>
<p class="small">{len(decision_skills)} skills carry R2 or R3.</p>
</div>""")

    p.append("<h2>Catalogue</h2><table><tr><th>Skill</th><th>Category</th><th>What it is for</th><th>Access</th></tr>")
    for r in rows:
        d = r["desc"]
        p.append(f"<tr><td><code>{esc(r['name'])}</code></td><td>{esc(r['category'])}</td><td>{esc(d[:180])}{'...' if len(d)>180 else ''}</td><td>{esc(r['pclass'])}</td></tr>")
    p.append("</table>")

    for cat in sorted(cats):
        p.append(f"<h2>{esc(cat)}</h2>")
        for r in cats[cat]:
            inside = [f"{r['words']} words"]
            inside.append("sections: " + ", ".join(r["headings"][:8]) if r["headings"] else "no section headings")
            if r["refs"]:
                inside.append("references: " + ", ".join(r["refs"]))
            inside.append("test cases: yes" if r["tests"] else "test cases: none")
            inside.append("limits file: yes" if r["limits"] else "limits inside SKILL.md")
            p.append(f"""<div class="skill">
<h3>{esc(r['name'])} <span class="tag">{esc(r['pclass'] or 'R0')}</span>{'<span class="tag">unregistered</span>' if not r['registered'] else ''}</h3>
<p class="small">{esc(r['path'])}</p>
<p>{esc(r['desc'])}</p>
<p class="small"><b>What is inside:</b> {esc('; '.join(inside))}.</p>""")
            if r["when"]:
                p.append("<p><b>When to use</b></p><ul>" + "".join(f"<li>{esc(x)}</li>" for x in r["when"][:4]) + "</ul>")
            if r["not"]:
                p.append("<p><b>When not to use</b></p><ul>" + "".join(f"<li>{esc(x)}</li>" for x in r["not"][:3]) + "</ul>")
            if r["lim"]:
                p.append("<p><b>Limits that matter before you start</b></p><ul>" + "".join(f"<li>{esc(x)}</li>" for x in r["lim"][:3]) + "</ul>")
            if r["requires"]:
                p.append(f"<p class=\"small\"><b>Requires:</b> {esc(', '.join(r['requires']))}</p>")
            if "R2" in r["pclass"] or "R3" in r["pclass"]:
                note = DECISIONS["R3"] if "R3" in r["pclass"] else DECISIONS["R2"]
                p.append(f"<div class=\"warn\"><b>Decision needed:</b> {esc(note)}</div>")
            p.append("</div>")

    p.append(f"""<h2>Keeping this guide true</h2>
<p>The guide is generated from the tree, so it cannot drift the way a hand-written list does. After any change to the skill set, the registry, or a skill's limits, run <code>python3 scripts/usage_guide.py</code> and commit the regenerated <code>docs/usage-guide.html</code> and <code>docs/usage-guide.pdf</code> in the same change. A skill printed with an "unregistered" tag is a defect to fix, not a state to leave.</p>
<p class="small">Generated {today}.</p></body></html>""")
    return "\n".join(p)


def main():
    rows = collect()
    doc = build(rows)
    html_path = os.path.join(ROOT, "docs", "usage-guide.html")
    open(html_path, "w", encoding="utf-8").write(doc)
    print("wrote", os.path.relpath(html_path, ROOT), len(rows), "skills")
    if "--html-only" in sys.argv:
        return 0
    pdf_path = os.path.join(ROOT, "docs", "usage-guide.pdf")
    cmd = ["/usr/bin/google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
           "--no-pdf-header-footer", "--print-to-pdf=" + pdf_path, "file://" + html_path]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if not os.path.exists(pdf_path):
        print("pdf failed:", r.stdout[-600:], r.stderr[-600:])
        return 1
    print("wrote", os.path.relpath(pdf_path, ROOT), os.path.getsize(pdf_path), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())

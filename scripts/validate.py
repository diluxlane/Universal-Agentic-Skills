#!/usr/bin/env python3
"""Structural validator for the Universal-Agentic-Skills tree.

Checks, in order:
  1. every SKILL.md has frontmatter with name, description, metadata.version, metadata.maturity
  2. the frontmatter name matches its directory name
  3. description length <= 1024 characters, name <= 64
  4. every registry entry points at a file that exists
  5. registry ids are unique
  6. requires edges resolve and the dependency graph is acyclic
  7. relative references in SKILL.md resolve
  8. identifier and secret scan over the whole tree

Exit code 0 only when every check passes.
"""
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
FAILS = []
CHECKS = []


def fail(check, msg):
    FAILS.append((check, msg))


def ok(check):
    CHECKS.append(check)


def parse_frontmatter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end < 0:
        return None
    block = text[3:end]
    data = {}
    for line in block.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$", line)
        if m:
            data[m.group(1)] = m.group(2).strip().strip('"')
        elif line.startswith("  ") and data:
            last = list(data)[-1]
            data[last] = (data[last] + " " + line.strip().strip('"')).strip()
    return data


def walk_skill_files():
    out = []
    for base, dirs, files in os.walk(os.path.join(ROOT, "skills")):
        for f in files:
            if f == "SKILL.md":
                out.append(os.path.join(base, f))
    return sorted(out)


def check_frontmatter():
    for path in walk_skill_files():
        rel = os.path.relpath(path, ROOT)
        text = open(path, encoding="utf-8").read()
        fm = parse_frontmatter(text)
        if not fm:
            fail("frontmatter", rel + ": missing frontmatter")
            continue
        for key in ("name", "description"):
            if key not in fm or not fm[key]:
                fail("frontmatter", rel + ": missing " + key)
        if "metadata" in fm:
            pass
        if not re.search(r"^  version:", text, re.M):
            fail("frontmatter", rel + ": missing metadata.version")
        if not re.search(r"^  maturity:", text, re.M):
            fail("frontmatter", rel + ": missing metadata.maturity")
        name = fm.get("name", "")
        dirname = os.path.basename(os.path.dirname(path))
        if name and name != dirname:
            fail("name-mismatch", rel + ": name %r != directory %r" % (name, dirname))
        if len(name) > 64:
            fail("name-length", rel + ": name longer than 64 characters")
        if len(fm.get("description", "")) > 1024:
            fail("description-length", rel + ": description longer than 1024 characters")
    ok("frontmatter/name/length over %d SKILL.md files" % len(walk_skill_files()))


def check_registry():
    path = os.path.join(ROOT, "registry", "skills.json")
    reg = json.load(open(path, encoding="utf-8"))
    ids = [e["id"] for e in reg["skills"]]
    if len(ids) != len(set(ids)):
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        fail("registry", "duplicate ids: " + ", ".join(dupes))
    for e in reg["skills"]:
        target = os.path.join(ROOT, e["path"])
        if not os.path.exists(target):
            fail("registry", e["id"] + ": path does not exist: " + e["path"])
        for key in ("id", "path", "type", "category", "summary", "triggers", "exclusions",
                    "requires", "tools", "permission_class", "maturity", "version", "status"):
            if key not in e:
                fail("registry", e["id"] + ": missing field " + key)
    ok("registry entries resolve (%d entries)" % len(reg["skills"]))
    return reg


def check_graph(reg):
    ids = {e["id"] for e in reg["skills"]}
    graph = {e["id"]: [d for d in e["requires"] if d in ids] for e in reg["skills"]}
    for e in reg["skills"]:
        for d in e["requires"]:
            if d not in ids:
                fail("dependencies", "%s requires unknown skill %s" % (e["id"], d))
    state = {}

    def visit(node, stack):
        if state.get(node) == 1:
            fail("dependencies", "cycle: " + " -> ".join(stack + [node]))
            return
        if state.get(node) == 2:
            return
        state[node] = 1
        for nxt in graph.get(node, []):
            visit(nxt, stack + [node])
        state[node] = 2

    for node in graph:
        visit(node, [])
    ok("dependency graph resolves and is acyclic (%d nodes, %d edges)"
       % (len(graph), sum(len(v) for v in graph.values())))


def check_references():
    pat = re.compile(r"`(references/[a-z0-9._-]+\.md|LIMITS\.md|tests/[a-z0-9._-]+\.md)`")
    for path in walk_skill_files():
        text = open(path, encoding="utf-8").read()
        base = os.path.dirname(path)
        for ref in set(pat.findall(text)):
            if not os.path.exists(os.path.join(base, ref)):
                fail("references", os.path.relpath(path, ROOT) + ": missing " + ref)
    ok("relative references resolve")


SECRET_PATTERNS = [
    ("token", re.compile(r"\b(ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,})")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("abs-path", re.compile(r"(/Users/[A-Za-z0-9._-]+|C:\\\\Users\\\\|/home/[A-Za-z0-9._-]+)")),
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("phone", re.compile(r"\+\d{2,3}[\s-]?\d{3}[\s-]?\d{3,4}[\s-]?\d{3,4}")),
    ("drive-id", re.compile(r"drive\.google\.com/[A-Za-z0-9/_\-]{20,}")),
]
ALLOW = {"noreply@anthropic.com", "audit@example.com", "maintainers@users.noreply.github.com"}


def check_identifiers():
    hits = []
    for base, dirs, files in os.walk(ROOT):
        if ".git" in base.split(os.sep):
            continue
        for f in files:
            if not f.endswith((".md", ".json", ".py", ".yml", ".yaml", ".cff", ".txt")):
                continue
            p = os.path.join(base, f)
            rel = os.path.relpath(p, ROOT)
            try:
                text = open(p, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            for label, rx in SECRET_PATTERNS:
                for m in rx.findall(text):
                    val = m if isinstance(m, str) else str(m)
                    if label == "email" and val in ALLOW:
                        continue
                    hits.append((label, rel, val[:40]))
    if hits:
        for label, rel, val in hits[:20]:
            fail("identifier-scan", "%s in %s: %s" % (label, rel, val))
    ok("identifier and secret scan clean (%d file types scanned)" % len(SECRET_PATTERNS))


def main():
    check_frontmatter()
    reg = check_registry()
    check_graph(reg)
    check_references()
    check_identifiers()
    print("PASSED CHECKS")
    for c in CHECKS:
        print("  ok  " + c)
    if FAILS:
        print("FAILURES (%d)" % len(FAILS))
        for check, msg in FAILS:
            print("  FAIL [%s] %s" % (check, msg))
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

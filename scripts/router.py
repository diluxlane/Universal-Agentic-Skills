#!/usr/bin/env python3
"""Deterministic, side-effect-free skill router.

Reads registry/skills.json, scores every candidate against a request string and prints
a shortlist. It never executes anything and never writes files.

Scoring (v2):
  * tokens are normalised, stop-worded and lightly stemmed
  * each skill is a document whose fields carry different weight
    (id words > category > summary > triggers > inputs/outputs)
  * rare terms are worth more than common ones (inverse document frequency
    over the registry itself, so no corpus outside this repository is used)
  * a multi-word match inside one field scores above the same words apart
  * a short curated synonym list maps ordinary request words onto the
    vocabulary the registry actually uses (documented in SYNONYMS below)
  * registry/routing-cues.json gives every skill request-language cues, so the
    router matches how people actually ask, not only how the skill is described
  * scoring is BM25 (term-frequency saturation plus length normalisation), so a
    long description cannot win by containing many of the words by accident
  * exclusions still remove a skill outright
  * the shortlist is seven entries: enough to cover a composite request, small
    enough that the first entry means something

Usage:
    python3 router.py "build a landing page for a bakery"
    python3 router.py --json "compare three static hosts"
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REGISTRY = os.path.join(HERE, "..", "registry", "skills.json")
CUES = os.path.join(HERE, "..", "registry", "routing-cues.json")
MAX_SKILLS = 7

STOP = set("""a an the and or but if then than that this these those it its of to in on at by for with
from as is are was were be been being do does did doing have has had having i we you he she they me us
them my our your his her their can could should would will shall may might must not no nor so up out
about into over under again further once here there when where why how all any both each few more most
other some such only own same too very just also get got make makes made want wants need needs like
please tell give show what which who whom whose why two three four one first next last new old current
actually really everyone someone anyone anything something nothing both either neither each per via
still even much many lot bit kind sort thing things way ways time times good better best bad worse worst
there their them then thus hence able unable done doing""".split())

# Ordinary words a person uses, mapped to the word the registry uses.
# Kept short on purpose: it is a vocabulary bridge, not a lookup table of answers.
SYNONYMS = {
    "grey": "contrast", "gray": "contrast", "readab": "contrast", "legib": "contrast",
    "keyboard": "keyboard", "focus": "focus", "tab": "keyboard",
    "slow": "performance", "lag": "performance", "speed": "performance", "load": "performance",
    "google": "search", "rank": "search", "index": "search", "serp": "search",
    "secret": "secret", "apikey": "secret", "token": "secret", "password": "secret",
    "credential": "secret", "key": "secret",
    "login": "browser", "log": "browser", "portal": "browser", "click": "browser",
    "fail": "failure", "failed": "failure", "error": "failure", "retry": "failure",
    "stuck": "failure", "broke": "failure", "broken": "failure",
    "spreadsheet": "tabular", "excel": "tabular", "sheet": "tabular", "csv": "tabular",
    "duplicate": "duplicates", "blank": "missing", "empty": "missing",
    "song": "music", "sound": "music", "stock": "footage", "photo": "image",
    "subtitle": "captions", "subtitles": "captions", "transcript": "captions",
    "cut": "cut", "trim": "cut", "edit": "edit",
    "ship": "release", "shipping": "release", "launch": "release", "publish": "release",
    "licence": "licence", "license": "licence", "copyright": "licence",
    "merge": "review", "pr": "review", "pull": "review", "diff": "review",
    "readme": "repository", "repo": "repository", "opensource": "repository",
    "phone": "breakpoint", "mobile": "breakpoint", "tablet": "breakpoint", "responsive": "breakpoint",
    "jquery": "platform", "polyfill": "platform", "library": "platform",
    "easing": "easing", "duration": "duration", "animation": "motion", "animate": "motion",
    "scroll": "motion", "transition": "motion",
    "flat": "hierarchy", "hierarchy": "hierarchy", "typography": "type", "font": "type",
    "abandon": "heuristic", "confusing": "heuristic", "friction": "heuristic",
    "email": "outreach", "cold": "outreach", "pitch": "outreach", "prospect": "outreach",
    "prompt": "prompt", "instruction": "prompt",
    "maturity": "maturity", "benchmark": "evaluation", "good": "quality",
    "safe": "privacy", "privacy": "privacy", "gdpr": "privacy", "personal": "privacy",
    "plan": "plan", "roadmap": "plan", "milestone": "milestone", "quarter": "milestone",
    "disagree": "calculation", "revenue": "calculation", "numbers": "calculation", "figure": "calculation",
    "prove": "claim", "true": "claim", "claim": "claim", "evidence": "evidence",
    "tool": "tool", "browser": "browser", "api": "tool",
    "scope": "scope", "replan": "replan", "changed": "replan",
    "intent": "intent", "ambiguous": "intent", "vague": "intent",
    "pipeline": "compose", "compose": "compose", "orchestrate": "compose", "workflow": "compose",
    "contract": "contract", "deliverable": "contract",
    "route": "routing", "which": "routing", "skills": "routing",
    "meant": "intent", "wants": "intent", "clarify": "intent", "vague": "intent", "asked": "intent",
    "says": "claim", "say": "claim", "worked": "claim", "effective": "claim", "believe": "claim",
    "campaign": "claim", "successful": "claim", "true": "claim",
}

WEIGHTS = {"id": 4.0, "cues": 3.2, "category": 2.2, "summary": 1.4, "triggers": 0.7, "io": 0.5}

_CUE_CACHE = {}


def cue_map(path=CUES):
    if path not in _CUE_CACHE:
        try:
            with open(path, encoding="utf-8") as fh:
                _CUE_CACHE[path] = json.load(fh).get("cues", {})
        except OSError:
            _CUE_CACHE[path] = {}
    return _CUE_CACHE[path]


def stem(tok):
    for suf in ("ations", "ation", "ings", "ing", "ies", "ied", "ers", "er", "ed", "es", "s"):
        if len(tok) - len(suf) >= 4 and tok.endswith(suf):
            return tok[: -len(suf)]
    return tok


def tokens(text):
    out = []
    for raw in re.findall(r"[a-z0-9]+", text.lower()):
        t = stem(raw)
        if t in STOP or raw in STOP or len(t) < 2:
            continue
        out.append(t)
        alt = SYNONYMS.get(raw) or SYNONYMS.get(t)
        if alt:
            a = stem(alt)
            if a not in out:
                out.append(a)
    return out


def _fields(entry, cues=None):
    id_words = " ".join(entry["id"].replace("-", " ").split())
    io_words = " ".join(entry.get("inputs", []) + entry.get("outputs", []) + entry.get("tools", []))
    cues = cues if cues is not None else cue_map()
    return {
        "id": tokens(id_words),
        "cues": tokens(" ".join(cues.get(entry["id"], []))),
        "category": tokens(entry.get("category", "")),
        "summary": tokens(entry.get("summary", "")),
        "triggers": tokens(" ".join(entry.get("triggers", []))),
        "io": tokens(io_words),
    }


MIN_SCORE = 0.0         # every positive candidate may fill the shortlist
DISTINCTIVE_IDF = 1.05  # a single match on a very common word is not evidence
K1 = 1.4          # term-frequency saturation
B = 0.72          # length-normalisation strength


def _index(entries, cues=None):
    """Weighted term frequencies per skill plus document frequency for idf (BM25)."""
    docs = []
    df = {}
    cues = cues if cues is not None else cue_map()
    for e in entries:
        fields = _fields(e, cues)
        tf = {}
        for field, toks in fields.items():
            w = WEIGHTS[field]
            for t in toks:
                tf[t] = tf.get(t, 0.0) + w
        length = sum(tf.values())
        docs.append((e, tf, length, fields))
        for t in tf:
            df[t] = df.get(t, 0) + 1
    n = max(len(docs), 1)
    idf = {t: math.log(1.0 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()}
    avgdl = (sum(d[2] for d in docs) / n) if docs else 1.0
    return docs, idf, avgdl


def _phrase_bonus(fields, query):
    """Extra credit when two adjacent query words appear adjacent in one field."""
    words = re.findall(r"[a-z0-9]+", query.lower())
    bonus = 0.0
    for i in range(len(words) - 1):
        pair = [stem(words[i]), stem(words[i + 1])]
        if any(w in STOP for w in pair):
            continue
        for field, toks in fields.items():
            if not toks:
                continue
            if " ".join(pair) in " ".join(toks):
                bonus += 0.9 * WEIGHTS[field] / WEIGHTS["summary"]
                break
    return bonus


def score(entry, req_tokens, tf, length, fields, idf, avgdl, query=""):
    hits = [t for t in set(req_tokens) if t in tf]
    if not hits:
        return 0.0
    s = 0.0
    for t in hits:
        f = tf[t]
        denom = f + K1 * (1 - B + B * (length / avgdl if avgdl else 1.0))
        s += idf.get(t, 1.0) * (f * (K1 + 1)) / denom
    coverage = len(hits) / max(len(set(req_tokens)), 1)
    s *= 0.55 + 0.9 * coverage
    s += _phrase_bonus(fields, query)
    return s


def excluded(entry, request_lower):
    return any(x.lower() in request_lower for x in entry.get("exclusions", []))


def plan_for(chosen, entries):
    """Order the shortlist into steps: a skill that another needs comes first.

    This is the difference between a shortlist and a plan. It stays deterministic
    and side-effect free: no execution, no writes, only an order and a reason.
    """
    by_id = {e["id"]: e for e in entries}
    ids = [e["id"] for e in chosen]
    order = []
    seen = set()

    def visit(sid, stack):
        if sid in seen or sid not in ids:
            return
        if sid in stack:          # dependency cycle: keep discovery order, do not loop
            return
        stack.add(sid)
        for req in by_id[sid].get("requires", []):
            visit(req, stack)
        stack.discard(sid)
        if sid not in seen:
            seen.add(sid)
            order.append(sid)

    for sid in ids:
        visit(sid, set())
    steps = []
    for i, sid in enumerate(order, 1):
        e = by_id[sid]
        steps.append({"step": i, "skill": sid, "type": e["type"],
                      "permission_class": e.get("permission_class", ""),
                      "why": e.get("summary", "").split(":")[0].strip()})
    return steps


def route(request, entries=None, limit=MAX_SKILLS):
    entries = entries if entries is not None else load()
    req = tokens(request)
    lower = request.lower()
    docs, idf, avgdl = _index([e for e in entries if e["type"] != "master"])
    scored = []
    for e, tf, length, fields in docs:
        if excluded(e, lower):
            continue
        hits = [t for t in set(req) if t in tf]
        if not hits:
            continue
        strongest = max(idf.get(t, 1.0) for t in hits)
        if len(hits) == 1 and strongest < DISTINCTIVE_IDF:
            continue  # one common word in common is a coincidence, not a match
        s = score(e, req, tf, length, fields, idf, avgdl, request)
        if s > MIN_SCORE:
            scored.append((s, e))
    scored.sort(key=lambda t: (-t[0], t[1]["id"]))
    chosen = [e for _, e in scored[:limit]]
    short = [e["id"] for e in chosen]
    deps = []
    for _, e in scored[:limit]:
        for d in e["requires"]:
            if d not in short and d not in deps:
                deps.append(d)
    return {"request": request, "selected": short, "dependencies": deps, "plan": plan_for(chosen, entries),
            "rejected_by_exclusion": [e["id"] for e in entries if excluded(e, lower)],
            "mode_hint": "WORK" if re.search(r"build|create|write|fix|make|send|cut|rewrite|review|plan", lower) else "ANSWER"}


def load(path=REGISTRY):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)["skills"]


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    if not args:
        print("usage: router.py [--json] \"request\"", file=sys.stderr)
        return 2
    result = route(" ".join(args))
    if "--json" in argv:
        print(json.dumps(result, indent=2))
    else:
        print("mode:", result["mode_hint"])
        print("selected:", ", ".join(result["selected"]) or "(none - state the gap)")
        if result["dependencies"]:
            print("requires:", ", ".join(result["dependencies"]))
        if result["rejected_by_exclusion"]:
            print("excluded:", ", ".join(result["rejected_by_exclusion"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

#!/usr/bin/env python3
"""Consistency checks for the design-interview skill. Stdlib only.

Run from the repo root: python3 scripts/check.py
Exits non-zero if any check fails.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "references/subject-kits.md",
    "references/invariant-questions.md",
    "templates/interview-prompt.md",
    "templates/memo.md",
    "examples/alpha.md",
    "scripts/check.py",
]

EXPECTED_KITS = 5
MODE_EXEMPT = "MODE"  # set by the chosen mode block, not by a kit
MEMO_SECTIONS = [
    "Decisions",
    "Still open",
    "The test",
    "What I would push back on",
    "Diff against current status",
    "Carry-forward",
]
INVARIANTS = [f"I{n}" for n in range(1, 11)]
SLOT_RE = re.compile(r"\{\{([A-Z_]+)\}\}")
DASHES = {chr(0x2014): "em dash", chr(0x2013): "en dash"}

results = []


def record(name, ok, detail):
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def split_sections(text, prefix):
    """Return {heading: body} for level-2 headings starting with prefix."""
    out = {}
    parts = re.split(r"^## ", text, flags=re.M)
    for part in parts[1:]:
        heading, _, body = part.partition("\n")
        if heading.startswith(prefix):
            out[heading.strip()] = body
    return out


def check_files():
    missing = [f for f in REQUIRED_FILES if not (ROOT / f).is_file()]
    empty = [f for f in REQUIRED_FILES
             if (ROOT / f).is_file() and not read(f).strip()]
    ok = not missing and not empty
    detail = f"{len(REQUIRED_FILES)} required files present and non-empty"
    if not ok:
        detail = f"missing={missing} empty={empty}"
    record("required files", ok, detail)


def check_slots():
    template = read("templates/interview-prompt.md")
    kits_text = read("references/subject-kits.md")
    slots = sorted(set(SLOT_RE.findall(template)))
    if not slots:
        record("slots", False, "no {{slots}} found in the template")
        return

    slot_doc = split_sections(kits_text, "Slots").get("Slots", "")
    undocumented = [s for s in slots if "{{%s}}" % s not in slot_doc]
    record("slots documented", not undocumented,
           f"{len(slots)} slots in template, all documented in the Slots section"
           if not undocumented else f"undocumented: {undocumented}")

    kits = split_sections(kits_text, "Kit:")
    if len(kits) != EXPECTED_KITS:
        record("kit count", False, f"expected {EXPECTED_KITS} kits, found {len(kits)}: {list(kits)}")
        return
    record("kit count", True, f"{len(kits)} kits: " + "; ".join(k[5:] for k in kits))

    print(f"       note: {{{{{MODE_EXEMPT}}}}} is exempt from the per-kit check; "
          "it is set by the live or batch mode block, not by a kit")
    gaps = {}
    for heading, body in kits.items():
        lacking = [s for s in slots
                   if s != MODE_EXEMPT and "{{%s}}" % s not in body]
        if lacking:
            gaps[heading] = lacking
    per_kit = len([s for s in slots if s != MODE_EXEMPT])
    record("slots filled per kit", not gaps,
           f"each kit fills all {per_kit} kit-owned slots" if not gaps else f"gaps: {gaps}")

    inv_gaps = {}
    for heading, body in kits.items():
        tags = set(re.findall(r"\bI(?:10|[1-9])\b", body))
        lacking = [i for i in INVARIANTS if i not in tags]
        if lacking:
            inv_gaps[heading] = lacking
    record("invariants covered per kit", not inv_gaps,
           "every kit agenda covers I1 to I10" if not inv_gaps else f"gaps: {inv_gaps}")


def check_dashes():
    hits = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.relative_to(ROOT).parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for ch, name in DASHES.items():
                if ch in line:
                    hits.append(f"{path.relative_to(ROOT)}:{lineno} ({name})")
    record("no em or en dashes", not hits,
           "none found" if not hits else "; ".join(hits[:20]))


def check_source_gone():
    gone = not (ROOT / "examples/alpha-source.md").exists()
    record("alpha-source removed", gone,
           "examples/alpha-source.md is gone" if gone else "examples/alpha-source.md still exists")


def check_memo():
    memo = read("templates/memo.md")
    headings = [h.strip() for h in re.findall(r"^## (.+)$", memo, flags=re.M)]
    missing = [s for s in MEMO_SECTIONS if s not in headings]
    order_ok = not missing and [h for h in headings if h in MEMO_SECTIONS] == MEMO_SECTIONS
    ok = not missing and order_ok
    detail = "all six sections present, in order"
    if missing:
        detail = f"missing: {missing}"
    elif not order_ok:
        detail = f"out of order: {[h for h in headings if h in MEMO_SECTIONS]}"
    record("memo sections", ok, detail)


def main():
    check_files()
    if (ROOT / "templates/interview-prompt.md").is_file() and \
            (ROOT / "references/subject-kits.md").is_file():
        check_slots()
    check_dashes()
    check_source_gone()
    if (ROOT / "templates/memo.md").is_file():
        check_memo()
    passed = all(results)
    print(f"{'PASS' if passed else 'FAIL'}: {sum(results)}/{len(results)} checks passed")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())

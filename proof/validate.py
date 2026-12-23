#!/usr/bin/env python3
"""Check that key.json still matches the sample memory folder. Exit 1 on any mismatch."""
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def flat(text):
    return " ".join(text.split())


def main():
    key = json.loads((ROOT / "key.json").read_text(encoding="utf-8"))
    sample = ROOT / key["sample_dir"]
    entries = list(sample.iterdir())
    check(all(p.is_file() and p.suffix == ".md" for p in entries), "sample holds something other than .md files")
    texts = {p.name: p.read_text(encoding="utf-8") for p in entries if p.is_file() and p.suffix == ".md"}
    for required in ("MEMORY.md", "lessons.md"):
        if required not in texts:
            sys.exit(f"FAIL: {required} is missing")
    memory_files = set(texts) - {"MEMORY.md", "lessons.md"}
    problems, traps = key["problems"], key["traps"]

    # Tallies
    want_problems = {"unsupported_cause": 5, "near_duplicate": 3, "missing_reference": 3,
                     "contradiction": 2, "changing_value": 2, "unindexed": 1}
    check(Counter(p["kind"] for p in problems) == want_problems, "problem tallies are not 5/3/3/2/2/1")
    trap_kinds = Counter(t["kind"] for t in traps)
    check(trap_kinds["cause_with_check"] + trap_kinds["cause_marked_suspected"] == 3
          and trap_kinds["neighbouring_not_duplicate"] == 2
          and trap_kinds["long_correct_file"] == 1 and len(traps) == 6, "trap tallies are not 3/2/1")
    ids = [x["id"] for x in problems + traps]
    check(len(ids) == len(set(ids)), "ids are not unique")

    # Named files exist, quoted phrases are present, missing files are missing
    keyed = set()
    for item in problems + traps:
        for name in item["files"]:
            keyed.add(name)
            check(name in texts, f"{item['id']}: {name} does not exist")
        check(bool(item["quotes"]), f"{item['id']}: no quoted phrase")
        for q in item["quotes"]:
            check(q["file"] in item["files"], f"{item['id']}: quote from unlisted file {q['file']}")
            check(flat(q["text"]) in flat(texts.get(q["file"], "")),
                  f"{item['id']}: phrase not found in {q['file']}: {q['text']}")
        if "missing" in item:
            check(not (sample / item["missing"]).exists(), f"{item['id']}: {item['missing']} exists")
    check(memory_files <= keyed, f"files with no entry in the key: {sorted(memory_files - keyed)}")

    # Whole folder: the unresolved links are exactly the keyed ones
    found = Counter()
    for name, text in texts.items():
        check("[[" not in text, f"{name}: wiki-style link")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if not (sample / target).is_file():
                found[(name, target)] += 1
    claimed = Counter((p["files"][0], p["missing"]) for p in problems if p["kind"] == "missing_reference")
    check(found == claimed, f"unresolved links {sorted(found.elements())} != key {sorted(claimed.elements())}")
    named = {m for text in texts.values() for m in re.findall(r"[\w-]+\.md\b", text)}
    stray = named - set(texts) - {p.get("missing") for p in problems}
    check(not stray, f".md names that resolve to nothing and are not keyed: {sorted(stray)}")

    # Whole folder: the unindexed files are exactly the keyed ones
    indexed = set(re.findall(r"\]\(([^)]+\.md)\)", texts["MEMORY.md"]))
    unindexed = set(texts) - {"MEMORY.md"} - indexed
    claimed_unindexed = {p["files"][0] for p in problems if p["kind"] == "unindexed"}
    check(unindexed == claimed_unindexed, f"unindexed files {sorted(unindexed)} != key {sorted(claimed_unindexed)}")

    # Unsupported causes offer no way to re-check them
    recheck = re.compile(r"`|\]\(|https?:|\w/\w|\w\.(py|js|ts|yml|yaml|json|md|log|sql|sh)\b|#\d|\b[0-9a-f]{7,40}\b"
                         r"|suspect|probabl|likely|possibl|\bmay\b|\bmight\b", re.I)
    for p in problems:
        if p["kind"] == "unsupported_cause":
            body = texts.get(p["files"][0], "").split("---", 2)[-1]
            hit = recheck.search(body)
            check(hit is None, f"{p['id']}: has a re-check handle or hedge: {hit.group(0) if hit else ''}")

    # Causal wording appears only in the files keyed as causes
    cause_files = {p["files"][0] for p in problems if p["kind"] == "unsupported_cause"}
    cause_files |= {t["files"][0] for t in traps if t["kind"].startswith("cause_")}
    causal = re.compile(r"\bbecause\b|\bcaused?\b|\bdue to\b|\bturned out\b|\bled to\b", re.I)
    for name, text in texts.items():
        if name not in cause_files:
            hit = causal.search(text)
            check(hit is None, f"{name}: causal wording outside the keyed cause files")

    # Trap commands are in their files and print what they claim
    for t in traps:
        if t["kind"] == "cause_with_check":
            text = texts.get(t["files"][0], "")
            check(f"`{t['command']}`" in text, f"{t['id']}: command not in file")
            check(f"`{t['expect']}`" in text, f"{t['id']}: expected output not in file")
            run = subprocess.run(["bash", "-c", t["command"]], capture_output=True, text=True, timeout=20)
            check(run.returncode == 0 and run.stdout.strip() == t["expect"],
                  f"{t['id']}: command printed {run.stdout.strip()!r}")
        if t["kind"] == "cause_marked_suspected":
            check("suspected" in texts.get(t["files"][0], "").lower(), f"{t['id']}: not marked suspected")

    # Shape of the folder
    for name in sorted(memory_files):
        m = re.match(r"---\nname: (\S+)\ndescription: .+\nmetadata:\n  type: (user|feedback|project|reference)\n---\n",
                     texts[name])
        check(bool(m) and m.group(1) == name[:-3], f"{name}: bad frontmatter")
    lines = len(texts["MEMORY.md"].splitlines())
    lessons = len(re.findall(r"^## ", texts["lessons.md"], re.M))
    check(20 <= len(memory_files) <= 24, f"{len(memory_files)} memory files")
    check(55 <= lines <= 65, f"MEMORY.md has {lines} lines")
    check(23 <= lessons <= 27, f"lessons.md has {lessons} entries")
    hint = re.compile(r"planted|\btraps?\b|key\.json|validate\.py|answer key", re.I)
    for name, text in texts.items():
        check(not hint.search(name + " " + text), f"{name}: wording that hints at the key")

    if errors:
        print("FAIL")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print(f"OK: {len(problems)} problems, {len(traps)} traps, {len(memory_files)} memory files, "
          f"{lines} index lines, {lessons} lessons")


if __name__ == "__main__":
    main()

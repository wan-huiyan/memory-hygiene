// The README is what a stranger follows. These checks fail when it says
// something the skill or the repo layout contradicts.
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const read = (p) => readFileSync(join(root, p), "utf8");
const readme = read("README.md");
const AXIOM_CAP = 12;

test("README never proposes more axioms than the cap the skill enforces", () => {
  const offenders = [...readme.matchAll(/(\d+)(?:\s*-\s*(\d+))?\s+behavioral overrides/g)]
    .filter((m) => Number(m[2] ?? m[1]) > AXIOM_CAP)
    .map((m) => m[0]);
  assert.deepEqual(offenders, []);
});

test("no install line clones the repo root into a skills folder", () => {
  // SKILL.md lives in plugins/memory-hygiene/, so a root clone leaves it nested
  // where Claude Code does not look.
  const offenders = readme.split("\n").filter((l) => /git clone\b.*\/skills\//.test(l));
  assert.deepEqual(offenders, []);
});

test("every copy-install line points at a folder that holds SKILL.md", () => {
  const sources = [...readme.matchAll(/cp -R \/tmp\/memory-hygiene\/(\S+)/g)].map((m) => m[1]);
  assert.ok(sources.length > 0, "README has no copy-install line to check");
  for (const s of sources) {
    assert.ok(existsSync(join(root, s, "SKILL.md")), `${s} has no SKILL.md`);
  }
});

test("the version history lists the shipped version", () => {
  const version = read("VERSION").trim();
  assert.ok(readme.includes(`| ${version} |`), `no row for ${version}`);
});

test("a missing axioms.md is never reported as Critical", () => {
  // axioms.md is this skill's own convention. A stock setup does not have one.
  for (const p of ["README.md", "plugins/memory-hygiene/SKILL.md"]) {
    const blocks = [...read(p).matchAll(/^ *### Critical[\s\S]*?(?=^ *###? |^ *```)/gm)].map((m) => m[0]);
    assert.ok(blocks.length > 0, `${p} has no Critical block to check`);
    const offenders = blocks.flatMap((b) => b.split("\n")).filter((l) => /axioms\.md\b.*\bmissing/i.test(l));
    assert.deepEqual(offenders, [], p);
  }
});

test("neither file requires axioms.md to exist", () => {
  const offenders = ["README.md", "plugins/memory-hygiene/SKILL.md"].flatMap((p) =>
    read(p).split("\n").filter((l) => /axioms\.md:? (exists|missing)|\*\*axioms\.md\*\* \| Exists/i.test(l)));
  assert.deepEqual(offenders, []);
});

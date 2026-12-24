// Phase templates and the seven-folder docs/ layout are this skill's own
// conventions. A user with neither must get a full audit and no complaint.
// These checks read SKILL.md; they do not run an audit.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const skill = readFileSync(join(root, "plugins/memory-hygiene/SKILL.md"), "utf8");

/** Text from a heading line up to the next heading of the same or a higher level. */
function section(start) {
  const lines = skill.split("\n");
  const i = lines.findIndex((l) => l.startsWith(start));
  assert.notEqual(i, -1, `no heading starting "${start}"`);
  const level = lines[i].match(/^#+/)[0].length;
  const rest = lines.slice(i + 1);
  const j = rest.findIndex((l) => new RegExp(`^#{1,${level}} `).test(l));
  return rest.slice(0, j === -1 ? rest.length : j).join("\n");
}

test("the templates folder is only created when the user asks for templates", () => {
  const offenders = skill.split("\n").filter((l) =>
    /templates\/`? doesn't exist/.test(l) && !/\basks?\b/.test(l));
  assert.deepEqual(offenders, []);
});

test("both layouts run only when asked for or already present", () => {
  const gate = section("### Two optional layouts");
  assert.match(gate, /asks for/);
  assert.match(gate, /Phase templates/);
  assert.match(gate, /three or more of the seven/);
  assert.match(gate, /do not mention that it is missing/);
  // a drifted layout must still be audited, or the check never sees the drift
  assert.match(gate, /misnamed form/);
  assert.match(section("#### 1j."), /misnamed form/);
  assert.match(section("#### 1j."), /\*\*Optional\.\*\*/);
});

test("rule-glob and axiom-cap checks run for everyone", () => {
  const body = section("#### 1b2.");
  const gateAt = body.indexOf("**Only if the user asks for phase templates or already has them:**");
  assert.notEqual(gateAt, -1, "1b2 has no template gate");
  const always = body.slice(0, gateAt);
  assert.match(always, /dead globs/);
  assert.match(always, /over Cowan cap/);
  assert.match(always, /Universal ?\/ ?Role ?\/ ?Phase/);
});

test("the report marks the two optional blocks and keeps rule globs outside them", () => {
  assert.match(skill, /^### Phase Templates \[optional\]$/m);
  assert.match(skill, /^### Project `docs\/` Taxonomy \(§1j\) \[optional\]$/m);
  assert.doesNotMatch(section("### Phase Templates [optional]"), /dead `paths:` globs/);
});

test("every numbered check is still there", () => {
  for (const id of ["1a", "1a2", "1b", "1b2", "1c", "1c2", "1d", "1e", "1f", "1g", "1h", "1i", "1j", "1k"]) {
    assert.match(skill, new RegExp(`^#### ${id}\\.`, "m"), id);
  }
});

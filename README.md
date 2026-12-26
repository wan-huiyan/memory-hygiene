<h1 align="center"><img src="docs/readme/banner.svg" width="100%" alt="memory-hygiene"/></h1>

<p align="center">
  <img src="docs/readme/how-it-works.svg" width="720" alt="A small film. A hamster stands beside a growing pile of notes for Claude. It puts on glasses and takes out a magnifier. One note says an email went out twice because both web servers ran the scheduler, with no way to check that. Two notes, release-steps and going-live, say the same thing. A line in MEMORY.md points to vat-rules.md, a file that is gone. The hamster shows a list of three changes and waits. Someone says yes, please. Then the cause is marked as suspected, the two notes are one, every line leads to a note, and the pile is straight."/>
  <br/><sub>The shop is made up; its notes are from <a href="#proof-a-tie">the test below</a>, shortened. In that test a plain "clean up my memory" request did just as well. The test stopped at the list; the repairs at the end show what the skill is told to do.</sub>
</p>

<p align="center">
  <a href="https://github.com/wan-huiyan/memory-hygiene/releases"><img src="https://img.shields.io/github/v/release/wan-huiyan/memory-hygiene" alt="GitHub release"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/wan-huiyan/memory-hygiene" alt="license"/></a>
  <a href="https://github.com/wan-huiyan/memory-hygiene/commits"><img src="https://img.shields.io/github/last-commit/wan-huiyan/memory-hygiene" alt="last commit"/></a>
  <a href="https://claude.com/claude-code"><img src="https://img.shields.io/badge/Claude_Code-skill-orange" alt="Claude Code skill"/></a>
</p>

> **For people with months of Claude Code memory notes and lessons: a check-up that lists what is wrong and changes nothing until you approve.**

It checks them for:

- **Causes nobody can re-check.** A note says something broke because of Y. It gives no command, query or line of code to confirm that, and does not say "suspected".
- **Duplicates.** The same thing written twice, or two lessons with the same number.
- **Dead references.** Notes that point to a file, function or record that is gone.

**In its one small test, a plain "clean up my memory" request did just as well:** both found 16 of 16 planted problems, and neither flagged any of the 6 traps (notes that look wrong but are fine). One run each, on made-up notes. [Proof: a tie](#proof-a-tie).

It also looks at the size of `MEMORY.md`, stale feedback notes, lessons worth loading every time and the numbering of decision records (ADRs). [The full list](#what-it-audits).

## The Problem

At the start of a session Claude Code loads only the first 200 lines or 25KB of `MEMORY.md`, whichever comes first ([Claude Code docs](https://code.claude.com/docs/en/memory)). Loading everything is no cure: models make worse use of the middle of a long text than of its start and end ([Liu et al. 2023](https://arxiv.org/abs/2307.03172)).

Without maintenance the notes also collect duplicate lesson numbers, files missing from the index, references to renamed code, ADR numbers used twice, and important lessons buried in an archive.

<img src="docs/readme/ducks-in-a-row.svg" width="100%" alt=""/>

## Quick Start

[Install it](#installation), then say "run a memory audit" or "clean up my lessons". You get a list like this. These are three of the 16 findings version 3.5.1 gave in [the test](#proof-a-tie), word for word:

| Note | What it said |
|---|---|
| `basket-reminder-twice.md` | The cause of the double email is stated as fact with no way to re-check it and no hedge, so add a check or mark it as suspected. |
| `release-steps.md` and `going-live.md` | Two notes describe the same release procedure, so merge them into one and keep a single MEMORY.md line. |
| `MEMORY.md:25` | The "VAT rules" entry links to a file that does not exist, so remove the entry or restore the note. |

You say which fixes to make. It makes those, then checks the notes again.

<details>
<summary>A longer example, made up: a lessons file of 1,400 lines</summary>

This is an illustration of the flow, not a recorded run.

```
You: my lessons file is 1400 lines and critical rules keep getting ignored

Claude: [Reads axioms.md, CLAUDE.md, MEMORY.md, lessons, topic files, ADRs]
        [Checks tiered loading, axioms health, staleness, duplicates]
        [Produces structured audit report grouped by severity]

        ## Memory Hygiene Audit

        ### Critical
        - CLAUDE.md says "read lessons.md" (bulk-load anti-pattern)

        ### Axioms
        - axioms.md: not used (optional)
        - 6 lessons in T3 qualify for axioms promotion (override default behavior)
        - CLAUDE.md retrieval strategy: needs update (grep, not bulk-read)

        ### Tiering
        - 3 items at wrong tier (lesson #68 at line 617 → promote to T0)
        - lessons.md: 1,406 lines (archive only, never bulk-read)

        ### Staleness
        - 2 memory files reference functions that no longer exist

        ### Duplicates
        - Global lessons: 5 number collisions

        ### Recommendations
        - Create axioms.md with up to 12 behavioral overrides from lessons.md
        - Update CLAUDE.md checklist: load axioms.md, grep lessons.md
        - Merge 5 lesson pairs, suffix 5 number collisions

        Want me to proceed with all fixes?

You: yes, go ahead

Claude: [Creates axioms.md, updates CLAUDE.md, fixes duplicates, verifies]
        Done. axioms.md: 52 lines (12 behavioral overrides). CLAUDE.md: updated
        to grep-not-read strategy. No duplicate lesson numbers remain.
```

</details>

## Installation

**Claude Code plugin (recommended).** Run the two commands one at a time:

```
/plugin marketplace add wan-huiyan/memory-hygiene
```

```
/plugin install memory-hygiene@wan-huiyan-memory-hygiene
```

<details>
<summary>Copy it by hand, or use it in Cursor</summary>

**Copy the skill by hand:**

```bash
git clone --depth 1 https://github.com/wan-huiyan/memory-hygiene.git /tmp/memory-hygiene
mkdir -p ~/.claude/skills && cp -R /tmp/memory-hygiene/plugins/memory-hygiene ~/.claude/skills/memory-hygiene
```

**Cursor (2.4+):**

```bash
# Per-project rule (most reliable)
mkdir -p .cursor/rules
# Copy SKILL.md content into .cursor/rules/memory-hygiene.mdc with alwaysApply: true

# Manual global install
git clone --depth 1 https://github.com/wan-huiyan/memory-hygiene.git /tmp/memory-hygiene
mkdir -p ~/.cursor/skills && cp -R /tmp/memory-hygiene/plugins/memory-hygiene ~/.cursor/skills/memory-hygiene
```

</details>

<img src="docs/readme/ducks-in-a-row.svg" width="100%" alt=""/>

<a id="comparison"></a>

## Proof: a tie

We planted 16 problems and 6 traps (notes that look wrong but are fine) in a made-up notes folder, then asked for a clean-up three ways.

| Run | Problems found | Causes nobody can re-check | Traps wrongly flagged |
|---|---|---|---|
| With this skill (3.5.1) | 16 of 16 | 5 of 5 | 0 of 6 |
| Plain "clean up my memory" request | 16 of 16 | 5 of 5 | 0 of 6 |
| Same plain request, told to check twice | 16 of 16 | 5 of 5 | 0 of 6 |

The skill did no better than a plain request on this folder. The five causes are part of the 16.

This is one run each, on made-up material. All three runs also had the tester's own standing instructions loaded, which already ask for a way to re-check any stated cause. So this does not show how a plain request does without such a rule.

The notes, the answer key, all findings and the score are in [`proof/`](proof/). `python3 proof/validate.py` checks that the key still matches the notes. Three findings also quoted the tester's own private instructions; those words were taken out on 23 December 2026, and nothing else in the findings was changed.

<img src="docs/readme/ducks-in-a-row.svg" width="100%" alt=""/>

## How It Works

| Phase | What happens |
|-------|-------------|
| **Discover** | Reads `CLAUDE.md`, `MEMORY.md`, the notes it points to, lessons, session files and ADRs, and `axioms.md` if you have one |
| **Report** | Lists the findings by severity, each with a suggested fix |
| **Approve** | You decide which fixes to apply |
| **Execute** | Applies the ones you approved: merges, moves, shortens, corrects links |
| **Verify** | Confirms `MEMORY.md` is under 200 lines, every note is indexed, no lesson or ADR number is used twice, and the fixes broke no reference |

<a id="what-you-get"></a>

## What It Audits

Besides the three checks at the top, it goes through each kind of file Claude Code keeps notes in.

<details>
<summary>The full list: 13 things it looks at</summary>

| Target | Checks |
|--------|--------|
| **Notes that explain an incident** | A cause that nobody can re-check and that is not marked "suspected"; an index line that names a different cause from the note it points to; two notes that explain one incident differently |
| **MEMORY.md**, Claude's own and any in the repository | Line count, content that belongs in its own file, links that lead nowhere |
| **Memory files** | Missing from the index, invalid frontmatter, broken references, relative dates such as "last week", contradicted by the code, overlap with another note |
| **Feedback notes** | Whether the rule has already been moved to your lessons or rules; untouched for over 30 days; contradicted by a later note |
| **Project and global lessons** | Duplicate numbers, the same lesson in both, lessons that contradict each other, lessons worth loading in every session, lessons worth sharing across projects |
| **CLAUDE.md** | Whether it tells Claude to read the whole lessons file instead of searching it |
| **Session files** | Old and long ones to shorten, ones that overlap, an archive over 200 lines |
| **ADRs** | Duplicate numbers, a number that differs from the file name, "supersedes" links that go one way only, missing Confirmation section, missing index file, gaps in the numbering |
| **Tables of codes and their meanings** | Rows that name no source. This one needs a script from [session-handoff](https://github.com/wan-huiyan/session-handoff); without it the report says the check was skipped |
| **`.claude/rules/`** | Rules whose `paths:` match no file in the project |
| **axioms.md** (optional) | More than 12 items; rules to add, merge or move out |
| **Phase templates** (optional) | Only if you have them or ask for them: project rules that differ from their template, missing templates |
| **Seven `docs/` folders** (optional) | Only if you ask, or if three or more of the seven are already there (misnamed ones count): decisions, runbooks, analysis, references, reviews, handoffs, deliverables. It finds loose files, misnamed or doubled folders (`handoff/` and `handoffs/`) and files in the wrong folder. It proposes the moves and you approve them one at a time |

Before it writes a new note it asks three things: would forgetting this cause a repeated mistake, is it something the code does not already show, and is it written down elsewhere?

</details>

## The Tiered Architecture

The skill sorts notes by how often Claude should load them: a few rules every time, topic files when needed, long archives only by searching. `axioms.md`, the tier names and the phase templates are its own conventions, not part of Claude Code. You can use the skill without `axioms.md` or templates.

<details>
<summary>The tiers, when a rule moves up or down, and the optional templates</summary>

| Tier | File | Budget | When loaded | Contains |
|------|------|--------|-------------|----------|
| **T0** | `axioms.md` | **≤12 items** (Cowan cap) | Every session | Universal + Role behavioral overrides |
| **T0** | `CLAUDE.md` | ~70 lines | Every session | Workflow rules, retrieval strategy |
| **T1** | `MEMORY.md` | ~40-80 lines (hard limit: 200 / 25KB) | Every session | One-line pointers to topic files |
| **T1-repo** (optional) | `MEMORY.md` in the repository itself | Same as T1 | Sessions in that repository | One-line pointers to files in the repository |
| **T1.5** (optional) | `.claude/rules/phase-*.md` | ~5 rules per file | **Auto on file match** | Phase-specific rules with `paths:` YAML frontmatter |
| **T2** | `feedback_*.md`, `reference_*.md` | ~50 lines each | On demand | Workflow reminders, key references |
| **T3** | `lessons.md`, `sessions_archive.md`, `handoffs/` | Unlimited | **grep only** | Full history, all lessons, session logs |

### Axiom Classification (three categories)

| Category | Definition | Location | Example |
|----------|-----------|----------|---------|
| **Universal** | Applies regardless of project or phase | `axioms.md` (always) | "Never fabricate data", "Bash PATH is stripped" |
| **Role** | Applies to all projects for this user's role | `axioms.md` (until role changes) | "No jargon in client materials" (agency DS) |
| **Phase** | Only relevant during specific project phases | **Phase templates** (auto on file match) if you use them, else `lessons.md` | "Current-vs-planned boundary" (data sourcing) |

### Promotion/Demotion Lifecycle

```
lessons.md (T3, grep only)
    ↓ Fires in 2+ sessions without being queried (two-incident rule)
axioms.md (T0, ≤12 items)  ←── Promotion criteria: default wrong + silent failure + recent
    ↓ Dormant 20+ sessions OR caught by tooling OR subsumable
    ├── DEMOTE → back to lessons.md (T3)
    └── PHASE  → ~/.claude/templates/phase_*.md → .claude/rules/ (T1.5), if you use templates
```

**Capacity enforcement**: Hard cap of 12 items (Cowan 2001: 3-4 chunks × 3 items/chunk). Every new promotion past 12 requires a demotion or merge.

**Agency-aware staleness**: For consultants/agency workers who cycle through projects, staleness is measured across the user's portfolio (calendar time), not within one project (session count). A rule dormant in THIS project may fire immediately in the next client engagement.

### Phase Templates (optional)

A stock setup has none, and the skill does not ask you to. If you use them or ask for them, these are the global templates at `~/.claude/templates/` — reusable across all client projects:

| Template | Key rules | Auto-trigger paths |
|----------|-----------|-------------------|
| `phase_onboarding.md` | "Building on, not replacing"; learn terminology | Manual `@import` |
| `phase_data_sourcing.md` | Current-vs-planned; provenance; spot-check | `data/**`, `scripts/fetch_*` |
| `phase_analysis.md` | Permutation before reporting; effect sizes | `webapp/ci/**`, `scripts/submit_*` |
| `phase_deliverables.md` | No jargon; probability framing; consistency | `deliverables/**`, `docs/client_*` |
| `phase_code_review.md` | Fix one + grep siblings; functional tests | All code files during review |

**New project setup:**
```bash
# Option A: Path-scoped (automatic)
cp ~/.claude/templates/phase_*.md new-project/.claude/rules/
# Edit paths: in each file to match project structure

# Option B: @import (manual swap)
# In project CLAUDE.md:
@~/.claude/templates/phase_data_sourcing.md
```

</details>

## File Format Conventions

<details>
<summary>What the skill expects in 5 kinds of file</summary>

- **axioms.md**: Short behavioral overrides grouped by theme. Each rule references the source lesson number. Target ~50 lines.
- **MEMORY.md**: No frontmatter. One-line index entries under semantic sections. Target ~40 lines.
- **Memory files**: YAML frontmatter with `name`, `description`, `type` (user/feedback/project/reference)
- **Lessons**: `### N. Title` with `**Pattern:**` and `**Rule:**` sections
- **ADRs**: `NNNN-kebab-case.md` with `# ADR-NNNN: Title`, Status/Context/Decision sections

</details>

## Limitations

- Does not validate the *content quality* of memories or lessons — only structural issues and staleness
- Does not automatically determine whether a cross-file duplicate should live in global vs project (asks the user)
- Does not renumber all lessons sequentially (that would break external references) — only fixes collisions
- Axioms promotion candidates are flagged but require user approval — never auto-promotes
- Stale memory files are flagged but never auto-deleted — user must confirm
- Codebase contradiction detection requires package.json/requirements.txt or similar manifests

<img src="docs/readme/ducks-in-a-row.svg" width="100%" alt=""/>

## Inspired By

The tiers and the rules for moving a lesson up or down come from ten papers and articles; some of the checks come from seven other projects.

<details>
<summary>All 17 sources, and what each one gave</summary>

### Academic foundations (v3.0)

The tiered architecture, phase templates, and promotion/demotion lifecycle are grounded in:

- **Liu et al. (2024)** ["Lost in the Middle"](https://arxiv.org/abs/2307.03172) — accuracy can drop by more than 20% when the answer sits in the middle of the context (GPT-3.5-Turbo, multi-document questions; TACL, Stanford/Meta AI). Motivates small T0.
- **EMNLP 2025** ["Context Length Alone Hurts"](https://arxiv.org/abs/2510.05381) — Performance degrades even with perfect retrieval. Confirms the problem persists in 2025.
- **Chroma (2025)** ["Context Rot"](https://research.trychroma.com/context-rot) — 18 production models all degrade with context length. Breaking point is unpredictable.
- **Cowan (2001)** "The Magical Number 4" — Working memory is ~4 chunks → 12-item axiom cap (3 items × 4 chunks).
- **Sweller (1988)** Cognitive Load Theory — Extraneous load competes with task-relevant processing.
- **Lewis et al. (2020)** [RAG](https://arxiv.org/abs/2005.11401) — Selective retrieval outperforms preloading. T3 grep = lightweight RAG.
- **Lunney & Lueder (2017)** [Google SRE Postmortems](https://www.usenix.org/publications/login/spring2017/lunney) — Two-incident rule for runbook promotion; "would it recur silently?" demotion test.
- **Fiedler et al. (2018)** [Intentional Forgetting](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.00051/full) — Demotion = removing retrieval cues, not deletion.
- **Markus (2001)** "Toward a Theory of Knowledge Reuse" — Push vs pull: pure push risks overload. Pull surfaces knowledge at moment of need.
- **Nygard (2011)** [ADRs](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — "Nobody ever reads large documents, either."

### AI agent memory systems (v2.0)

- [OpenViking](https://github.com/volcengine/OpenViking) (ByteDance) — L0/L1/L2 tiered context loading, filesystem paradigm, auto-compression
- [MADR 4.0](https://adr.github.io/madr/) — Confirmation section, structured pros/cons, YAML frontmatter, status lifecycle
- [claude-memory-skill](https://github.com/SomeStay07/claude-memory-skill) — Three-question quality gate, codebase contradiction detection
- [Cog](https://github.com/marciopuga/cog) — Hot/warm/glacier memory tiers, /housekeeping and /reflect skills
- [Cursor Memory Bank](https://github.com/vanzan01/cursor-memory-bank) — Stability-axis organization pattern
- [MemOS](https://arxiv.org/abs/2507.03724) (Jul 2025) — Three-tier memory hierarchy formalization
- [Zep/Graphiti](https://arxiv.org/abs/2501.13956) (Jan 2025) — Temporal knowledge graph, contradiction invalidation

</details>

See [docs/research-best-practices.md](docs/research-best-practices.md) for the full research synthesis and [docs/openviking-assessment.md](docs/openviking-assessment.md) for the detailed OpenViking comparison.

## Version History

<details>
<summary>13 versions, newest first</summary>

| Version | Date | Changes |
|---------|------|---------|
| 3.6.1 | 2026-12-26 | Two statements in `SKILL.md` corrected against their sources: what happens to a `MEMORY.md` over the limit, and how much worse models use the middle of a long text. The checks did not change |
| 3.6.0 | 2026-12-24 | Phase templates and the seven-folder `docs/` layout are optional: checked only if you ask or already have them, and `~/.claude/templates/` is no longer created unasked. The README and plugin descriptions lead with the three main checks and the tie |
| 3.5.2 | 2026-12-23 | Having no `axioms.md` is no longer reported as Critical: the file is optional. Adds a small proof run in `proof/`, which came out as a tie |
| 3.5.1 | 2026-12-23 | README fixes: the example no longer proposes more than 12 axioms, and the copy-install lines now put `SKILL.md` where Claude Code looks for it. `SKILL.md` points at the research notes in this repo |
| 3.5.0 | 2026-08-07 | Mechanism-claim integrity (§1k): flags incident memories that state a cause with no way to check it again |
| 3.4.0 | 2026-08-06 | Fixed the cross-plugin script lookup in §1i — `label_audit.py` was reached through the `~/.claude/skills/session-handoff/` root alone, which does not exist on a plugin install, so the label-table check silently did nothing while the audit still read clean. It now resolves across `$CLAUDE_PLUGIN_ROOT`, `~/.claude/skills/`, and the plugin cache (version-ranked), and a miss is reported as a skipped check naming every path tried instead of a bare "not installed" |
| 3.3.0 | 2026-05-15 | Label-table integrity audit (§1i) — catches fabricated code→label tables in `lessons.md` / `feedback_*.md` / `reference_*.md`; project `docs/` taxonomy audit & migration (§1j) — 7-bucket canonical taxonomy defined here as source-of-truth, with review-first `git mv` migration branch |
| 3.2.0 | 2026-05-15 | In-repo `MEMORY.md` tier detection (§1a2) — scans both auto-memory and in-repo `MEMORY.md` (project root or `docs/`), reported as separate T1 / T1-repo tiers in the audit |
| 3.1.0 | 2026-04-24 | Feedback lifecycle detection (§1c2) — classifies each `feedback_*.md` as Incorporated / Pending / Dormant / Superseded and emits a `feedback_incorporation_rate` metric for downstream consumers |
| 3.0.0 | 2026-04-15 | Phase template system (T1.5 path-scoped rules, `~/.claude/templates/`), three-category axiom classification (Universal/Role/Phase), 12-item Cowan cap with structured promotion/demotion lifecycle, agency-aware staleness detection, 2025 research updates (EMNLP, Chroma Context Rot) |
| 2.1.0 | 2026-04-10 | Axioms tier (T0 behavioral overrides), promotion criteria, CLAUDE.md retrieval strategy audit, "Lost in the Middle" awareness, academic foundations |
| 2.0.0 | 2026-03-31 | Tiered loading audit, session compression, staleness detection, ADR best practices, writing quality gate, cross-project scope review |
| 1.0.0 | 2026-03-31 | Initial release — audit + fix workflow for MEMORY.md, lessons, ADRs |

</details>

## License

MIT

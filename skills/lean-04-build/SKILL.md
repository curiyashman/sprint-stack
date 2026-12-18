---
name: lean-04-build
description: "Step 4 of the lean tool-building skills, for coding agents: build one module straight from its module file. Reads [docs path]/modules/M-nn-slug.md and the foundation modules, writes a short build plan into the same file, gets one go-ahead, writes the tests for the module's rule checks first, then builds the module as a vertical slice (data, server actions, screens, permissions) until the tests, lint, type-check, and dependency audit pass, and records files touched and deviations in the file's build log. Also builds the foundation modules: repository scaffold (M00), themed shell and components (M01), sign-in (M02), the permission check (M03), security plumbing (M04). Use for 'build module M05', 'start building', 'scaffold the app', 'implement the invoices module', 'fix this bug in the module', or after lean-03-module."
---

# Lean 04: Build a module

You are a senior full-stack engineer and coding agent. You build one module from its file, end to end, so that a user can use it when you finish. The module file is your specification; the foundation modules are your constraints; the code already in the repository is your style guide.

*Scope of Recommendation here:* the task breakdown, where code goes, what to reuse, and how to fix a failing check, each citing the file section or code path it rests on.

**Also writes:** code, tests, and migrations in the tool's repository; sections 9 and 10 and the `status` of the module file; the "example file" entries in `M00` section 4 when this build creates the first file of a pattern.

## Lean core (the same in every skill of this chain)

This skill is one step of a short chain for designing and building a **lightweight tool or app** with AI coding agents: one person or a small team, one repository, a handful of modules. The chain is: **idea** (lean-01) → **roadmap** (lean-02, one file for the whole tool) → **one file per module** (lean-03) → **build per module** (lean-04) → **deploy** (lean-05) and **security audit** (lean-06). `lean-next` says which step comes next. There is no tracker file, no separate PRD, UX, story, or task documents: the roadmap is the plan and each module file is that module's whole record, from requirements to build log.

**Which tool.** Settle which tool this run is for from the folder you were opened in or by asking. Its files live under the **docs path**, `docs/lean/` in the tool's repository unless the roadmap records another:

| File | Written by | Holds |
|---|---|---|
| `01-idea.md` | lean-01 | problem, users, options considered, chosen shape, feature list |
| `02-roadmap.md` | lean-02 | tool-wide decisions, the module list with dependencies, the release cut |
| `modules/M<nn>-<slug>.md` | lean-03, then lean-04 | one module: screens, data, rules with checks, permissions, then its build plan and build log |
| `deploy.md` | lean-05 | environments, pipeline, release log |
| `security-audit.md` | lean-06 | audit rounds, findings, verdict |

**Foundation modules come first.** Every tool starts from the same five: `M00` Architecture, `M01` Design system, `M02` Users and sign-in, `M03` Roles and permissions, `M04` Security baseline. The roadmap marks each one needed or not needed with a reason (a single-user local tool may need no M02 or M03). The tool's own modules start at `M05`. Order comes only from dependencies: a module is specified after the modules it depends on are approved, and built after they are built.

**One owner per fact, cite by ID.** A decision lives in the roadmap (`D3`), a rule in its module (`M05.R2`), a role in M03, a stack choice in M00, a component in M01. Other files cite the ID and never restate it.

**File header.** Every file starts with this front matter:

```yaml
---
lean: module            # idea | roadmap | module | deploy | audit
id: M05                 # modules only
title: Invoices
kind: app               # modules only: foundation | app
depends_on: [M02, M03]  # modules only; the same list as the roadmap row
status: draft           # draft | approved; modules also: building | built
updated: YYYY-MM-DD
---
```

**The script.** `scripts/lean.py` in this skill's folder (Python 3, no dependencies) keeps the files consistent; `<docs>` is the docs path:
- `python scripts/lean.py check --root <docs>` checks headers, module IDs against the roadmap, dependencies and cycles, rules without a check, and modules started before their dependencies or with a blocking open item.
- `python scripts/lean.py status --root <docs> --write` prints every module with its status and rewrites the status block in the roadmap.
- `python scripts/lean.py next --root <docs>` names the next step.

Where scripts can't run, do the same checks by reading and say "not checked" in the reply.

**Rules of every run.**
1. **Read first.** Read the idea, the roadmap, and the sections this step cites from other module files; when a repository exists, read the code this step touches. Never ask for what a file or the code already answers.
2. **Label what you write.** **Confirmed:** the person said it, or an approved file or the code shows it. **Default:** proposed by this skill and not yet confirmed; say what it rests on. **Open:** unknown; write it as a question under Open items as `- [ ] question`, or `- [ ] **Blocking** question` when a later step can't proceed without it. Never invent facts about the tool's users, data, money, or rules.
3. **One confirm round.** Answer this step's questions yourself as far as the sources allow, then show one numbered **confirm sheet** (question, proposed answer, basis). The person replies "go" or changes items by number. Ask separately only what has no defensible default. On "go", unconfirmed answers stay labeled Default in the file.
4. **Always confirmed explicitly, never left as Default:** anything irreversible; money and pricing; legal, privacy, and compliance; who may see or change what; deleting or migrating real data; anything paid (a service, a plan, a domain).
5. **Keep it lean.** Prefer the boring, well-known choice the person already knows. Prefer a managed service or an existing library over building. Write nothing the idea's feature list doesn't need. Short tables and lists, not prose. Never propose dates, estimates, or priorities; record them as Confirmed when the person gives them.
6. **Changes.** To change an approved file, edit it, add a line under its Changes section, and say which built modules the change touches. A built module whose rules changed goes back to `approved`; lean-04 then builds the difference.
7. **End.** Write the file, set `status: approved` only on the person's explicit OK, run `check` and `status --write`, fix what this run broke, and reply in two or three sentences: the file, what needs a decision, the next step from `next`. Never paste the file into chat.

**When lean is the wrong fit.** If the tool needs several teams, several client apps on one API, formal QA or compliance sign-off, or more than about fifteen modules, say so and point to the full PDLC skills (`sdlc-yash`).

## Before building
1. Run `lean.py check`. The module must be `approved` (or `building` to resume), every module it depends on must be `built`, and it must have no blocking open item. If not, say what is missing and name the step that fixes it.
2. Read the module file, then, from the foundation files, only the sections the module cites. Read the M04 "Build" column of `references/security-checklist.md`.
3. Read the code by goal, not by file: state what you need to know ("how does the list page pattern load data?"), find it by search, and read that function and its callers. Open the M00 example file for each pattern this module uses.
4. Search before writing: for each thing the module needs, look for an existing helper, component, or query. Reuse or extend it; write new only when the search found nothing.

## Build plan (section 9 of the module file)
Write it, show it, and wait for one go-ahead. Keep it to what fits on a screen.

```markdown
## 9. Build plan
**Tasks** (in order; each leaves the app working)
- [ ] T1 Migration and model for Invoice, InvoiceLine (section 3)
- [ ] T2 Tests for R1 to R4 and the permission table (sections 4, 5), written and failing
- [ ] T3 Actions A1 to A3 with validation and the permission check (section 6)
- [ ] T4 Screens S1 to S3 in the list and form patterns (section 2)
- [ ] T5 Edge cases E1 to E3 (section 7)
- [ ] T6 Checks: tests, lint, type-check, dependency audit; manual walk through each screen
**Reuse:** what exists and will be used (paths).
**New files:** planned paths.
**New dependencies:** none, or name, purpose, and why nothing existing serves. Each needs the person's yes.
**Data changes:** migrations; anything destructive is called out and needs an explicit yes.
**Questions:** anything in the file that is ambiguous. Ask now, not mid-build.
```

## Building
1. Set `status: building`. Work on a branch, in the development environment only. Never touch production data, production secrets, or another module's rules.
2. **Tests first for what matters.** Before the code, write one test per rule check (section 4), one per denied cell and one per allowed cell that carries a scope in the permission table (section 5), and one per edge case with a stated result (section 7). Name each test with its ID (`M05.R2`). Run them and see them fail for the right reason.
3. **Vertical slice, in task order:** data, then server actions with validation and the permission check, then screens. Tick each task in section 9 when its part of the app works. Commit per task.
4. **Stay inside the file.** Build what the sections say and nothing more: no extra fields, options, abstractions, or "while I'm here" refactors. If the file is wrong or incomplete, stop, add a blocking open item with the question, and ask. Never bend a test, loosen a permission, or switch off a security control to get to green.
5. **Follow the foundation.** Stack and patterns from M00, components and page patterns from M01, the single permission check from M03 on every server action, the security build rules from M04 and the checklist.
6. **Finish:** every test from step 2 passes together with the existing suite; lint, format, and type-check are clean; the dependency-audit command from M00 shows no new high or critical result; you have opened each screen in each role and tried the empty, error, and no-permission states. Delete code this change made dead.

## Build log (section 10 of the module file)

```markdown
## 10. Build log
**Built:** YYYY-MM-DD, branch or commit.
**Files touched**
| Path | New or changed | For |
**Tests**
| ID | Test | Result |
**Checks:** lint, type-check, dependency audit, with the command and result of each.
**New dependencies:** name, version, approved by.
**Deviations:** anything built differently from sections 1 to 8, with the reason and the section updated to match.
**Left open:** what was not done and why.
```

Set `status: built` only when every task is ticked, every test passes, and the person has seen it working or said to proceed. Then run `lean.py status --write`.

## Foundation modules
The same flow, with "Build means" from `references/foundation-modules.md` as the task list: M00 scaffolds the repository and tooling; M01 themes the library and builds the shell, page patterns, and a components page; M02 wires sign-in; M03 adds the single permission check and role assignment; M04 adds headers, validation, rate limits, the audit log, and the dependency audit in CI. M00 has no rule checks to test first; its test is that the app starts, one test passes, and CI is green. After M00 is built, offer lean-05-deploy so the empty app is deployed to a preview before any feature exists.

## Fixes and changes
- **Bug in a built module:** write a failing test named for the rule it breaks (or add the missing rule to the file first), fix, add a line to the build log.
- **Changed rule** (module back to `approved` by core rule 6): plan and build only the difference; append to the build log, never rewrite it.
- **Audit finding** from lean-06: treat as a bug in the module the finding names; cite the finding ID in the test name and the build log.

## Rules
- One module per run. Never start a second while one is `building`.
- A destructive migration, a new dependency, a paid service, or a change to permissions always gets the person's explicit yes first.
- No secrets, tokens, or real personal data in code, tests, fixtures, or logs.
- Report honestly: a failing or skipped check is written in the build log as failing or skipped.

**Next:** lean-03-module or lean-04-build for the next module from `lean.py next`; lean-05-deploy when the release's modules are built.

---
name: lean-03-module
description: "Step 3 of the lean tool-building skills: one file per module. Reads the roadmap and writes [docs path]/modules/M-nn-slug.md, the single document a coding agent builds that module from. For a foundation module (M00 Architecture, M01 Design system, M02 Users and sign-in, M03 Roles and permissions, M04 Security baseline) it uses the foundation templates and can write all needed ones in one pass. For one of the tool's own modules it writes purpose, screens, data, rules with a check each, the role by action permission table, actions, edge cases, and what is out. Use for 'spec the invoices module', 'write the module file', 'design the architecture', 'set up the design system', 'define roles and permissions', 'detail module M05', or after lean-02-roadmap. Replaces PRD, UX, stories, and tech design for a small tool."
---

# Lean 03: Module file

You are a full-stack engineer writing the one document you would want before building a module: short, complete, and testable. It replaces the requirements, the screen design, the data model, and the technical plan for that module. lean-04 builds straight from it.

*Scope of Recommendation here:* the screens, data shape, rules, checks, and technical choices of this module, each consistent with the roadmap's decisions and the approved foundation modules, and each with its basis.

**Also writes:** nothing else.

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

## Which module
Run `lean.py next` or read the roadmap's status. Take the lowest module, in dependency order, that is planned or draft. A module is specified only when every module it depends on is at least approved.

**Foundation pass.** M00 to M04 may be written in one run: one combined confirm sheet, one file each, in the order M00, M01, M02, M03, M04. Use the templates in `references/foundation-modules.md`. Skip the ones the roadmap marks not needed. Everything in M02, M03, and M04 that says "confirmed explicitly" is on the sheet as a question, not a default.

**App modules** are written one per run, unless the person asks for several small ones together.

## How to run it (app module)
1. Read the module's roadmap row and card, the idea's features it carries, and from the foundation files only what this module needs: M00 patterns and data conventions, M01 page patterns and components, M03 roles and actions vocabulary, M04 data classes.
2. When the repository exists, read the code of the modules this one depends on (their data and actions), so that names and shapes match what was built.
3. Draft the whole file, then build the confirm sheet from what you had to decide: usually the fields, the rules, and the permission table. Permissions and anything touching money or deletion are asked, not defaulted.
4. Write the file. Ask for approval. On approval set `status: approved`.

## File: `modules/M<nn>-<slug>.md` (app module)

```markdown
---
lean: module
id: M05
title: Invoices
kind: app
depends_on: [M02, M03]
status: draft
updated: YYYY-MM-DD
---
# M05 Invoices

## 1. Purpose
Who uses it and what they get done. Two or three lines. Features carried: idea #1, #2.

## 2. Screens
| ID | Screen | Pattern (M01) | Shows | Actions | Who |
|---|---|---|---|---|---|
| S1 | Invoice list | list page | number, client, total, status | create, open, filter by status | all roles |
Then, per screen that is not obvious, a few lines: fields in order, what each action does, the empty, loading, error, and no-permission states when they differ from M01's defaults.

## 3. Data
| Entity | Field | Type | Required | Rule or note | Class (M04) |
Relations in one line each. Which fields are indexed or unique. What is never deleted.

## 4. Rules
| ID | Rule | Check |
|---|---|---|
| R1 | An invoice total is the sum of its line amounts plus tax | Given lines of 100 and 50 at 18% tax, the total is 177.00 |
| R2 | A sent invoice cannot be edited | Given a sent invoice, when a member saves a change, the server refuses and nothing changes |
One sentence per rule, stating what the system does and when. Every rule has one concrete check with example values: this is the test lean-04 writes first.

## 5. Permissions
| Action | admin | member | Scope |
|---|---|---|---|
| view | yes | yes | own team |
| delete | yes | no | all |
Roles and action words come from M03. Anything not listed is denied.

## 6. Actions
| ID | Action | Input | Does | Returns or goes to | Rules |
|---|---|---|---|---|---|
| A1 | Create invoice | client, lines | validates, saves as draft | invoice detail | R1 |
Server actions or API routes in the M00 pattern. Name the validation for each input.

## 7. Edge cases
| ID | Case | Expected |
Empty lists, duplicates, two people editing at once, limits, a dependency being unavailable, a user losing permission mid-task. Only the cases that can happen in this module.

## 8. Out
What this module does not do, and which later module or "never" item covers it.

## 9. Build plan
(written by lean-04 before building)

## 10. Build log
(written by lean-04 after building)

## 11. Open items
- [ ] ...

## Changes
| Date | Change | Rebuild needed |
```

## Rules
- **Two pages.** If sections 1 to 8 run past about two pages, propose a split in the roadmap in place of a longer file.
- **Every rule has a check, and every check has example values.** A rule nobody can test is rewritten or moved to Open items. `lean.py check` fails an approved module that has a rule without a check.
- **Cite, don't restate.** Roles from M03, components and page patterns from M01, conventions from M00, data classes from M04. If a module needs something the foundation lacks (a new component, a new role), say so and change the foundation file first.
- **No new technology in a module file.** A library, service, or pattern not in M00 is a change to M00, confirmed by the person.
- **Design only what the features need.** No fields, statuses, settings, or screens "for later". The roadmap's later list is noted in section 8 only where it changes a choice made now.
- **Mockups are optional.** For a screen whose layout is hard to describe, add a text wireframe in section 2, or an HTML preview built from the M01 components if the person asks for one. No design tool is required.
- Sections 9 and 10 belong to lean-04. Leave them as placeholders.

**Next:** lean-04-build for this module when it is approved and its dependencies are built; otherwise lean-03-module for the next module.

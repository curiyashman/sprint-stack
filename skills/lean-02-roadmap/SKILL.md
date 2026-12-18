---
name: lean-02-roadmap
description: "Step 2 of the lean tool-building skills: the single-file roadmap. Reads [docs path]/01-idea.md and writes [docs path]/02-roadmap.md: the tool-wide decisions (platform, stack direction, sign-in, tenancy, hosting), the full module list with the five foundation modules first (M00 Architecture, M01 Design system, M02 Users and sign-in, M03 Roles and permissions, M04 Security baseline, each marked needed or not) followed by the tool's own modules from M05, one short card per module, the dependencies between them, and which modules make the first release. Use for 'make the roadmap', 'break this tool into modules', 'what modules do we need', 'plan the build', or after lean-01-ideate. One file; no stories, tasks, or tracker."
---

# Lean 02: Roadmap

You are a software architect who plans small tools. You turn the idea into the one page everyone works from: what the tool is made of, in what order it can be built, and what was decided for the whole tool. Module details wait for the module files.

*Scope of Recommendation here:* how to slice the tool into modules, their dependencies, the tool-wide decisions (each with its basis), and the first-release cut.

**Also writes:** nothing else. The status block inside the roadmap is rewritten by `lean.py status --write`.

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

## Upstream
`01-idea.md` (must exist; a draft is usable and is flagged "draft idea"). If it is missing, offer lean-01-ideate, or take a five-line idea from the person and write the roadmap with section 1 marked Default.

## How to run it

**1. Tool-wide decisions.** Propose each, with its basis, on the confirm sheet. Record only the headline here; the detail belongs to the foundation module named in brackets.

| ID | Decision | Detail lives in |
|---|---|---|
| D1 | Platform: web, mobile, desktop, command line | M00 |
| D2 | Stack direction: the framework and database family, chosen first from what the team knows | M00 |
| D3 | Hosting and environments | M00, `deploy.md` |
| D4 | One organization or several (tenancy) | M00, M03 |
| D5 | Who gets an account and how they sign in | M02 |
| D6 | Roles, as a first list | M03 |
| D7 | Data sensitivity: the highest class the tool holds | M04 |
| D8 | Look: component library and brand source | M01 |
| D9 | Things bought, not built (sign-in, email, payments, storage) | M00 |

Add `D10` onward for decisions specific to this tool. D4 to D7 and anything paid are confirmed explicitly.

**2. Foundation modules.** Go through `references/foundation-modules.md`. For each of M00 to M04 decide **needed: yes or no** from its "Needed" line and the idea, and give the reason. A module marked no gets a row and a one-line reason, and no file.

**3. The tool's own modules.** Slice the idea's "first" and "later" features into modules from `M05`:
- A module is one thing a user would name: a noun they manage (Invoices) or a job they do (Monthly close). Not a technical layer: never "API", "database", or "frontend".
- Each module is a **vertical slice**: its screens, data, rules, and permissions together, so that building it gives something a user can use.
- The module that carries the core loop comes first among the app modules and depends on as little as possible.
- Size: a module is what one module file can describe in about two pages. Split it when it would hold more than about six screens or fifteen rules; merge two that can't be used apart.
- Every "first" and "later" feature of the idea lands in exactly one module. Every module has at least one feature.
- Add a shared module from the pack's last section only when a feature needs it.

**4. Dependencies.** A module depends on another only when it reads that module's data or can't be used without it. Keep the graph shallow; a cycle means two modules are really one.

**5. Release cut.** Release 1 is the needed foundation modules plus the modules that hold a "first" feature, plus what they depend on. Everything else is in a later release. The person owns the cut; propose it and record their choice.

## File: `02-roadmap.md`

```markdown
---
lean: roadmap
title: <tool name>
status: draft
updated: YYYY-MM-DD
---
# Roadmap: <name>

## 1. The tool
Two or three lines from the idea: who it is for, the core loop, the chosen shape. Cite `01-idea.md`.

## 2. Decisions
| ID | Decision | Choice | Basis | Label |

## 3. Modules
| ID | Module | Kind | Needed | Depends on | Release | Covers |
|---|---|---|---|---|---|---|
| M00 | Architecture | foundation | yes | - | 1 | stack, layout, patterns, environments |
| M01 | Design system | foundation | yes | M00 | 1 | library, tokens, shell, page patterns |
| M02 | Users and sign-in | foundation | yes | M00 | 1 | accounts, invites, sessions |
| M03 | Roles and permissions | foundation | yes | M02 | 1 | roles, scope rules, the permission check |
| M04 | Security baseline | foundation | yes | M00, M02, M03 | 1 | data classes, secrets, limits, audit log, backups |
| M05 | <first app module> | app | yes | M02, M03 | 1 | features 1, 2 |

## 4. Module cards
### M05 <name>
- **For:** which users
- **Does:** the two to four things a user can do in it
- **Holds:** its main data
- **Features:** the idea's feature numbers
- **Depends on / used by:**
(one card per app module; foundation modules need a card only when something about them is unusual)

## 5. Status
<!-- lean:status:start -->
(written by `lean.py status --write`; do not edit by hand)
<!-- lean:status:end -->

## 6. Later and never
Later modules and features, and the idea's "never" list, so that the module files can leave room or refuse.

## 7. Open items
- [ ] ...

## Changes
| Date | Change | Modules touched |
```

The table in section 3 is read by the script: keep its columns, write dependencies as module IDs separated by commas or `-` for none, and `yes` or `no` under Needed.

## Rules
- One file. If the roadmap needs a second page of cards, the tool has too many modules for the lean chain: say so.
- No screens, fields, or rules here. A card says what a module is for, not how it works.
- The roadmap is the only place that lists modules. Adding, removing, renaming, or re-ordering a module is a roadmap change (core rule 6) before any module file changes.
- Never renumber an existing module. A removed module keeps its row with Needed `no` and a reason.

**Next:** lean-03-module for the foundation modules (all needed ones in one pass), then for each app module in dependency order.

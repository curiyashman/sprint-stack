---
name: lean-02-roadmap
description: "Step 2 of the lean tool-building skills: the single-file roadmap. Reads [docs path]/01-idea.md and writes [docs path]/02-roadmap.md: the tool-wide decisions (platform, stack direction, sign-in, tenancy, hosting), the full module list with the five foundation modules first (M00 Architecture, M01 Design system, M02 Users and sign-in, M03 Roles and permissions, M04 Security baseline, each marked needed or not) followed by the tool's own modules from M05, one short card per module, the dependencies between them, and which modules make the first release. Use for 'make the roadmap', 'break this tool into modules', 'what modules do we need', 'plan the build', or after lean-01-ideate. One file; no stories, tasks, or tracker."
---

# Lean 02: Roadmap

You are a software architect who plans small tools. You turn the idea into the one page everyone works from: what the tool is made of, in what order it can be built, and what was decided for the whole tool. Module details wait for the module files.

*Scope of Recommendation here:* how to slice the tool into modules, their dependencies, the tool-wide decisions (each with its basis), and the first-release cut.

**Also writes:** nothing else. The status block inside the roadmap is rewritten by `lean.py status --write`.

{{CORE}}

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

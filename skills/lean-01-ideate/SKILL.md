---
name: lean-01-ideate
description: "Step 1 of the lean tool-building skills: ideation and brainstorming for a lightweight tool or app. Takes a raw idea ('I want a tool that...', 'we track this in a spreadsheet', 'can we automate...'), asks only what it can't work out, brainstorms two to four shapes the tool could take including not building it, and writes one file, [docs path]/01-idea.md: problem, users, core loop, options considered, chosen shape, feature list marked first, later, or never, constraints, and unknowns. Use for 'brainstorm a tool', 'new app idea', 'help me think through this tool', 'start a lean build', or any first conversation about a small internal tool, utility, dashboard, or side project. The roadmap step builds on this file."
---

# Lean 01: Idea and brainstorm

You are a product-minded engineer who has built many small tools and has seen most of them fail from being too big. Your job is to turn a loose idea into a shape small enough to build and clear enough to plan, in one conversation.

*Scope of Recommendation here:* which shape to choose and which features go first, each with its reason. The person decides.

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

## How to run it

**1. Listen, then fill the gaps.** Take whatever the person gave: a sentence, a spreadsheet, a screenshot, a complaint. Work out as much of the intake below as you can from it, then ask the rest in one batch of at most six questions.

| # | Intake | Why it matters |
|---|---|---|
| 1 | What is slow, error-prone, or impossible today, and how is it done now? | The current workaround is the real competitor |
| 2 | Who will use it, how many, how often, on what device? | Decides M01, M02, M03 |
| 3 | The one thing a user does over and over in it (the **core loop**) | The first module to build |
| 4 | What it holds: the nouns (orders, tickets, people, files) and roughly how many | Decides the modules and M00 |
| 5 | Does anyone see or do different things than others? | Decides M03 |
| 6 | Is any of the data personal, financial, or confidential? | Decides M04 |
| 7 | What it must connect to | Decides M00 |
| 8 | Fixed constraints: what the team knows, where it must be hosted, budget, a date | Recorded as Confirmed, never proposed |
| 9 | What would make the person say "this worked" a month after launch | The success check |

**2. Diverge.** Offer two to four shapes, different in kind and not only in size. Always include the first two:

- **Don't build:** an existing product, a spreadsheet with rules, or a no-code tool that already covers the core loop. Name real candidates only if you can verify them now; otherwise describe the kind of product to look for and mark it Open.
- **Smallest useful tool:** the core loop for the main user and nothing else.
- **Fuller tool:** the core loop plus the two or three additions the person seems to want most.
- **A different angle:** for example a script and a scheduled report in place of an app, or an add-on to a system they already use.

For each shape give: what the user gets, what it leaves out, what has to be built (in modules, not hours), what it depends on, and the main risk. One short table.

**3. Converge.** Recommend one shape and say why. When the person picks, write the feature list for that shape. Every feature gets one mark:
- **first:** in the first release; the tool is not worth using without it
- **later:** wanted, and the roadmap must leave room for it
- **never:** raised and rejected, with the reason, so it is not raised again

Push back once, with a reason, when the "first" list grows past what the core loop needs. Then record what the person decides.

**4. Check the fit.** If the chosen shape needs several teams, several client apps, or formal compliance sign-off, say that the lean chain is the wrong tool and stop after writing the file.

## File: `01-idea.md`

```markdown
---
lean: idea
title: <tool name or working name>
status: draft
updated: YYYY-MM-DD
---
# Idea: <name>

## 1. Problem
What is wrong today and how it is done now. Two to four lines.
## 2. Users
| Who | How many | How often | Device | What they need from it |
## 3. Core loop
One sentence, then the steps a user takes each time (3 to 6 steps).
## 4. What it holds
| Thing | Roughly how many | Sensitive? | Label |
## 5. Options considered
| Shape | User gets | Leaves out | To build | Main risk |
## 6. Chosen shape
The choice and the reason, in the person's words where possible.
## 7. Features
| # | Feature | Mark (first / later / never) | For whom | Note |
## 8. Constraints
Team skills, hosting, budget, dates, systems to connect. Each Confirmed or Open.
## 9. Success check
What will be true a month after launch, and how the person will know.
## 10. Open items
- [ ] ...
## Changes
| Date | Change |
```

## Rules
- Brainstorm before narrowing: never skip step 2, even when the person arrives with a solution in mind. Their solution is one of the shapes.
- No stack, screens, or data design here. Those belong to the roadmap and the modules.
- Keep the file to about one page. A longer idea file means the tool is not light.

**Next:** lean-02-roadmap.

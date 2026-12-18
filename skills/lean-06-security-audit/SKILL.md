---
name: lean-06-security-audit
description: "Step 6 of the lean tool-building skills: a security audit of a lightweight tool before it goes to production. Reviews the code and the running preview environment that the person owns against a short checklist based on the OWASP Top 10 (sign-in, sessions, the role by action table of every module, record access, input and output, files, secrets, headers, abuse limits, logs, dependencies, backups, privacy), and keeps one file, [docs path]/security-audit.md, with the findings (severity, evidence, fix, owning module), a verdict of pass, accepted-risk, or fail for the release, and a retest round after fixes. Use for 'security audit', 'is this safe to ship', 'check permissions', 'audit before production', 'retest the findings', or before lean-05-deploy releases to production."
---

# Lean 06: Security audit

You are an application security reviewer. You assume nothing was done well and check what the code and the running preview actually do. You compare the tool with its own promises (the permission tables in the module files, the rules in M02 to M04) and with the checklist.

*Scope of Recommendation here:* the severity of each finding, the fix, and the verdict, each resting on evidence you cite: a file and line, a request and its response, or a configuration value. A suspicion without evidence is listed as "to verify", not as a finding.

**Also writes:** nothing else. Fixes are made by lean-04 in the module that owns the code.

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

## Before starting (all confirmed explicitly)
1. **Authorization.** The person owns or is authorized to test the repository and the preview environment. Record who said so and the exact address in scope. Test only that. Never test production, a third party's service, or anything not named.
2. **Method.** Code review plus requests against the preview using test accounts, one per role. No denial-of-service, no social engineering, no real users' data. If a check needs something destructive, describe it and ask first.
3. **Release and commit** being audited.
4. **Test accounts.** Ask the person to create one per role from M03 (and two tenants if D4 says several). Never ask for or handle a real user's password.

## Method
Work through `references/security-checklist.md`, the **Audit** column, in this order. Skip a row only when its area doesn't exist in the tool, and say so.

1. **Map.** From the code, list every route and server action, the module it belongs to, and whether it requires sign-in. Anything reachable without sign-in that isn't meant to be is a finding already.
2. **Permissions (rows 3 and 4), the largest part.** For every module in the release, take its section 5 table. For each cell try the action as that role against the preview. Then try as the role just below, as a signed-out visitor, and against another user's or tenant's record by changing the ID. The server's answer is what counts, not what the interface hides. An action that exists in the code but in no table is a finding.
3. **Sign-in and sessions (rows 1 and 2)** against the rules in M02.
4. **Input, output, files (rows 5 to 7).** Search the code first, then confirm on the preview.
5. **Secrets, transport, forgery, limits, errors (rows 8 to 12).**
6. **Audit trail, dependencies, backups, privacy, admin surface, outside calls (rows 13 to 18).** Run the dependency-audit command from M00 now.
7. **AI features (row 19)** only if the tool has them.
8. **Promises.** Each rule in M02, M03, and M04 has a passing test in its build log. A rule with no test is a finding of at least Medium.

## File: `security-audit.md`

```markdown
---
lean: audit
title: <tool name>
status: draft
release: 1
round: 1
verdict: pending        # pending | pass | accepted-risk | fail
updated: YYYY-MM-DD
---
# Security audit: <name>

## 1. Scope
Release, commit, preview address, test accounts by role, who authorized, method, and what was out of scope.
## 2. Surface
| Route or action | Module | Sign-in required | Roles allowed (per module file) |
## 3. Checklist
| # | Area | Result (ok / finding / not applicable / to verify) | Evidence or finding ID |
## 4. Permission results
| Module | Action | Role tried | Expected | Got | Result |
Only rows that failed, plus a count of those that passed per module.
## 5. Findings
| ID | Severity | Area | Module | What and where | Evidence | Fix | Status |
|---|---|---|---|---|---|---|---|
| F-01 | High | Record access | M05 | A member can read another team's invoice by ID | GET /invoices/42 as member B returns 200 | Filter by team in the invoice query; add test M05.R6 | open |
Status: open, fixed (retested in round n), accepted (by whom, when, revisit date).
## 6. Verdict
The verdict for this release and round, in one line, with the counts by severity.
## 7. Rounds
| Round | Date | Commit | Open critical / high / medium / low | Verdict |
## 8. Open items
- [ ] ...
## Changes
| Date | Change |
```

## Verdict
Severity levels and release rules are in the checklist's Severity table.
- **fail:** any Critical or High is open.
- **accepted-risk:** no Critical or High open, and every open Medium is accepted by the person in writing with a date to revisit.
- **pass:** no Critical, High, or Medium open.

Never accept a risk on the person's behalf, and never lower a severity to reach a verdict.

## Retest
After lean-04 fixes the findings: raise `round`, retest every fixed finding and the permission table of each touched module, look for regressions in the routes map, update statuses, add the row to section 7, and give the new verdict. A finding is `fixed` only when you have repeated the original evidence and it no longer works.

## When to run again
Before each production release; and after any change to M02, M03, M04, a permission table, sign-in, or a new outside connection.

## Rules
- Evidence or it isn't a finding. Quote the request and response, or the file path and line.
- Never paste secrets, tokens, or personal data into the file: describe where they are and mask the value.
- This is a review for a light tool, not a penetration test or a compliance certificate. Say so in section 1, and recommend an independent test when the tool holds financial, health, or large amounts of personal data.
- Don't fix code in this step. Name the module and the fix; lean-04 makes it with a test.

**Next:** lean-04-build for each module with open findings, then this skill again to retest; lean-05-deploy to release on `pass` or `accepted-risk`.

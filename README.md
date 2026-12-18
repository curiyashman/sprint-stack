# Sprint Stack

**7 Agent Skills** for one person or a small team building a **small tool or app** with AI coding agents (Cursor, Claude Code, and anything that reads `SKILL.md`).

Idea → roadmap → one file per module → build → deploy → security audit. Same habits as the full [PDLC skills](https://github.com/curiyashman/sdlc-yash) (propose then confirm, cite by ID, tests before code), a fraction of the documents.

```
idea  →  roadmap  →  one file per module  →  build per module  →  deploy  →  security audit  →  production
 01        02              03                     04               05            06               05
```

| | Full PDLC ([`sdlc-yash`](https://github.com/curiyashman/sdlc-yash)) | Sprint Stack (this repo) |
|---|---|---|
| For | products with product, design, dev, QA, ops, security roles | internal tools, utilities, dashboards, side projects |
| Skills | 37 | **7** |
| Documents per feature | PRD, UX, stories, mockups, tech design, backend, frontend, build record | **one module file** |
| Planning | `tracker.yaml`, initiatives, scopes, stories, versions | **one roadmap file** |
| Script | `pdlc.py` (lint, board, story, contracts, …) | `lean.py` (check, status, next) |

**Use Sprint Stack** for a small multi-user web tool, dashboard, or side project (roughly up to about fifteen modules). **Move to PDLC** when you need several teams, several client apps on one API, formal QA or compliance sign-off, or the product outgrows a single roadmap.

## Install (once, at user scope)

Skills are installed into your editor skills folder, not into each tool repo. Each tool keeps only its own `docs/lean/`.

```bash
git clone https://github.com/curiyashman/sprint-stack.git
cd sprint-stack
python3 source/build.py          # only if you edited source/; a clone from main is already built
python3 tools/install.py         # → ~/.cursor/skills/
python3 tools/install.py --claude --plugin-local   # also Claude Code + local plugin symlink
```

| Flag | Effect |
|---|---|
| `--claude` | also install into `~/.claude/skills/` |
| `--plugin-local` | symlink this repo for Cursor plugin loading (reload the window after) |
| `--dry-run` | print what would be installed |

Skill names all start with `lean-`, so they sit beside the PDLC skills without clashing. Open a tool's folder and ask **"what next"** or describe your idea.

Plugin manifest: [`plugin.json`](plugin.json). Logo: [`assets/logo.svg`](assets/logo.svg).

## The workflow

1. **Idea (`lean-01-ideate`)** → `01-idea.md`: problem, users, core loop, two to four shapes (always including "don't build"), chosen shape, features marked first / later / never.
2. **Roadmap (`lean-02-roadmap`)** → `02-roadmap.md`: tool-wide decisions and the module list with dependencies and the release cut. Five **foundation modules** come first (each marked needed or not):

   | ID | Module | Settles |
   |---|---|---|
   | M00 | Architecture | stack, repository layout, code patterns, environments, what is bought not built |
   | M01 | Design system | component library, tokens, app shell, page patterns, states |
   | M02 | Users and sign-in | who gets an account, sign-in method, sessions, leaving |
   | M03 | Roles and permissions | roles, scope rules, the single permission check |
   | M04 | Security baseline | data classes, secrets, limits, audit log, backups, privacy |

   Your own modules start at `M05` (vertical slices a user would name: Invoices, Leave requests).
3. **Module file (`lean-03-module`)** → `modules/M05-….md`: purpose, screens, data, rules with a check each, role × action table, actions, edge cases, what is out. Foundations can be written in one pass.
4. **Build (`lean-04-build`)**: coding agent builds one module from its file — short plan in the same file, one go-ahead, tests for the rule checks first, then data → actions → screens, then lint / type-check / dependency audit, and a build log (files touched, tests, deviations) in the same file.
5. **Deploy (`lean-05-deploy`)** → `deploy.md`: put the empty app on a preview as soon as M00 is built; later ship built modules to production.
6. **Security audit (`lean-06-security-audit`)** → `security-audit.md`: before production, check code and preview against a short OWASP-based checklist and each module's permission table. Production needs a `pass` or `accepted-risk` verdict.

`lean-next` answers "what next" and "where are we" at any point.

## What a tool leaves behind

```
docs/lean/
  01-idea.md
  02-roadmap.md            # decisions, module table, status block (generated)
  modules/
    M00-architecture.md
    M01-design-system.md
    M02-users-and-sign-in.md
    M03-roles-and-permissions.md
    M04-security-baseline.md
    M05-<your-module>.md   # sections 1–8 spec, 9 build plan, 10 build log
  deploy.md
  security-audit.md
```

No tracker file. Status lives in each file's header (`draft → approved → building → built`). The roadmap status block is generated from those headers.

## Skills

| Step | Skill | Works on | Output (under `docs/lean/`) |
|---|---|---|---|
| — | [lean-next](skills/lean-next/SKILL.md) | any time | next skill and module; refreshed status block |
| 1 | [lean-01-ideate](skills/lean-01-ideate/SKILL.md) | the tool | `01-idea.md` |
| 2 | [lean-02-roadmap](skills/lean-02-roadmap/SKILL.md) | the tool | `02-roadmap.md` |
| 3 | [lean-03-module](skills/lean-03-module/SKILL.md) | one module, or the foundation pass | `modules/M<nn>-<slug>.md` |
| 4 | [lean-04-build](skills/lean-04-build/SKILL.md) | one module | code and tests; sections 9 and 10 of the module file |
| 5 | [lean-05-deploy](skills/lean-05-deploy/SKILL.md) | setup, a release, a rollback | `deploy.md` |
| 6 | [lean-06-security-audit](skills/lean-06-security-audit/SKILL.md) | one release | `security-audit.md` |

**Reference packs** (bundled only where used): `foundation-modules.md` (what to settle for M00–M04) and `security-checklist.md` (Build column for lean-04, Audit column for lean-06).

## The script

`tools/lean.py` (Python 3, standard library only) is bundled in every skill as `scripts/lean.py`.

| Command | What it does |
|---|---|
| `check --root docs/lean` | Headers, module IDs vs the roadmap, unknown deps and cycles, rules without a check, modules started before deps are built or with a blocking open item, live releases with unbuilt modules or a failed audit. Exit 1 on errors. |
| `status --root docs/lean [--write]` | Every module with release, dependency level, status, open items; `--write` refreshes the `lean:status` block in the roadmap. |
| `next --root docs/lean` | The next step: which skill, for which module. |

Try the sample:

```bash
python3 tools/lean.py status --root examples/sample-tool/docs/lean
python3 tools/lean.py next   --root examples/sample-tool/docs/lean
python3 tools/lean.py check  --root examples/sample-tool/docs/lean
```

## Rules every skill shares

From [`source/core.md`](source/core.md):

- **One confirm round.** The skill answers its own questions as far as it can and shows one numbered sheet; you reply "go" or change items by number.
- **Never defaulted:** access rules, money, real-data deletion or migration, legal and privacy, anything paid or irreversible.
- **Confirmed / Default / Open** on what is written; nothing about users, data, or rules is invented.
- **Boring choices:** what the team knows, managed services over hand-built, nothing the feature list doesn't need.
- **Order from dependencies only.** No dates, estimates, or priorities are proposed.

## Sample

[`examples/sample-tool/`](examples/sample-tool/) is a fictional leave tool ("Leave Desk") part-way through the chain: M00 built, M01 approved, later modules planned. It is the test fixture for `lean.py` and a worked example of the files and headers.

## Editing this package

Never edit the generated `skills/` folders by hand. Edit `source/` (and `tools/lean.py`), then rebuild:

```bash
python3 source/build.py            # rebuild skills/
python3 source/build.py --check    # what CI should run: fails if skills/ is out of date
python3 -m unittest discover tests
python3 tools/lean.py check --root examples/sample-tool/docs/lean
```

| Path | Holds |
|---|---|
| `source/core.md` | shared core inlined into every skill at `{{CORE}}` |
| `source/skills/*.md` | skill sources |
| `source/packs/` | reference packs |
| `source/build.py` | builds `skills/` |
| `tools/lean.py`, `tools/install.py` | script and installer |
| `skills/` | generated, installable skill folders |
| `examples/sample-tool/` | worked example |
| `tests/` | tests for `lean.py` |

## Contributing

This is a public, maintainer-gated repo. See [CONTRIBUTING.md](CONTRIBUTING.md). Prefer small fixes that keep the chain lean; heavier process belongs in [`sdlc-yash`](https://github.com/curiyashman/sdlc-yash).

## License

[MIT](LICENSE) — use and adapt freely.

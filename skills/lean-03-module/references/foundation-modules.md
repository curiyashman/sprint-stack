# Foundation modules (reference pack)

The five modules every tool starts from. For each: when it is needed, what to settle, the lean default to propose, and the sections of its module file. Defaults are proposals with a stated basis, never facts: the person confirms them on the confirm sheet. Anything in the always-explicit list of the core (access, money, real data, paid services) is confirmed one by one.

A foundation module file uses the standard header (`kind: foundation`) and the sections below in place of sections 1 to 8 of the app-module template. Sections 9 to 12 (build plan, build log, open items, changes) are the same in every module file.

## M00 Architecture

**Needed:** always.
**Depends on:** nothing.

**Settle**
1. Where the tool runs: web, mobile, desktop, command line, or a mix; who hosts it.
2. What the person or team already knows and already pays for. This outranks every other reason for a stack choice.
3. Expected size, in the person's words: users, records, files, requests. Label it Confirmed or Open, never guess.
4. Single organization or several (tenants).
5. What must connect to it: sign-in provider, email, payments, storage, other systems.
6. What must never happen: data loss, downtime during work hours, data leaving a region.

**Lean defaults to propose**
- One repository, one deployable app, one database. No microservices, queues, or caches until a rule in a module needs one.
- A full-stack framework the team knows, with its standard structure, router, data layer, and test runner.
- A managed relational database with automatic backups.
- Managed sign-in (a provider or the framework's maintained auth library) instead of hand-written authentication.
- A platform host that deploys from the repository, with one preview environment and one production environment.
- A server-side job runner only when a module rule needs background work.

**File sections**
1. Shape of the tool (one paragraph, one diagram line: client → app → database → outside services)
2. Stack (table: layer | choice | version | why | label) for language, framework, database, data access, sign-in, hosting, files, email, jobs, tests, lint and format
3. Repository layout (the folders and what goes in each)
4. Patterns: one **example file** per pattern, named once it exists (route or action, data access, validation, error handling, a form, a list page, a test). New code copies the example and never adds a second style.
5. Data conventions (IDs, timestamps, soft delete or not, money and time zone handling, tenant column if any)
6. Environments and configuration (names of environments; names of config values, never their values)
7. Budgets (page load, request time, file size limits) only where the person gave or confirmed one
8. Buy, don't build (services and libraries used instead of writing: each with cost label Confirmed)

**Build (lean-04) means:** scaffold the repository, the empty app shell that starts, the database connection and first migration, lint, format, type-check, test runner, one passing test, the dependency-audit command, and the example files as they appear.

## M01 Design system

**Needed:** whenever the tool has screens. Not needed for a command-line tool or a pure API.
**Depends on:** M00.

**Rule: adopt, don't create.** A light tool uses one maintained component library that fits the stack and changes only tokens. Creating components from scratch needs a reason recorded in the roadmap.

**Settle**
1. Existing brand or design source (a Figma file, a website, a logo): record the link and what was taken from it as Observed.
2. Component library (proposed from the M00 stack).
3. Tokens: brand color and neutrals, one font family, type scale, spacing scale, radius, light and dark or light only.
4. The app shell: navigation style (sidebar or top bar), page header, content width, where the user menu sits.
5. Density: comfortable (forms) or compact (data tables).
6. Accessibility baseline: WCAG 2.2 AA contrast, keyboard reach, visible focus, labels on every input.

**File sections**
1. Sources and library (with version)
2. Tokens (table: token | value | use)
3. App shell (text wireframe of the layout; navigation items come from the roadmap's modules)
4. Core components (table: component | library part | variants used). Keep to what the modules need: button, input, select, checkbox, date, form layout, table, pagination, modal, toast, tabs, badge, empty state.
5. Page patterns: list page, detail page, form page, settings page. Each module's screens name one of these.
6. States every screen must have: loading, empty, error, no permission, success feedback.
7. Copy rules (button verbs, date and number formats, error message style)

**Build (lean-04) means:** install and theme the library, build the shell and the four page patterns with placeholder content, and one page that shows every core component and state.

## M02 Users and sign-in

**Needed:** whenever more than one person uses the tool or data must be protected. Not needed for a local single-user tool.
**Depends on:** M00.

**Settle (all confirmed explicitly)**
1. Who can get an account: invite only, anyone with a company email domain, or open sign-up.
2. Sign-in method: single sign-on with the organization's provider, email magic link, or email and password with a second factor.
3. What the tool stores about a user (keep the least: name, email, status).
4. Session length and what ends a session.
5. Leaving: deactivate or delete, and what happens to what the user created.
6. Whether an organization or team level exists above the user (tenancy from M00).

**File sections**
1. Account model (fields, statuses: invited, active, deactivated)
2. Sign-in and sign-out flow, including the first sign-in of an invited user
3. Invite, resend, and revoke
4. Recovery (only for password sign-in) with messages that do not reveal whether an account exists
5. Profile (what a user can change about themselves)
6. Deactivation and deletion
7. Rules (`R` table with one check each), for example "a deactivated user cannot sign in and their sessions end at once"
8. Screens (sign-in, invite accept, profile, user list for admins)

**Build (lean-04) means:** the provider or library wired in, the user table, the sign-in screens in the M01 shell, session handling, and tests for every rule.

## M03 Roles and permissions

**Needed:** whenever users differ in what they may see or do. If every user may do everything, record that as one line in the roadmap and skip the file.
**Depends on:** M02.

**Settle (all confirmed explicitly)**
1. The roles, as few as possible. Start from two (admin, member) and add one only for a named real person or job.
2. Whether a user has one role or several, and whether roles are per organization.
3. Who assigns roles, and who can assign the top role.
4. Record-level rules: "own records only", "own team only", "all".

**File sections**
1. Roles (table: role | who it is for | assigned by)
2. Actions vocabulary (view, create, edit, delete, approve, export, manage) so every module uses the same words
3. Scope rules (own, team, all) and how tenancy limits everything
4. Enforcement (the one place in the code where permission is checked; every server action calls it; the interface only hides what the server would refuse)
5. The matrix lives in the modules: each module file has its own role × action table citing these roles. This file lists the modules and links to them.
6. Rules (`R` table), always including: deny by default; the server checks on every request; a user cannot raise their own role; the last admin cannot be removed.
7. Screens (role assignment inside the user list)

**Build (lean-04) means:** the role field or table, the single permission-check function, its use in one example route, the role assignment screen, and tests for deny by default and each rule.

## M04 Security baseline

**Needed:** always. For a local single-user tool it shrinks to data handling, backups, and dependencies.
**Depends on:** M00, and M02 and M03 when they exist.

Use `security-checklist.md` as the list of areas. This module records the tool's answer for each area once, so module files only cite it.

**Settle (all confirmed explicitly)**
1. Data classes the tool holds: public, internal, personal, financial, sensitive. Name the fields in the top two classes.
2. Where data may be stored and for how long; what deletion means.
3. Backups: how often, kept how long, who restores, and whether a restore has ever been tried.
4. Who has production access.
5. Obligations the person names (a law, a client contract, a company policy). Record them as Confirmed with the source; never state a legal requirement yourself.

**File sections**
1. Data classes and where each lives
2. Secrets and configuration (where secrets live, who can read them, rotation)
3. Transport and headers (HTTPS only, secure cookies, the security headers the framework sets)
4. Input and output (validation at the server boundary, parameterized queries, output encoding, file upload limits and types)
5. Abuse limits (rate limits on sign-in and on expensive actions)
6. Audit log (which actions are recorded: sign-in, role change, delete, export; never secrets or full personal data)
7. Backups and restore
8. Dependencies (the audit command from M00, how often, who fixes)
9. Privacy (personal fields kept, retention, export and delete requests)
10. Rules (`R` table with checks) for each item above that a test or a config check can prove

**Build (lean-04) means:** headers and cookie settings, the validation helper, rate limiting, the audit-log helper and table, the backup setting, the dependency audit in CI, and a test or config check per rule.

## Shared modules to consider (not foundations)

Propose one of these as an ordinary module (`M05` onward, `kind: app`) only when the idea's feature list needs it: notifications and email; audit trail screen; settings; file uploads; search; import and export; billing; reporting; an admin area.

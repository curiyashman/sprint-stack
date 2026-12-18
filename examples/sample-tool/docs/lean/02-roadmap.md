---
lean: roadmap
title: Leave Desk
status: approved
updated: 2026-12-18
---
# Roadmap: Leave Desk

## 1. The tool
A leave request and approval tool for one 20-person company: employees request, managers decide, the admin sets allowances. Smallest useful shape first (`01-idea.md` section 6).

## 2. Decisions
| ID | Decision | Choice | Basis | Label |
|---|---|---|---|---|
| D1 | Platform | responsive web app | idea section 2: phone and laptop | Confirmed |
| D2 | Stack direction | TypeScript full-stack framework, PostgreSQL | idea section 8: team skills | Confirmed |
| D3 | Hosting | current platform host; preview and production | idea section 8: no new budget | Confirmed |
| D4 | Tenancy | one organization | idea section 1 | Confirmed |
| D5 | Sign-in | Google single sign-on, company domain only, no passwords | idea section 8 | Confirmed |
| D6 | Roles | admin, manager, member | idea section 2 | Confirmed |
| D7 | Data sensitivity | personal; sick leave reason is sensitive | idea section 4 | Confirmed |
| D8 | Look | one maintained component library, company blue | common practice | Default |
| D9 | Bought, not built | sign-in (Google), email (host's mail add-on) | D5, D3 | Confirmed |

## 3. Modules
| ID | Module | Kind | Needed | Depends on | Release | Covers |
|---|---|---|---|---|---|---|
| M00 | Architecture | foundation | yes | - | 1 | stack, layout, patterns, environments |
| M01 | Design system | foundation | yes | M00 | 1 | library, tokens, shell, page patterns |
| M02 | Users and sign-in | foundation | yes | M00 | 1 | Google sign-in, people list |
| M03 | Roles and permissions | foundation | yes | M02 | 1 | three roles, manager-of-team scope |
| M04 | Security baseline | foundation | yes | M00, M02, M03 | 1 | data classes, audit log, backups |
| M05 | Allowances | app | yes | M02, M03 | 1 | feature 3 |
| M06 | Leave requests | app | yes | M05 | 1 | features 1, 2 |
| M07 | Team calendar | app | yes | M06 | 2 | feature 4 |
| M08 | Payroll export | app | yes | M06 | 2 | feature 5 |
| M09 | Notifications | app | no | - | - | email is sent from M06 directly; a module is not needed yet |

## 4. Module cards
### M05 Allowances
- **For:** admin
- **Does:** set days per person per leave type per year; see balances
- **Holds:** leave types, allowances
- **Features:** 3
- **Depends on / used by:** M02, M03 / M06

### M06 Leave requests
- **For:** members and managers
- **Does:** request with balance preview; approve or decline with overlap warning; cancel
- **Holds:** requests and decisions
- **Features:** 1, 2
- **Depends on / used by:** M05 / M07, M08

## 5. Status
<!-- lean:status:start -->
| ID | Module | Kind | Release | Level | Status | Depends on | Open (blocking) |
|---|---|---|---|---|---|---|---|
| M00 | Architecture | foundation | 1 | 0 | built | - | 0 (0) |
| M01 | Design system | foundation | 1 | 1 | approved | M00 | 1 (0) |
| M02 | Users and sign-in | foundation | 1 | 1 | draft | M00 | 1 (1) |
| M03 | Roles and permissions | foundation | 1 | 2 | planned | M02 | - |
| M04 | Security baseline | foundation | 1 | 3 | planned | M00, M02, M03 | - |
| M05 | Allowances | app | 1 | 3 | planned | M02, M03 | - |
| M06 | Leave requests | app | 1 | 4 | planned | M05 | - |
| M07 | Team calendar | app | 2 | 5 | planned | M06 | - |
| M08 | Payroll export | app | 2 | 5 | planned | M06 | - |
| M09 | Notifications | app | - | - | not needed | - | - |

Modules built: 1 of 9. Live releases: none. Audit: not run. Deploy: not set up.

**Next**
- lean-04-build: build M01 Design system
- lean-03-module: foundation pass for M02, M03, M04
- lean-05-deploy: setup, and put the app on the preview environment
<!-- lean:status:end -->

## 6. Later and never
Later: M07 Team calendar, M08 Payroll export. Never: timesheets (idea feature 6).

## 7. Open items
- [ ] Do public holidays differ per person (remote staff)? Affects M05.

## Changes
| Date | Change | Modules touched |
|---|---|---|
| 2026-12-18 | First version | all |

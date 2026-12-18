---
lean: module
id: M00
title: Architecture
kind: foundation
depends_on: []
status: built
updated: 2026-12-18
---
# M00 Architecture

## 1. Shape
Browser → one web app → PostgreSQL; outside services: Google sign-in, mail add-on.

## 2. Stack
| Layer | Choice | Why | Label |
|---|---|---|---|
| Language and framework | TypeScript full-stack framework (exact name and version recorded at scaffold) | D2 | Confirmed |
| Database | managed PostgreSQL with daily backups | D2, D3 | Confirmed |
| Sign-in | the framework's maintained auth library with the Google provider | D5 | Confirmed |
| Tests | the framework's default test runner | common practice | Default |

## 3. Repository layout
`app/` routes and screens, `server/` actions and data access, `db/` migrations, `tests/`.

## 4. Patterns
| Pattern | Example file |
|---|---|
| Server action with validation | `server/people/list.ts` |
| Test | `tests/health.test.ts` |

## 5. Data conventions
UUID keys, `created_at` and `updated_at` in UTC, dates without time for leave days, no soft delete.

## 6. Environments and configuration
preview, production. `DATABASE_URL`, `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `SESSION_SECRET`.

## 9. Build plan
- [x] T1 Scaffold, lint, type-check, test runner
- [x] T2 Database connection and first migration
- [x] T3 CI with dependency audit

## 10. Build log
**Built:** 2026-12-18, branch `m00-scaffold`.
**Files touched**
| Path | New or changed | For |
|---|---|---|
| `package.json`, `app/`, `server/`, `db/migrations/0001_init.sql` | new | T1, T2 |
| `.github/workflows/ci.yml` | new | T3 |
**Checks:** lint ok, type-check ok, 1 test passed, dependency audit: no high or critical.

## 11. Open items

## Changes
| Date | Change | Rebuild needed |
|---|---|---|

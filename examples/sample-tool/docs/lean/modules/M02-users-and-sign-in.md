---
lean: module
id: M02
title: Users and sign-in
kind: foundation
depends_on: [M00]
status: draft
updated: 2026-12-18
---
# M02 Users and sign-in

## 1. Account model
Name, email, status (active, deactivated), manager. Created on first Google sign-in from the company domain.

## 7. Rules
| ID | Rule | Check |
|---|---|---|
| R1 | Only accounts from the company's Google domain can sign in | Given a Google account from another domain, sign-in is refused and no user row is created |
| R2 | A deactivated user cannot sign in and their sessions end at once | Given an active session, when an admin deactivates the user, the next request is redirected to sign-in |

## 9. Build plan
(written by lean-04 before building)

## 10. Build log
(written by lean-04 after building)

## 11. Open items
- [ ] **Blocking** What happens to a leaver's past requests: kept, or deleted after how long?

## Changes
| Date | Change | Rebuild needed |
|---|---|---|

---
lean: idea
title: Leave Desk
status: approved
updated: 2026-12-18
---
# Idea: Leave Desk

## 1. Problem
A 20-person company tracks leave in a shared spreadsheet. Requests arrive by chat, balances are worked out by hand, and two people were once approved for the same critical week. (Confirmed)

## 2. Users
| Who | How many | How often | Device | What they need from it |
|---|---|---|---|---|
| Employee | 20 | a few times a month | phone and laptop | request leave, see balance |
| Manager | 4 | weekly | laptop | approve or decline, see who is away |
| Office admin | 1 | monthly | laptop | set allowances, export for payroll |

## 3. Core loop
An employee requests leave and their manager decides.
1. Employee picks dates and a leave type. 2. The tool shows the balance after the request. 3. Manager sees the request with who else is away. 4. Manager approves or declines. 5. Employee is told.

## 4. What it holds
| Thing | Roughly how many | Sensitive? | Label |
|---|---|---|---|
| People | 20 | personal (name, email) | Confirmed |
| Leave requests | 400 a year | personal; sick leave is sensitive | Confirmed |
| Allowances | 20 a year | internal | Confirmed |

## 5. Options considered
| Shape | User gets | Leaves out | To build | Main risk |
|---|---|---|---|---|
| Don't build: an HR product | everything, today | fit with payroll export | nothing | monthly cost per person; kind of product to look for, candidates Open |
| Smallest useful tool | request and approve, balance | calendar, export | 5 foundation + 2 modules | admin still exports by hand |
| Fuller tool | plus team calendar and payroll export | public holidays by region | 5 foundation + 4 modules | more to maintain |
| Spreadsheet with a form | a request form | approval flow, balances | a form and formulas | the same errors as today |

## 6. Chosen shape
Smallest useful tool first, with the calendar and export planned as later modules. "I want approvals out of chat this quarter; the rest can follow." (Confirmed)

## 7. Features
| # | Feature | Mark (first / later / never) | For whom | Note |
|---|---|---|---|---|
| 1 | Request leave with balance preview | first | employee | |
| 2 | Approve or decline with overlap warning | first | manager | |
| 3 | Yearly allowance per person and leave type | first | admin | |
| 4 | Team calendar | later | all | |
| 5 | Payroll export | later | admin | |
| 6 | Timesheets | never | - | out of purpose |

## 8. Constraints
Team knows TypeScript and PostgreSQL (Confirmed). Company uses Google accounts (Confirmed). No budget beyond current hosting (Confirmed).

## 9. Success check
One month after launch no leave request is made in chat, and the admin has not opened the spreadsheet.

## 10. Open items
- [ ] Which existing HR products were ruled out, and why?

## Changes
| Date | Change |
|---|---|
| 2026-12-18 | First version |

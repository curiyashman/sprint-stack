# Security checklist (reference pack)

One list, used three ways: lean-03 writes the tool's answers into `M04`; lean-04 applies the **Build** column in every module; lean-06 runs the **Audit** column against the code and the running preview. The areas follow the OWASP Top 10 and the level-1 intent of the OWASP Application Security Verification Standard, cut down to what a light tool needs. Check the current versions of both before citing a specific item number.

These are engineering checks, not legal advice. Obligations come from what the person recorded in `M04` section 1 and 9.

| # | Area | Build (lean-04 does this) | Audit (lean-06 checks this) |
|---|---|---|---|
| 1 | Sign-in | Use the managed provider or maintained library from M00; no hand-written password storage; rate limit sign-in | Sign-in can't be bypassed by calling a route directly; error text doesn't reveal whether an account exists; attempts are limited |
| 2 | Sessions | Secure, HttpOnly, SameSite cookies; session ends on sign-out and on deactivation | A copied session stops working after sign-out; a deactivated user's session ends |
| 3 | Permissions | Every server action calls the single permission check from M03; deny by default | For every module, try each role × action cell of its matrix, plus one role above its rights; the server refuses, not only the interface |
| 4 | Record access | Every query for a record filters by owner, team, or tenant as the module's scope rule says | Change the ID in a URL or request to another user's or tenant's record; the server refuses |
| 5 | Input | Validate at the server boundary with the M00 validation pattern; parameterized queries only; no string-built queries or shell commands | Search the code for string-built SQL, shell calls, and unvalidated request bodies; send oversized and malformed input |
| 6 | Output | Rely on the framework's escaping; never render user content as raw HTML unless sanitized | Store a script string in each free-text field and view it in every screen that shows it |
| 7 | Files | Limit size and type; store outside the web root or in object storage; random names; never execute | Upload a wrong type, an oversized file, and a file with a script; fetch another user's file by guessing its address |
| 8 | Secrets | Only in the host's secret store or an untracked env file; names in M00, values nowhere in the repository | Scan the repository and its history for keys and passwords; check that client bundles hold no server secret |
| 9 | Transport and headers | HTTPS only; the framework's security headers on; cross-origin access limited to known origins | Read the response headers of the preview; check that plain HTTP redirects |
| 10 | Requests that change data | Anti-forgery protection on by default in the framework; no state change on GET | Find GET routes that change data; replay a form from another origin |
| 11 | Abuse limits | Rate limit sign-in, invites, exports, emails, and anything that costs money per call | Call each of those in a loop and see the limit apply |
| 12 | Errors and logs | Generic error pages; no stack traces to users; no secrets or full personal data in logs | Force an error and read what the user sees; read a sample of logs for secrets and personal data |
| 13 | Audit trail | Record sign-in, role change, delete, export with who and when | Do each action and find its record |
| 14 | Dependencies | Run the audit command from M00 in CI; pin versions with a lock file | Run the audit now; list high and critical results; check the lock file is committed |
| 15 | Data and backups | Backups on as M04 says; destructive migrations need an explicit yes | Confirm a backup exists and when a restore was last tried; ask if never |
| 16 | Privacy | Store only the personal fields M04 lists; implement the delete and export M04 promises | Compare the database columns with M04 section 9; run a delete and check what remains |
| 17 | Admin and debug | No debug mode, sample accounts, or open admin consoles in production; database not reachable from the internet | Check the production configuration and the open ports the host reports |
| 18 | Outside calls | Outbound requests only to named services; verify signatures on incoming webhooks | Send an unsigned webhook; look for user-supplied URLs fetched by the server |
| 19 | AI features (only if the tool has them) | Treat model output and retrieved text as untrusted input; no secrets in prompts; spending limit per user | Put instructions inside user content and see whether the tool obeys them; check the spending limit |

## Severity

| Level | Means | Release rule |
|---|---|---|
| Critical | Anyone can read or change other people's data, sign in as someone else, or run code | Blocks production |
| High | A signed-in user can exceed their role or reach another tenant's data; a secret is exposed | Blocks production |
| Medium | Needs unusual conditions or leaks limited information | Fix, or the person accepts the risk in writing with a date to revisit |
| Low | Hardening and hygiene | Listed; fixed when the module is next touched |

A finding's severity is a Recommendation with its evidence. The person may accept a Medium or Low risk; a Critical or High is never accepted on their behalf.

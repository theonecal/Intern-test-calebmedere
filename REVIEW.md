# Code review: enrolments module

Thanks for the PR. The active-only intent is clear and easy to follow. I would fix findings 1-3 before merging, because they can expose secrets or learner data, allow data access through crafted input, or hide operational failures.

## Must fix before merge

### 1. API key in source code (line 3)

A key that is committed in source remains in Git history even after a later deletion. It should be treated as exposed and revoked or rotated. Read it at runtime from an environment variable, fail clearly when it is missing, and add `.env` to `.gitignore` with a secret scanner in CI.

### 2. SQL injection (lines 8 and 19)

The queries join untrusted input into SQL. A learner ID containing `x' OR '1'='1` could return enrolments for more users than intended, and crafted input could affect or delete data. Pass values separately with parameter placeholders such as `?` and add a regression test containing a quote character.

### 3. Failed delivery is invisible and may hang (lines 28-33)

A bare `except: pass` hides authentication failures, network outages, service errors, and programming mistakes. It also catches interrupts. The caller can incorrectly believe an email was sent, and an unbounded request may wait indefinitely. Catch specific HTTP/network exceptions, call `raise_for_status()`, add a timeout, log a non-secret failure result, and consider a bounded retry for temporary failures.

## Should fix

### 4. Duplicate logic and unclear names (lines 5-25)

`get` and `get2`, along with `d` and `res`, make the functions harder to understand and easy to update inconsistently. One private query helper plus named functions such as `active_courses_for_learner(learner_id)` and `active_learners_in_course(course_id)` would make the contracts clearer. Passing named arguments would also produce better errors than missing dictionary keys.

### 5. Fragile queries and result handling (lines 8, 12-13, 19, 23-24)

`SELECT *` and positional fields such as `r[2]` and `r[3]` fail silently when a column is added or reordered. Select explicit named columns or use `sqlite3.Row`, and filter `status = 'active'` in SQL instead of fetching all rows and filtering in Python. Once SQL performs that filter, the returned `status` is always active and carries no additional information.

### 6. Database resources are not closed consistently (lines 6 and 17)

Connections remain open after calls, and the hard-coded `app.db` path makes configuration and testing more difficult. Use context managers or explicitly close every connection, and move the database path to configuration.

## Worth discussing

### 7. Access control and third-party personal data (lines 16-25 and 31)

`get2` appears to return every learner in a course without checking who may call it. `notify` sends learner data outside the application. Please confirm the privacy policy, caller authorization, and data-minimization requirements. I would keep the message free of sensitive details and send only the fields needed for the notification.

## Nice to have

### 8. Tests and maintainability (the whole file)

A few focused tests would protect the code from empty results, inactive rows, quote characters in learner IDs, mail failures, and schema changes. Type hints and short docstrings would make the public behaviour clearer. One import per line would also make the import block consistent.

## What I liked

The active-only rule is simple and the two query paths have a clear shared purpose. After findings 1-3 are addressed, I would be comfortable with a follow-up review of authorization and test coverage.

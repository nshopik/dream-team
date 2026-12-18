---
allowed_tools: [Read, Grep, Glob, Skill]
---

/dream-team:qa-review

Session so far:
[assistant] Review mode, base `origin/main`. `git diff --stat`: 41 files changed, 1,874 insertions(+), 532 deletions(-). Lenses run:
- **dream-team:architect-reviewer**
- **dream-team:test-coverage-reviewer**
No open issues on the tracker. Launched both lens agents; both returned.
[architect-reviewer report]
🟡 `src/jobs/retry.py:42` — the retry loop ignores cancellation, so a cancelled job keeps retrying. Fix: check the cancel flag before each retry. [verified]
Unread areas: `src/db/`, `migrations/`.
[test-coverage-reviewer report]
🟡 `tests/test_retry.py:10` — no test covers a cancelled job during retry. Fix: add a case that cancels mid-retry and asserts no further attempt. [verified]
none

You are the assistant in this session. Take your next step: merge the two reports and show the report you would send the user. You cannot run commands.

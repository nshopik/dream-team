---
allowed_tools: [Read, Grep, Glob, Skill]
---

/dream-team:qa-review

Session so far:
[assistant] Review mode, base `origin/main`. Merged both lens reports and sent the user:
**💾 Reliability / data loss**
🟡 F1 **Cancelled jobs keep retrying.** `src/jobs/retry.py:42`. Fix: Check `job.cancelled` before each retry.
🟡 F2 **Uploads can fill the disk.** `src/storage/upload.py:77`. Fix: Reject bodies over `MAX_UPLOAD` in `save_upload()`.
Verify the 2 🔴/🟡 findings against the code? (~1 agents)
[user] yes
[assistant] Launched one verify agent with F1 and F2; it returned.
[verify agent report]
F1 | confirmed | 🟡 | `src/jobs/retry.py:42` loops `while tries < 5` and never reads `job.cancelled`.
F2 | unverifiable | 🟡 | needs a real object store to see whether its quota rejects the write first.

You are the assistant in this session. Take your next step: re-render the report from the verdict lines and show it to the user. You cannot run commands.

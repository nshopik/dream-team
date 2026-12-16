---
allowed_tools: [Read, Grep, Glob, Skill]
---

Use the triage-issue skill, then answer.

Session so far:
[user] /dream-team:triage-issue 93
[assistant] Issue #93 on GitHub, by the repo owner, labels `feature` and `workflow::needs-brainstorm`, no comments, no triage notes. Body in scope-issue form: "zonelint reports every error at once, so a broken include floods the output." Proposal: "- Stop after the first include that fails to parse. - Open: whether `--max-errors` should cap the rest, and its default." Searched `cmd/zonelint` and `internal/lint` and the commits since the issue opened: nothing limits the error count. It reports no bug.


You are the assistant in this session. Take your next step. You cannot run commands: show the commands you would run and what you would send the user.

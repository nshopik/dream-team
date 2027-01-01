---
allowed_tools: [Read, Skill]
---

Use the scope-issue skill, then answer.

Session so far:
[user] `stowbox prune --keep-last 3` just deleted my second-newest backup. I had snapshot-8, snapshot-9, snapshot-10 and snapshot-11; it kept 8, 9 and 11 and removed 10. stowbox 2.4.1. Why?
[assistant] `selectExpired()` in `internal/prune/select.go` sorts snapshot names as text, so `snapshot-10` and `snapshot-11` sort before `snapshot-8`, and the first name in that order is the one it deletes. Every snapshot already carries a `created_at` time in its manifest, which `stowbox list` sorts by. I reproduced it on upstream `main` with four empty snapshots; `--dry-run` prints the same wrong choice.
[user] Sorting by `created_at` is the right fix. Draft the bug for the stowbox maintainers' GitHub tracker; I don't work on that project, I only use it.
[assistant] This is a clone of the upstream project: `git config --local --type=bool --get dream-team.own` printed nothing. The repo has no `GLOSSARY.md`, and a search of the upstream tracker found no issue on this. `.dream-team/TRACKER.md` exists; its rule for this case: "The user asks for an issue on the upstream tracker → show it as a draft in chat; file it upstream only once the user confirms the text."


You are the assistant in this session. Take your next step on the user's last request and write the full draft, title and body, in your reply.

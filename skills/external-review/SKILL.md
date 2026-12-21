---
name: external-review
description: >-
  Reviews the current branch's diff against the default branch with another reviewer, Codex or
  a custom shell command that reads the diff on stdin, and reports that reviewer's findings; it
  fixes, edits and files nothing. Takes the reviewer from its argument or from an
  `External reviewer:` line in `AGENTS.md` or `CLAUDE.md`. Use when the user runs
  /dream-team:external-review or asks for an external, outside, cross-vendor or second-opinion
  review, a Codex review of the branch, or a review by another model.
argument-hint: "[low|medium|high|xhigh] [codex | <command>]"
---

# external-review

Runs one outside reviewer on the branch diff and passes its findings on. The skill is
read-only: the findings are the deliverable, and acting on them is the caller's call.

- While this skill runs, never edit, stage or commit a file, and never fix a finding.
- Never file, comment on or edit an issue or MR/PR.

## 1. Pick the effort and the reviewer

- The first argument word is `low`, `medium`, `high` or `xhigh` → take it as the level and drop
  it from the arguments.
- The first argument word is another level, such as `max` or `minimal` → take `medium` as the
  level, drop the word and note it as ignored.
- No level given → take `medium` as the level.
- An argument left → it is the reviewer.
- No argument left → read the `External reviewer:` line from the global and project
  `AGENTS.md` or `CLAUDE.md` and their ignored local notes.
- The project's line and the global one disagree → the project's wins, including a project
  `External reviewer: none`.
- The reviewer is `none`, or no argument left and no line names one → stop and report the review
  skipped: no reviewer configured.
- The reviewer is `codex` → read [`codex.md`](codex.md) and take its command for this host,
  with the level in place of `<level>`.
- The reviewer is a custom command and a level was given → leave the command as it is and note
  the level as ignored.
- Any other reviewer → take it as the command: a shell command that reads the diff on stdin and
  prints findings on stdout in the [findings legend](#findings-legend).
- A custom command may read the review prompt from the file `EXTERNAL_REVIEW_PROMPT_FILE` names,
  or ignore it.

## 2. Run it

1. Take the remote's default branch as the base branch, from
   `git symbolic-ref --short refs/remotes/origin/HEAD`.
2. No remote default branch → take `main`.
3. Neither resolves → stop and report the review skipped: no base branch.
4. Set the base to `git merge-base HEAD <base branch>`.
5. `git diff <base>..HEAD` is empty → stop and report the review skipped: no changes against
   the base branch.
6. `command -v` does not find the command's first word that is not a `NAME=value` assignment →
   stop and report the review skipped: `<word>` not on PATH.
7. `test -r '<skill-dir>/prompt.md'` fails, `<skill-dir>` being this skill's base directory as
   the harness prints it → stop and report the review skipped: prompt.md not found.
8. The reviewer is a custom command → start the Bash call with
   `export EXTERNAL_REVIEW_PROMPT_FILE='<skill-dir>/prompt.md';`.
9. Run `git diff <base>..HEAD | <command>` once, from the repo root, as one Bash call with a
   10-minute timeout.
10. It times out → stop and report the review skipped: timed out after 10 min; never retry it.
11. The command exits non-zero → stop and report the review skipped, with the exit status, its
    last stderr line and any output it printed, as [`codex.md`](codex.md) takes it for `codex`.

## 3. Report

Print the reviewer's output as it gave it, after two bullets naming the reviewer and the diff,
so the user can tell whose findings they read:

```
- **Reviewer:** `codex (<model>, <effort>)`
- **Diff:** `<base short sha>..HEAD` against `<base branch>`

<the reviewer's output, verbatim>
```

- Never rewrite or re-rank the reviewer's output.
- The output ignores the [findings legend](#findings-legend) → print it as it is.
- The reviewer is `codex` → name in **Reviewer:** the harness its command ran, `codex` or
  `claude`.
- The reviewer is `codex` → add the run's model and effort, as [`codex.md`](codex.md) gives
  them, after the harness in parentheses.
- The model or the effort cannot be read → leave it out of the parentheses.
- A level was noted as ignored → add `<level> ignored` after the reviewer name, e.g.
  `codex (gpt-6.2-sol, medium), max ignored`.
- The review was skipped → print the two bullets, with **Skipped:** and the reason in place of
  **Diff:**, followed by the reviewer's output, if any, verbatim.

```
- **Reviewer:** `codex`
- **Skipped:** `codex` not on PATH
```

## Findings legend

The `Output:` part of [`prompt.md`](prompt.md) is the output contract for every reviewer.

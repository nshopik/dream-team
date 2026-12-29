# Re-review of external-review fixes

The run's own reviewers check the committed fixes; the external reviewer does not run again.

## Reviewers

- Light tier → every step-6 reviewer.
- Full tier and `assemble-meta` → one per key in the loop result's `reviewers`.
- A hand-back result you carried on from by settling its disputes has no `reviewers` → take the
  keys of its `verdicts`.
- A loop key such as `dream-team:architect-reviewer` is the agent type to dispatch; the part after
  the colon is its role name in `role-fallback.md`.
- A loop reviewer on Claude Code → set its model to `opus`.

## Brief

Give each reviewer:

- The issue, the worktree's absolute path and the base.
- The fixed external findings, numbered.
- On the light tier, its own numbered 🔴/🟡 findings from step 6 too.
- The command `git diff <head before the fixes>..HEAD` for the fix diff.
- Read-only: no edit, no commit, no build or test run.
- List each numbered finding as resolved or standing.
- Raise a new finding only on a line the fix diff adds or changes, or on a defect it newly reaches
  or worsens.
- Rate each new finding in the 🔴/🟡/🔵/❓ legend.
- For a loop reviewer: `git show <base>:REVIEW.md`, when that file exists, wins over its default
  severities and over what it reports or skips.

## Rounds

1. Dispatch the reviewers in parallel and collect every reply.
2. No finding standing and no new 🔴/🟡 → the re-review is done; skip the steps below.
3. Record `git rev-parse HEAD` as the new head before the fixes.
4. Fix each standing finding and each new 🔴/🟡 inline, in one pass.
5. Commit the fix as `fixup! <subject of the commit it repairs>`.
6. Run every `gateCommands` entry.
7. Dispatch the same reviewers once more, with the findings step 4 fixed as the numbered findings.
8. A finding standing or a new 🔴/🟡 → hand the branch back.

- A red `gateCommands` run → fix it, commit the fix as in step 5 and rerun every entry before the
  dispatch, or hand the branch back.
- A 🔵 finding → take no action.
- A ❓ finding → settle it with step 5's questions.

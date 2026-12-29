# Building from a chat brief

A chat brief is a change described in chat, with no issue behind it. It runs craft-it's steps and
tiers in any repo, with nothing written to a tracker, so the user hears in chat whatever an issue
would have recorded.

- A line here wins over any craft-it line it conflicts with, in `SKILL.md`, `workflow-result.md`,
  `subagent-loop.md` or `external-fix-review.md`.
- Read "the issue" and "the proposal" in those files as the brief.
- Read `issue-<n>-<slug>` and `issue-<n>-*` there as `<slug>`, a short kebab-case name for the
  change.
- Create, comment on or close no issue, and write no local issue file.
- A step there posts a comment or files an issue → put that content in the report instead.
- On a brief run, this file also wins over any session or `scope-issue` rule that files an issue or
  comments on one without asking.
- The user accepts the offer in [Stop and offer an issue](#stop-and-offer-an-issue) → that issue may
  be filed.
- `.dream-team/TRACKER.md` is missing → carry on.

## Steps 1 and 2: read and triage

- Take the brief from the argument, plus the shared understanding when a `brainstorm` just
  finished.
- Skip step 1's fetch.
- Skip step 2's `triage-issue` and label checks.
- A brief with no acceptance criteria → not an open decision by itself.
- A user decision, a new component or a lab check the brief needs → stop, per
  [Stop and offer an issue](#stop-and-offer-an-issue).

## Steps 2a to 4: tier, gate commands, run

- Research tier → report the findings and gaps in chat.
- Research tier → skip the gate-command and acceptance-criteria lines below.
- The brief has no `## Acceptance criteria` section → append one, with one observable check per
  behaviour the brief asks for.
- After step 3, before any edit or loop run, read the gate commands per step 4 from the new
  worktree.
- Ask the user once to confirm them.
- Show the drafted checks with that question, without asking for approval.
- Run the confirmed list wherever a step runs `gateCommands`, on the light tier too.
- Pass the slug as `issue` and `branch`, and the no-issue line below in `notes`:

```json
{
  "issue": "retry-backoff",
  "title": "<the change in one line>",
  "body": "<the brief, verbatim, then the drafted `## Acceptance criteria` section if it had none>",
  "notes": "`retry-backoff` names a chat brief, not an issue: commits cite no issue.",
  "branch": "retry-backoff",
  "base": "<sha from step 3>",
  "gateCommands": ["<each confirmed command>"]
}
```

## Step 5: judge the result

- A question or an `assumptions` entry only the user can settle, a new component in the diff, or a
  lab check the change needs → stop, per [Stop and offer an issue](#stop-and-offer-an-issue).
- An adjacent defect step 5 would file → report it in chat.

## Steps 6 and 7: MR/PR

- After the fold and before any push, show the MR/PR description as a draft and ask whether to
  push and open it.
- Put no `Closes` line in the MR/PR.
- The user says no → push nothing, skip step 7 and keep the branch and its worktree.
- After the merge, skip the check that the issue closed.

## Stop and offer an issue

1. Leave any branch and worktree as they are.
2. Tell the user what blocks the build and what you learned.
3. Offer to file it with `scope-issue`, and wait.
4. The user accepts → call the Skill tool with `scope-issue`.

## Report back

- Give each question you settled one `**Question:**` bullet: the answer and why.
- Give each adjacent defect you did not fix one `**Adjacent defect:**` bullet: the file and what
  is wrong.
- MR/PR opened → end with `Work on <slug> is done: <MR/PR link>`.
- Research tier with no MR/PR → end with `Work on <slug> is done.`
- User declined the MR/PR → end with `Work on <slug> is done: <branch> in
  .claude/worktrees/<slug>, not pushed`.
- Handed back → end with `Work on <slug> is handed back: <branch> in .claude/worktrees/<slug> —
  <why>`.

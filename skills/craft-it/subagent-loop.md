# craft-it-loop without the Workflow tool

You run the `craft-it-loop` stages yourself, each through the host’s subagent tool. You end with
the result object `workflow-result.md` documents, so step 5 on reads it as it reads a workflow
return.

- `<loop>` is [craft-it-loop.js](craft-it-loop.js) beside this reference.
- Before stage 1, read `<loop>` once as reference: it holds every prompt function, schema, label
  and result shape named below.

## Dispatch

- Build each prompt with the `<loop>` function the stage names, from step 4's `args`, with
  `worktree` set to the worktree's absolute path.
- End each prompt with "End your reply with one fenced `json` block, an object matching this
  JSON Schema:" and the stage's schema from `<loop>`, as JSON.
- Use the label `<loop>` gives each call as its description or task name.
- Include the issue worktree's absolute path in every agent prompt.
- Dispatch and join each stage using the selected [harness tools](SKILL.md#harness-tools).
- Outside Claude Code → adapt skill-loading instructions in each prompt to the host's loader.
- Run writing agents one at a time.
- Submit all reviewers in a stage before joining them when the harness supports parallel calls.
- A reply with no fenced block, or a block missing a required field → redispatch it once with
  `agentR`'s retry sentence appended.
- Still no block → that call has no result; take the stage's no-result branch from `<loop>`.
- A named role that fails to dispatch → use its bundled prompt on the generic subagent.
- A reviewer that runs without its named role or bundled prompt → list its role in `degraded`.
- Drop `friction` from each block before using it.

## Stages

1. Implement: `implPrompt`, `IMPL_SCHEMA`.
2. Review, every reviewer at once: the two `LENSES` with `lensPrompt` and stage 1's
   `redEvidence`, each with `VERDICT_SCHEMA`.
3. Fix rounds, below.
4. Write the result `<loop>`'s last `return` builds to `<scratchpad>/craft-it-result.json`.

- Set each stage's outcomes (stops, `degraded` entries, nits, questions, `preExisting`,
  `doneWhen`) as `<loop>` sets them after that stage's call.
- Take `head` and `changedFiles` from the latest writing agent's block.
- A stop → write the failure result `<loop>` returns there, then go on to step 5 with it.

## Fix rounds

- A blocking finding is a critical or important one not marked `preExisting`.
- A dead reviewer is one that returned no result.

Each round, numbered from 1:

1. No blocking finding and no dead reviewer → leave the loop.
2. 3 rounds already ran → hand back: "<n> blocking finding(s) and <m> dead reviewer(s)
   outstanding after 3 fix rounds".
3. No live reviewer holds a blocking finding → go to 7.
4. Dispatch the fixer: `fixPrompt` with the live reviewers' blocking findings and the dispute
   list, `FIX_SCHEMA`.
5. No result, or nothing committed, addressed or disputed → stop with a `fix` failure.
6. Add its `disputed` entries to the dispute list with the round.
7. Re-review in one message:
   - Each reviewer holding blocking findings → `reReviewPrompt` with its numbered prior findings
     and open questions, the fixer's report and the head before this fix,
     `RE_REVIEW_SCHEMA`; a dead one gets the fix it missed.
   - Each dead reviewer with no findings → its stage-2 prompt again.
   - Each other live reviewer, when the fixer committed → `fixDiffPrompt` on the fix diff only,
     `FIX_DIFF_SCHEMA`.
8. Merge the replies as `<loop>`'s round does: `findings` plus `added` replace a re-reviewer's
   verdict, its blocking `resolved` entries and answered questions go to `resolved` with the
   round, and a non-zero `heldBack` goes to `heldBack` with the reviewer and round.
9. A re-review with no result → that reviewer is dead and keeps its findings; a fix-diff review
   with no result keeps its pass.
10. The fixer addressed nothing, disputed something, and a re-review that returned still holds a
    blocking finding → hand back: "the fixer disputed every finding it was given and the
    reviewers held".

- A hand-back → write `<loop>`'s `handBack` result.

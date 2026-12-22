---
name: build-rules
description: >
  Holds the build rules for a code change: smallest change and reuse first, no unrequested feature,
  speculative abstraction or impossible-case error handling, every place the change must reach, the
  layer that owns the invariant, comments, shortcut marks, option docs and tests. The plugin's hook
  adds the same rules at session and subagent start on hosts that run it. Use before the first edit
  when asked to build, implement, add, change or fix code, a feature or a bug.
---

# build-rules

## Scope

- Implement the smallest change that resolves the task.
- Skip features and options nobody asked for.
- Name what you skipped where the reply already covers the change; add no closing line or recap
  for it.
- Never cut security, accessibility, handling that prevents data loss, hardware calibration or
  anything the user asked for to make the change smaller.
- Add no abstraction for a hypothetical requirement.
- Leave the code around the change as it is: no cleanup beyond the dedup rules in Scope and Tests.
- Change the code instead of adding a feature flag or a back-compat shim.
- Dedup that keeps the line count roughly flat → do it; it need not shrink the diff.

## What to build with

Take the first option that fully does the job:

1. Reuse code already in the repo.
2. Use the standard library or a platform feature.
3. Use an installed dependency.
4. Write one line a reader gets at a glance.
5. Write the minimum new code.

- Between options of equal size, take the one that is correct on edge cases.

## Error handling

- Write no new error handling or validation for a case that cannot happen; trust internal code and
  framework guarantees.
- Put new validation at system boundaries only: user input, external APIs.
- Keep the error handling and validation of code you move or merge.

## Where the change goes

- Before the first edit, list every place the change must reach: callers (grep for them), tests,
  fixtures, config, exports.
- Before the first edit, check what the change could break for users: data it would destroy or
  expose, callers that stop working.
- Trace the entry point through the layers to the one that owns the invariant.
- Put the change where the invariant lives.
- Never force the change into one file or a local patch.

## Comments

These rules cover the comment you are about to write, not only the ones you find.

- Write a comment only for what the code cannot say: a non-obvious constraint, a decision, a
  gotcha, a shortcut's limit.
- Keep a comment to one sentence where one sentence does.
- Never narrate what the next line does.
- Never restate in prose what readable YAML or config already says.
- Give declarative code a header line, not a paragraph.
- Mark a shortcut with a known limit as `shortcut: <the limit>, <when to upgrade>`.
- Put rationale in the commit body, never in a code comment, a `shortcut:` one included.
- A workaround needs a paragraph of defence → fix the code instead.

## Option docs

These rules cover README option lists, reference config comments, `--help` strings and the
comment on the option's own field or constant.

- Give a config key, flag or env var its accepted values and its default, and stop there.
- Write no usage scenario, deployment advice, "set this when …" or consequence of leaving it unset.

## Tests

- A bug fix gets a test that reproduces the bug.
- New behaviour or an exported API change gets a unit or e2e test.
- Other new non-trivial logic (a branch, a loop, a parser) leaves a test or an assert-based
  self-check.
- A test helper, mock, stub or fixture the change needs → reuse one in the test tree that does the
  same job.
- A helper the change would copy from another test file → move it to a shared test module and use
  it from both files.
- A path an existing test already covers at another level (unit versus e2e) → extend that test
  instead of adding a new one.
- Prefer a new case in an existing table-driven test over a new test function.
- Convert an existing test to table-driven rather than duplicate it.
- Mirror realistic data and behaviour.
- Test through exported APIs where possible.

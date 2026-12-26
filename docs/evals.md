# Running evals

Facts about writing cases, graders and runners are in `MAINTAINING.md`.

## `claude plugin eval`

- Run the top-level `evals/` cases with
  `claude plugin eval . --trust-plugin --model opus --threshold 0.8 --ablation none`.
- In a top-level `evals/` case with five or more graders, give the key grader `weight: 2`.
- Run `claude plugin eval` with `--keep-temp` when a failed run's reply must be read; without it
  the trace is deleted and only the grader verdict survives.
- To run some of the cases, pass `--case` one glob, with no `{a,b}` braces or `[ab]` classes.

## Skill runners

- Set `PLUGIN_DIR=<absolute checkout path>` for `skills/review-bench/run.sh` and the two trigger
  runners below; without it `run.sh` measures the installed plugin, and the trigger runners refuse
  to start.
- Check a `description:` change with a runner whose prompts never name the skill:
  `skills/scope-commit/evals/run_commitflow.sh` for `scope-commit`, `run_trigger.sh` beside it for
  other skills. Both are gitignored and exist only in the maintainer's main checkout.
- Keep the `run_trigger.sh` fixture repo consistent with each prompt, or the agent stops before
  loading any skill.

## Headless sessions

- Run up to 10 headless `claude -p` sessions at once, counting each eval run's `JOBS` (3 runs ×
  `JOBS=3` = 9).
- In a headless `claude -p` run, pipe the prompt on stdin or put it before `--allowed-tools`; that
  flag is variadic and swallows a trailing prompt ("Input must be provided").
- A headless `claude -p` craft-it or assemble-meta eval never exits on its own: craft-it
  step 7's merge poll keeps it alive. Once the PR opens, read the result from the PR and the
  workflow journal, then kill the run.
- Give a headless `pi -p` run without piped input `< /dev/null`; under a Claude Bash call it
  waits forever on the harness stdin socket, 0% CPU, empty output.

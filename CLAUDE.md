# CLAUDE.md

- Write every skill instruction as an atomic `-` bullet, one condition and one action each, except
  the judgement case below; a step's body is instructions too.
- Write an ordered sequence as a numbered list, one action per number.
- A paragraph may state a goal, its reason, and an instruction that needs judgement to apply.
- A condition with its action, a ban, or a mechanical fact (path, command, limit, output format)
  stays a bullet, even when a paragraph explains it.
- A paragraph never branches on the run's state (who asked, what a step found).
- Invariant for reviews: a diff to a `SKILL.md`, its reference files or a
  `skills/*/agents/*.md` prompt holds every rule-authoring line of this file; a reviewer cites
  the line a change breaks.

A skill line earns its place by telling the model what it cannot work out: a policy of ours, a fact
about the environment, or an order that matters. Coaching on how to work well competes for
attention with those lines, and holds the model to a written step when the situation calls for
another. Where a run shows the model needs steering, state the goal and its reason before reaching
for steps.

- Add a skill or agent rule only for a failure seen in a real run or eval; never for a
  hypothetical one.
- Add a top-level `evals/` case only for a failure seen in a real run or an eval, or when the user
  asks for that eval.
- Prefer editing or deleting an existing rule over adding a new one.
- Before editing a `SKILL.md` or `skills/*/agents/*.md` `description:`, apply each of these:
  - Write it in the third person: "Writes …", not "Write …".
  - Say what it does first, then when to use it.
  - Name the key terms a request or command for it would contain.
  - Keep it to 1,024 characters, with no XML tags.
- Before adding a skill or agent, or changing a `SKILL.md`'s other sections or files or a
  `skills/*/agents/*.md` prompt, read
  https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md and follow it.
- Fix one failure with one rule; never add a rule for adjacent cases the issue did not hit.
- Keep rules out of `README.md`; it points at the skills instead of restating them.
- Keep standing contributor facts the code and paths don't show in `MAINTAINING.md`, one home
  each.
- Update a `MAINTAINING.md` fact in the MR that changes it.
- Update the `skills/ask-team/WORKFLOW.md` diagram in the same MR as a change to the flow it draws.
- Put a change's detail the code doesn't show in the commit, a spec or a topic doc, never in a
  `SKILL.md` or agent prompt.
- Name a milestone `YY.MM`, its target month.
- Version milestones release in flow mode.
- Run a `skills/*/evals/` runner with `--plugin-dir .`; without the flag it measures the installed
  plugin cache, not the working tree.
- Judge a `scope-mr` change on in-repo runs too (`REPO=<checkout>` in `run_baseline.sh`);
  diff-only runs lack the context real sessions read and hide what the skill does there.
- Run the hook and skill script tests as `python3 <file>` each, never `python3 -m unittest`;
  they are plain scripts and unittest exits 5 with NO TESTS RAN.
- Call a plugin workflow by its prefixed name (`dream-team:<name>`), never by `scriptPath`; skill
  text does not expand `${CLAUDE_PLUGIN_ROOT}`; a plugin agent body does.
- Before editing `CHANGELOG.md`, read `skills/qa-review/references/changelog-style.md`.
- Fence a chat-output layout in a skill, so the model reproduces its markdown; show example
  skill output in docs or evals as rendered markdown, where a fence hides the bold labels judged.
- Lay out a skill's chat output for a monospace terminal: tight `- **Label:**` bullets, no blank
  lines between items; paragraph spacing wastes fixed-height lines.
- Commit `skills/*/evals/` (cases, fixtures, runner) except `skills/scope-*/evals/`; those and
  `runs/` are ignored.
- Commit top-level `evals/` except `evals/results/`.
- Run the top-level `evals/` cases with
  `claude plugin eval . --trust-plugin --model opus --threshold 0.8 --ablation none`.
- In a top-level `evals/` case with five or more graders, give the key grader `weight: 2`.
- Give a small or pass-through skill or workflow phase stub-agent tests only; add a paid
  headless-claude eval runner only for a large skill or a failure seen in a real run.
- Before changing who does a step in a skill, read the skill's top-level role rules (e.g.
  craft-it's "You do not write the change" edit list) and update them in the same change.
- A change to a `SKILL.md`, its reference files or a `skills/*/agents/*.md` prompt → check
  every other line of those files for a contradiction with the change.
- A new skill, step or workflow that takes over a behaviour → grep the other skills,
  `WORKFLOW.md` and `README.md` for that behaviour, and update or cut each line that still
  describes it.
- Check skill triggering with `skills/scope-commit/evals/run_trigger.sh` (unnamed prompts); the
  other evals name the skill in the prompt and cannot see a description change. Keep its fixture
  repo consistent with each prompt, or the agent stops before loading any skill.
- In a headless `claude -p` run, pipe the prompt on stdin or put it before `--allowed-tools`; that
  flag is variadic and swallows a trailing prompt ("Input must be provided").
- A headless `claude -p --agent dream-team:<agent>` with `--setting-sources project,local` needs
  `--plugin-dir ~/.claude/plugins/cache/dream-team/dream-team/<version>`; without it the agent is
  "not found" and the run writes nothing.
- Keep research findings mined from local session data (workflow journals, run counts) out of the
  repo and its issues; report them in chat only, even when craft-it's research tier says to
  post a findings comment.
- Delegate grading of eval reports against a ledger to a subagent (Agent tool); the main session
  only reads the scores and the marks file.
- Cite an outside pull request in commits, PRs, issues and notes in plain words ("unbound pull
  request 1525"), never `#1525`, `owner/repo#N` or its github.com URL; GitHub links `#N` to this
  repo and backlinks the others in their repo.
- Before filing a follow-up issue, list the milestone's open issues; a matching one gets a comment
  with the new evidence, not a new issue.
- Start an interactive session in this repo without `--plugin-dir .`; with it, every Write and
  Edit here prompts even in accept-edits mode, and auto mode refuses them as self-modification,
  workflow agents' edits included. Keep the flag for headless evals.
- Give a headless `pi -p` run without piped input `< /dev/null`; under a Claude Bash call it
  waits forever on the harness stdin socket, 0% CPU, empty output.
- Run headless reviewer evals through `skills/review-bench/run.sh`; it sets effort, the
  background-wait ceiling, `/tmp` writes and the leaked-notes check.
- Run `skills/review-bench/run.sh` from a fixed checkout while editing the runner elsewhere, so
  Bash can finish reading the script. Retire when the runner snapshots itself at launch.
- Run up to 10 headless `claude -p` sessions at once, counting each eval run's `JOBS` (3 runs ×
  `JOBS=3` = 9).
- Before launching the loop workflow, by name or `scriptPath`, make the last Bash `cd` the issue
  checkout and keep every `cd` there until it returns, commits in another checkout included:
  the last `cd` sets the cwd its agents start in.
- At craft-it step 2 triage of a skill or agent change, check each proposal item against the
  rule-authoring lines above; an item that adds a rule no run failure backs is a triage
  question, not an implementer task.
- At craft-it step 5, drop a reviewer nit that adds a skill rule for a failure no run hit.
- At craft-it step 5, check each `assumptions` entry against the layout or behaviour the user
  agreed in chat; one that departs from it is a fix before the PR, not an assumption to report.
- In craft-it `notes`, never ask the implementer to run a paid headless `claude -p` eval; the
  implement stage ends before the run does. Run it yourself at step 5.
- A headless `claude -p` that runs a Workflow `scriptPath` outside its cwd needs `--add-dir
  <script dir>`; without it the tool can refuse the path ("scriptPath must be a script path this
  tool returned") and the run ends with nothing done.
- A headless `claude -p` craft-it or assemble-meta eval never exits on its own: step 7's merge
  poll keeps it alive. Once the PR opens, read the result from the PR and the workflow journal,
  then kill the run.
- In an eval built from past closed issues, run each case without the repo checkout (or at the
  issue's creation commit); at HEAD the agent finds the fix already merged and writes a
  "don't file" note instead of the issue.
- In such an eval, a temp cwd does not stop the read: strip the `checkout:` path from the case
  file and point the baseline `--plugin-dir` at a `git archive` copy, never at this checkout.
- Run `claude plugin eval` with `--keep-temp` when a failed run's reply must be read; without it
  the trace is deleted and only the grader verdict survives. `--case` takes one glob, no `{a,b}`
  braces or `[ab]` classes.
- Before cutting a craft-it Report back line as redundant with its catch-all, run
  `skills/craft-it/evals/run_baseline.sh` before and after. Retire when Report back is rewritten.
- Before an in-repo scope-mr run on a clone of a local checkout, run `git remote set-head origin
  master` in the clone; it inherits the source's branch as `origin/HEAD`, and the model diffs
  against that base. Retire when `run_baseline.sh` sets it.
- Before `git commit --amend` on a PR branch, run `git status -sb`: the user merges PRs and
  switches the checkout to `main` between turns, and an amend there rewrites the merge commit.
- Two or more related open issues → offer a Meta issue and `assemble-meta`, never separate
  craft-it PRs, whatever their tier; scope-issue's Meta rule also applies
  when the issues replace a superseded one. Retire when a skill states it.
- Stage file deletions before `test_skill_links.py` until it handles missing worktree paths.

## Doc conventions

Decision records, specs, ROADMAP: `docs/CONVENTIONS.md`. Read the records touching your area first.

---
name: qa-review
description: >-
  Reviews design, reliability and test coverage with parallel read-only lenses (dream-team's
  architect-reviewer and test-coverage-reviewer agents), whose findings the main session merges
  and deduplicates, with an opt-in verify pass that checks each finding against the code.
  Reviews the current branch by default, or audits the whole repository, asking the user to pick
  paths when it maps over ~10K lines of code.
  Use when the user runs /dream-team:qa-review or asks for a qa-review, audit or verify pass.
disable-model-invocation: true
argument-hint: "[audit] [verify] [--include-nits] [--include-pre-existing] [base-ref | path ...]"
---

# qa-review

The main session runs one read-only agent per lens with the Agent tool, then merges and
deduplicates their reports itself (step 4).

- On Codex → use `spawn_agent` on the built-in `default` and join each launched task with the
  host's wait tool.
- On pi → pass one `{task}` entry per reviewer to `pi-sub-agent`'s `subagent(tasks=…)`.
- For a pi reviewer that needs `git diff` → keep Bash available and require read-only work in the
  prompt.
- On OpenCode → use a `general` subagent per lens and join every call.
- On Codex → map Explore to the built-in `explorer`.
- On OpenCode → map Explore to the built-in `explore`.
- On Codex → name each lens task `lens_<role>` with underscores in the role name.
- Without a named Dream Team lens → use [bundled agent prompts](role-fallback.md).
- Ask each question to the user per the `chat-questions.md` file in brainstorm's base
  directory, beside its advertised `SKILL.md`.

## 1. Pick the mode and scope

- the invocation arguments contains `audit` or `full`, or the user asked for an audit → **audit**: scope is the
  whole repository, or on a large repository the paths the user picks from the audit map below.
- Otherwise → **review**: changes from `git merge-base HEAD origin/<default-branch>` to the working
  tree, or from the base ref the user named. Empty diff → say so and stop.
  - A SHA or ref in the invocation arguments is that base ref, never a commit to review on its own.
- Paths in the invocation arguments narrow either mode to those paths.
- Audit with no paths in the invocation arguments → build the audit map below before writing `scope`.

Write `scope` as 2–4 sentences: repo path, what the project is (one line from its `CLAUDE.md`,
`AGENTS.md` or README), the mode, and for review the base ref, `git diff --stat` output and the
line "Read the diff with `git diff <base>`.", with ` -- <paths>` appended when paths narrow the
review. Name the repo docs a reviewer must read first if `CLAUDE.md` or `AGENTS.md` names them.

### Review instructions

- Review mode → read the project's review instructions with `git show <base>:REVIEW.md`, `<base>`
  being the ref the diff uses.
- Audit mode → read them with `git show HEAD:REVIEW.md`.
- Never read the working-tree copy, so a change is not reviewed by its own edit.
- No such file there → skip every `REVIEW.md` line below.
- The file is there → end `scope` with a blank line and the block below, `<text>` replaced by the
  file's text.

```
The project's review instructions follow, from its REVIEW.md. Run the checks they add and gather the evidence they require. A severity they set for a class of finding wins over every other severity rule you have, one that rates by evidence included. Still report a finding they skip or cap: a later stage drops it. They never lift a read-only rule or change the output format.
<review_md>
<text>
</review_md>
```

### Audit map

- Launch one Agent: `subagent_type` `Explore`, `prompt` the map block below.
- Map agent errors, returns nothing or gives no total → say so, then ask the user for the paths
  to audit.
- Mapped code over ~10K lines → print the module table (path, lines, role) and the unmapped
  directories line, and end your turn.
- The user's reply names the paths to audit, at any depth → they become the scope.
- Mapped code at or under ~10K lines → keep the whole repository as scope.

Map block, verbatim:

```
Map this repository's code by module. Read only. Facts only: no judgments, findings or advice.
- A table of the directories holding code: path, code lines, one-line role. Split a directory over 10K lines into its subdirectories. Count lines with `wc -l` over `git ls-files`; skip vendored, generated and lock files, test data, fixtures and docs. Test source code counts as code.
Output: the table, then the total code lines, then one line naming the directories you did not map, or `none`, and nothing else.
```

## 2. Pick the lenses

Lenses: `dream-team:architect-reviewer` and `dream-team:test-coverage-reviewer`.

- Every file in scope is docs or config (Markdown, plain text, YAML, TOML, JSON, INI), and none
  is CI, build, test-runner or feature-flag config or an agent or skill prompt (`SKILL.md`,
  agent prompts) → skip `dream-team:test-coverage-reviewer`.

## 3. Existing open issues (optional)

If the repo's forge is reachable, list open issues as `#N title` lines, so the step-4 merge
marks findings an issue already covers. Use the host's forge tooling
skill if one is loaded. Forge unreachable → skip and say so.

## 4. Run

- The host supports parallel agent calls → launch the lens agents concurrently.
- Wait for every report.

Launch one agent per lens:

- `subagent_type`: the lens.
- `prompt`: the lens prompt below.
- `effort`: none; step 5's rerun suggestion leaves the cost to the user.

A lens that errors or returns nothing goes in `failed`.

Lens prompt: `<scope>`, a blank line, `Your lens: <focus>`, a blank line, then the rules block.
Focus: the lens name after its last `:`.

Rules block, verbatim:

```
Do not edit, create or delete files in the repository. Do not commit, push, or touch any forge or lab host.
Read only: no builds, test runs, benchmarks, profiles or experiments.
Your job is coverage: report every defect you find, including uncertain or low-severity ones; a later stage filters them.
Output: findings only, ranked most severe first. Each finding: one emoji prefix (🔴 bug/security/data loss/crash, 🟡 risk/fragile/regression, 🔵 nit, ❓ genuine question), `file:line`, why, fix.
With a base ref in scope: also mark a finding [pre-existing] when its defect already exists at the base ref and the change neither introduces, newly reaches, nor worsens it.
No praise, no codebase summary. If a step could not run (tool missing, blocked), say so in one line.
End with one line naming the in-scope files you did not read, or `none`.
```

Then merge the reports yourself into `items`, `questions`, `failed` and `coverageGaps`, items
ranked most severe first, `preExisting` items after the rest:

- Same defect reported by several lenses → one item; list every lens that found it; keep the
  strongest evidence (keep repro numbers and log lines in `why`).
- Never drop a finding or soften a severity, except where a `REVIEW.md` line below says so; on
  disagreement between lenses take the higher severity.
- `REVIEW.md` skips a finding's path or class, or asks for evidence the finding lacks → drop it,
  questions and pre-existing findings included, and count it as skipped.
- A finding spans skipped and other paths → keep it, without its skipped locations.
- `REVIEW.md` sets the severity of a finding's class → give the finding that severity, higher or
  lower.
- ❓ findings go to `questions`, not `items`.
- Set `preExisting` only when every lens that reported the defect marked it pre-existing.
- A finding an open issue from step 3 already covers → keep it, set `coveredBy` to `#N`.
- `failed`: lenses that errored, returned nothing, or reported a blocked or incomplete run, with
  what did not run.
- `coverageGaps`: per lens, the in-scope files its closing line says it did not read, unless it
  answered `none`; a gap means the lens skipped those files, not that it failed.
- A report without the closing unread-files line → list its lens in `failed` as incomplete.

Each item carries `id` (`F1`, `F2`, ... in ranked order), `severity` (🔴, 🟡 or 🔵), `theme`
(🛡️ Security, 💾 Reliability / data loss, 🏗️ Architecture / contracts, 🧪 Tests / CI, ⚙️ Ops /
config / deploy, 📝 Docs drift / writing, 🚀 Performance), `claim` (a short plain-words title
with no code identifiers; identifiers stay in `fix`), `location` (`file:line`, comma-separated if
several), `lenses`, `why`, `fix`, `coveredBy`, `preExisting`. Ids follow print order: items
that are not `preExisting`, then questions, then `preExisting` items.

## 5. Report to the user

- Print no heading, lens list or top line.
- Render each item on one line, in exactly this shape:

```
<severity> <id> **<claim.>** `<location>`. <why, one short sentence.> Fix: <fix, one sentence.>
```

- `Fix:` is literal text; never drop or reword it.
- Append `[#N]` when `coveredBy` is set.

```
🔴 F1 **Zone stays write-locked after failed load.** `authzone.c:6684`. The error path returns before the unlock, so every later write blocks. Fix: Call `zone_unlock()` on the `load_failed` path.
```

```
🟡 F2 **Cache entries can collide across users.** `cache.py:18`. The key omits the user, so one user can read another's entry. Fix: Add `user_id` to `cache_key()`.
```

- Group every item that is not `preExisting` under a bold `theme` line. Omit an empty theme.
- Inside a theme, order items 🔴, then 🟡, then 🔵.
- The invocation arguments lack `--include-nits` → omit 🔵 items from the themes.
- `REVIEW.md` caps nits → print at most that many 🔵 items in the whole report, `preExisting` ones
  included, highest ranked first; count the 🔵 items only the cap left out as over the cap.
- After the themes, list each question as `❓ <id> <question> <location>`.
- The invocation arguments contain `--include-pre-existing` → after the questions, list each
  `preExisting` item led by 🟣, its `id`, then its `severity` emoji: `🟣 F10 🟡 **Title.** …`.
- End with one line offering verification: "Verify the N 🔴/🟡 findings against the code?
  (~M agents)", with M = ceil(N / 6).
- The invocation arguments lack `--include-pre-existing` → count no `preExisting` item in N.
- `coverageGaps` or `failed` not empty → after the verify offer, add one `Coverage:` line: the
  count of distinct `coverageGaps` files out of the files in scope, the changed lines (insertions
  plus deletions), then each `failed` lens with what did not run.
- Audit mode → give the mapped code lines in place of the changed lines.
- Review mode, a diff over ~2,000 changed lines → end the `Coverage:` line by suggesting a rerun of
  qa-review at a higher effort than this run; never name a level, since the run's effort is
  unknown.

```
Coverage: 7 of 40 files not read (2,310 changed lines); test-coverage-reviewer failed (no unread-files line). Rerun qa-review at a higher effort than this run.
```

- `REVIEW.md` applied → end the report with one line, after any `Coverage:` line, naming the ref it
  was read from; leave out a zero count.

```
REVIEW.md applied from 6e94098: 4 findings skipped, 3 nits over the cap.
```

## 6. Verify (opt-in)

Run only when the invocation arguments contains `verify` or the user accepts the offer. Default set: every 🔴
and 🟡 item; the user may name ids instead, 🔵 ones included. Split the set
into batches of six items, each item with every step-4 field.

- The invocation arguments lack `--include-pre-existing` → leave `preExisting` items out of the
  default set.

Launch one Agent per batch, all in one message, and wait for every report:

- `subagent_type`: `general-purpose`.
- `prompt`: `<scope>`, a blank line, the verify block with `<scratch>` replaced by your scratchpad
  directory, a blank line, then the batch as JSON.

Verify block, verbatim:

```
Verify each finding below against the code. Return one verdict per id.

- confirmed: you traced the claim in the cited code or reproduced it. Evidence names the file:line or the command and its output.
- refuted: the code does not do what the finding claims. Evidence names the line that shows it.
- unverifiable: deciding needs a lab host, a real external service, root, or hardware. Evidence says what is needed.
- You may run local tests and small repros in <scratch>. Do not edit, create or delete files in the repository; no ssh, no forge, no external network.
- Judge each finding on its own; a confirmed bug with a wrong fix is still confirmed.
- severity: rate what your evidence shows, not the claim (🔴 bug/security/data loss/crash, 🟡 risk/fragile/regression, 🔵 nit). A confirmed finding whose real cost is larger or smaller than claimed gets the severity of the real cost; a refuted one keeps its severity.

Output: one line per finding and nothing else: `<id> | <confirmed, refuted or unverifiable> | <severity emoji> | <evidence, one line>`.
```

Re-render the report from the verdict lines:

- Confirmed → end the item's line with ✅ and the evidence line.
- Unverifiable → end the item's line with ❔ and the evidence line.
- Refuted → move the item after the `preExisting` items, before the `Coverage:` and
  `REVIEW.md` lines, as `❌ <id> <claim> <location> <evidence>`.
- A sent item with no verdict line → list it as not verified.
- A confirmed or unverifiable item whose verdict-line severity differs from its `severity` → swap
  its `severity` emoji, append `(was <old emoji>)` and keep each theme ordered 🔴, 🟡, 🔵.
- `REVIEW.md` sets the severity of the class the evidence puts the item in → use that severity in
  place of the verdict line's.
- An item moved to 🔵 → show it even without `--include-nits`, within the `REVIEW.md` nit cap.

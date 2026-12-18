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
- Pass Claude model and effort fields only to Claude Agent calls.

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

### Audit map

- Launch one Agent: `subagent_type` `Explore`, `model` `haiku`, `prompt` the map block below.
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

Before launching, list the lenses that run as a bullet list, one bold name per bullet; list each
skipped lens the same way with its reason.

## 3. Existing open issues (optional)

If the repo's forge is reachable, list open issues as `#N title` lines, so the step-4 merge
marks findings an issue already covers. Use the host's forge tooling
skill if one is loaded. Forge unreachable → skip and say so.

## 4. Run

- The host supports parallel agent calls → launch the lens agents concurrently.
- Wait for every report.

Launch one agent per lens:

- `subagent_type`: the lens.
- `model`: the session model's tier (`opus`, `sonnet`, `haiku` or `fable`), taken from the
  environment section of your system prompt.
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
Output: findings only, ranked most severe first. Each finding: one emoji prefix (🔴 bug/security/data loss/crash, 🟡 risk/fragile/regression, 🔵 nit, ❓ genuine question), `file:line`, why, fix. Mark each [verified] (traced in code) or [suspected].
With a base ref in scope: also mark a finding [pre-existing] when its defect already exists at the base ref and the change neither introduces, newly reaches, nor worsens it.
No praise, no codebase summary. If a step could not run (tool missing, blocked), say so in one line.
End with one line naming the in-scope areas you did not read, or `none`.
```

Then merge the reports yourself into `items`, `questions`, `failed` and `coverageGaps`, items
ranked most severe first, `preExisting` items after the rest:

- Same defect reported by several lenses → one item; list every lens that found it; keep the
  strongest evidence (verified beats suspected; keep repro numbers and log lines in `why`). Set
  `disputed` when one lens marked it verified and another suspected.
- Never drop a finding. Never soften a severity; on disagreement take the higher one.
- ❓ findings go to `questions`, not `items`.
- Set `preExisting` only when every lens that reported the defect marked it pre-existing.
- A finding an open issue from step 3 already covers → keep it, set `coveredBy` to `#N`.
- `failed`: lenses that errored, returned nothing, or reported a blocked or incomplete run, with
  what did not run.
- `coverageGaps`: per lens, the in-scope areas its closing line says it did not read, unless it
  answered `none`; a gap means the lens skipped those areas, not that it failed.
- A report without the closing unread-areas line → list its lens in `failed` as incomplete.

Each item carries `id` (`F1`, `F2`, ... in ranked order), `severity` (🔴, 🟡 or 🔵), `theme`
(🛡️ Security, 💾 Reliability / data loss, 🏗️ Architecture / contracts, 🧪 Tests / CI, ⚙️ Ops /
config / deploy, 📝 Docs drift / writing, 🚀 Performance), `claim`, `location` (`file:line`,
comma-separated if several), `status` (verified or suspected), `disputed`, `lenses`, `why`, `fix`,
`coveredBy`, `preExisting`.

## 5. Report to the user

- Top line, no heading: lenses run and each skipped lens with its reason.
- `failed` not empty → add a `**Failed lenses:**` bullet under the top line, one entry per lens.
- `coverageGaps` not empty → add a `**Coverage gaps:**` bullet, each lens with its unread areas.
- Review mode, a diff over ~2,000 changed lines (insertions plus deletions) and `coverageGaps` not
  empty → end the `**Coverage gaps:**` bullet by suggesting a rerun of qa-review at a higher session
  effort (e.g. `/effort high`).

```
Lenses run: architect-reviewer, test-coverage-reviewer.
- **Failed lenses:** test-coverage-reviewer — incomplete, no unread-areas line.
- **Coverage gaps:** architect-reviewer — `src/db/`, `migrations/`. Rerun qa-review at a higher effort (`/effort high`).
```

- Render each item in one or two lines with its `id`, status icon, claim, `location`, and fix.
- Put exactly one status icon immediately after the `id`: ☑️ for verified and ❔ for suspected.
- Append `(disputed)` when `disputed` is set.
- Append `[#N]` when `coveredBy` is set.

```
F1 ☑️ The retry loop ignores cancellation. `jobs.py:42` — Check cancellation before retrying.
```

```
F2 ❔ The cache key may collide across users. `cache.py:18` — Include the user ID in the key.
```

- Section headings, in this order: `### 🔴 Critical`, `### 🟡 Important`, `### 🔵 Nit`,
  `### ❓ Questions`, `### 🟣 Pre-existing`. Omit an empty section.
- The invocation arguments lack `--include-nits` → omit the `### 🔵 Nit` section.
- The invocation arguments lack `--include-pre-existing` → omit the `### 🟣 Pre-existing` section,
  whatever each item's severity.
- A section omitted for a missing flag held items → after the sections, add one count line with
  each hidden count, naming only the flags that would show something:
  `Hidden: 4 🔵, 2 🟣 — rerun with --include-nits / --include-pre-existing`.
- Render `preExisting` items under `### 🟣 Pre-existing` only, each line led by its `severity`
  emoji.
- Under 🟡, and under 🔴 when it has more than 5 items, group by `theme` with bold sub-headings.
  Omit an empty theme.
- End with one line offering verification: "Verify the N 🔴/🟡 and disputed 🔵 findings
  against the code? (~M agents)", with M = ceil(N / 6). Then the offer to file issues.
- The invocation arguments lack `--include-nits` → drop "and disputed 🔵" from that line and count
  only 🔴/🟡 items in N.
- The invocation arguments lack `--include-pre-existing` → count no `preExisting` item in N.

## 6. Verify (opt-in)

Run only when the invocation arguments contains `verify` or the user accepts the offer. Default set: every 🔴
and 🟡 item, plus each 🔵 item with `disputed` set when the invocation arguments contain
`--include-nits`; the user may name ids instead. Split the set
into batches of six items, each item with every step-4 field.

- The invocation arguments lack `--include-pre-existing` → leave `preExisting` items out of the
  default set.

Launch one Agent per batch, all in one message, and wait for every report:

- `subagent_type`: `general-purpose`.
- `model`: the session model's tier, as in step 4.
- `effort`: `medium`.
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

- Confirmed → replace the status emoji after the item's `id` with ✅ and append the evidence line.
- Unverifiable → replace the status emoji with ❔ and append the evidence line.
- Refuted → move the item to a final `### ❌ Refuted` section with its evidence line.
- A sent item with no verdict line → list it as not verified.
- A confirmed or unverifiable item whose verdict-line severity differs from its `severity` → move
  it to that severity's section and append `(was <old emoji>)`.
- An item moved to 🔵 → show it under `### 🔵 Nit` even without `--include-nits`.
- A confirmed or unverifiable `preExisting` item whose verdict-line severity differs → swap its
  lead emoji and append `(was <old emoji>)` instead.

Do not fix anything. Filing issues waits for the user to pick the items.

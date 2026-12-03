# Codex reviewer commands

The command for the `codex` reviewer, per host. Both prompts ask for the findings legend in
[`SKILL.md`](SKILL.md).

## Any host but Codex CLI

```sh
codex --ask-for-approval never exec --sandbox read-only --ephemeral \
  'Review the diff on stdin. Look for what breaks under stress: untrusted or malformed input,
  partial failure and half-done setup or teardown, timeouts and deadlines, restarts, concurrency,
  and zero, empty or maximum values. Report only what you can point to in the code. Write each
  finding as one "-" bullet: one emoji for its severity (🔴 critical, 🟡 important, 🔵 nit,
  ❓ question), then file:line, why it breaks and the fix, tersely. List the 🔴 findings first,
  then 🟡, 🔵 and ❓.'
```

- Take the model from the `model:` line of its stderr header.

## Codex CLI

```sh
claude -p 'Review the diff on stdin. Look for what breaks under stress: untrusted or malformed
  input, partial failure and half-done setup or teardown, timeouts and deadlines, restarts,
  concurrency, and zero, empty or maximum values. Report only what you can point to in the code.
  Write each finding as one "-" bullet: one emoji for its severity (🔴 critical, 🟡 important,
  🔵 nit, ❓ question), then file:line, why it breaks and the fix, tersely. List the 🔴 findings
  first, then 🟡, 🔵 and ❓.' \
  --output-format json \
  --strict-mcp-config --setting-sources project --disable-slash-commands --tools Read,Grep,Glob
```

- Take its JSON `result` field as the reviewer's output, on a skip too.
- Take the model from the JSON `modelUsage` key with the most `outputTokens`.
- The JSON has `is_error` true or no `result` → report the review skipped, naming its `subtype`
  and its `result` text when present.
- `claude` cannot reach the Anthropic API from Codex's sandbox → report the review skipped and
  name the fix: `network_access = true` under `[sandbox_workspace_write]` in
  `~/.codex/config.toml`, which gives every command in that sandbox network access.

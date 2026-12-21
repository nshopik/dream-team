# Codex reviewer commands

The command for the `codex` reviewer, per host. Both send [`prompt.md`](prompt.md) as the prompt.

- Replace `<skill-dir>` with this skill's base directory, as the harness prints it.

## Any host but Codex CLI

```sh
codex --ask-for-approval never exec --sandbox read-only --ephemeral \
  -c model_reasoning_effort=<level> "$(cat '<skill-dir>/prompt.md')"
```

- Take the model from the `model:` line of its stderr header.
- Take the effort from the `reasoning effort:` line of its stderr header.

## Codex CLI

```sh
claude -p "$(cat '<skill-dir>/prompt.md')" \
  --output-format json --effort <level> \
  --strict-mcp-config --setting-sources project --disable-slash-commands --tools Read,Grep,Glob
```

- Take its JSON `result` field as the reviewer's output, on a skip too.
- Take the model from the JSON `modelUsage` key with the most `outputTokens`.
- Take the effort as the level passed.
- The JSON has `is_error` true or no `result` → report the review skipped, naming its `subtype`
  and its `result` text when present.
- `claude` cannot reach the Anthropic API from Codex's sandbox → report the review skipped and
  name the fix: `network_access = true` under `[sandbox_workspace_write]` in
  `~/.codex/config.toml`, which gives every command in that sandbox network access.

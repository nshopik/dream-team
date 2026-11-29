# Codex reviewer commands

The command for the `codex` reviewer, per host.

## Any host but Codex CLI

```sh
codex --ask-for-approval never exec --sandbox read-only --ephemeral \
  'Review the diff on stdin. Look for what breaks under stress: untrusted or malformed input,
  partial failure and half-done setup or teardown, timeouts and deadlines, restarts, concurrency,
  and zero, empty or maximum values. Report only what you can point to in the code. Tag each
  finding [critical], [important], [nit] or [question] and give its file and line.'
```

## Codex CLI

```sh
claude -p 'Review the diff on stdin. Look for what breaks under stress: untrusted or malformed
  input, partial failure and half-done setup or teardown, timeouts and deadlines, restarts,
  concurrency, and zero, empty or maximum values. Report only what you can point to in the code.
  Tag each finding [critical], [important], [nit] or [question] and give its file and line.' \
  --strict-mcp-config --setting-sources project --disable-slash-commands --tools Read,Grep,Glob
```

- `claude` cannot reach the Anthropic API from Codex's sandbox → report the review skipped and
  name the fix: `network_access = true` under `[sandbox_workspace_write]` in
  `~/.codex/config.toml`, which gives every command in that sandbox network access.

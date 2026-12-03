# Lab work runs in a generic subagent that loads the lab-runner skill

The `lab-runner` agent existed mainly for its `model: sonnet` and `effort: medium` pin, which only
Claude Code reads, and its wait rule named a completion notification only Claude Code sends; on
Codex and pi the plugin already ran its body as a plain subagent prompt. Lab rules live in the
harness-neutral `lab-runner` skill, and callers dispatch a generic subagent told to load it, so
raw lab output still stays out of the caller's context. The cost is the model and effort pin: the
lab subagent runs on the caller's default model.

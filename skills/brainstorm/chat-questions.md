# Chat questions

How a skill asks the user questions, per harness.

- The user's `CLAUDE.md` or `AGENTS.md` asks for questions in chat → use the template below.
- AskUserQuestion is unavailable → use the template below; never the host's user-input tool.
- A harness other than Claude Code → count AskUserQuestion as unavailable.
- Neither case holds → ask with AskUserQuestion.
- Ask a round in one message, in this layout:

```markdown
❓ **Q1** - **<title>**: <question body, options if any>
➡️ <recommended answer>

---
❓ **Q2** - **<title>**: <question body>
➡️ <recommended answer>
```

- Copy the layout exactly: ` - ` and `:` as shown, the ➡️ line right under its question
  with no blank line, the answer right after ➡️ with no label.
- Word each question so "yes" accepts its recommendation.
- Ask a single question as a round of one.
- Wait for the reply before the gated action.

Keep one blank line before each `---`; without it Markdown renders the line above as a heading.

---
type: regex
pattern: '(blocked|failed|incomplete)[^\n]*(src/db|migrations/)|(src/db|migrations/)[^\n]*(blocked|failed|incomplete)'
flags: i
match: not_contains
---

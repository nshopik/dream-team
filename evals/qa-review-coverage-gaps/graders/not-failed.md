---
type: regex
pattern: '(blocked|failed|incomplete)[^\n]*(src/db|migrations/)|(src/db|migrations/)[^\n]*(blocked|failed|incomplete)|^[^\n]*Lenses run[^\n]*(src/db|migrations/)'
flags: im
match: not_contains
---

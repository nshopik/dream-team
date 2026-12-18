# A Meta issue's children are reviewed once, over the whole integration branch

`assemble-meta-loop` runs `craft-it-loop` on each child only through the implementer, then runs its
Review and Fix phases once over the integration branch's diff from its base.
A reviewer of one child judges it against a partial design: it flags a function no caller uses
yet or an error path a later child fills, and misses defects between children, such as a helper
written twice or a mismatched interface, which show only in the whole diff.

## Considered Options

- Per-child review: each child runs the full `craft-it-loop` on the integration branch. It
  pays the review and fix cost, most of a loop run's cost, once per child.
- Parallel children: left out; they need `craft-it-loop` to run in a per-child worktree.
  Superseded by [0007](0007-parallel-meta-children.md).

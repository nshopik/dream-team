`flowlog tail` exits with status 0 when the log file it follows is deleted, so a supervisor never
restarts it and the stream stops silently.

## Proposal

- Return an error from `tail.Follow` when the followed file is removed, and exit with status 1.
- Cover it with a test in `internal/tail/follow_test.go` that deletes the file mid-follow.

## Done when

- `flowlog tail` exits 1 after its file is deleted, and the new test passes.

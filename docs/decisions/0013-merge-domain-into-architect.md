# architect-reviewer absorbs the domain lens

The domain lens ran on every qa-review and craft-it review at about 30% of its tokens, and across
56 craft-it-loop runs it was never the sole blocker: 9 of its 12 important findings repeated
another lens's, and two of the other three were Done-when checks that did not hold (#738). Project
knowledge reaches every reviewer through the repo's `CLAUDE.md` files, and qa-review's through
`AGENTS.md` too, so the lens is deleted and its Done-when check moves into craft-it's
architect-reviewer prompt. We accept losing its outside-facts check; a repo that wants one names
its reference sources in the file its reviewers read.

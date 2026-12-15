# architect-reviewer absorbs sre-engineer

`sre-engineer` ran on every qa-review and craft-it review but added 0 points over the other lenses
on the #217 sweep's typical-size commits; most of its prompt was chaos and test-planning keyword
lists, and its resilience list repeated `architect-reviewer`'s. Its failure focus, its data and
observability paragraph and its flow-control credit check move into `architect-reviewer`, and the
agent is deleted. We accept a possible small loss on very large diffs, where a merged lens scored
46.3 against 51.0 on unbound pull request 1525 (#331), to cut the cost of every review; #719
validates the merge on typical diffs afterwards.

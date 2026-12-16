# Flow mode releases when ready, apart from milestones

After the MVP a flow-mode project builds a backlog of loosely related issues and releases main
whenever what has merged looks ready, like the Linux kernel and most open-source projects. A
flow-mode version milestone is the bucket of what is planned for its month: it has no release
criterion, its due date is a soft target that triggers nothing, and releases go through
`ship-it`, which already releases main at any time. Its close is housekeeping: open issues move
on.

## Considered Options

- Release at the due date (the old rule), with a ready check, a rename on a failing gate and a
  bugfix-only window before it (#722, #723): it grew a 12-rule matrix in `milestone-close` to
  protect a release schedule a release-when-ready project does not have.

---
name: ship-it
description: >-
  Releases main, with or without a milestone: reads the commits and CHANGELOG `[Unreleased]`
  entries since the last release, proposes the next version in the last release's scheme (`0.x`,
  CalVer `YY.MM.MICRO` or SemVer), bumps each version file and moves the entries under the new
  version in one MR, merges that MR once its CI passes, then tags its merge commit. Asks once, for
  the version, unless it came as the argument.
  Use when the user asks to "cut a release", "release main", "ship 26.11", "ship it" or "bump the
  version".
---

# ship-it

## 1. Propose

- Last release: the newest `v*` tag on main; no tag → the last commit that changed the version
  file.
- Read the commits on main since the last release and the CHANGELOG `[Unreleased]` entries.
- Propose the next version from the last release's version, its tag or else the version file;
  the user approves it, names another version or declines:
  - No tag and no version file → `0.1.0`.
  - A `0.x` version → the next minor: `v0.4.0` → `0.5.0`.
  - A CalVer `YY.MM.MICRO` version → this month's `YY.MM`, MICRO one above the last release's in
    the same month, else 0: `v26.11.0` → `26.11.1` in November 2026, `26.12.0` in December.
  - A CalVer month has no leading zero: `27.5.0`, never `27.05.0`.
  - A SemVer version at `1.0` or above → the next minor, unless the user names a CalVer version.
- A version passed as the skill argument → that version is the release; don't wait for a reply.
- The user's yes, the version they name or the skill argument approves the merge and the tag too;
  ask again only where step 3 says so.
- No version file or no CHANGELOG `[Unreleased]` entries → say so in the proposal; create neither.
- The project's `CLAUDE.md` or `AGENTS.md` forbids tagging → the **Tag:** line reads
  `none, <that file> forbids tagging`.
- Lay out the proposal as:

```
- **Version:** <current> → <next>
- **Commits:** <n> since <last tag or version commit>
- **CHANGELOG:** <n> `[Unreleased]` entries move under `[<next>] - <date>`
- **Tag:** `v<next>` on the MR's merge commit, pushed once it merges
```

## 2. Bump

- One commit: bump each version file, rename the CHANGELOG `[Unreleased]` to
  `[<version>] - <date>` and add an empty `[Unreleased]` above it.
- Called from a `milestone-close` offer while that close's docs MR is open → push the commit to
  that MR, then read its state again; else, or merged without the commit, open one MR with it.

## 3. Merge

The approval reaches the merge because the MR holds only the version bump the user approved. Any
other change, in the MR or new on main, still needs the user.

- Run each poll below every 30s through the host's tooling skill, in a background call (Claude
  Code: Bash `run_in_background`), or in the foreground on a host without one.
- Checks take time to register → read the check list as complete, or as empty, only from 2 minutes
  after the MR opens.

Leave the merge to the user when any of these holds:

- The bump commit sits in a `milestone-close` docs MR, whose review approves the doc edits.
- The MR has no CI checks.
- `CLAUDE.md` or `AGENTS.md` forbids agent merges.

Then:

1. Tell the user why the merge is theirs and that you wait for it.
2. Poll until the MR reads `merged` or `closed`, never on "not open".

Otherwise merge it yourself:

1. Poll until every check on the bump commit finishes, or the MR reads `merged` or `closed`.
2. Fetch main and compare it with the main commit step 1 read.
3. Every check passed or was skipped → merge with the merge method the repo's merged MRs used,
   passing the bump commit's SHA as the expected head.

- The MR reads `merged` or `closed` at item 1 → go to step 4.
- A check ends any other way, or the forge refuses the merge → stop: name the check and its result,
  or the refusal, leave the MR open and push no tag.
- Main has new commits at item 2 → list them and ask before merging.

## 4. Tag

- `CLAUDE.md` or `AGENTS.md` forbids tagging → no tag; this wins over the lines below.
- The MR reads `closed`, or its merge commit lacks the bump's changes → push no tag and report why
  in one line.
- The MR merged, by you or by the user → create and push a `v<version>` tag on its merge commit
  without asking, and report it in one line.
- Called from a `milestone-close` offer → the tag message names the milestone.

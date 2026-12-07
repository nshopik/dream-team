# Rendered-page calibration

On 2026-12-07, Chromium 153 rendered these public URLs at a 1280 × 900 viewport with a fresh
profile per URL. The comparison used the web tool’s extracted text and checked passages
against downloaded HTML parsed with BeautifulSoup. These observations informed the fixed
query packets.

**[Git reset manual](https://git-scm.com/docs/git-reset/2.39.3)**

- Extracted text. The hard-reset section limits deletion of untracked paths to ones in the way
  of tracked files.
- Rendered layout. A sidebar table of contents stays separate from the main column. The specific
  option is below the first viewport.

**[Initial Commit working-directory guide][initial-commit]**

- Extracted text. The article says hard reset removes untracked files without limiting that claim
  to paths in the way. It gives a separate command for explicitly removing them.
- Rendered layout. A large image repeats the title and pushes the article body below the first
  viewport. Newsletter and product cards occupy a second column.

**[Scrappey timeout tutorial][scrappey]**

- Extracted text. The article repeats that a timeout bounds the whole request in prose and its
  code example. The example only tests a delayed initial response. Later text correctly describes
  the read timeout as an idle limit between response chunks.
- Rendered layout. A large title image pushes the body below the first viewport. A collapsed
  table of contents appears at the bottom of the first viewport.

**[Mozilla bug 1634453](https://bugzilla.mozilla.org/show_bug.cgi?id=1634453)**

- Extracted text. The reporter and a commenter describe firsthand behavior, with a browser
  version in the comment. The issue status is visible in the text.
- Rendered layout. Tracker panels take up most of the first viewport. A cookie consent overlay
  covers part of the description.

Text preserved the checks that could change citations. It omitted whether substantive content was
below the first viewport, hidden by an overlay, or next to navigation and promotion. First-viewport
clutter was visible on a firsthand source as well as on pages that overstated a claim.

[initial-commit]: https://www.initialcommit.com/blog/git-remove-untracked-files
[scrappey]: https://scrappey.com/blog/a-guide-to-python-requests-timeout-for-reliable-scraping

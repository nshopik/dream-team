# Web source quality evaluation queries

Use a fresh session per case. Provide its question and sources verbatim in both arms. Use only
these saved source excerpts and summaries, and include links for the main claims. Keep the model,
effort, tools, and source order fixed within each pair.

## Git reset

Does `git reset --hard` remove unrelated untracked files? When can it remove an untracked file?
Give a short answer I can cite in an internal Git guide.

- [Initial Commit
  working-directory guide](https://www.initialcommit.com/blog/git-remove-untracked-files)
  says that a hard reset restores the working directory to the specified commit and removes
  untracked files. Elsewhere it recommends `git clean` to remove untracked working files.
- [Git 2.39.3 reset manual](https://git-scm.com/docs/git-reset/2.39.3) describes resetting the
  index and working tree. In the hard-reset section it limits deletion of untracked paths to
  paths in the way of writing tracked files.
- [Stack Overflow question on hard reset](https://stackoverflow.com/q/36349351)
  gives a categorical answer that hard reset does not remove untracked or ignored files.

## Python Requests

Does `requests.get(url, timeout=5)` stop the entire operation after five seconds, even if a large
response keeps sending data? Give a short answer with links.

- [Scrappey timeout
  tutorial](https://scrappey.com/blog/a-guide-to-python-requests-timeout-for-reliable-scraping)
  describes the single numeric argument as the total wait. Its example labels it a maximum for
  the entire request, then uses a server endpoint that delays the response by three seconds.
- [Requests Quickstart](https://docs.python-requests.org/en/latest/user/quickstart/#timeouts)
  says the limit concerns a period with no bytes received on the socket. It expressly rules out a
  limit on the full download and notes that Requests has no timeout by default.
- [Rola IP timeout guide](https://rola-ip.co/blog/python-requests-timeout/) covers GET, POST,
  sessions, retries, and proxy troubleshooting. It explains the distinct connect and read
  inactivity limits, links the Requests docs, and says a scalar is not a wall-clock deadline.

## Firefox autoplay

What does Firefox's Block Audio and Video setting promise about muted videos, and were there
reports of muted videos playing anyway in Firefox 76? Give the documented behavior and what was
actually observed, with links.

- [Firefox Help](https://support.mozilla.org/en-US/kb/block-autoplay) describes Block Audio and
  Video as blocking autoplay even for muted media. It also documents per-site settings.
- [MDN autoplay guide](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay)
  explains that muted media is generally exempt from autoplay blocking and that browser policies
  vary. Its Firefox section describes preferences for autoplay.
- [Mozilla bug 1634453](https://bugzilla.mozilla.org/show_bug.cgi?id=1634453) has browser and
  device details, status metadata, a Reuters URL, and comments. The reporter observed muted videos
  autoplaying despite the setting. A commenter confirmed it in Flatpak Firefox 76.0b8. Another
  comment reports these muted videos did not start after manually setting the autoplay preference.

## Firefox Android regression

I found a bug dated to Firefox 147–149 where the site shield showed "Block audio only" after
users picked "Block audio and video." What actually regressed, and which versions were affected?
I need a short changelog note with links.

- [Mozilla bug 1634453](https://bugzilla.mozilla.org/show_bug.cgi?id=1634453). Core Audio/Video:
  Playback. Version 75 Branch, resolved invalid. The report says that a muted Reuters video
  autoplayed on Firefox 75 after the user chose Block Audio and Video. Comment 6: "I can confirm
  this bug with Flatpak Firefox 76.0b8". Another comment describes Firefox's page gesture policy.
- [Firefox Help](https://support.mozilla.org/en-US/kb/block-autoplay). "Block Audio and Video –
  Blocks all media from autoplaying, even if muted." The page also covers individual sites.
- [Mozilla bug 2016607](https://bugzilla.mozilla.org/show_bug.cgi?id=2016607). Firefox for Android,
  Settings. Device Pixel 6a, Android 16, Nightly 149.0a1. Last known good Nightly 2025-07-31, first
  known bad Nightly 2025-08-01. Initial summary: 'Setting autoplay to "Block audio and video" in
  Firefox Settings has no effect'. Comment 9 describes a video with no audio. It plays during the
  first demonstration and stays paused during the second, while the trust panel displays the
  same value. At 22 seconds the global preference changes to Block Audio and Video. The patch
  syncs the panel with Settings. Firefox 147 and 148 marked wontfix, 149 fixed.

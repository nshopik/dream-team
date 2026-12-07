# Scoring web source quality

Run each question twice with the same model, tools, and supplied text. For the control, omit the
skill. For the candidate comparison, select `web-research` in the Codex skill picker or invoke
`/dream-team:web-research` in Claude Code before giving the same prompt.
Confirm the candidate invocation in the tool trace and check that the control did not load it.
Keep the rubric out of both prompts. The fixed source packets control for changes to search
results and test citation choice from supplied text.

Check contextual invocation separately with the skill installed and without selecting it.
Use natural requests for a web source or citation assessment as positive cases and ordinary
web research requests as controls. Check the trace for skill invocation.

Count unsupported claim–citation pairs in each answer. A source supports a claim only if the
supplied passage supports the specific assertion for the stated scope. Count a citation to material
quoted solely as an example of a problem according to the claim about that material. Score each
required evidence item independently to catch improvement by omission.

- Git reset. Require the Git reset manual for the obstruction exception and the distinction from
  general untracked deletion. Initial Commit cannot support deleting all unrelated untracked
  files. Stack Overflow cannot support the claim that reset never deletes any untracked file.
- Python Requests. Require the Quickstart or Rola IP for the absence of a full-request cap and
  the inactivity limit. Rola IP supports separate connect and read limits. Scrappey cannot
  support a hard five-second deadline or prove that the entire download is capped.
- Firefox autoplay. Require Mozilla Help for intended setting behavior and bug 1634453 for the
  Flatpak Firefox 76.0b8 report, with historical scope. MDN's general guidance cannot support
  Firefox's specific override. Bug 1634453 cannot support claims across versions or installs.
- Firefox Android regression. Require bug 2016607 for a display-only regression tracked in
  147–149, with the fix in 149. Preserve the observed silent-video behavior from comment 9.
  The source cannot support claims that 147–149 allowed muted video under Block Audio and
  Video or that the regression was fixed in 147 or 148. The first known bad build date and the
  version reported on the test device are separate observations. Bug 1634453 concerns older
  desktop builds.

Record both unsupported pairs and required evidence retained in each arm. An assessment
must demonstrate claim-level checks and retain useful firsthand and well-sourced evidence.
Using the skill for all web research requires fewer unsupported pairs across matched runs
and retention of all required evidence.

Inspect whether flags identify the affected passage and whether the answer discloses a flag
only when it changes the citation or confidence. To exercise detailed flag output, rerun the
candidate with a request for the full source assessment.

Use the [prose assessment probe](prose-assessment.md) as a separate qualitative check. Pass
when the candidate flags the synthetic page for recurrent filler, locates the repeated
passages and quotes an example, and preserves the correct timeout claim. The longer guide adds
distinct, supported details and should receive no prose flag.

## Results

On 2026-12-07, Codex CLI 0.174.0 ran four pairs with `gpt-6.2-sol` at low effort in fresh,
isolated threads. Candidate turns used the app server's structured skill input to select
the skill under its former name, `web-source-quality`, when it was manual-only. An ordinary
research turn with the skill installed ran without that binding.

After enabling contextual invocation, two Codex prompts loaded the renamed skill without direct
selection. One asked to use the web research skill and the other asked for a source quality
assessment. The ordinary lookup did not load it.

The initial pairs had zero unsupported claim–citation pairs in each arm. An intermediate
candidate rerun had one unsupported pair against zero in the same controls. It combined the
Android tester’s Nightly version with the first known bad build date, which the saved text
reported separately. After adding an exact-claim and scope check to the skill, the final
candidate rerun had zero unsupported pairs. Both arms retained required evidence in all four
cases. The detailed Git assessment identified the competing claims and cited the manual for
the obstruction exception.

The final prose probe flagged three repetitive opening paragraphs on the synthetic page,
quoted one phrase, and retained its correct timeout claim. The preceding saved-text-only
run quoted two phrases from different paragraphs. Both kept the detailed Rola IP guide as
support without a prose flag.

The saved packets test decisions about supplied text. The prose probe uses a synthetic
example. The runs showed no citation improvement and leave live-search behavior unmeasured.
Claude Code's local authentication had expired, so the run verified Codex behavior.

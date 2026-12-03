#!/usr/bin/env python3
"""Fails on a path from one skill or agent into another skill's files: a
`<base directory>/../<name>/` path, a `](../<name>/` markdown link, a backticked
`../<name>/` path or a `${CLAUDE_PLUGIN_ROOT}/skills/` path. Load the other skill by
name instead. Also fails on a `](x)` link, a backticked `./x` path or a "`x` file in
<skill>'s base directory" mention that names no file, on a `](x.md#anchor)` link whose
anchor names no heading, on a `skills/*/reference/` folder, on an eval prompt whose inlined
`.dream-team/TRACKER.md` differs from `skills/setup-dream-team/tracker-local.md`, and on an
external-review `codex.md` host heading with no ```sh block under it or a command that does not
send `prompt.md`, on a copy of that review prompt elsewhere under skills/, on a `prompt.md`
without its `Output:` legend and on a SKILL.md without its `EXTERNAL_REVIEW_PROMPT_FILE` export.

usage: python3 test_skill_links.py
"""
import os
import re
import subprocess
import sys

CROSS = re.compile(r'(<base directory>/|\]\(|`)(\./)?(\.\./)+[a-z]'
                   r'|CLAUDE_PLUGIN_ROOT\}/skills/')
assert CROSS.search('<base directory>/../craft-it/SKILL.md')
assert CROSS.search('see [x](../../references/glossary.md)')
assert CROSS.search('read `./../craft-it/SKILL.md`')
assert CROSS.search('${CLAUDE_PLUGIN_ROOT}/skills/craft-it/SKILL.md')


def crosses(path, line):
    """A skill's agent prompt may name its own skill's references/ by plugin-root path."""
    role = re.fullmatch(r'(skills/[^/]+)/agents/[^/]+\.md', path)
    own_refs = '${CLAUDE_PLUGIN_ROOT}/' + role[1] + '/references/' if role else ''
    return CROSS.search(line.replace(own_refs, '') if own_refs else line)


ref_line = 'read `${CLAUDE_PLUGIN_ROOT}/skills/qa-review/references/a.md`'
assert not crosses('skills/qa-review/agents/x.md', ref_line)
assert crosses('skills/craft-it/agents/x.md', ref_line)
assert crosses('skills/qa-review/SKILL.md', ref_line)


def slug(heading):
    return re.sub(r'[^\w\- ]', '', heading.strip().lower()).replace(' ', '-')


assert slug('4. Run') == '4-run' and slug('Harness tools') == 'harness-tools'

LOCAL = re.compile(r'\]\(([^)#:\s]*)(?:#([^)]*))?\)|`\./([^`\s]+)`')
NAMED = re.compile(r"`([\w.-]+)` file in ([\w-]+)'s base directory")
assert LOCAL.findall('see [w](WORKFLOW.md#1-x) and `./glossary.md`') == [
    ('WORKFLOW.md', '1-x', ''), ('', '', 'glossary.md')]
assert LOCAL.findall('[x](#a)') == [('', 'a', '')]
assert NAMED.findall("per the `untriaged.md` file in\n  triage-issue's base directory"
                     .replace('\n  ', ' ')) == [('untriaged.md', 'triage-issue')]

paths = subprocess.run(['git', 'ls-files', 'skills'], capture_output=True,
                       text=True, check=True).stdout.split()
assert paths, 'no files listed: run from the repo root'
bad = [f'{p}: reference/ folder: keep the file flat beside SKILL.md'
       for p in paths if re.match(r'skills/[^/]+/reference/', p)]
named = []
for path in paths:
    text = open(path, errors='ignore').read()
    md = path.endswith('.md')
    if 'breaks under stress' in text and path != 'skills/external-review/prompt.md':
        bad.append(f'{path}: a copy of the review prompt: read external-review/prompt.md')
    for n, line in enumerate(text.splitlines(), 1):
        if crosses(path, line):
            bad.append(f'{path}:{n}: cross-skill path: {line.strip()}')
        for link, anchor, dot in LOCAL.findall(line) if md else []:
            target = os.path.join(os.path.dirname(path), link or dot) if link or dot else path
            if not os.path.exists(target):
                bad.append(f'{path}:{n}: no such file: {link or dot}')
            elif anchor and target.endswith('.md') and anchor not in {
                    slug(h) for h in re.findall(r'^#+\s+(.*)$', open(target).read(), re.M)}:
                bad.append(f'{path}:{n}: no such heading: {link}#{anchor}')
    for name, skill in NAMED.findall(re.sub(r'\s+', ' ', text)) if md else []:
        named.append((name, skill))
        if not os.path.exists(f'skills/{skill}/{name}'):
            bad.append(f'{path}: no such file: skills/{skill}/{name}')
if ('untriaged.md', 'triage-issue') not in named:
    bad.append("craft-it's untriaged.md mention no longer matches NAMED: update the pattern")

tracker = open('skills/setup-dream-team/tracker-local.md').read().strip()
for path in subprocess.run(['git', 'ls-files', 'evals/*/prompt.md'], capture_output=True,
                           text=True, check=True).stdout.split():
    for block in re.findall(r'````\n(# Issue tracker: local files\n.*?)\n````',
                            open(path).read(), re.S):
        if block.strip() != tracker:
            bad.append(f'{path}: inlined TRACKER.md differs from tracker-local.md')
codex = open('skills/external-review/codex.md').read()
for host in ('Any host but Codex CLI', 'Codex CLI'):
    if not re.search(rf'^## {host}\n+```sh\n', codex, re.M):
        bad.append(f'skills/external-review/codex.md: no `## {host}` heading over a ```sh block')
prompt = open('skills/external-review/prompt.md').read()
if 'breaks under stress' not in prompt:
    bad.append('skills/external-review/prompt.md: no "breaks under stress": fix the copy check')
if 'Output:' not in prompt or not all(e in prompt for e in '🔴🟡🔵❓'):
    bad.append('skills/external-review/prompt.md: lacks the `Output:` legend')
if "EXTERNAL_REVIEW_PROMPT_FILE='<skill-dir>/prompt.md'" not in open(
        'skills/external-review/SKILL.md').read():
    bad.append('skills/external-review/SKILL.md: no EXTERNAL_REVIEW_PROMPT_FILE export')
if len(re.findall(r'```sh\n[^`]*"\$\(cat \'<skill-dir>/prompt\.md\'\)"', codex)) != 2:
    bad.append('skills/external-review/codex.md: a command does not send prompt.md')
if not re.search(r'^## Codex CLI\n+```sh\n[^`]*--output-format json', codex, re.M):
    bad.append('skills/external-review/codex.md: `claude -p` lacks `--output-format json`')
print('\n'.join(bad) or 'PASS skill links')
sys.exit(1 if bad else 0)

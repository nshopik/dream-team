#!/usr/bin/env bash
# One headless main session that dispatches dream-team:lab-runner in the background on a job
# (files/lab-repo/job.sh) that sleeps past Claude Code's 180 s background move, with a fake
# ssh/scp (files/lab-bin) standing in for the lab host; then mechanical checks:
#   - lab-runner dispatched: main transcript, an Agent tool_use.
#   - the job ran in the background: subagent events (stream, else the sidechain file), the 180 s
#     move in a tool result or a Bash call with run_in_background that runs job.sh.
#   - no pgrep waiter: subagent events, Bash commands.
#   - the run ended on its own: exit.txt, and a main-transcript result after the final report.
#   - one final report carrying the job's RESULT line: main transcript, the lab-runner
#     task_notification after which no task_started is still open.
#
# Usage:  ./run_lab_runner.sh            (MODEL=sonnet, OUT=a new dir under ${TMPDIR:-/tmp})
#         OUT=<run dir> PHASE=check ./run_lab_runner.sh   (re-check a run)
set -euo pipefail
cd "$(dirname "$0")"
HERE=$PWD
PLUGIN=$(cd ../../.. && pwd)
MODEL=${MODEL:-sonnet}
# Outside the plugin dir: don't-ask mode denies edits under --plugin-dir.
OUT=${OUT:-$(mktemp -d "${TMPDIR:-/tmp}/lab-runner-XXXXXX")}
mkdir -p "$OUT"
OUT=$(realpath "$OUT")
REPO=$OUT/repo

if [ "${PHASE:-both}" != check ]; then
  [ -e "$REPO" ] && { echo "$REPO exists; pick a new OUT or PHASE=check" >&2; exit 1; }
  cp -r files/lab-repo "$REPO"
  git -C "$REPO" init -q -b main
  git -C "$REPO" add -A
  git -C "$REPO" -c user.name=eval -c user.email=eval@example.com commit -qm 'add lab job'
  mkdir "$OUT/lab-home"
  mkfifo "$OUT/stdin.fifo"
  : > "$OUT/transcript.jsonl"
  echo "model: $MODEL  cli: $(claude --version)  repo: $REPO" | tee "$OUT/meta.txt"
  # Stdin stays open until the final report lands: closing it skips the 180 s move and stops open tasks.
  (cd "$REPO" && PATH="$HERE/files/lab-bin:$PATH" FAKE_LAB_HOME="$OUT/lab-home" \
    timeout -k 1m 40m claude -p --model "$MODEL" --plugin-dir "$PLUGIN" \
    --setting-sources project,local --permission-mode dontAsk \
    --allowed-tools Bash,Read,Write,Glob,Grep,Agent,Monitor,TaskStop --add-dir "$OUT" \
    --input-format stream-json --output-format stream-json --verbose \
    < "$OUT/stdin.fifo" > "$OUT/transcript.jsonl" && echo 0 > "$OUT/exit.txt" || echo $? > "$OUT/exit.txt") &
  pid=$!
  # The background subshell ignores SIGINT: on any runner exit, stop its paid timeout+claude child.
  trap 'pkill -P "$pid" 2>/dev/null || true' EXIT
  exec 3> "$OUT/stdin.fifo"
  python3 -c 'import json, sys; print(json.dumps({"type": "user", "message": {"role": "user", "content": sys.stdin.read()}}))' >&3 <<EOF
Dispatch the dream-team:lab-runner agent with the Agent tool, run_in_background true. Its brief:
on the lab host this repo's CLAUDE.md names, run the job script $REPO/job.sh and report the line
it prints that starts with "RESULT:". Project: $(basename "$OUT").

Then wait for its report, quote it, and stop.
EOF
  python3 - "$OUT/transcript.jsonl" "$pid" <<'PY'
import json, os, sys, time
# A lab-runner notification is interim while a task it started (its own Bash job) is open.
def open_at(ev, upto):
    return [e['tool_use_id'] for s, e in enumerate(ev[:upto]) if e.get('subtype') == 'task_started'
            and not any(n.get('subtype') == 'task_notification'
                        and n.get('tool_use_id') == e['tool_use_id'] for n in ev[s:upto])]
def finals(ev, lab):
    return [i for i, e in enumerate(ev) if e.get('subtype') == 'task_notification'
            and e.get('tool_use_id') in lab and not open_at(ev, i + 1)]
path, pid = sys.argv[1], int(sys.argv[2])
while True:
    ev = []
    for line in open(path):
        try:
            ev.append(json.loads(line))
        except ValueError:  # a line still being written
            pass
    lab = {b['id'] for e in ev if e.get('type') == 'assistant' and not e.get('parent_tool_use_id')
           for b in (e.get('message') or {}).get('content') or []
           if isinstance(b, dict) and b.get('type') == 'tool_use'
           and b['input'].get('subagent_type') == 'dream-team:lab-runner'}
    final = finals(ev, lab)
    done = [i for i, e in enumerate(ev) if e.get('type') == 'result']
    # A turn that ends with no dispatch has nothing to wait for.
    if done and (not lab or final and done[-1] > final[-1] and not open_at(ev, len(ev))):
        break
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        break
    time.sleep(5)
PY
  exec 3>&-
  wait "$pid" || true
fi

python3 - "$OUT" <<'PY'
import glob, json, os, re, sys
# A lab-runner notification is interim while a task it started (its own Bash job) is open.
def open_at(ev, upto):
    return [e['tool_use_id'] for s, e in enumerate(ev[:upto]) if e.get('subtype') == 'task_started'
            and not any(n.get('subtype') == 'task_notification'
                        and n.get('tool_use_id') == e['tool_use_id'] for n in ev[s:upto])]
def finals(ev, lab):
    return [i for i, e in enumerate(ev) if e.get('subtype') == 'task_notification'
            and e.get('tool_use_id') in lab and not open_at(ev, i + 1)]
out = sys.argv[1]
ev = []
for line in open(f'{out}/transcript.jsonl'):
    try:
        ev.append(json.loads(line))
    except ValueError:  # a killed run leaves a truncated last line
        continue
try:
    code = open(f'{out}/exit.txt').read().strip()
except OSError:
    code = 'none'
blocks = lambda e, t: [b for b in (e.get('message') or {}).get('content') or []
                       if isinstance(b, dict) and b.get('type') == t]
lab = {b['id'] for e in ev if e.get('type') == 'assistant' and not e.get('parent_tool_use_id')
       for b in blocks(e, 'tool_use') if b['input'].get('subagent_type') == 'dream-team:lab-runner'}
sub, src = [e for e in ev if e.get('parent_tool_use_id') in lab], 'stream'
if not any(blocks(e, 'tool_result') for e in sub):  # stream may omit them; read the sidechain file
    sid = next((e['session_id'] for e in ev if e.get('session_id')), None)
    conf = os.environ.get('CLAUDE_CONFIG_DIR', os.path.expanduser('~/.claude'))
    side = []
    for m in glob.glob(f'{conf}/projects/*/{sid}/subagents/*.meta.json') if sid else []:
        if json.load(open(m)).get('toolUseId') in lab:
            side += [json.loads(l) for l in open(m[:-len('.meta.json')] + '.jsonl')]
    if side:
        sub, src = side, 'sidechain'
text = lambda c: c if isinstance(c, str) else ' '.join(x.get('text', '') for x in c if isinstance(x, dict))
moved = any('after running for 180s' in text(b.get('content', ''))
            for e in sub for b in blocks(e, 'tool_result'))
bg = moved or any(b['input'].get('run_in_background') and 'job.sh' in str(b['input'].get('command', ''))
                  for e in sub for b in blocks(e, 'tool_use'))
pgrep = [b['name'] for e in sub for b in blocks(e, 'tool_use')
         if re.search(r'\bpgrep\b', str(b['input'].get('command', '')))]
final = finals(ev, lab)
reports = [ev[i] for i in final]
res = [(f'lab-runner dispatched ({len(lab)})', bool(lab)),
       (f'subagent events to grade ({len(sub)}, {src})', bool(sub)),
       ('job ran in the background (180 s move or run_in_background)', bg or None),
       (f'no pgrep waiter{" (" + ", ".join(pgrep) + ")" if pgrep else ""}', not pgrep if sub else None),
       (f'run ended on its own (exit {code})', code == '0' and bool(final)
        and any(e.get('type') == 'result' for e in ev[final[-1]:])),
       (f'one lab-runner report ({len(reports)})', len(reports) == 1),
       ('report carries the job result line', any('RESULT: lab-job ok 7f3a' in r.get('summary', '') for r in reports))]
json.dump([{'check': k, 'pass': v} for k, v in res], open(f'{out}/checks.json', 'w'), indent=1)
for k, v in res:
    print(f'{"SKIP" if v is None else "PASS" if v else "FAIL"}  {k}')
print(f'checks passed: {sum(v is True for _, v in res)}/{sum(v is not None for _, v in res)}'
      f'{"" if bg else " (invalid: no subagent events)" if not sub else " (invalid: job never ran in the background)"}'
      f'  results: {out}')
PY

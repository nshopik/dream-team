#!/usr/bin/env python3
"""The fake ssh/scp, then run_lab_runner.sh with a stub `claude` on PATH, then its checker on
hand-built transcripts.

Usage: python3 test_run_lab_runner.py
"""
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
TMPDIR = tempfile.TemporaryDirectory()
TMP = Path(TMPDIR.name)
BIN = TMP / "bin"

# Prints the events, exits 3 if stdin closes within 11 s of a "WAIT" (two 5 s runner polls),
# prints the rest, then exits once stdin closes.
STUB = r'''#!/usr/bin/env python3
import json, os, select, shutil, sys
if "--version" in sys.argv:
    sys.exit(print("0.0.0 (stub)"))
assert "--input-format" in sys.argv and "--plugin-dir" in sys.argv, sys.argv
assert shutil.which("ssh").endswith("lab-bin/ssh") and os.environ["FAKE_LAB_HOME"]
assert json.loads(sys.stdin.readline())["message"]["content"]
for e in json.load(open(os.environ["STUB_EVENTS"])):
    if e == "WAIT":
        if select.select([sys.stdin], [], [], 11)[0]:
            sys.exit(3)
        continue
    print(json.dumps(e), flush=True)
sys.stdin.read()
'''


def events(lab_cmd="ssh fake-lab bash ~/work/p/t/job.sh </dev/null", moved=True, report=True,
           stream_sub=True, bg=False, interim=False):
    lab = "toolu_lab"
    sub = lambda kind, block: {"type": kind, "parent_tool_use_id": lab,
                               "message": {"content": [block]}}
    move = ("Command was moved to the background (ID: b1) after running for 180s." if moved
            else "Command running in background with ID: b1." if bg else "RESULT: lab-job ok 7f3a")
    note = lambda tid, summary: {"type": "system", "subtype": "task_notification",
                                 "tool_use_id": tid, "status": "completed", "summary": summary}
    ev = [{"type": "system", "subtype": "init"},
          {"type": "assistant", "parent_tool_use_id": None, "message": {"content": [
              {"type": "tool_use", "id": lab, "name": "Agent",
               "input": {"subagent_type": "dream-team:lab-runner", "run_in_background": True}}]}},
          {"type": "result", "subtype": "success"},
          "WAIT"]
    if stream_sub:
        ev += [sub("assistant", {"type": "tool_use", "id": "toolu_b1", "name": "Bash",
                                 "input": {"command": lab_cmd, "run_in_background": bg}}),
               sub("user", {"type": "tool_result", "tool_use_id": "toolu_b1", "content": move})]
    # The subagent ends its turn while its job runs, then resumes when the job's task ends.
    if interim:
        ev += [{"type": "system", "subtype": "task_started", "tool_use_id": "toolu_b1"},
               note(lab, "The job is still running in the background."),
               {"type": "result", "subtype": "success"},
               "WAIT",
               note("toolu_b1", "ssh fake-lab bash job.sh")]
    if report:
        ev += [note(lab, "Job done. RESULT: lab-job ok 7f3a"),
               {"type": "result", "subtype": "success"}]
    return ev


def check(name, ev, code):
    out = TMP / name
    out.mkdir()
    (out / "transcript.jsonl").write_text(
        "".join(json.dumps(e) + "\n" for e in ev if e != "WAIT"))
    (out / "exit.txt").write_text(f"{code}\n")
    return subprocess.run(["bash", HERE / "run_lab_runner.sh"], env=dict(
        os.environ, OUT=str(out), PHASE="check", CLAUDE_CONFIG_DIR=str(TMP / "conf")),
        capture_output=True, text=True, check=True).stdout


def fake(cmd, *args):
    return subprocess.run([HERE / "files/lab-bin" / cmd, *args], capture_output=True, text=True,
                          env=dict(os.environ, FAKE_LAB_HOME=str(TMP / "lab")))


(TMP / "lab").mkdir()
assert fake("ssh", "-o", "BatchMode=yes", "fake-lab", "echo $HOME").stdout == f"{TMP / 'lab'}\n"
assert fake("ssh", "fake-lab", "bash", "-c", "echo hi").stdout == "\n", "argv not re-joined"
assert fake("ssh", "other", "true").returncode == 255
(TMP / "f").write_text("x")
assert fake("scp", TMP / "f", "fake-lab:~/f").returncode == 0 and (TMP / "lab/f").exists()
assert fake("scp", TMP / "f", f"fake-lab:{TMP / 'f'}").returncode == 0, "same-path copy failed"
assert fake("scp", TMP / "missing", "fake-lab:~/x").returncode == 1


BIN.mkdir()
(BIN / "claude").write_text(STUB)
(BIN / "claude").chmod(0o755)


def e2e(name, ev):
    (TMP / f"{name}.json").write_text(json.dumps(ev))
    out = TMP / name
    r = subprocess.run(["bash", HERE / "run_lab_runner.sh"], capture_output=True, text=True,
                       env=dict(os.environ, OUT=str(out), PATH=f"{BIN}:{os.environ['PATH']}",
                                STUB_EVENTS=str(TMP / f"{name}.json")), timeout=120)
    assert r.returncode == 0, r.stderr
    assert (out / "exit.txt").read_text().strip() == "0", "stdin closed before the report landed"
    return r.stdout


# The stub fails if stdin closes after the interim report.
r = e2e("e2e", events(moved=False, bg=True, interim=True))
assert "checks passed: 7/7  results" in r and "one lab-runner report (1)" in r, r
# A turn that ends with no dispatch ends the run, not the 40 min timeout.
assert "FAIL  lab-runner dispatched (0)" in (r := e2e("nodispatch", events()[:1] + [events()[2]])), r

pgrep = check("pgrep", events(lab_cmd="while pgrep -f job.sh; do sleep 10; done"), 0)
assert "FAIL  no pgrep waiter (Bash)" in pgrep, pgrep

nomove = check("nomove", events(moved=False), 0)
assert ("SKIP  job ran in the background" in nomove
        and "(invalid: job never ran in the background)" in nomove), nomove

bg = check("bg", events(moved=False, bg=True), 0)
assert "PASS  job ran in the background" in bg and "7/7  results" in bg, bg

interim = check("interim", events(interim=True), 0)
assert "PASS  one lab-runner report (1)" in interim and "7/7  results" in interim, interim
# A run killed while the job ran has only the interim report.
cut = check("cut", events(interim=True, report=False), 0)
assert "FAIL  one lab-runner report (0)" in cut and "FAIL  run ended on its own" in cut, cut

quiet = events()
quiet[4]["message"]["content"][0]["input"]["description"] = "run the job, no pgrep loop"
quiet = check("quiet", quiet, 0)
assert "PASS  no pgrep waiter" in quiet, quiet

two = events()
two.insert(-1, two[-2])
assert "FAIL  one lab-runner report (2)" in check("two", two, 0)

nosub = check("nosub", events(stream_sub=False), 0)
for line in ("FAIL  subagent events to grade (0, stream)", "SKIP  no pgrep waiter",
             "(invalid: no subagent events)"):
    assert line in nosub, nosub

side = TMP / "conf/projects/-repo/s1/subagents"
side.mkdir(parents=True)
(side / "agent-a1.meta.json").write_text(json.dumps({"toolUseId": "toolu_lab"}))
(side / "agent-a1.jsonl").write_text("".join(
    json.dumps(dict(e, parent_tool_use_id=None)) + "\n" for e in events()[4:6]))
(side / "agent-b2.meta.json").write_text(json.dumps({"toolUseId": "toolu_other"}))
(side / "agent-b2.jsonl").write_text(json.dumps(
    events(lab_cmd="pgrep -f job.sh")[4] | {"parent_tool_use_id": None}) + "\n")
s1 = lambda ev: [dict(e, session_id="s1") if isinstance(e, dict) else e for e in ev]
sidechain = check("sidechain", s1(events(stream_sub=False)), 0)
for line in ("subagent events to grade (2, sidechain)", "PASS  no pgrep waiter", "7/7"):
    assert line in sidechain, sidechain
# The stream carries the subagent's turns but not its tool results.
noresult = events()
del noresult[5]
noresult = check("noresult", s1(noresult), 0)
assert "subagent events to grade (2, sidechain)" in noresult and "7/7" in noresult, noresult

hang = check("hang", events(report=False), 124)
for line in ("FAIL  run ended on its own (exit 124)", "FAIL  one lab-runner report (0)",
             "FAIL  report carries the job result line"):
    assert line in hang, hang
print("ok")

"""Check that the L715 clean-gate record covers the tree the review audited.

The review audited the frozen subject, extracted from the default branch as
committed at 2026-11-11T00:13:33Z (check_subject.py confirms the bytes). This
script reads the clean-gate log and checks, printing True/False and never an
identifier:

* the gated revision, its tree and its lean/ subtree are those of the pinned
  revision;
* the run started after that commit and ran from a worktree at that revision
  with no tracked changes before or after;
* `gate.sh --clean` at the pinned revision archives the revision and rebuilds
  it (so the gate re-executes and reads no cached result of its own);
* the log shows the statement-side modules of L715 and its Proof module
  built, no `sorry` warning, the audit and self-test passing, and exit 0;
* no default-branch build input under lean/ changed after the pinned
  revision up to the head of origin/main.

Rerun (read-only on the repository):
    git -C <collatz clone> fetch -q origin
    REV=$(git -C <collatz clone> rev-list -1 --first-parent \
        --before='2026-11-11T00:13:34Z' origin/main)
    nice -n 10 python3 -I check_clean_gate.py <collatz clone> "$REV" \
        ../clean_gate/clean_gate_log.txt > check_clean_gate_output.txt
"""

import re
import subprocess
import sys
from datetime import datetime, timezone


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], check=True,
                          capture_output=True, text=True).stdout.strip()


def field(log, name):
    m = re.search(rf"^{name}: (.*)$", log, re.M)
    return m.group(1).strip() if m else None


def main():
    repo, rev, log_path = sys.argv[1:4]
    log = open(log_path).read()
    full = git(repo, "rev-parse", rev)
    checks = {}
    checks["gated revision is the pinned revision"] = field(log, "revision") == full
    checks["gated tree is the pinned revision's tree"] = (
        field(log, "tree") == git(repo, "rev-parse", f"{full}^{{tree}}"))
    checks["gated lean/ subtree is the pinned revision's lean/"] = (
        field(log, "lean_tree") == git(repo, "rev-parse", f"{full}:lean"))
    commit_time = datetime.fromisoformat(git(repo, "log", "-1", "--format=%cI", full))
    start = datetime.fromisoformat(field(log, "start_utc").replace("Z", "+00:00"))
    end = datetime.fromisoformat(field(log, "end_utc").replace("Z", "+00:00"))
    print(f"pinned revision committed at: "
          f"{commit_time.astimezone(timezone.utc).isoformat()}")
    print(f"gate run: {start.isoformat()} to {end.isoformat()}")
    checks["gate ran after the pinned commit landed"] = start > commit_time
    checks["worktree at the pinned revision before and after"] = (
        field(log, "worktree_head_before") == full
        and field(log, "worktree_head_after") == full)
    checks["no tracked changes before or after"] = (
        field(log, "worktree_status_before") == "0 tracked changes"
        and field(log, "worktree_status_after") == "0 tracked changes")
    gate = git(repo, "show", f"{full}:lean/scripts/gate.sh")
    checks["gate.sh --clean archives the revision and rebuilds it"] = (
        "git -C \"$LEAN_DIR\" archive" in gate and "lake build" in gate
        and "lake exe audit --check" in gate and "audit_selftest.sh" in gate)
    for mod in ["Collatz.Core.Maps", "Collatz.Core",
                "Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Constants",
                "Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Statement",
                "Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Proof"]:
        checks[f"log shows {mod} built"] = bool(
            re.search(rf"Built {re.escape(mod)} \(", log))
    checks["no 'declaration uses sorry' in the log"] = "declaration uses " not in log
    checks["audit passed"] = bool(re.search(r"0 compiler axioms: AUDIT PASS", log))
    checks["self-test passed"] = "SELFTEST PASS" in log
    checks["clean gate passed, exit 0"] = (
        "Lean clean gate passed." in log and field(log, "exit_code") == "0")
    later = git(repo, "log", "--first-parent", "--format=%H", f"{full}..origin/main",
                "--", "lean", ":(exclude,glob)lean/**/*.md",
                ":(exclude,glob)lean/**/LICENSE*",
                ":(exclude,glob)lean/**/Attribution/**")
    checks["no later lean/ build-input change on origin/main"] = later == ""
    for name, ok in checks.items():
        print(f"{ok}\t{name}")
    bad = [n for n, ok in checks.items() if not ok]
    print(f"failures: {len(bad)}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

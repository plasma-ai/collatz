#!/usr/bin/env python3
"""Evidence orchestrator for the relative-phase wall page.

Runs the page's full battery -- the attack pair (primary aggregator with
its four verdict-flipping controls, independent check), the exact (7,5)
enumerator replay against the tracked orbit engine, and the two later
independent implementations (`converge_independent.py` and
`resolve_independent.py`, the latter with four controls of its own) -- writing
every output into a temporary directory so the tracked tree stays clean.

Standard library only.  Expected terminal line: status=pass.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def repo_root() -> Path:
    p = HERE
    while p != p.parent:
        if (p / "collatz" / "lemmas.md").is_file():
            return p
        p = p.parent
    raise SystemExit("repo root with collatz/lemmas.md not found above evidence dir")


def run(cmd, cwd=None):
    proc = subprocess.run([sys.executable, *map(str, cmd)], cwd=cwd,
                          text=True, capture_output=True)
    return proc.returncode, proc.stdout + proc.stderr


def main() -> int:
    root = repo_root()
    out = Path(tempfile.mkdtemp(prefix="relative_phase_wall_"))
    failures = 0

    def expect(label, rc, text, want_rc, needles=()):
        nonlocal failures
        ok = rc == want_rc and all(n in text for n in needles)
        if not ok:
            failures += 1
        print(f"[{'OK' if ok else 'FAIL'}] {label}: rc={rc} (want {want_rc})"
              + (f", needles={list(needles)}" if not ok else ""))

    rc, text = run([HERE / "run_all.py", out / "primary"])
    expect("primary engine + 4 controls", rc, text, 0,
           ("controls_rejected=4/4", "status=pass"))

    rc, text = run([HERE / "independent_wall_check.py", out / "independent"])
    expect("independent wall check", rc, text, 0,
           ("checks=11 failures=0", "status=pass"))

    rc, text = run([HERE / "converge_independent.py"])
    expect("independent implementation (converge_independent.py)", rc, text, 0,
           ("checks_failed=0", "status=pass"))

    rc, text = run([HERE / "phase_wall_extension.py"])
    expect("extension battery (phase_wall_extension.py, secs. 4-8)", rc, text, 0,
           ("checks_failed=0", "status=pass"))

    rc, text = run([HERE / "resolve_independent.py", out / "resolve"])
    expect("independent implementation (resolve_independent.py)", rc, text, 0,
           ("checks_failed=0", "status=pass"))

    for ctrl in ("truncated_log", "weak_power", "saturate_model", "bad_window"):
        rc, text = run([HERE / "resolve_independent.py", out / f"ctrl_{ctrl}",
                        f"--control={ctrl}"])
        expect(f"resolve_independent.py control rejected: {ctrl}", rc, text, 1,
               ("[FAIL]",))

    rc, text = run([HERE / "rerun_exemplar_75.py", out / "exemplar_75"], cwd=root)
    expect("(7,5) exemplar replay against the tracked enumerator", rc, text, 0,
           ("checks=6 failures=0", "status=pass"))

    print(f"engines_failed={failures}")
    print(f"status={'pass' if failures == 0 else 'fail'}")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

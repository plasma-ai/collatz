"""Evidence entry point for L690 (keyhole ladder rigidity).

The claim's machine checks are the rigidity lead's exhaustive certificates;
this dispatcher runs them in place, with real exit codes:

  keyhole_ladder_rigidity/evidence/main.py            the rigidity
      certificate (single-rung fiber law, ladder interval, exhaustive
      residue rings at its stated moduli);
  keyhole_ladder_rigidity/evidence/mutation_audit.py  the planted-mutation
      audit, which must fail closed.

Exits 0 iff both exit 0.  Stdlib only; exact integers.
"""

import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def repo_root() -> str:
    d = HERE
    while d != os.path.dirname(d):
        if os.path.exists(os.path.join(d, "math", "lemmas.md")):
            return d
        d = os.path.dirname(d)
    raise SystemExit("repo root with math/lemmas.md not found")


def main() -> int:
    lead = os.path.join(repo_root(), "math", "spine_potential",
                        "L315_reaching_one_iff_kills", "leads",
                        "keyhole_ladder_rigidity", "evidence")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    # mutation_audit.py's --output defaults into the tracked corpus; send its
    # report to scratch so the gate battery never dirties the lead's tree.
    tmpdir = tempfile.mkdtemp(prefix="l690_mutation_audit_")
    failed = []
    for name in ("main.py", "mutation_audit.py"):
        argv = [sys.executable, os.path.join(lead, name)]
        if name == "mutation_audit.py":
            argv += ["--output",
                     os.path.join(tmpdir, "mutation_results.json")]
        print(f"== running keyhole_ladder_rigidity/evidence/{name} ==",
              flush=True)
        rc = subprocess.run(argv, cwd=lead, env=env).returncode
        print(f"== {name} exit {rc} ==", flush=True)
        if rc != 0:
            failed.append(name)
    status = "PASS" if not failed else "FAIL"
    print(f"\nL690 EVIDENCE: {status} drivers=2 "
          f"failed={failed if failed else 'none'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

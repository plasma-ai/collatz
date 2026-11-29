"""Mutation runs of the frozen evidence (subject copy), to see that legs can fail.

Loads the frozen main.py as a module (path in argv[1]; default: the
repository path, read from the repository root), applies one mutation per
run, runs main() with --quick and reports the exit status. Its 'tools'
import resolves in the checkout's environment.
  M0: no mutation (control; expect 0)
  M1: the card's table entry for d = 11 changed from 10 to 11 (expect != 0)
  M2: ht(m) lowered by 10^4, so that (A) holds widely (expect the (iii) and
      (iv) legs and the observation to fail, != 0)
"""

import importlib.util
import io
import sys
from contextlib import redirect_stdout

sys.dont_write_bytecode = True  # write no __pycache__ beside the frozen file

SUBJECT = "wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/main.py"


def load():
    spec = importlib.util.spec_from_file_location("l13486_main", SUBJECT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run(label, mutate):
    mod = load()
    mutate(mod)
    sys.argv = ["main.py", "--quick"]
    buf = io.StringIO()
    with redirect_stdout(buf):
        status = mod.main()
    failing = [line.strip() for line in buf.getvalue().splitlines() if "[ok]" not in line and line.strip()]
    print(f"{label}: exit status {status}")
    for line in failing:
        print(f"    {line}")


def m1(mod):
    mod.QUICK_TABLE[11] = 11


def m2(mod):
    original = mod.ht
    mod.ht = lambda m, spread: original(m, spread) - 10**4


def main():
    global SUBJECT
    if len(sys.argv) > 1:
        SUBJECT = sys.argv[1]
    print(f"loading {SUBJECT}")
    run("M0 (none)", lambda mod: None)
    run("M1 (table d=11 -> 11)", m1)
    run("M2 (ht lowered by 10^4)", m2)


if __name__ == "__main__":
    main()

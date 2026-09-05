"""Driver: the post-tape universality lead's four exact checks.

Runs, in order: THEOREM 1 end-to-end by exhaustion (all odd-start words,
H <= 10); THEOREM 2 on six words at t = 0..3 with positional predictions
asserted against the true orbit and access 0; the class-invariance /
LEMMA A census / identical-window legs; LEMMA C residue constancy and
the type-B non-vacuity witness. Exits non-zero on any assertion failure.
"""
import os, runpy, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
for script in (
    "indep_post_tape.py",
    "extended_post_tape.py",
    "extended_post_tape2.py",
    "extended_post_tape3.py",
):
    sys.argv = [script]
    try:
        runpy.run_path(script, run_name="__main__")
    except SystemExit as e:  # scripts end with sys.exit(0/1); 0 must not halt the batch
        if e.code not in (0, None):
            raise
print("POST-TAPE UNIVERSALITY EVIDENCE: ALL CHECKS PASS")

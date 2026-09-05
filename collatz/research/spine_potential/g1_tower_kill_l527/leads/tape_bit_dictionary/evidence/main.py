"""Driver: the tape-bit dictionary's independent checker, bounded default.

Runs indep_dictionary.py over every word of length <= 8 (residues found
by exhaustive search, uniqueness proved by the same search) plus a
300-seed orbit sweep, the 144-case local-A brute force, and the
naive-law mutation refutation. Expected runtime about two minutes; the
full run (lengths <= 12, 3,000 seeds — counts pinned on the evidence
index) is `python3 indep_dictionary.py`. Exits non-zero on any failure.
"""
import os, runpy, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.argv = ["indep_dictionary.py", "8", "300"]
try:
    runpy.run_path("indep_dictionary.py", run_name="__main__")
except SystemExit as exc:
    if exc.code not in (0, None):
        sys.exit(exc.code)
print("TAPE-BIT DICTIONARY EVIDENCE: ALL CHECKS PASS")

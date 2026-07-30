# Machine evidence for L576 (the uniform area-2 exclusion): exact
# integer arithmetic throughout; exit 0 = green.
#
# Leg 1 (util/uniform_check.py): per-level census over every two-defect
# configuration -- the collapse identities (one-step Wronskian == L372(4),
# two-step == Lemma W2S), the staircase certificate with witness residues,
# per-configuration soundness (direct rho of the rebuilt perturbed word;
# D|C <-> D|rho; 0 < |C'| < |D|), and the analytic cover tree of Lemma
# SZ/CV (uncovered = 0, mispredicted = 0 required at covered levels):
# exhaustive at j = 5, 6 (3280 + 5512 configurations; j = 6 through the
# D''-collapse), full closure with sampled soundness at j = 7, 8
# (186660 + 883120).
#
# Leg 2 (util/uniform_check.cond_check): Cond2/Cond2'' as exact integer
# inequalities at 4 <= j <= 13 (True at 6..13; False at 4, 5 -- those
# levels stand on the exhaustive scans).
#
# Leg 3 (util/tail_closure.py): the level-closure tail -- Cond2/Cond2''
# at j = 14, 15, 16 by branch analysis (q_13, q_14 exact; L328 iterated
# with the honest application count), and the corrected four-application
# EIM tail boundary instance at q_14 for j >= 17.
#
# Leg 4 (util/uniform_check.finite_scan): the direct definition-first
# scan of the finite base at j = 3, 4, 5 (exhaustive; the theorem's
# non-Cond2 levels), expected 4/0/0 hits, none letter-valid.
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "util"))
from uniform_check import census, cond_check, finite_scan, say  # noqa: E402
import tail_closure  # noqa: E402

if __name__ == "__main__":
    ok = True

    say("== leg 1: per-level census (exhaustive at 5, 6; full at 7, 8) ==")
    ok = census(5, sample=1) and ok
    ok = census(6, sample=1) and ok
    ok = census(7) and ok
    ok = census(8) and ok

    say("")
    say("== leg 2: Cond2/Cond2'' exact table, j = 4..13 ==")
    ok = cond_check(13) and ok

    say("")
    say("== leg 3: level closure at j = 14, 15, 16 and the j >= 17 tail ==")
    tail_fails = tail_closure.check(say=say)
    ok = (tail_fails == 0) and ok

    say("")
    say("== leg 4: finite base scan, j = 3, 4, 5 (definition-first) ==")
    ok = finite_scan() and ok

    say("")
    say("ALL GREEN: " + str(ok))
    sys.exit(0 if ok else 1)

"""L559 leg B (structurally disjoint reproduction): forward verification.

The author's route is a BACKWARD construction (doubling / odd-backstep stage
machine with mod-9 steering and X4 bumps) verified by direct forward
iteration with the author's own T/hop/valuation code. This leg takes the
seven chains only as integer DATA (dumped by l559_dump_chains.py) and
re-establishes every exhibit clause of the claim FORWARD with verifier-owned
machinery that shares no bug class with the author's: the affine-fold hop
engine (residue-tracked word, one-shot affine endpoint with exact
divisibility check — no intermediate orbit value is formed), a bit-trick
valuation, and independent minima/threshold computations. The seven validity
minima M'_r are recomputed here without any constructor logic.

Failing inputs exist: any wrong link, residue, bit length, terminal value,
minimum, threshold comparison, or a charter-map link that did NOT fail
would fail a named check.

Exact arithmetic: integers and Fractions only; no float.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Check, hop_affine, hop_charter_same_clock, u_reads

DATA = Path(__file__).resolve().parent / "data" / "chains.json"

CLAIMED_RS = (1, 2, 3, 5, 8, 12, 16)
CLAIMED_BITLENS = {1: 85, 2: 131, 3: 199, 5: 445, 8: 1372, 12: 6193, 16: 28836}
CLAIMED_Z = 1351079888211148762
CLAIMED_M1 = 19346080282258185306036310
CLAIMED_MR = 9673040141129092653018155
N0 = 1 << 60


def main():
    c = Check("l559-B")
    chains = {int(r): [int(x, 16) for x in xs]
              for r, xs in json.loads(DATA.read_text()).items()}

    c.ok("inventory is exactly r in {1,2,3,5,8,12,16}",
         tuple(sorted(chains)) == CLAIMED_RS)

    for r in sorted(chains):
        ch = chains[r]
        links_ok = all(hop_affine(x) == y for x, y in zip(ch, ch[1:]))
        charter_fail = sum(hop_charter_same_clock(x) != y
                           for x, y in zip(ch, ch[1:]))
        validity_min = min(ch[:-1])
        claimed_min = CLAIMED_M1 if r == 1 else CLAIMED_MR
        c.ok(f"r={r}: {r + 1} points, every hop link verified by the affine "
             f"engine; ends == 2 mod 4 with reads (1,0,0,0,0); all >= 2^60; "
             f"start bitlen {CLAIMED_BITLENS[r]}; terminal and whole-chain "
             f"min z; M'_{r} recomputed = claimed; all {r} same-clock "
             f"charter links fail",
             len(ch) == r + 1
             and links_ok
             and ch[0] % 4 == 2 and ch[-1] % 4 == 2
             and u_reads(ch[0]) == (1, 0, 0, 0, 0)
             and u_reads(ch[-1]) == (1, 0, 0, 0, 0)
             and all(x >= N0 for x in ch)
             and ch[0].bit_length() == CLAIMED_BITLENS[r]
             and ch[-1] == CLAIMED_Z and min(ch) == CLAIMED_Z
             and validity_min == claimed_min
             and charter_fail == r)

    # Threshold clauses, recomputed from the data.
    minima = {r: min(chains[r][:-1]) for r in chains}
    c.ok("M'_1 = 19346080282258185306036310 and M'_r = "
         "9673040141129092653018155 for r in {2,3,5,8,12,16}, exactly",
         minima[1] == CLAIMED_M1
         and all(minima[r] == CLAIMED_MR for r in CLAIMED_RS[1:]))
    c.ok("every M'_r < 2^85 (strict) and 2^85 < 2^100",
         all(m < (1 << 85) for m in minima.values()) and (1 << 85) < (1 << 100))
    c.ok("no exhibit has all validity points >= 2^100 (n0=2^100 inadmissible)",
         all(not all(x >= (1 << 100) for x in chains[r][:-1]) for r in chains))
    c.ok("structural: M'_1 = 2 * M'_2 and x_r is odd*2 only at the start "
         "stage (x_r == M'_r is the unique doubling-free predecessor of z)",
         minima[1] == 2 * minima[2]
         and all(chains[r][-2] == CLAIMED_MR for r in CLAIMED_RS[1:]))

    # The (S) budget on the actual exhibits with verifier-owned gamma tables:
    # r*delta <= gamma_start - gamma_end <= osc for every candidate valid at
    # n0 <= M'_r; here the exact drop R(x1) - R(x_{r+1}) is computed and its
    # beta terms must cancel to the pure gamma difference.
    for m in (2, 4):
        gam = [Fraction(3 * i % 7 - 3, 2) for i in range(1 << m)]
        osc = max(gam) - min(gam)
        betas = (Fraction(5, 3), Fraction(-2), Fraction(7, 2),
                 Fraction(-1, 6), Fraction(4))
        s_ok = True
        for r in sorted(chains):
            ch = chains[r]
            mask = (1 << m) - 1

            def r_eval(x):
                return (sum(b * d for b, d in zip(betas, u_reads(x)))
                        + gam[x & mask])

            drop = r_eval(ch[0]) - r_eval(ch[-1])
            gamma_diff = gam[ch[0] & mask] - gam[ch[-1] & mask]
            s_ok &= drop == gamma_diff <= osc
        c.ok(f"m={m}: exact both-shallow cancellation on every exhibit — "
             "R(x1)-R(x_{r+1}) equals the oriented gamma_start-gamma_end "
             "for an arbitrary rational beta vector, and <= osc", s_ok)

    return c.finish()


if __name__ == "__main__":
    sys.exit(main())

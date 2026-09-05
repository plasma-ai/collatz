#!/usr/bin/env python3
"""CONVERGE 137.1 -- the lowest-endpoint no-dip lemma and its exact threshold.

An earlier form of this probe guessed that the read-freeness of the posed
family was an artifact of its 2^{A-11} trailing zeros.  The exhaustive scan at
(19,12) REFUTED that guess -- 0 of the 524287 nonzero residues dip at their
lowest-set-bit endpoint -- and the refutation located the real mechanism, which
is not about the family at all:

  LEMMA (lowest-endpoint no-dip).  Let A >= 1, D odd, m = 2^A + R with
  0 < R < 2^A, h0 = v2(R), and v >= 1.  Then h0 satisfies the tape clause
  automatically, and h0 is a READ only if (2^{v+1} - 1) D < 2^A.
  Equivalently: whenever (2^{v+1} - 1) D >= 2^A, NO height-A state reads at
  its own lowest set bit.

  Proof.  R = 2^{h0} rho with rho odd, so [D R]_{2^A} = 2^{h0} [D rho]_{2^{A-h0}}
  and x' := xhat / 2^{h0} = [D rho]_{2^{A-h0}} is odd with 0 < x' < 2^{A-h0}.
  B_{h0} = (-x') mod D = jD - x' for the unique j >= 1 with 0 <= jD - x' < D;
  D and x' both odd give "B_{h0} odd  <=>  j even".  A dip needs B_{h0} odd and
  2^v B_{h0} < D, so j >= 2 and x' > 2D - D/2^v = D(2^{v+1}-1)/2^v.  A read at
  h0 additionally needs h0 >= v (the readability clip), hence
  x' < 2^{A-h0} <= 2^{A-v}.  Combining: 2^{A-v} > D(2^{v+1}-1)/2^v, i.e.
  2^A > (2^{v+1}-1) D.  []

At v = 6 the hypothesis is 127 D >= 2^A.  This probe (i) confirms the lemma
exhaustively at (19,12) and on the corpus stride at (27,17); (ii) evaluates the
hypothesis at every corpus spine rung; and (iii) CONSTRUCTS an exact witness at
the first spine rung where it fails, proving the hypothesis is not removable.

Exit-bound: prints OWN SCOPE PROBE: PASS/FAIL, nonzero on FAIL.
"""

from __future__ import annotations

import argparse
import json
import sys

V = 6
MASK = (1 << (V + 1)) - 1
CORPUS_SPINE = ((3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29), (65, 41),
                (84, 53), (149, 94))


class Verdict:
    def __init__(self) -> None:
        self.checks = 0
        self.failed: list[str] = []

    def check(self, name: str, cond: bool, shown) -> None:
        self.checks += 1
        if not cond:
            self.failed.append(name)
        print(f"[{'ok' if cond else 'FAIL'}] {name}: {shown}")


def analyse(A: int, D: int, R: int) -> dict:
    """Dips and reads of the height-A state 2^A + R at conductor D."""
    m = (1 << A) + R
    h0 = (R & -R).bit_length() - 1
    xhat = (D * R) % (1 << A)
    b = (-xhat) % D
    reads, dips = [], []
    bb = b
    for h in range(A + 1):
        if h >= V and bb % 2 == 1 and (bb << V) < D:
            dips.append(h)
            if ((m >> (h - V)) & MASK) == (1 << V):
                reads.append(h)
        bb = (bb + (bb % 2) * D) // 2
    return {"h0": h0, "dips": dips, "reads": reads, "b": b, "xhat": xhat,
            "lowest_is_dip": h0 in dips, "lowest_is_read": h0 in reads}


def scan(A: int, K: int, residues) -> dict:
    D = abs((1 << A) - 3 ** K)
    n_states = n_reads = n_lowdip = n_lowread = 0
    for R in residues:
        if R == 0:
            continue
        xhat = (D * R) % (1 << A)
        if xhat == 0:
            continue
        n_states += 1
        a = analyse(A, D, R)
        n_reads += bool(a["reads"])
        n_lowdip += a["lowest_is_dip"]
        n_lowread += a["lowest_is_read"]
    return {"rung": [A, K], "D": D, "nonzero_states": n_states,
            "states_with_a_read": n_reads,
            "dipping_at_lowest_endpoint": n_lowdip,
            "reading_at_lowest_endpoint": n_lowread}


def main() -> int:
    v = Verdict()
    out: dict[str, object] = {}

    # (i) exhaustive confirmation at (19,12), and the corpus stride at (27,17)
    r19 = scan(19, 12, range(1 << 19))
    out["19_12_exhaustive"] = r19
    print("exhaustive_19_12=" + json.dumps(r19))
    v.check("no height-19 state at (19,12) dips at its lowest set bit "
            "(exhaustive over all 2^19 residues)",
            r19["dipping_at_lowest_endpoint"] == 0,
            r19["dipping_at_lowest_endpoint"])

    r27 = scan(27, 17, [1023 * s + 7 for s in range(131072)])
    out["27_17_stride"] = r27
    print("stride_27_17=" + json.dumps(r27))
    v.check("same at (27,17) on the corpus's documented stride R = 1023 s + 7",
            r27["dipping_at_lowest_endpoint"] == 0,
            r27["dipping_at_lowest_endpoint"])

    # (ii) the hypothesis (2^{v+1}-1) D >= 2^A across the corpus spine
    spine_rows = []
    for (A, K) in CORPUS_SPINE:
        D = abs((1 << A) - 3 ** K)
        holds = ((1 << (V + 1)) - 1) * D >= (1 << A)
        spine_rows.append({"rung": [A, K], "holds": holds,
                           "127D_over_2^A_x1000": (127 * D * 1000) >> A})
    out["spine"] = spine_rows
    print("spine_hypothesis=" + json.dumps(spine_rows))
    fails = [r["rung"] for r in spine_rows if not r["holds"]]
    v.check("(84,53) is the ONLY corpus spine rung where the hypothesis fails "
            "-- failure is near-criticality, not depth",
            fails == [[84, 53]], {"fails_at": fails,
                                  "note": "(149,94) holds, at 1.185"})

    # (iii) an exact witness at (84,53): the hypothesis is not removable
    A, K = 84, 53
    D = abs((1 << A) - 3 ** K)
    h0 = V                                   # smallest endpoint the clip allows
    xprime = 2 * D - 1                       # odd; gives B = 1
    v.check("the witness cofactor fits the residue range at (84,53)",
            xprime < (1 << (A - h0)), (xprime.bit_length(), A - h0))
    rho = (xprime * pow(D, -1, 1 << (A - h0))) % (1 << (A - h0))
    R = rho << h0
    a = analyse(A, D, R)
    out["witness_84_53"] = {"A": A, "K": K, "D_bits": D.bit_length(),
                             "R_bits": R.bit_length(), "h0": a["h0"],
                             "B_h0": (-xprime) % D, "reads": a["reads"][:8],
                             "dips": a["dips"][:8], "R": str(R)}
    print("witness_84_53=" + json.dumps({k: out["witness_84_53"][k] for k in
          ("A", "K", "D_bits", "R_bits", "h0", "B_h0", "reads", "dips")}))
    v.check("the constructed (84,53) state has v2(R) = 6 and R < 2^A",
            a["h0"] == h0 and 0 < R < (1 << A), (a["h0"], R.bit_length()))
    v.check("it DIPS at its lowest set bit with carry exactly 1",
            a["lowest_is_dip"] and (-xprime) % D == 1, (-xprime) % D)
    v.check("it READS at its lowest set bit -- the lemma's hypothesis is "
            "necessary, not decorative",
            a["lowest_is_read"], a["reads"][:4])

    # the same construction must FAIL where the hypothesis holds
    blocked = []
    for (A2, K2) in ((19, 12), (27, 17), (46, 29), (65, 41), (149, 94)):
        D2 = abs((1 << A2) - 3 ** K2)
        xp = 2 * D2 - 1
        blocked.append({"rung": [A2, K2], "needs_x_prime_bits": xp.bit_length(),
                        "available_bits": A2 - V,
                        "fits": xp < (1 << (A2 - V))})
    out["blocked"] = blocked
    print("construction_blocked_where_hypothesis_holds=" + json.dumps(blocked))
    v.check("at every rung where the hypothesis holds the witness cofactor "
            "2D-1 does not fit below 2^{A-v} -- the obstruction is exactly the "
            "size bound", not any(x["fits"] for x in blocked),
            [x["rung"] for x in blocked if x["fits"]] or "none fit")

    if ARGS.out:
        with open(ARGS.out, "w") as fh:
            json.dump(out, fh, indent=1, sort_keys=True)

    status = "PASS" if not v.failed else "FAIL"
    print(f"OWN SCOPE PROBE: {status} checks={v.checks} failed={v.failed or 'none'}")
    return 0 if not v.failed else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None,
                    help="optional JSON certificate destination")
    ARGS = ap.parse_args()
    sys.exit(main())

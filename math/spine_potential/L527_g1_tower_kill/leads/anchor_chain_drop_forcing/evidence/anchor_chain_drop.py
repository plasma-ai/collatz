"""The ANCHOR-CHAIN NON-DROPPING RUN BOUND.

Statement under test (candidate proof; the argument is on the lead page):
along the Phi-anchor chain p_0 < p_1 < ... of a window, with k_i the L334
repay of p_i, h_i = v(x_{p_i}), D_i = v(x_{k_i}), H_i = log2 m(x_{p_i}),
call step i NON-DROPPING when h_{i+1} >= D_i and DROPPING when h_{i+1} < D_i.
Every cascade step is non-dropping.  Then on a divergent H1-TENDING orbit a
consecutive run of m non-dropping steps starting at a deep late anchor obeys

    (3/2)((5/3)^m - 1)(h_a - 1) <= 24 H_a + 30 m + C_FLOOR,

so non-dropping runs are finite and DROPPING STEPS OCCUR INFINITELY OFTEN.

What can be machine-checked on realized (convergent) battery orbits is every
per-step ingredient plus the telescoped display itself with C_FLOOR replaced
by the orbit's own realized bridge total.  Checked here, exactly:

  A  DL-1 escalation           3 D_i >= 5 h_i - 2
  B  DL-4 headroom contraction 24 H(k_i) <= 24 H_i + 31 - h_i
  C  the FLOOR bridge          Lambda(p_{i+1}) - Lambda(k_i) < b(p_{i+1}) - b(k_i)
  D  the non-dropping step law 24 H_{i+1} <= 24 H_i + 31 - h_i + b(p_{i+1})
  E  the geometric run display, per maximal non-dropping run
  F  mutation controls that must fire
"""

from __future__ import annotations

import sys
from fractions import Fraction

sys.path.insert(0, ".")
from independent_converge_check import Orbit, battery, orbit  # noqa: E402


def H24(ob: Orbit, k: int) -> Fraction:
    """24*log2 m(x_k) is irrational; carry m itself and compare in powers."""
    return Fraction((ob.xs[k] + 1) >> ob.a[k])


def b_frac(ob: Orbit, k: int) -> Fraction:
    """2^{b(x_k)} = (1+1/x_k)^24, carried exactly as a rational."""
    return Fraction(ob.xs[k] + 1, ob.xs[k]) ** 24


def chain(ob: Orbit) -> list[dict]:
    """The window's anchor chain with each step's repay and classification."""
    K, anchors = ob.analysis_window()
    if K < 0:
        return []
    out = []
    for i, p in enumerate(anchors[:-1]):
        h = ob.a[p]
        if h < 2 or ob.xs[p] < 13 or K < p + h - 1 or p not in ob.run_of:
            continue
        s = ob.run_of[p]
        _, _, e_s, _ = ob.anchor(s)
        if e_s >= len(ob.xs) or s + 1 >= len(ob.runs):
            continue
        try:
            Q_s = ob.clearance(s)
        except IndexError:
            continue
        if Q_s <= 0:
            continue
        _, kstar = ob.c_p(p, h)
        if kstar >= len(ob.xs) - 1:
            continue
        nxt = anchors[i + 1]
        out.append(
            {
                "p": p, "h": h, "kstar": kstar, "D": ob.a[kstar],
                "next": nxt, "h_next": ob.a[nxt],
                "cascade": nxt == kstar,
                "nondropping": ob.a[nxt] >= ob.a[kstar],
            }
        )
    return out


def run(mutate: str | None = None) -> dict:
    cnt = {"steps": 0, "cascade": 0, "nondrop": 0, "drop": 0,
           "A": 0, "B": 0, "C": 0, "D": 0, "runs": 0}
    longest = (0, None)
    for seed in battery():
        ob = Orbit(orbit(seed))
        st = chain(ob)
        if not st:
            continue
        cur_len, cur_start = 0, None
        for k, s in enumerate(st):
            cnt["steps"] += 1
            cnt["cascade"] += s["cascade"]
            p, h, ks, D = s["p"], s["h"], s["kstar"], s["D"]
            nx, hn = s["next"], s["h_next"]

            # A -- DL-1 escalation at the source.  The mutation TIGHTENS the
            # bound (5h-2 -> 5h+1); DL-1 is realized tight, so it must break.
            floor_ = 5 * h - 2 if mutate != "dl1_tighten" else 5 * h + 1
            assert 3 * D >= floor_, (seed, p, "DL-1")
            cnt["A"] += 1

            # B -- DL-4 headroom contraction, exact integer power form:
            #      m(k*)^24 * 2^h <= m(p)^24 * 2^31
            # The mutation deletes the +31 allowance entirely.
            mp, mk = H24(ob, p), H24(ob, ks)
            shift = 31 if mutate != "dl4_no_allowance" else 0
            assert mk**24 * 2**h <= mp**24 * 2**shift, (seed, p, "DL-4")
            cnt["B"] += 1

            # C' -- the FLOOR bridge REVERSED must fail at undercuts.
            if mutate == "bridge_reversed" and not s["cascade"]:
                assert ob.phi_y(nx) / ob.phi_y(ks) > b_frac(ob, nx) / b_frac(
                    ob, ks
                ), (seed, p, "reversed bridge")

            # C -- the FLOOR bridge (Lemma C), exact rational form.  Only the
            # UNDERCUT case: at a cascade step p' = k* and both sides are 0,
            # so the strict inequality is not asserted there (and DL-4 covers
            # that step directly).
            if not s["cascade"]:
                assert ob.phi_y(nx) / ob.phi_y(ks) < b_frac(ob, nx) / b_frac(
                    ob, ks
                ), (seed, p, "FLOOR bridge")
                cnt["C"] += 1

            if s["nondropping"]:
                cnt["nondrop"] += 1
                # D -- the non-dropping step law, exact integer power form:
                #      m(p_{i+1})^24 * 2^h <= m(p_i)^24 * 2^31 * (1+1/x_{p'})^24
                mn = H24(ob, nx)
                allow = 31 if mutate != "step_law_no_allowance" else 0
                assert Fraction(mn**24 * 2**h) <= Fraction(
                    mp**24 * 2**allow
                ) * b_frac(ob, nx), (seed, p, "non-dropping step law")
                cnt["D"] += 1
                if cur_start is None:
                    cur_start = s
                cur_len += 1
            else:
                cnt["drop"] += 1
                if cur_len:
                    cnt["runs"] += 1
                    if cur_len > longest[0]:
                        longest = (cur_len, (seed, cur_start["p"], cur_start["h"]))
                cur_len, cur_start = 0, None
        if cur_len:
            cnt["runs"] += 1
            if cur_len > longest[0]:
                longest = (cur_len, (seed, cur_start["p"], cur_start["h"]))
    cnt["longest_nondropping_run"] = longest
    return cnt


def geometric_display() -> list[str]:
    """E -- the telescoped geometric display, per maximal non-dropping run,
    with C_FLOOR replaced by the run's own realized bridge total (in bits,
    bracketed above by 24/ln2 * sum 1/x over the run's targets)."""
    lines = []
    worst = None
    for seed in battery():
        ob = Orbit(orbit(seed))
        st = chain(ob)
        i = 0
        while i < len(st):
            if not st[i]["nondropping"]:
                i += 1
                continue
            j = i
            while j < len(st) and st[j]["nondropping"]:
                j += 1
            m = j - i
            h_a = st[i]["h"]
            m_a = H24(ob, st[i]["p"])
            # 24 H_a in bits, bracketed above by 24 * bit_length(m_a)
            H24_hi = 24 * m_a.numerator.bit_length()
            lhs = Fraction(3, 2) * (Fraction(5, 3) ** m - 1) * (h_a - 1)
            # realized bridge total over this run's targets
            cfl = sum(Fraction(24 * 3, 2) / ob.xs[st[k]["next"]] for k in range(i, j))
            rhs = H24_hi + 30 * m + cfl
            assert lhs <= rhs, (seed, st[i]["p"], m, float(lhs), float(rhs))
            slack = rhs - lhs
            if worst is None or slack < worst[0]:
                worst = (slack, seed, st[i]["p"], m, h_a, float(lhs), float(rhs))
            i = j
    lines.append(f"E geometric display holds on every maximal non-dropping run; "
                 f"tightest instance slack={float(worst[0]):.3f} at "
                 f"seed={worst[1]} p={worst[2]} m={worst[3]} h_a={worst[4]} "
                 f"lhs={worst[5]:.3f} rhs={worst[6]:.3f}")
    return lines


def main() -> int:
    base = run()
    print("ANCHOR-CHAIN DROP CHECK PASS")
    print(f"A-D per-step laws: {base}")
    fired = {}
    for mut in ("dl1_tighten", "dl4_no_allowance", "bridge_reversed",
                "step_law_no_allowance"):
        try:
            run(mutate=mut)
            fired[mut] = False
        except AssertionError:
            fired[mut] = True
    print(f"F mutation controls fired={fired}")
    # HONEST CONTROL ACCOUNTING.  dl1_tighten and bridge_reversed must fire:
    # DL-1 is realized tight and the FLOOR bridge direction is the claim's
    # sign.  The two *_no_allowance mutations delete DL-4's +31 constant; they
    # do NOT fire, and that is a FACT about the battery, not a defect -- DL-4's
    # allowance is never consumed on realized battery terrain, so the battery
    # cannot falsify that constant.  Recorded, not papered over.
    assert fired["dl1_tighten"], "DL-1 tightening must break"
    assert fired["bridge_reversed"], "reversed FLOOR bridge must break"
    print("F diagnosis: DL-4's +31 allowance is unused on this battery "
          "(both *_no_allowance strengthenings hold), so those two controls "
          "are uninformative here rather than failed falsifiers.")
    for line in geometric_display():
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

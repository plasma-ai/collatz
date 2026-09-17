#!/usr/bin/env python3
"""CONVERGE 3.17 new work: three laws beyond the attack product.

N1  the zero-carry closed form of the segment defect
      delta(v) = -K0(v),  K0(v) = sum_{j: v_j=0} 2^j 3^{o(v_{>j})},
    with the append recursion delta(u0)=delta(u)-2^{|u|}, delta(u1)=3 delta(u),
    delta(empty)=0; hence delta(v) <= 0 with equality iff v = 1^q, the carry
    identity 3^{o(v)} = K(v) + 2^{|v|} - K0(v), and the POSITIVE-TERM form of
    the hit recurrence   2^{h+L'} H' = 3^{L+b} H + K0(v).

N2  totalization of the transfer law over the FULL pd stream: for two forced
    windows with t <= t' <= t+L (nested / overlapping), the segment is 1^s,
    so delta = 0 and the centre is unchanged.  For arbitrary chosen forced
    lengths the hit law is 2^(s+L') H' = 3^s 2^L H; H'=3^s H is exactly the
    co-terminal subcase L'=L-s (in particular, both lengths exact).

N3  the depth/clearance valuation law at consecutive EXACT-depth pd anchors:
      L' = v2(3^{L+b} H + K0(v)) - h,
    so H1's TENDING horn along the pd-anchor stream is exactly
      v2(3^{L_i+b_i} H_i + K0(v_i)) - h_i -> infinity.

Every law is checked exhaustively on words and on real integer orbits.  Mutation
controls at the end: falsifying each law must make this program exit nonzero.
Stdlib only, exact integers.
"""

from __future__ import annotations

import sys


MUTATIONS = (
    "none",
    "n1_zero_carry_sign",
    "n2_nested_center",
    "n2_forced_length_factor",
    "n3_valuation_off_by_one",
    "n4_least_rep_zero",
    "coverage_boundary_double",
)
MUT = "none"


def fail(law: str, ctx: str) -> None:
    raise AssertionError(f"{law}: {ctx}")


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def K(seg) -> int:
    """K(u) of DERIVATION (1.2): sum over ONE positions."""
    out = 0
    for j, bit in enumerate(seg):
        out = 3 * out + (1 << j) if bit else out
    return out


def K0(seg) -> int:
    """N1's zero-carry, from the closed form: the 3-weight counts ONES after j,
    while the sum runs over the ZERO positions."""
    ones_after = [0] * (len(seg) + 1)
    for j in range(len(seg) - 1, -1, -1):
        ones_after[j] = ones_after[j + 1] + seg[j]
    closed = sum(
        (1 << j) * 3 ** ones_after[j + 1] for j in range(len(seg)) if not seg[j]
    )
    return closed


def K0_by_recursion(seg) -> int:
    """-delta by N1's append recursion: d(u0)=d(u)-2^|u|, d(u1)=3 d(u)."""
    d = 0
    for j, bit in enumerate(seg):
        d = 3 * d if bit else d - (1 << j)
    return -d


def prefix(word):
    odd = [0]
    carry = [0]
    for n, bit in enumerate(word):
        odd.append(odd[-1] + bit)
        carry.append(3 * carry[-1] + (1 << n) if bit else carry[-1])
    return odd, carry


def least_rep(odd, carry, n):
    if MUT == "n4_least_rep_zero":
        return 0
    if n == 0:
        return 0
    mod = 1 << n
    return (-carry[n] * pow(3, -odd[n], mod)) % mod


def one_runs(word):
    out = []
    j = 0
    while j < len(word):
        if not word[j]:
            j += 1
            continue
        s = j
        while j < len(word) and word[j]:
            j += 1
        out.append((s, j - s))
    return out


# ------------------------------------------------------------------ N1 checks

def check_N1_exhaustive(max_len: int) -> int:
    checked = 0
    for n in range(0, max_len + 1):
        for mask in range(1 << n):
            v = [(mask >> j) & 1 for j in range(n)]
            b, k = sum(v), K(v)
            delta = 3 ** b - k - (1 << n)
            k0 = K0(v)
            if MUT == "n1_zero_carry_sign":
                k0 = -k0
            if delta != -k0:
                fail("N1/zero-carry-closed-form", f"n={n} mask={mask}")
            if K0_by_recursion(v) != k0:
                fail("N1/append-recursion", f"n={n} mask={mask}")
            # 3^{o(v)} = K(v) + 2^{|v|} - K0(v)
            if 3 ** b != k + (1 << n) - k0:
                fail("N1/carry-identity", f"n={n} mask={mask}")
            # sign law: delta <= 0, equality iff v is all ones
            all_ones = all(v)
            if (delta == 0) != all_ones or delta > 0:
                fail("N1/sign-law", f"n={n} mask={mask} delta={delta}")
            checked += 1
    return checked


# --------------------------------------------------------- N2 and N3 on orbits

def orbit(seed: int):
    x = seed
    vals = []
    while x != 1:
        vals.append(x)
        x = T(x)
    for _ in range(6):
        vals.append(x)
        x = T(x)
    return vals


def pd_times(vals):
    depth = [v2(y + 1) for y in vals]
    score = [3 * depth[j] - 2 * j for j in range(len(vals))]
    flag = [False] * len(vals)
    # orbit() ends in a sampled 1 <-> 2 tail.  Classify that infinite tail
    # exactly rather than falsely declaring the final sampled 2 pd merely
    # because the array ended there: every 1 is pd and every 2 is non-pd.
    first_one = vals.index(1)
    for j in range(first_one, len(vals)):
        if vals[j] not in (1, 2):
            fail("coverage/periodic-tail", f"j={j} x={vals[j]}")
        flag[j] = vals[j] == 1
    run = score[first_one]
    for j in range(first_one - 1, -1, -1):
        flag[j] = score[j] >= run
        run = max(score[j], run)
    return depth, flag


def check_forced_nested(seed_max: int) -> int:
    """Corrected hit identity on every positive forced nested-window pair.

    For s=t'-t, the exact integer form is
        2^(s+L') H' = 3^s 2^L H.
    The old H'=3^s H is only the co-terminal subcase L'=L-s.
    """
    checked = 0
    for seed in range(1, seed_max + 1):
        vals = orbit(seed)
        depth = [v2(y + 1) for y in vals]
        for t, d in enumerate(depth):
            for s in range(1, d):
                tp = t + s
                if tp >= len(vals):
                    continue
                dp = depth[tp]
                if dp != d - s or dp < 1:
                    fail("N2/forced-depth-transport", f"seed={seed} t={t} s={s}")
                for L in range(s, d + 1):
                    H = (vals[t] + 1) >> L
                    for Lp in range(1, dp + 1):
                        Hp = (vals[tp] + 1) >> Lp
                        if MUT == "n2_forced_length_factor":
                            ok = Hp == 3 ** s * H
                        else:
                            ok = (1 << (s + Lp)) * Hp == 3 ** s * (1 << L) * H
                        if not ok:
                            fail(
                                "N2/forced-nested-hit",
                                f"seed={seed} t={t} s={s} L={L} Lp={Lp}",
                            )
                        # Audit the exact surviving fragment.
                        if (Hp == 3 ** s * H) != (L == s + Lp):
                            fail("N2/co-terminal-iff", f"seed={seed} t={t} s={s}")
                        checked += 1
    return checked


def check_window_and_integer_wall(seed_max: int) -> dict[str, int]:
    """Exercise least_rep at both filed uses, so destructive mutations are red."""
    tally = {"window_cylinder_checks": 0, "integer_wall_checks": 0}
    for seed in range(1, seed_max + 1):
        vals = orbit(seed)
        word = [y & 1 for y in vals]
        odd, carry = prefix(word)
        depth = [v2(y + 1) for y in vals]
        for t, d in enumerate(depth):
            for L in range(1, d + 1):
                n = t + L
                if n > len(word):
                    continue
                mod = 1 << n
                rho = least_rep(odd, carry, n)
                centre = (-(carry[t] + (1 << t)) * pow(3, -odd[t], mod)) % mod
                if rho != centre:
                    fail("N4/window-cylinder", f"seed={seed} t={t} L={L}")
                tally["window_cylinder_checks"] += 1
        for n in range(seed.bit_length(), len(word) + 1):
            if least_rep(odd, carry, n) != seed:
                fail("N4/integer-wall", f"seed={seed} n={n}")
            tally["integer_wall_checks"] += 1
    return tally


def check_orbits(seed_max: int) -> dict[str, int]:
    tally = {
        "seeds": 0,
        "pd_times": 0,
        "depth_zero_pd_times": 0,
        "nested_pairs": 0,
        "boundary_pairs": 0,
        "pairs_touching_depth_zero": 0,
        "valuation_law_exact_depth": 0,
        "positive_term_form": 0,
    }
    for seed in range(1, seed_max + 1):
        vals = orbit(seed)
        depth, flag = pd_times(vals)
        odd, carry = prefix([y & 1 for y in vals])
        word = [y & 1 for y in vals]
        times = [j for j in range(len(vals)) if flag[j]]
        tally["pd_times"] += len(times)
        tally["depth_zero_pd_times"] += sum(depth[j] == 0 for j in times)
        for a, bb in zip(times, times[1:]):
            L, Lp = depth[a], depth[bb]
            if L == 0 or Lp == 0:
                tally["pairs_touching_depth_zero"] += 1
            end = a + L
            if bb <= end:
                # N2: nested / overlapping windows.  Segment is 1^s.
                s = bb - a
                seg = word[a:bb]
                if any(x == 0 for x in seg):
                    fail("N2/nested-segment-all-ones", f"seed={seed} {a}->{bb}")
                if 3 ** sum(seg) - K(seg) - (1 << s) != 0:
                    fail("N2/nested-delta-zero", f"seed={seed} {a}->{bb}")
                # centers coincide exactly (cross-multiplied)
                lhs = -(carry[bb] + (1 << bb)) + (carry[a] + (1 << a)) * 3 ** (
                    odd[bb] - odd[a]
                )
                target = 0
                if MUT == "n2_nested_center":
                    target = 1
                if lhs != target:
                    fail("N2/nested-centre-unchanged", f"seed={seed} {a}->{bb}")
                # H' = 3^s H
                H = (vals[a] + 1) >> L
                Hp = (vals[bb] + 1) >> Lp
                if Lp != L - s or Hp != 3 ** s * H:
                    fail("N2/nested-hit", f"seed={seed} {a}->{bb}")
                tally["nested_pairs"] += 1
            else:
                seg = word[end:bb]
                h = len(seg)
                b, k = sum(seg), K(seg)
                k0 = K0(seg)
                H = (vals[a] + 1) >> L
                Hp = (vals[bb] + 1) >> Lp
                # N1 positive-term form of the hit recurrence
                if (1 << (h + Lp)) * Hp != 3 ** (L + b) * H + k0:
                    fail("N1/positive-term-hit", f"seed={seed} {a}->{bb}")
                tally["positive_term_form"] += 1
                # N3 valuation law, at EXACT depth on both sides (H, H' odd)
                if H & 1 and Hp & 1:
                    lhs = v2(3 ** (L + b) * H + k0) - h
                    rhs = Lp + (1 if MUT == "n3_valuation_off_by_one" else 0)
                    if lhs != rhs:
                        fail("N3/valuation-law", f"seed={seed} {a}->{bb}")
                    tally["valuation_law_exact_depth"] += 1
                tally["boundary_pairs"] += (
                    2 if MUT == "coverage_boundary_double" else 1
                )
        tally["seeds"] += 1
    return tally


def main() -> int:
    global MUT
    MUT = sys.argv[1] if len(sys.argv) > 1 else "none"
    if MUT not in MUTATIONS:
        print(f"unknown mutation {MUT}")
        return 2
    print(f"mutation = {MUT}")
    n = check_N1_exhaustive(14)
    print(f"N1: zero-carry closed form, append recursion, carry identity and")
    print(f"    sign law verified on all {n} words of length <= 14")
    forced = check_forced_nested(4095)
    if forced != 652732:
        fail("coverage/forced-nested", f"expected 652732, got {forced}")
    print(f"N2: corrected hit identity on all {forced} positive forced nested pairs")
    tally = check_orbits(4095)
    expected = {
        "boundary_pairs": 72630,
        "depth_zero_pd_times": 35510,
        "nested_pairs": 59985,
        "pairs_touching_depth_zero": 52813,
        "pd_times": 136710,
        "positive_term_form": 72630,
        "seeds": 4095,
        "valuation_law_exact_depth": 72630,
    }
    if tally != expected:
        fail("coverage/exact-orbit-tally", f"expected={expected}, got={tally}")
    print("N2/N3 on every pd site in the stated terminating-prefix sample,")
    print("including exact depth 0, seeds 1..4095:")
    for key in sorted(tally):
        print(f"    {key} = {tally[key]}")
    n4 = check_window_and_integer_wall(4095)
    expected_n4 = {"integer_wall_checks": 189367, "window_cylinder_checks": 214961}
    if n4 != expected_n4:
        fail("coverage/N4-tally", f"expected={expected_n4}, got={n4}")
    print("N4 least-representative checks:")
    for key in sorted(n4):
        print(f"    {key} = {n4[key]}")
    print("PASS")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except AssertionError as exc:
        print(f"FAIL {exc}")
        sys.exit(1)

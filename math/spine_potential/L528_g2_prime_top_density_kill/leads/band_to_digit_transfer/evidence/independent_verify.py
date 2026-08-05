#!/usr/bin/env python3
"""CONVERGE 4.10 independent verifier for the band-to-digit transfer.

Written from the dossier STATEMENTS alone (DIGIT_EXTRACTION_LEMMA.md,
ZERO_RUN_COSET_BRIDGE.md, QUANTITATIVE_CRITERION.md,
DIAGONAL_ESCAPE_CLASS.md).  It imports nothing from tmp/attack and shares no
code with the attack drivers.

Sections:
  A  the dynamics bridge: the (d,g) anchor recursion IS the real shortcut
     orbit's normal form (the load-bearing assumption no attack artifact
     simulates for arbitrary words)
  B  C1 digit extraction: exact tail valuation, low residue, odd cylinder
  C  C2 lifted long division / zero-run dictionary, sign and lift fences
  D  C3 affine transfer identity, lift dichotomy, frontier rate
  E  C4 diagonal escape: independent construction, escape, coordinate weld
  F  crack hunts: (a) general-g unit-scope defect, (b) negation off-by-one,
     (c) the counting comparison for C4's qualitative content

Exact integers only.  Exit 0 iff every check passes; every check prints.
"""

from __future__ import annotations

import json
from itertools import product
from pathlib import Path

OUT = Path(__file__).resolve().parent / "output" / "independent_verify.json"
report: dict[str, object] = {}


def v2(n: int) -> int:
    assert n != 0
    return (n & -n).bit_length() - 1


def v2_rational(num: int, den: int) -> int:
    """v2 of num/den with den odd."""
    assert den % 2 == 1 and num != 0
    return v2(num)


# ---------------------------------------------------------------- A. dynamics


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def anchor_walk(m0: int, d0: int, hops: int):
    """Walk the real shortcut orbit from x0 = 2^{d0} m0 - 1 in anchor form.

    Returns (depths, gaps, mantissas) where depth_j = v2(x+1) at anchor j and
    gap_j = number of halvings to the next odd value.  No algebra used: pure
    orbit simulation.
    """
    depths: list[int] = []
    gaps: list[int] = []
    mant: list[int] = []
    assert m0 & 1
    x = (1 << d0) * m0 - 1
    for _ in range(hops + 1):
        d = v2(x + 1)
        m = (x + 1) >> d
        depths.append(d)
        mant.append(m)
        for _ in range(d):  # d odd steps exhaust the depth
            assert x & 1
            x = shortcut(x)
        g = 0
        while x % 2 == 0:  # the gap: halvings to the next odd value
            x //= 2
            g += 1
        gaps.append(g)
    return depths, gaps, mant


def carry_form(depths: list[int], gaps: list[int], n: int):
    """(H_n, D_n, C_n) from the dossier recursion, computed independently."""
    h = d = c = 0
    for j in range(n):
        c = 3 ** depths[j] * c + (1 << h) * ((1 << gaps[j]) - 1)
        d += depths[j]
        h += gaps[j] + depths[j + 1]
    return h, d, c


def check_A() -> dict:
    """2^{H_N} m_N = 3^{D_N} m_0 + C_N along genuine orbits."""
    checked = 0
    worst = 0
    for m0 in range(1, 8000, 2):
        for d0 in (1, 2, 3):
            hops = 6
            depths, gaps, mant = anchor_walk(m0, d0, hops)
            assert depths[0] == d0
            assert mant[0] == m0
            for n in range(hops + 1):
                h, d, c = carry_form(depths, gaps, n)
                lhs = (1 << h) * mant[n]
                rhs = 3**d * m0 + c
                assert lhs == rhs, (m0, d0, n, lhs, rhs)
                checked += 1
                worst = max(worst, h)
            # the odd mantissa cylinder of C1 (4) contains the true m0
            h, d, c = carry_form(depths, gaps, hops)
            mod = 1 << (h + 1)
            res = ((1 << h) - c) * pow(3, -d, mod) % mod
            assert res % 2 == 1
            assert m0 % mod == res, (m0, d0, res)
    # mutation: the recursion with H off by one must break
    broke = 0
    for m0 in (7, 27, 1235):
        depths, gaps, mant = anchor_walk(m0, 1, 3)
        h, d, c = carry_form(depths, gaps, 3)
        if (1 << (h + 1)) * mant[3] != 3**d * m0 + c:
            broke += 1
    assert broke == 3
    print(f"A PASS anchor recursion = real shortcut orbit: {checked} "
          f"(m0,N) identities on odd m0 < 8000 x d0 in {{1,2,3}}, 7 anchors each; "
          f"max H_N = {worst}; off-by-one mutation fired {broke}/3")
    return {"identities": checked, "max_H": worst, "mutation_fires": broke}


# --------------------------------------------------------------- B. C1 digits


def two_adic_limit_mod(depths: list[int], gaps: list[int], prec: int) -> int:
    """S_2 mod 2^prec, summed term by term until terms vanish 2-adically."""
    mod = 1 << prec
    total = 0
    h = d = 0
    for j in range(len(gaps)):
        term_num = (1 << h) * ((1 << gaps[j]) - 1)
        d_next = d + depths[j]
        if h >= prec:
            break
        total = (total + term_num * pow(3, -d_next, mod)) % mod
        d = d_next
        h += gaps[j] + depths[j + 1]
    else:
        raise AssertionError("word too short for the requested precision")
    return total


def check_B() -> dict:
    """C1 (2),(3),(4) at full generality d,g in {1,2,3}, plus named words."""
    rows = 0
    val_ok = 0
    for depths in product((1, 2, 3), repeat=7):
        for gaps in product((1, 2, 3), repeat=6):
            for n in (1, 2, 3):
                h, d, c = carry_form(list(depths), list(gaps), n)
                prec = h + 4
                s2 = two_adic_limit_mod(list(depths), list(gaps), prec)
                sn = c * pow(3, -d, 1 << prec) % (1 << prec)
                diff = (s2 - sn) % (1 << prec)
                assert diff != 0
                assert v2(diff) == h, (depths, gaps, n, v2(diff), h)
                val_ok += 1
                # (3): m_* = -S_2 agrees with -C_N/3^{D_N} below H_N
                mstar = (-s2) % (1 << prec)
                assert mstar % (1 << h) == (-c * pow(3, -d, 1 << h)) % (1 << h)
                # (4): the odd cylinder at H_N + 1
                mod1 = 1 << (h + 1)
                cyl = ((1 << h) - c) * pow(3, -d, mod1) % mod1
                assert mstar % mod1 == cyl
                assert cyl % 2 == 1
                # sharpness: the finite rational differs at exactly bit H_N
                fin = (-c) * pow(3, -d, mod1) % mod1
                assert (fin ^ cyl) == (1 << h)
            rows += 1
    print(f"B PASS C1 at general (d,g) in {{1,2,3}}: {rows} words x 3 "
          f"checkpoints = {val_ok} exact tail valuations v2(S2-SN)=H_N, "
          f"low-residue and odd-cylinder identities, cutoff sharpness")
    return {"words": rows, "checkpoints": val_ok}


# --------------------------------------------------------- C. C2 long division


def lifted_digits(c: int, p: int, count: int):
    """The dossier recursion (1): s0=C, eps=s mod 2, s'=(s+eps*P)/2."""
    s = c
    eps = []
    states = [s]
    for _ in range(count):
        e = s & 1
        eps.append(e)
        s = (s + e * p) // 2
        states.append(s)
    return eps, states


def two_adic_digits(num: int, den: int, count: int):
    """LSB-first digits of num/den in Z_2 by residue arithmetic (independent)."""
    mod = 1 << count
    val = num * pow(den, -1, mod) % mod
    return [(val >> i) & 1 for i in range(count)]


def check_C() -> dict:
    """C2: digit identity, s_i = C 2^{-i} mod P, zero-run dictionary, signs."""
    pairs = 0
    positions = 0
    runs = 0
    sign_fires = 0
    lift_fires = 0
    for p in range(3, 200, 2):
        for c in list(range(1, p)) + [p + 2, 2 * p + 1, 5 * p + 4, 17 * p + 2]:
            if c % 3 == 0 and p % 3 == 0:
                continue
            from math import gcd
            if gcd(c, p) != 1:
                continue
            count = 40
            eps, states = lifted_digits(c, p, count + 6)
            eps = eps[:count]
            # (1): the digits are those of -C/P
            assert eps == two_adic_digits(-c, p, count), (c, p)
            # wrong sign (the refuted pose): -C2^{-i} computes +C/P
            wrong = two_adic_digits(c, p, count)
            if wrong != eps:
                sign_fires += 1
            for i, s in enumerate(states[:count]):
                # (2)
                assert s % p == c * pow(2, -i, p) % p
                positions += 1
                # (3) zero runs <-> exact halving, both directions
                for ell in range(1, 6):
                    if i + ell > len(eps):
                        continue
                    zero_run = all(e == 0 for e in eps[i:i + ell])
                    assert zero_run == (s == (1 << ell) * states[i + ell])
                    if zero_run:
                        runs += 1
                        if s < p:  # canonical strip: (4)
                            b_end = states[i + ell]
                            assert s == (1 << ell) * b_end
                            assert 0 < b_end * (1 << ell) < p
                            assert b_end == c * pow(2, -(i + ell), p) % p
                # canonical persistence
                if s < p:
                    assert states[i + 1] < p
                    assert s == c * pow(2, -i, p) % p
            # integer-lift fence: reducing a high state mod P can flip a digit
            for i, s in enumerate(states[:count]):
                if s >= p and (s % p) % 2 != s % 2:
                    lift_fires += 1
            pairs += 1
    print(f"C PASS C2 lifted division: {pairs} (C,P) pairs, {positions} "
          f"states, {runs} zero-run equivalences (both directions), "
          f"s_i = C*2^-i mod P everywhere")
    print(f"C PASS C2 fences: wrong-sign mutation fired {sign_fires} times; "
          f"parity-changing high-lift reductions found {lift_fires} times "
          f"(the integer lift is load-bearing)")
    return {"pairs": pairs, "positions": positions, "runs": runs,
            "sign_mutation": sign_fires, "lift_mutation": lift_fires}


# -------------------------------------------------------------- D. C3 transfer


def check_D() -> dict:
    """C3 (1),(2),(4),(6) exactly, on the corner recursion's own data."""
    cases = 0
    low = high = 0
    frontier_ok = 0
    mut_drop = 0
    for depths in product((1, 2), repeat=9):
        gaps = [1] * 9
        for n in range(2, 9):
            h, d, c = carry_form(list(depths), gaps, n)
            pn, qn = 3**d, 1 << h
            if c % 3 == 0:
                continue
            rbar = (-c) * pow(pn, -1, qn) % qn
            assert (pn * rbar + c) % qn == 0
            a = (pn * rbar + c) // qn
            assert a > 0
            # (1) exact
            from fractions import Fraction
            assert Fraction(rbar) == Fraction(qn * a, pn) - Fraction(c, pn)
            b = max(Fraction(c, pn) for c, pn in
                    [(carry_form(list(depths), gaps, k)[2],
                      3 ** carry_form(list(depths), gaps, k)[1])
                     for k in range(1, 9)])
            if a >= pn:
                high += 1
                assert rbar >= qn - b
            else:
                low += 1
                assert a == c * pow(qn, -1, pn) % pn
                # (3)->(4) with the exact minimal L
                ln = 0
                while a < pn * Fraction(1, 1 << ln):
                    ln += 1
                assert a >= pn * Fraction(1, 1 << ln)
                assert rbar >= (1 << (h - ln)) - b
                fn = h - ln
                if fn >= 1 and (1 << fn) >= 2 * b:
                    assert rbar >= 1 << (fn - 1)
                    assert rbar.bit_length() >= fn  # (6)
                    frontier_ok += 1
            # mutation: dropping the -S_N correction breaks the identity
            if rbar != qn * a // pn:
                mut_drop += 1
            cases += 1
    print(f"D PASS C3 identity + dichotomy: {cases} corner cases "
          f"({low} low lift, {high} high lift); frontier bound R_N >= F_N "
          f"verified on {frontier_ok} low-lift cases")
    print(f"D PASS C3 mutation (drop the -S_N correction) fired {mut_drop} "
          f"of {cases}")
    return {"cases": cases, "low": low, "high": high,
            "frontier": frontier_ok, "mutation": mut_drop}


# --------------------------------------------------------------- E. C4 diagonal


def affine_of(word: str):
    mult, carry = 1, 0
    for j, bit in enumerate(word):
        if bit == "1":
            mult *= 3
            carry = 3 * carry + (1 << j)
    return mult, carry


def parity_word(x: int, count: int) -> str:
    bits = []
    for _ in range(count):
        bits.append("1" if x & 1 else "0")
        x = shortcut(x)
    return "".join(bits)


def least_rep(word: str) -> int:
    if not word:
        return 1
    mult, carry = affine_of(word)
    mod = 1 << len(word)
    r = (-carry) * pow(mult, -1, mod) % mod
    return r if r else mod


def check_E(stages: int = 60) -> dict:
    blk = lambda m: "10" + "110" * m
    P, Q = blk(3) + blk(4), blk(4) + blk(3)
    assert len(P) == len(Q) == 25 and P != Q
    assert 2**25 < 3**16
    rows = []
    for name, control in (("thue_morse", lambda n: n.bit_count() & 1),
                          ("all_zero_then_one", lambda n: int(n % 3 == 0)),
                          ("sparse", lambda n: int(bin(n).count("1") == 1))):
        word = ""
        prev = least_rep(word)
        prev_len = 0
        inc_ok = 0
        weld_ok = 0
        for n in range(stages):
            r = least_rep(word)
            assert parity_word(r, len(word)) == word
            # the orbit's own next 25 digits, from the endpoint after |word|
            x = r
            for _ in range(len(word)):
                x = shortcut(x)
            actual = parity_word(x, 25)
            excl = Q if actual == P else P
            assert excl != actual
            w2 = word + excl
            r2 = least_rep(w2)
            assert parity_word(r2, len(w2)) == w2
            assert r2 >= r + (1 << len(word))          # the escape theorem (2)
            word = w2 + (Q if control(n) else P)
            r3 = least_rep(word)
            assert r3 >= r2 >= r + (1 << len(w2) - 25)
            inc_ok += 1
            # the coordinate weld (3), against the anchor form independently
            depths, gaps = [], []
            i = 0
            while i < len(word):
                j = i
                while j < len(word) and word[j] == "1":
                    j += 1
                depths.append(j - i)
                z = j
                while z < len(word) and word[z] == "0":
                    z += 1
                gaps.append(z - j)
                i = z
            hops = len(depths) - 1
            h, d, c = carry_form(depths, gaps, hops)
            assert h == len(word) - 2, (h, len(word))
            mod = 1 << (h + 1)
            cyl = ((1 << h) - c) * pow(3, -d, mod) % mod
            assert cyl == (r3 + 1) // 2, (cyl, r3)
            assert cyl % 2 == 1
            weld_ok += 1
            if n >= 1:
                assert (r3 + 1) // 2 >= (prev + 1) // 2 + (1 << (prev_len - 1))
            prev, prev_len = r3, len(word)
        rows.append({"control": name, "stages": stages,
                     "escapes": inc_ok, "welds": weld_ok,
                     "final_len": len(word),
                     "final_rep_bits": least_rep(word).bit_length()})
    print(f"E PASS C4 escape + weld, independent implementation: "
          f"{len(rows)} controls x {stages} stages; every stage satisfies "
          f"R(W_{{n+1}}) >= R(W_n) + 2^{{|W_n|}}, r_N = (R+1)/2, H_N = L-2")
    return {"controls": rows}


# ------------------------------------------------------------------ F. cracks


def check_F() -> dict:
    """Crack hunts named by the plan, plus the C4 counting comparison."""
    # (a) general-g unit scope: is C_N always a unit mod 3^{D_N}?
    bad = []
    for depths in product((1, 2), repeat=5):
        for gaps in product((1, 2), repeat=4):
            for n in (1, 2, 3, 4):
                h, d, c = carry_form(list(depths), list(gaps), n)
                if c % 3 == 0:
                    bad.append({"depths": list(depths), "gaps": list(gaps),
                                "N": n, "C": c, "D": d})
    assert bad, "expected general-g words with 3 | C_N"
    # gap one never does
    gap1_bad = 0
    for depths in product((1, 2, 3), repeat=7):
        for n in range(1, 7):
            _, _, c = carry_form(list(depths), [1] * 7, n)
            if c % 3 == 0:
                gap1_bad += 1
    assert gap1_bad == 0
    print(f"F PASS crack (a): {len(bad)} general-g words have 3 | C_N "
          f"(smallest: d={bad[0]['depths']} g={bad[0]['gaps']} N={bad[0]['N']}"
          f" C={bad[0]['C']}) -> C2/C3's unit hypothesis genuinely needs the "
          f"gap-one restriction; at gap one 0 of 3^7*6 checks fail")

    # (b) negation off-by-one: the twin orientation of the digit stream
    flips = 0
    same = 0
    for p in range(3, 60, 2):
        for c in range(1, p):
            from math import gcd
            if gcd(c, p) != 1:
                continue
            plus = two_adic_digits(c, p, 24)
            minus = two_adic_digits(-c, p, 24)
            if plus != minus:
                flips += 1
            else:
                same += 1
    assert same == 0
    print(f"F PASS crack (b): the +C and -C digit streams differ on all "
          f"{flips} tested (C,P) pairs -> the dictionary is sign-separating, "
          f"no orientation collapse")

    # (c) counting comparison for C4's qualitative content
    realizable_words = "countable: the parity word determines x mod 2^n for " \
                       "all n, so x is determined in Z_2 and the map is " \
                       "injective on positive integers"
    print("F NOTE crack (c): C4's *existence* content (continuum-many "
          "aperiodic {P,Q} words with unbounded representatives) also follows "
          "from cardinality alone — " + realizable_words + " — so C4's "
          "marginal content is effectivity + the explicit rate + the weld")
    return {"general_g_nonunits": len(bad[:5]), "gap_one_nonunits": gap1_bad,
            "sign_separating_pairs": flips}


def main() -> int:
    report["A_dynamics_bridge"] = check_A()
    report["B_C1_digit_extraction"] = check_B()
    report["C_C2_lifted_division"] = check_C()
    report["D_C3_transfer"] = check_D()
    report["E_C4_diagonal"] = check_E()
    report["F_cracks"] = check_F()
    report["result"] = "PASS"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2, default=str) + "\n")
    print(f"ALL PASS wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

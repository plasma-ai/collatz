#!/usr/bin/env python3
"""Machine check for the forced-tail certificate section (LEMMA Gamma, LEMMA
B-tail, THEOREM H, HC2-h, PROPOSITION C-tail).

Proposed tracked home: `evidence/util/descent_tail.py` on
`leads/rooted_growth_certificate`, beside `attenuation.py`.

Standard library only; every acceptance decision is exact integer arithmetic.
Self-contained: it re-implements T, d, D3, the anchor stream and the 2-adic
realizer rather than importing them, so it is a check and not a restatement.

D3 is computed by materializing the orbit to the value 1 and adding the exact
contribution of the 1,2,1,2 tail; no analytic truncation rule is used, so
LEMMA Gamma and LEMMA B are never assumed by the routine that tests them.
"""

from __future__ import annotations

import argparse
import json


# --------------------------------------------------------------- primitives

def step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def depth(x: int) -> int:
    return ((x + 1) & -(x + 1)).bit_length() - 1


def orbit_to_one(x: int) -> list[int]:
    out = [x]
    while out[-1] != 1:
        out.append(step(out[-1]))
    return out


def d3_exact(x: int) -> int:
    values = orbit_to_one(x)
    return max(3 * depth(v) - 2 * j for j, v in enumerate(values))


def suffix_d3(values: list[int]) -> list[int]:
    j0 = len(values) - 1
    scores = [3 * depth(v) - 2 * j for j, v in enumerate(values)]
    out = [0] * len(values)
    run = 3 - 2 * j0
    for j in range(j0, -1, -1):
        run = max(run, scores[j])
        out[j] = run + 2 * j
    return out


def anchors(values: list[int]) -> list[tuple[int, int, int, bool]]:
    d3 = suffix_d3(values)
    rows = []
    for r, v in enumerate(values):
        if v % 2 == 0 or (r > 0 and values[r - 1] % 2 == 1):
            continue
        dd = depth(v)
        if r + dd < len(values):
            q = d3[r + dd]
            rows.append((r, dd, q, q <= 5 * dd))
    return rows


def parity_word(values: list[int], start: int, length: int) -> str:
    return "".join("1" if values[start + t] % 2 else "0" for t in range(length))


def realize(word: str) -> int:
    """Least positive integer whose first len(word) shortcut parities are word."""
    a, b, r, mod = 1, 0, 0, 1
    for t, letter in enumerate(word):
        want = 1 if letter == "1" else 0
        cand = r
        while (((a * cand + b) >> t) & 1) != want:
            cand += mod
        r, mod = cand, mod * 2
        if want:
            a, b = 3 * a, 3 * b + (1 << t)
    x = r
    while x <= 0 or parity_word(orbit_to_one(x), 0, len(word)) != word:
        x += mod
    return x


def theorem_a(D: int, m: int, Htil: int) -> tuple[list[int], list[bool]]:
    Q = [max(3 * D - 2, Htil - (m - 1 - i) * (2 * D + 2)) for i in range(m - 1)] + [Htil]
    return Q, [q <= 5 * D for q in Q]


def R2_of(D: int, m: int) -> int:
    return 5 * D + (m - 2) * (2 * D + 2)


def hc2(xe: int, L: int, R2: int) -> bool:
    return (xe + 2 ** L) ** 3 <= 2 ** (R2 + 2 + 5 * L)


def hc2_start(xh: int, D: int, m: int, L: int) -> bool:
    lhs = ((3 ** D + 1) ** m * (xh + 1) + (2 ** L - 1) * 2 ** ((D + 1) * m)) ** 3
    return lhs <= 2 ** (R2_of(D, m) + 2 + 5 * L + 3 * (D + 1) * m)


FILED = {24: 30877535909344329, 25: 1023186548584017913,
         26: 116243230214582271, 27: 14083839511624275732040723641}


# ------------------------------------------------------------------- checks

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default=None)
    args = ap.parse_args()
    report: dict = {}
    ok = True

    # LEMMA Gamma, exact integer form (x'+1)^3 < 4 (x+1)^3
    fails = sum(1 for x in range(1, 60001) if (step(x) + 1) ** 3 >= 4 * (x + 1) ** 3)
    ids = (all(step(x) + 1 == 3 * (x + 1) // 2 for x in range(1, 60001, 2))
           and all(step(x) + 1 == (x + 2) // 2 for x in range(2, 60001, 2)))
    print(f"{'PASS' if not fails and ids else 'FAIL'} LEMMA Gamma: 60000 orbit edges, "
          f"violations={fails}; branch identities exact={ids}; sign site 27<32={3**3 < 2**5}")
    ok &= not fails and ids
    report["gamma"] = {"violations": fails, "identities": ids}

    # LEMMA B, exact integer form
    fails = sum(1 for x in range(1, 20001) if 2 ** max(d3_exact(x), 0) > (x + 1) ** 3)
    print(f"{'PASS' if not fails else 'FAIL'} LEMMA B: 2^D3(x) <= (x+1)^3 on 1..20000, "
          f"violations={fails} (equality at x=1, so the bound is attained)")
    ok &= not fails
    report["B"] = {"violations": fails}

    # the naive five-per-letter form is FALSE; (BT) is tight there
    H = d3_exact(2)
    naive = (2 + 1) ** 3 <= 2 ** (0 + 5)
    corrected = (2 + 2) ** 3 <= 2 ** (1 + 5)
    good = H == 1 and naive and corrected
    print(f"{'PASS' if good else 'FAIL'} five-per-letter refutation: x_e=2 L=1 has "
          f"D3=1, the naive form asserts D3<=0 (its integer test (x_e+1)^3<=2^5 is "
          f"{naive}), and (BT) asserts D3<=1 (integer test {corrected}) -- tight")
    ok &= good
    report["b_prime"] = {"H": H, "naive_asserts_zero": naive, "bt_tight": corrected}

    # (BT) exhaustively, the exact tail identity, and the odd-part rewrite
    pairs = viol = tight = ident = 0
    for xe in range(2, 8193, 2):
        v2 = (xe & -xe).bit_length() - 1
        H = d3_exact(xe)
        for L in range(1, v2 + 1):
            pairs += 1
            if H > 0 and 2 ** (H + 5 * L) > (xe + 2 ** L) ** 3:
                viol += 1
            if H > 0 and 2 ** (H + 1 + 5 * L) > (xe + 2 ** L) ** 3:
                tight += 1
            if H != max(0, d3_exact(xe >> L) - 2 * L):
                ident += 1
    print(f"{'PASS' if not (viol or ident) else 'FAIL'} LEMMA B-tail: all {pairs} pairs (x_e,L) "
          f"with x_e even <= 8192 and 1<=L<=v2(x_e), violations={viol}, "
          f"identity H=max(0,D3(x_e/2^L)-2L) violations={ident}, "
          f"tight to one bit on {tight}")
    ok &= not (viol or ident)
    report["BT"] = {"pairs": pairs, "violations": viol,
                    "identity_violations": ident, "tight": tight}

    rewrite = cases = 0
    for xe in range(2, 4097, 2):
        for L in range(1, (xe & -xe).bit_length()):
            for D, m in ((2, 3), (5, 4), (10, 3)):
                R2 = R2_of(D, m)
                cases += 1
                rewrite += hc2(xe, L, R2) != (((xe >> L) + 1) ** 3 <= 2 ** (R2 + 2 + 2 * L))
    print(f"{'PASS' if not rewrite else 'FAIL'} odd-part rewrite: (HC2) <=> "
          f"(x_e/2^L+1)^3 <= 2^(R2+2+2L) on {cases} cases, mismatches={rewrite}")
    ok &= not rewrite
    report["odd_part"] = {"cases": cases, "mismatches": rewrite}

    # THEOREM A + THEOREM H + HC2-h on realized cylinders
    rows, fired, fired_h = [], 0, 0
    for D, m, L in ((2, 3, 1), (2, 3, 4), (2, 4, 6), (3, 3, 8), (4, 3, 13),
                    (4, 4, 16), (4, 5, 14), (6, 3, 17), (2, 5, 2), (3, 4, 3)):
        base = ("1" * D + "0") * m + "0" * L
        for cont in ("", "1", "0", "11", "10", "01", "111", "1011"):
            n = realize(base + cont)
            values = orbit_to_one(n)
            e = m * (D + 1)
            xe, xh = values[e], values[0]
            Htil = max(0, d3_exact(xe) - 2)
            predQ, predpd = theorem_a(D, m, Htil)
            meas = {r: (dd, q, p) for r, dd, q, p in anchors(values)}
            agree = all(meas.get(i * (D + 1), (None,) * 3) == (D, predQ[i], predpd[i])
                        for i in range(m))
            good = agree
            if hc2(xe, L, R2_of(D, m)):
                fired += 1
                good &= all(meas[i * (D + 1)][2] and meas[i * (D + 1)][1] >= 3 * D - 2
                            for i in (0, 1))
            if hc2_start(xh, D, m, L):
                fired_h += 1
                good &= hc2(xe, L, R2_of(D, m))
            rows.append(good)
    print(f"{'PASS' if all(rows) else 'FAIL'} THEOREM A + THEOREM H: {len(rows)} "
          f"2-adically realized cylinders; every designed anchor's depth, exact "
          f"clearance and pd flag matches; (HC2) fired {fired} times and its "
          f"conclusion held; (HC2-h) fired {fired_h} times and implied (HC2)")
    ok &= all(rows)
    report["theorem_h"] = {"cylinders": len(rows), "hc2_fired": fired,
                           "hc2_h_fired": fired_h}

    # (FEAS) against the certificate's actual firing table
    agree = amb = dis = 0
    for D in range(2, 41):
        num, den = (3 ** D + 1) ** 3, 2 ** (3 * (D + 1))
        hi, lo = num.bit_length() - den.bit_length() + 1, num.bit_length() - den.bit_length() - 1
        for m in range(3, 10):
            for L in range(0, 25):
                fires = hc2_start(2 ** D - 1, D, m, L)
                left_lo, left_hi = m * (2 * D + 2 - hi) + 5 * L, m * (2 * D + 2 - lo) + 5 * L
                if left_lo >= 2 * D + 2:
                    agree += fires
                    dis += not fires
                elif left_hi < 2 * D + 2:
                    agree += not fires
                    dis += fires
                else:
                    amb += 1
    print(f"{'PASS' if not dis else 'FAIL'} PROPOSITION C-tail (FEAS): law vs actual "
          f"firing over D<=40, m<=9, L<=24: agree={agree} disagree={dis} "
          f"inside-log-bracket={amb}")
    ok &= not dis
    report["feas"] = {"agree": agree, "disagree": dis, "ambiguous": amb}

    # the word price, and the filed witnesses' (HC2) miss
    price = {}
    for D in range(2, 41):
        best = min((m * (D + 1) + L, m, L) for m in range(3, 12) for L in range(0, 60)
                   if hc2_start(2 ** D - 1, D, m, L))
        price[3 * D - 3] = best
    coincide = all(price[3 * D - 3][0] == 3 * D - 3 + 6 for D in range(2, 11))
    print(f"{'PASS' if coincide else 'FAIL'} word price: min W=m(D+1)+L equals V+6 "
          f"for every D<=10 (FC's placement law); W at V=117 is {price[117][0]} "
          f"(slope ~{(price[117][0] - price[12][0]) / 105:.4f} bits per unit V)")
    ok &= coincide
    report["price"] = {str(k): v for k, v in price.items()}

    # the agreement is an IDENTITY, not a coincidence: FC's D(V) = floor((V+5)/3)
    # equals D at V = 3D-3, so 3 D(V) + 3 is literally m(D+1) at m = 3
    ident = all((lambda V: (V + 5) // 3 == D and 3 * ((V + 5) // 3) + 3 == 3 * (D + 1)
                 )(3 * D - 3) for D in range(2, 200))
    print(f"{'PASS' if ident else 'FAIL'} FC identity: D(V)=floor((V+5)/3)=D at "
          f"V=3D-3 for D=2..199, so 3D(V)+3 IS m(D+1) at m=3 -- both count three "
          f"consecutive depth-D anchors with unit gaps; the V+6 agreement carries no "
          f"independent information, and the content is that H2's sufficient word "
          f"meets FC's necessary floor exactly for V<=27")
    ok &= ident
    report["fc_identity"] = ident

    misses = {}
    for V, n in sorted(FILED.items()):
        values = orbit_to_one(n)
        beta = n.bit_length()
        h = next(r for r, dd, q, pd in anchors(values) if r >= beta and pd)
        D = depth(values[h])
        m = 0
        while (all(values[h + m * (D + 1) + t] % 2 for t in range(D))
               and values[h + m * (D + 1) + D] % 2 == 0
               and depth(values[h + m * (D + 1)]) == D):
            m += 1
        e = h + m * (D + 1)
        L = 0
        while values[e + L] % 2 == 0:
            L += 1
        misses[f"n{V}"] = 3 * values[e].bit_length() - (R2_of(D, m) + 2 + 5 * L)
        print(f"PASS reach n{V}: beta={beta} h={h} D={D} m={m} L={L}; (HC2) misses by "
              f"{misses[f'n{V}']} bits (3*bitlength(x_e) over-estimates 3log2 by <=3)")
    report["filed_miss"] = misses
    ok &= all(v > 0 for v in misses.values())        # the documented separation

    if args.output:
        with open(args.output, "w") as fh:
            json.dump(report, fh, indent=2, sort_keys=True)
        print(f"WROTE {args.output}")
    print("OVERALL: PASS" if ok else "OVERALL: FAIL")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()

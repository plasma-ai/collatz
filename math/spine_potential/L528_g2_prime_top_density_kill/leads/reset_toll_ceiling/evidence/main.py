"""Machine evidence for the reset-toll instrument and its ceiling.

Exact integer / Fraction arithmetic only; standard library only. Every
inequality is decided as an integer or Fraction comparison -- no floating
point anywhere, and no float ever appears in a decision.

Legs, in the order the lead page states its clauses:

  A  the anchor frame, the run law, and L577(D)'s honest hop
  B  L577(C)'s one-block carry/reset recursion, exactly
  C  clause (a): q_r <= Q_r and 3d' <= 2g + q_r <= 2g + Q_r
  D  clause (b): A^3 < 2^(5g+q_r)(m')^3 <= 2^(5g+Q_r)(m')^3
  E  clause (c): 2^(3(d'+g))(m')^3 = B^3 exactly; theta_r >= 0;
                 theta_r = 0 iff 3d' >= 2g  (the identity branch)
  F  clause (d): the constant-width gap window, two-sided
  G  clause (e): 2^g | A-1 hence 2^g <= A-1 and m' < A/2, unconditionally
  H  clause (f): the cone 3a <= 2tau + Q_r, the exact (x+1) transfer
                 2^(tau+a)M = A*3^O*P with P > 1, and GRT
  I  clause (f): the record-return shadow on exact slope-record pairs
  J  clause (g): the single-charge cone at every later anchor
  K  the ceiling: exact bank slack, with L577(C) summed independently
  L  the telescope and the consecutive-tail/cofinal-subsequence seam
  M  sharpness: the odd-Mersenne family (identity branch) and the
     bounded-bank seam family
  N  four mutations that must fire, and the two wall-blindness controls
  O  the H2 bridge through L577(E): pd times <-> pd anchors with Q <= 5a

Exit 0 = every leg green. Any failure prints its witness and exits 1.
"""

from __future__ import annotations

import sys
from fractions import Fraction

FAIL: list[str] = []


def check(tag: str, ok: bool, detail: str = "") -> None:
    if not ok:
        FAIL.append(f"{tag}: {detail}")
        print(f"FAIL {tag} {detail}")


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(seed: int, cap: int = 6000) -> list[int]:
    """Orbit to two visits of 1, plus a fixed tail. Inside the 1 -> 2 -> 1
    cycle depths are <= 1, so 3a - 2h <= 3 - 2h is decreasing there and the
    recorded window provably contains the attained max defining D3."""
    xs, x, hits = [seed], seed, 0
    while len(xs) < cap:
        x = T(x)
        xs.append(x)
        if x == 1:
            hits += 1
            if hits >= 2:
                break
    for _ in range(8):
        x = T(x)
        xs.append(x)
    return xs


def frame(seed: int):
    xs = orbit(seed)
    a = [v2(x + 1) for x in xs]
    anc = [t for t in range(len(xs)) if a[t] >= 1 and (t == 0 or a[t - 1] == 0)]
    return xs, a, anc


def clearance(a: list[int], e: int) -> tuple[int, int]:
    best = max(3 * a[e + h] - 2 * h for h in range(len(a) - e))
    return best, 3 - 2 * (len(a) - e)


SEEDS = list(range(1, 3001)) + [2**40 - 3, 2**61 - 1, 2**89 - 1, 3**37,
                                27, 703, 10087, 6 * 10**19 + 1]


def rows_of(seed: int):
    xs, a, anc = frame(seed)
    out = []
    for i in range(len(anc) - 1):
        r, rp = anc[i], anc[i + 1]
        d = a[r]
        e = r + d
        if e >= len(xs) or rp <= e or rp + a[rp] >= len(a):
            continue
        Q, tail = clearance(a, e)
        Qp, _ = clearance(a, rp + a[rp])
        out.append(dict(seed=seed, xs=xs, a=a, r=r, d=d, m=(xs[r] + 1) >> d,
                        e=e, g=rp - e, rp=rp, dp=a[rp],
                        mp=(xs[rp] + 1) >> a[rp], Q=Q, Qp=Qp, tail=tail))
    return out


def periodic_clearances(ds: tuple[int, ...],
                        gs: tuple[int, ...]) -> tuple[int, ...]:
    """Exact infinite clearances of a periodic anchor grammar.

    The absolute anchor score drops by ``2*sum(d+g)`` on each full turn, so
    the future maximum from one exit occurs among the next ``len(ds)``
    anchors.  No orbit realization is asserted.
    """
    check("L-period-domain", len(ds) == len(gs) and len(ds) > 0
          and min(ds) >= 1 and min(gs) >= 1)
    m = len(ds)
    out = []
    for i in range(m):
        dist = gs[i]  # from exit i to anchor i+1
        candidates = [0]
        for t in range(1, m + 1):
            k = (i + t) % m
            candidates.append(3 * ds[k] - 2 * dist)
            if t < m:
                dist += ds[k] + gs[k]
        out.append(max(candidates))
    return tuple(out)


def enforce_obstruction_scope(scope: str) -> None:
    """The repaired obstruction is legal only on a consecutive tail.

    Replacing ``consecutive`` by ``cofinal`` activates each exact
    countermodel and must raise.  This is the red leg for the repaired
    quantifier clause.
    """
    if scope not in ("consecutive", "cofinal"):
        raise AssertionError(f"unknown obstruction scope: {scope}")

    v1_d = (9, 2, 2, 2, 2)
    v1_g = (1, 1, 1, 1, 1)
    v1_q = periodic_clearances(v1_d, v1_g)
    check("L-V1-Q", v1_q == (4, 7, 13, 19, 25), f"got={v1_q}")
    check("L-V1-pd", 5 * v1_d[0] >= v1_q[0])
    check("L-V1-slope", 3 ** sum(v1_d) > 2 ** (sum(v1_d) + sum(v1_g)))
    # 9 > 5/(5-2 log_2 3) iff 2^40 > 3^18.
    v1_conclusion = 2**40 <= 3**18
    v1_premise = (all(q <= 5 for q in v1_q) if scope == "consecutive"
                  else v1_q[0] <= 5)
    if v1_premise and not v1_conclusion:
        raise AssertionError(
            "V=1 cofinal-selected word refutes the mutated absorption"
        )

    v0_d = (9, 1, 2, 2, 2, 2)
    v0_g = (2, 1, 1, 1, 1, 1)
    v0_q = periodic_clearances(v0_d, v0_g)
    check("L-V0-Q", v0_q == (0, 4, 7, 13, 19, 25), f"got={v0_q}")
    check("L-V0-pd", 5 * v0_d[0] >= v0_q[0])
    O, E = sum(v0_d), sum(v0_g)
    check("L-V0-slope", 3**O > 2 ** (O + E))
    # The invalid cofinal reading would demand 2E >= 3(O-d_selected).
    v0_conclusion = 2 * E >= 3 * (O - v0_d[0])
    v0_premise = (all(q == 0 for q in v0_q) if scope == "consecutive"
                  else v0_q[0] == 0)
    if v0_premise and not v0_conclusion:
        raise AssertionError(
            "V=0 cofinal-selected word refutes the mutated absorption"
        )


def main() -> int:
    print("RESET-TOLL INSTRUMENT AND ITS CEILING -- exact evidence")
    print(f"python={sys.version_info.major}.{sys.version_info.minor}."
          f"{sys.version_info.micro} arithmetic=exact int/Fraction "
          f"dependencies=stdlib only")
    print()

    rows = []
    for s in SEEDS:
        xs, _, _ = frame(s)
        # the D3-window certification's premise, checked rather than assumed:
        # a recorded orbit ending at 1 or 2 is inside 1 -> 2 forever after
        check("A-cycle", xs[-1] in (1, 2), f"seed={s}")
        rows.extend(rows_of(s))
    print(f"PASS A-cycle every recorded orbit ends inside 1 -> 2, so the "
          f"recorded window provably attains D3, seeds={len(SEEDS)}")
    print(f"honest-hop battery: seeds={len(SEEDS)} exhaustive=[1,3000] "
          f"structured=8 complete_anchor_hops={len(rows)}")

    theta0 = theta_pos = 0
    for row in rows:
        xs, a, r, d, m, e, g = (row['xs'], row['a'], row['r'], row['d'],
                                row['m'], row['e'], row['g'])
        dp, mp, Q, Qp = row['dp'], row['mp'], row['Q'], row['Qp']
        A = 3**d * m
        B = A + 2**g - 1
        q = max(0, 3 * dp - 2 * g)
        theta = 2 * g + q - 3 * dp
        # A: frame, run law, hop
        check("A", all(xs[r + j] & 1 for j in range(d)) and not (xs[e] & 1)
              and xs[e] + 1 == A and mp * 2**(dp + g) == B and g == v2(A - 1)
              and dp >= 1, f"seed={row['seed']} r={r}")
        check("A-window", Q > row['tail'], f"seed={row['seed']} r={r}")
        # B: L577(C)
        check("B", Q == max(0, 3 * dp - 2 * g, Qp - 2 * (dp + g)),
              f"seed={row['seed']} r={r} Q={Q} Qp={Qp}")
        # C: clause (a)
        check("C", q <= Q and 3 * dp <= 2 * g + q <= 2 * g + Q,
              f"seed={row['seed']} r={r}")
        # D: clause (b)
        check("D", A**3 < 2**(5 * g + q) * mp**3 <= 2**(5 * g + Q) * mp**3,
              f"seed={row['seed']} r={r}")
        # E: clause (c), the identity branch
        check("E-id", 2**(3 * (dp + g)) * mp**3 == B**3, f"seed={row['seed']} r={r}")
        check("E-theta", theta >= 0 and (theta == 0) == (3 * dp >= 2 * g),
              f"seed={row['seed']} r={r} theta={theta}")
        check("E-slack", Fraction(2**(5 * g + q) * mp**3)
              == Fraction(2**theta) * Fraction(B)**3, f"seed={row['seed']} r={r}")
        if theta == 0:
            check("E-exact", 2**(5 * g + q) * mp**3 == B**3,
                  f"seed={row['seed']} r={r}")
            # F: clause (d), the two-sided constant-width window, at the
            # tightest V and M for this hop
            V, M = -(-q // 5), mp
            check("F", 2**(5 * g) <= B**3 <= 2**(5 * g + 5 * V) * M**3,
                  f"seed={row['seed']} r={r}")
            theta0 += 1
        else:
            theta_pos += 1
        # G: clause (e)'s unconditional half
        check("G", (A - 1) % 2**g == 0 and 2**g <= A - 1 and 2 * mp < A,
              f"seed={row['seed']} r={r}")
    print(f"PASS A anchor frame, run law, L577(D) honest hop with strictly "
          f"positive carry, d'>=1, on rows={len(rows)}")
    print(f"PASS B L577(C) one-block recursion Q=max(0,3d'-2g,Q'-2(d'+g)) "
          f"exactly, on rows={len(rows)}")
    print(f"PASS C clause (a) local depth toll q<=Q and 3d'<=2g+q<=2g+Q")
    print(f"PASS D clause (b) A^3 < 2^(5g+q)(m')^3 <= 2^(5g+Q)(m')^3")
    print(f"PASS E clause (c) 2^(3(d'+g))(m')^3 = B^3 EXACTLY; theta>=0; "
          f"theta=0 iff 3d'>=2g")
    print(f"     identity branch (theta=0, clause (b) is the hop cubed): "
          f"{theta0}/{len(rows)} rows; strict branch: {theta_pos}")
    print(f"PASS F clause (d) two-sided window 2^(5g) <= B^3 <= 2^(5g+5V)M^3 "
          f"on all {theta0} identity-branch rows -- width V + (3/5)log2 M")
    print(f"PASS G clause (e) 2^g | A-1 hence 2^g <= A-1 and m' < A/2, "
          f"UNCONDITIONALLY, on rows={len(rows)}")

    # H: the cone, the exact transfer, GRT
    tgt = paths = 0
    for row in rows[::5]:
        xs, a, e, Q = row['xs'], row['a'], row['e'], row['Q']
        A = 3**row['d'] * row['m']
        for k in range(e + 1, min(e + 48, len(xs) - 8)):
            tau = k - e
            O = sum(1 for t in range(e, k) if xs[t] & 1)
            av = a[k]
            M = (xs[k] + 1) >> av
            check("H-cone", 3 * av <= 2 * tau + Q, f"seed={row['seed']} k={k}")
            check("H-GRT", A**3 * 3**(3 * O) < 2**(5 * tau + Q) * M**3,
                  f"seed={row['seed']} k={k}")
            check("H-TIME", 2**(5 * tau + Q) * M**3 > A**3,
                  f"seed={row['seed']} k={k}")
            tgt += 1
            if tau <= 20:
                P = Fraction(1)
                for t in range(e, k):
                    if not (xs[t] & 1):
                        P *= 1 + Fraction(1, xs[t] + 1)
                check("H-transfer", Fraction(2**(tau + av) * M)
                      == Fraction(A * 3**O) * P, f"seed={row['seed']} k={k}")
                check("H-P", P > 1, f"seed={row['seed']} k={k}")
                check("H-GRT-bank", Fraction(A**3 * 3**(3 * O)) * P**3
                      <= Fraction(2**(5 * tau + Q) * M**3),
                      f"seed={row['seed']} k={k}")
                paths += 1
    print(f"PASS H clause (f) cone 3a<=2tau+Q, GRT A^3*3^(3O)<2^(5tau+Q)M^3, "
          f"and the TIME form, on targets={tgt}")
    print(f"PASS H exact Fraction transfer 2^(tau+a)M = A*3^O*P with P>1, "
          f"and retained-bank GRT A^3*3^(3O)*P^3<=2^(5tau+Q)M^3, on "
          f"paths={paths}")

    # I: the record-return shadow. F(r') >= F(r) is 3^dO >= 2^dt exactly.
    hits = 0
    for row in rows:
        xs, r, rp, d, m, mp, Q, e = (row['xs'], row['r'], row['rp'], row['d'],
                                     row['m'], row['mp'], row['Q'], row['e'])
        dO = sum(1 for t in range(r, rp) if xs[t] & 1)
        if 3**dO >= 2**(rp - r):
            tau = rp - e
            check("I-NTR", 2**(2 * tau + Q) * mp**3 > 2**(3 * d) * m**3,
                  f"seed={row['seed']} r={r}")
            check("I-gap", 3**d >= 2**(d + row['g']), f"seed={row['seed']} r={r}")
            hits += 1
    print(f"PASS I clause (f) record-return toll on exact slope-record pairs "
          f"(3^dO >= 2^dt), antecedent hits={hits}")

    # J: the single-charge cone at every later anchor
    inst = deepest = 0
    for s in SEEDS[:800] + SEEDS[-8:]:
        xs, a, anc = frame(s)
        for r in anc:
            d = a[r]
            e = r + d
            if e >= len(xs):
                continue
            Q, _ = clearance(a, e)
            later = [t for t in anc if t > e]
            G = D = 0
            for idx, rho in enumerate(later, start=1):
                prev = e if idx == 1 else later[idx - 2] + a[later[idx - 2]]
                G += rho - prev
                check("J", rho == e + G + D and 3 * a[rho] <= 2 * (G + D) + Q,
                      f"seed={s} r={r} i={idx}")
                D += a[rho]
                inst += 1
                deepest = max(deepest, idx)
    print(f"PASS J clause (g) single-charge cone 3d_i <= 2(G_i+D_(i-1)) + Q_r "
          f"at EVERY later anchor: instances={inst}, deepest index={deepest}")

    # K + L: the ceiling and the telescope
    win = tel = ident = 0
    for s in SEEDS[:1200] + SEEDS[-8:]:
        xs, a, anc = frame(s)
        if len(anc) < 4:
            continue
        Q = {}
        for r in anc:
            e = r + a[r]
            if e < len(a):
                Q[r] = clearance(a, e)[0]
        for stride in (1, 2, 3):
            seq = anc[::stride]
            for n in range(1, min(len(seq) - 1, 10) + 1):
                sub = seq[:n + 1]
                if any(r not in Q for r in sub[:-1]):
                    continue
                ds = [a[r] for r in sub]
                gs = [sub[j + 1] - (sub[j] + ds[j]) for j in range(n)]
                if any(g < 1 for g in gs):
                    continue
                qs = sum(Q[r] for r in sub[:-1])
                lo, hi = sub[0], sub[-1]
                O = sum(1 for t in range(lo, hi) if xs[t] & 1)
                E = (hi - lo) - O
                m1 = (xs[lo] + 1) >> ds[0]
                mn = (xs[hi] + 1) >> ds[-1]
                Dsum = sum(ds[:n])
                # L: the telescope, integer form
                check("L", Fraction(2)**(5 * Dsum - 5 * O - 5 * E - qs)
                      * Fraction(27)**O * m1**3 < mn**3,
                      f"seed={s} stride={stride} n={n}")
                tel += 1
                if stride == 1:
                    # K: the window form, and its P-free lower bound is
                    # L577(C) summed INDEPENDENTLY.  The toll itself retains
                    # the positive bank slack.
                    check("K-window", Fraction(27)**O * m1**3
                          < Fraction(2)**(5 * E + qs) * mn**3,
                          f"seed={s} n={n}")
                    S1 = 3 * (O - ds[0] + ds[-1]) - 2 * E
                    check("K-sum", qs >= S1, f"seed={s} n={n}")
                    check("K-ident", 3 * O - 2 * E + 3 * ds[-1] - 3 * ds[0] == S1,
                          f"seed={s} n={n}")
                    P = Fraction(1)
                    for t in range(lo, hi):
                        if not (xs[t] & 1):
                            P *= 1 + Fraction(1, xs[t] + 1)
                    slack = (Fraction(2)**(5 * E + qs) * mn**3
                             / (Fraction(27)**O * m1**3))
                    check("K-slack", slack == Fraction(2)**(qs - S1) * P**3,
                          f"seed={s} n={n}")
                    ident += 1
                    win += 1
    sign_ratio = Fraction(2)**(-1) * Fraction(4, 3)**3
    check("K-sign-counterinput", sign_ratio == Fraction(32, 27)
          and sign_ratio > 1 and not (0 >= 1))
    print(f"PASS K the ceiling: on consecutive-anchor windows={win}, the "
          f"window form holds, sum Q >= S1 follows independently from "
          f"L577(C), and slack = 2^(sumQ-S1) P^3 exactly on {ident}/{ident}")
    print("PASS K bank-sign counterinput (S1,sumQ,P)=(1,0,4/3): "
          "slack=32/27>1 while sumQ>=S1 is false")
    print(f"PASS L the telescope holds on subsequences={tel} (strides 1,2,3)")
    enforce_obstruction_scope("consecutive")
    mutation_fired = False
    try:
        enforce_obstruction_scope("cofinal")
    except AssertionError:
        mutation_fired = True
    check("L-scope-mutation", mutation_fired,
          "cofinal-selected mutation did not expose a countermodel")

    xs63, a63, anc63 = frame(63)
    check("L-seed63-anchors", 0 in anc63 and 16 in anc63)
    Q63, _ = clearance(a63, a63[0])
    O63 = sum(xs63[t] & 1 for t in range(16))
    E63 = 16 - O63
    check("L-seed63", a63[0] == 6 and Q63 == 0 and O63 == 11 and E63 == 5
          and 3**O63 > 2**16 and 2 * E63 < 3 * (O63 - a63[0]))
    print("PASS L repaired scope: the obstruction is valid only on a "
          "consecutive bounded-clearance tail; the mutation back to cofinal "
          "selected anchors fires on both exact periodic max-plus words")
    print("     V=1 Q=(4,7,13,19,25), 3^17>2^22, 2^40>3^18; "
          "V=0 Q=(0,4,7,13,19,25), 2*7<3*(18-9)")
    print("PASS L genuine finite shadow: seed=63 selected anchors=(0,16), "
          "source d=6 Q=0 O=11 E=5, 3^11>2^16 and 2E<3(O-d)")

    # M: sharpness families, from their stated rules
    for N in range(1, 100, 2):
        A = 3**N
        check("M1-frame", v2(2**N) == N and (2**N) >> N == 1, f"N={N}")
        g = v2(A - 1)
        num = A + 2**g - 1
        dp = v2(num) - g
        mp = num >> (dp + g)
        q = max(0, 3 * dp - 2 * g)
        check("M1", g == 1 and dp == 1 and mp == (3**N + 1) // 4 and q == 1
              and 2**(5 * g + q) * mp**3 == (A + 1)**3 and A**3 < (A + 1)**3,
              f"N={N}")
    print("PASS M1 odd-Mersenne family N=1..99 odd: (g,d',m',q)=(1,1,(3^N+1)/4,1) "
          "and 2^(5g+q)(m')^3 = (A+1)^3 EXACTLY -- the identity branch")
    for D in range(1, 100, 2):
        g = 3 * D // 2 + 1
        if g % 2 == 0:
            g += 1
        while 2 * g <= 3 * D:
            g += 2
        A = 2**g * (2**D - 1) + 1
        check("M2-div3", A % 3 == 0, f"D={D}")
        m = A // 3
        num = A + 2**g - 1
        dp = v2(num) - g
        mp = num >> (dp + g)
        check("M2", m % 2 == 1 and v2(2 * m) == 1 and 3 * m == A
              and v2(A - 1) == g and dp == D and mp == 1
              and max(0, 3 * dp - 2 * g) == 0
              and 2**(3 * (g + D - 1)) < A**3 < 2**(3 * (g + D)), f"D={D}")
    print("PASS M2 bounded-bank seam family D=1..99 odd: honest hop "
          "(1,m)->(g,D,1), q=0, log2 A in (g+D-1, g+D) -- the 3/5 seam")

    # N: mutations that must fire, and the wall-blindness controls
    def fires(pred) -> tuple[bool, dict]:
        for row in rows:
            A = 3**row['d'] * row['m']
            q = max(0, 3 * row['dp'] - 2 * row['g'])
            if not pred(A, row['g'], q, row['mp'], row['Q'], row['dp']):
                return True, dict(seed=row['seed'], r=row['r'], A=A,
                                  g=row['g'], q=q, mp=row['mp'], Q=row['Q'])
        return False, {}

    for tag, pred, label in [
        ("N1", lambda A, g, q, mp, Q, dp: A**3 < 2**(4 * g + q) * mp**3,
         "coefficient 5g -> 4g"),
        ("N2", lambda A, g, q, mp, Q, dp: A**3 < 2**(5 * g) * mp**3,
         "deleting the local demand q"),
        ("N3", lambda A, g, q, mp, Q, dp: 3 * dp <= 2 * g + q - 1,
         "tightening the depth toll by one"),
        ("N4", lambda A, g, q, mp, Q, dp: A**3 < 2**(5 * g + q - 1) * mp**3,
         "shaving one bit off the toll exponent"),
    ]:
        fired, w = fires(pred)
        check(tag, fired, f"mutation {label} did NOT fire")
        print(f"PASS {tag} mutation {label} is refuted; witness={w}")

    pow2 = {2**t for t in range(20)}
    stream = [(1 if j in pow2 else 2, 1) for j in range(1, 3001)]
    toll_ok = all(3 * stream[j + 1][0] <= 2 * stream[j][1] + 5
                  for j in range(len(stream) - 1))
    check("N5", toll_ok, "grammar stream violated the (d,g)-visible toll")
    print(f"PASS N5 grammar-stream control: the (d,g)-visible depth toll "
          f"3d'<=2g+5V at V=1 is SATISFIED by the stream ({toll_ok}) -- the "
          f"toll layer excludes nothing there; clause (b) is inapplicable for "
          f"want of A and m'. FENCE READING RECORDED.")

    c_aff, start = 5_077_565, 2_273_747_284
    cs = [start]
    for _ in range(27):
        x = cs[-1]
        cs.append((3 * x + c_aff) // 2 if x & 1 else x // 2)
    creature = (cs[-1] == start
                and sum(x & 1 for x in cs[:-1]) == 17
                and all(cs[i] != start for i in range(1, 27))
                and all(2 * (cs[i + 1] + 1) - 3 * (x + 1) == c_aff - 1
                        for i, x in enumerate(cs[:-1]) if x & 1))
    check("N6", creature, "affine creature control did not behave as stated")
    print(f"PASS N6 wall-blindness control: the affine creature is the exact "
          f"27-cycle (17 odd steps) and its odd-step law is 2y'=3y+(c-1) with "
          f"c-1={c_aff - 1} != 0, so the transfer identity in clause (f) fails "
          f"at EVERY odd step. The instrument consumes c=1 arithmetic.")

    # O: the H2 bridge through L577(E). pd(t) iff 3a_t attains D3(x_t);
    # certified because every orbit ends inside 1 -> 2 (leg A-cycle), so
    # clearance's recorded max is the true max for every t <= n - 2.
    pdt = pda = zed = 0
    for s in SEEDS[:600] + SEEDS[-8:]:
        xs, a, anc = frame(s)
        if not anc:
            continue
        n = len(a)

        def pd(t):
            return clearance(a, t)[0] == 3 * a[t]

        for r in anc:
            d = a[r]
            e = r + d
            if e >= n - 2:
                continue
            Q, tail = clearance(a, e)
            if Q <= tail:
                continue
            # L577(E)'s iff at every run point of the block
            for j in range(d):
                check("O-E", pd(r + j) == (5 * a[r + j] >= Q),
                      f"seed={s} t={r + j} Q={Q}")
            # a pd time in the block forces the block's anchor pd, Q <= 5a
            for j in range(d):
                if pd(r + j):
                    check("O-anchor", pd(r) and Q <= 5 * a[r + j],
                          f"seed={s} t={r + j} Q={Q}")
                    pdt += 1
            # converse: a pd anchor's block realizes min pd depth ceil(Q/5)
            if pd(r):
                depths = [a[r + j] for j in range(d) if pd(r + j)]
                if Q > 0:
                    check("O-min", min(depths) == -(-Q // 5),
                          f"seed={s} r={r} Q={Q}")
                else:
                    check("O-all", len(depths) == d and pd(e) and a[e] == 0,
                          f"seed={s} r={r}")
                pda += 1
        # a depth-0 pd time lands on the previous anchor, pd with Q = 0
        for t in range(anc[0], n - 2):
            if a[t] == 0 and pd(t):
                r = max(x for x in anc if x <= t)
                Q, tail = clearance(a, r + a[r])
                if Q > tail:
                    check("O-zero", Q == 0 and pd(r), f"seed={s} t={t}")
                    zed += 1
    print(f"PASS O the H2 bridge through L577(E): the iff at every run "
          f"point; every positive-depth pd time sits in a block whose anchor "
          f"is PD with Q <= 5a (pd times={pdt}, pd anchors={pda}); depth-0 "
          f"pd times land on the previous anchor with Q = 0 (edges={zed}), "
          f"and the Q=V=0 converse uses that block's pd even exit. "
          f"So H2 <=> some V has cofinally many pd anchors with Q <= 5V.")

    print()
    if FAIL:
        print(f"OVERALL FAIL ({len(FAIL)} failures)")
        for f in FAIL[:20]:
            print("  " + f)
        return 1
    print("OVERALL PASS -- every leg green")
    print("SCOPE: finite exact computation. It supports the displayed "
          "identities, the window, the ceiling identity, and the falsifiers. "
          "It cannot verify divergence, slope runaway, the true infinite "
          "clearance, or any asymptotic quantifier.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

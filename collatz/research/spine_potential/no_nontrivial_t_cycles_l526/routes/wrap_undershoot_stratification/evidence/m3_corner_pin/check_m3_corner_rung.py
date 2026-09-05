#!/usr/bin/env python3
"""m=3 corner-rung pin: fresh reconstruction checker (scratch, tier-0 lead evidence).

Reconstructs and machine-checks the wrap_undershoot_stratification route's
m=3 corner elementary kill, whose first-wave probe scratch was replaced and
whose route directory carries no evidence/. Four legs:

  A. Certified rational brackets (exact Fractions, atanh series with tail
     bounds): delta = log2 3; corner eta = A - delta*K > 0; W = A - log2 Delta
     in (73, 74) at the corner cell (K, A) = (q_43, p_43).
  B. Toy censuses at (5,8), (8,13), (13,21), (41,65): the m=3 per-rotation
     grouped forms Sigma_p built exactly from block data; identities
     lift_p = S(rot_p word) + Delta and v_2(lift_p) = k_p; the iff
     Delta | S <=> Delta | Sigma_p; exact-integer undershoot censuses
     (expected 0/6, 117/126, 1386/1386, 197340/197340); zero closing
     profiles; soundness of the deficit-disjunction reduction (every
     surviving pivot satisfies an eased disjunct; every all-eased-fail
     pivot undershoots).
  C. Twin leg (K,A) = (7,11), Delta = -139: 64 profiles m <= 3; exactly the
     two m=2 17-cycle rotations close; grouped sums 695 and 139; zero false
     kills; the corner kill inequality does NOT fire (K = 7 below the bound).
  D. Corner leg: the complete deficit case split as 27 exact-rational LPs
     (Fourier-Motzkin), each infeasible at the exact corner integers with
     survival-eased brackets -- i.e., no m=3 corner profile survives all
     three rotations' undershoot test: every m=3 corner word undershoots at
     some rotation, so Delta divides no Sigma_p and no m=3 corner word closes.

Exact arithmetic only (int / Fraction). Prints RESULT PASS and exits 0, or
RESULT FAIL with the first failure. Single worker, stdlib only.
"""

import sys
from fractions import Fraction as F
from itertools import combinations

# ----------------------------------------------------------------------
# Leg A: certified brackets
# ----------------------------------------------------------------------

K_CORNER = 205632218873398596256
A_CORNER = 325919355854421968365


def atanh_brackets(x, terms):
    """[lo, hi] enclosure of atanh(x) for 0 < x < 1/2, exact Fractions."""
    s = F(0)
    xp = x
    x2 = x * x
    for n in range(terms):
        s += xp / (2 * n + 1)
        xp *= x2
    tail_hi = xp / ((2 * terms + 1) * (1 - x2))
    return s, s + tail_hi


def ln_brackets_of_fraction(q, terms=80):
    """[lo, hi] enclosure of ln(q) for Fraction q in [1, 4): ln q = 2 atanh((q-1)/(q+1))."""
    x = (q - 1) / (q + 1)
    if x == 0:
        return F(0), F(0)
    lo, hi = atanh_brackets(x, terms)
    return 2 * lo, 2 * hi


LN2_LO, LN2_HI = ln_brackets_of_fraction(F(2), terms=200)
LN3_LO, LN3_HI = ln_brackets_of_fraction(F(3), terms=200)
DELTA_LO = LN3_LO / LN2_HI          # log2 3 lower bracket
DELTA_HI = LN3_HI / LN2_LO          # log2 3 upper bracket
assert DELTA_LO < DELTA_HI and DELTA_HI - DELTA_LO < F(1, 2**200)


def log2_brackets_of_int(n, terms=80):
    """[lo, hi] enclosure of log2(n) for a positive integer n."""
    e = n.bit_length() - 1
    r = F(n, 2**e)                   # r in [1, 2)
    lo, hi = ln_brackets_of_fraction(r, terms)
    return e + lo / LN2_HI, e + hi / LN2_LO


def leg_a():
    eta_lo = A_CORNER - DELTA_HI * K_CORNER
    eta_hi = A_CORNER - DELTA_LO * K_CORNER
    assert eta_lo > 0, "corner eta must be positive (Delta > 0)"
    # W < 74  <=>  Delta > 2^(A-74)  <=>  2^(-eta) < 1 - 2^(-74)  <=>  eta > rho74
    # rho74 = -log2(1 - 2^-74); -ln(1-x) in (x, x + x^2) for 0 < x < 1/2
    x74 = F(1, 2**74)
    rho74_hi = (x74 + x74 * x74) / LN2_LO
    assert eta_lo > rho74_hi, "W < 74 certification failed"
    # W > 73  <=>  eta < rho73;  rho73_lo = x73 / ln2_hi
    x73 = F(1, 2**73)
    rho73_lo = x73 / LN2_HI
    assert eta_hi < rho73_lo, "W > 73 certification failed"
    print("leg A: PASS  delta in [%.30f, %.30f]" % (DELTA_LO, DELTA_HI))
    print("        corner eta = A - delta*K in [%.6e, %.6e]  (> 0: Delta > 0)"
          % (eta_lo, eta_hi))
    print("        certified: 73 < W = A - log2 Delta < 74 at the corner cell")
    return eta_lo, eta_hi


# ----------------------------------------------------------------------
# word / profile machinery
# ----------------------------------------------------------------------

def s_of_word(word):
    """(K, A, S) of a parity word (1 = odd step, 0 = even step), exact."""
    k = a = s = 0
    for c in word:
        if c:
            s = 3 * s + 2**a
            k += 1
        a += 1
    return k, a, s


def word_of_profile(ks, es):
    w = []
    for kj, ej in zip(ks, es):
        w += [1] * kj + [0] * ej
    return w


def s_f1(ks, es, K):
    """S via the paired positive block form F1 (one term per block)."""
    m = len(ks)
    s = 0
    P = 0
    kap = 0
    for j in range(m):
        kap += ks[j]
        s += 2**P * 3**(K - kap) * (3**ks[j] - 2**ks[j])
        P += ks[j] + es[j]
    return s


def lift_of_profile(ks, es, K):
    """Delta*(y+1)-side lift: sum_j 3^(K-kappa_j) * 2^(P_{j-1}+k_j) * (2^(e_j)-1)."""
    m = len(ks)
    t = 0
    P = 0
    kap = 0
    for j in range(m):
        kap += ks[j]
        t += 3**(K - kap) * 2**(P + ks[j]) * (2**es[j] - 1)
        P += ks[j] + es[j]
    return t


def rotations(ks, es):
    m = len(ks)
    for r in range(m):
        yield tuple(ks[r:] + ks[:r]), tuple(es[r:] + es[:r])


def compositions(total, parts):
    """all ordered compositions of `total` into `parts` positive parts"""
    for cuts in combinations(range(1, total), parts - 1):
        prev = 0
        out = []
        for c in cuts:
            out.append(c - prev)
            prev = c
        out.append(total - prev)
        yield tuple(out)


def v2(n):
    return (n & -n).bit_length() - 1


# eased survival disjuncts (survival-favoring brackets: delta_hi, c_hi)
def eased_disjuncts(kr, er, c_hi, d_hi):
    """rotation with pivot p = block 1 of (kr, er); returns [a, b, c] booleans.

    a: k_p + e_{p+1} + e_{p+2} - (delta-1)(k_{p+1}+k_{p+2}) <= c
    b: k_p + e_{p+2}           - (delta-1) k_{p+2}          <= c
    c: k_p <= c
    """
    k1, k2, k3 = kr
    e1, e2, e3 = er
    dm1 = d_hi - 1
    return [
        k1 + e2 + e3 - dm1 * (k2 + k3) <= c_hi,
        k1 + e3 - dm1 * k3 <= c_hi,
        k1 <= c_hi,
    ]


# ----------------------------------------------------------------------
# Leg B: toy censuses
# ----------------------------------------------------------------------

TOY_EXPECT = {(5, 8): (6, 0), (8, 13): (126, 117), (13, 21): (1386, 1386),
              (41, 65): (197340, 197340)}


def leg_b():
    for (K, A), (n_expect, kill_expect) in sorted(TOY_EXPECT.items()):
        L = A - K
        Delta = 2**A - 3**K
        assert Delta > 0
        lgD_lo, lgD_hi = log2_brackets_of_int(Delta)
        W_hi = A - lgD_lo
        c_hi = W_hi + DELTA_HI
        n = killed = closures = survivors = 0
        letterwise_checked = 0
        for ks in compositions(K, 3):
            for es in compositions(L, 3):
                n += 1
                S = s_f1(ks, es, K)
                # letterwise cross-check (exhaustive at small cells, sampled at (41,65))
                if K <= 13 or n % 997 == 0:
                    kk, aa, sw = s_of_word(word_of_profile(ks, es))
                    assert (kk, aa, sw) == (K, A, S), "F1 != letterwise S"
                    letterwise_checked += 1
                if S % Delta == 0:
                    closures += 1
                undershoot_somewhere = False
                for kr, er in rotations(list(ks), list(es)):
                    lift = lift_of_profile(list(kr), list(er), K)
                    # identity: lift = S(rotated word) + Delta
                    S_rot = s_f1(list(kr), list(er), K)
                    assert lift == S_rot + Delta, "lift identity failed"
                    assert v2(lift) == kr[0], "v2(lift) != k_pivot"
                    Sigma = lift >> kr[0]
                    assert (S % Delta == 0) == (Sigma % Delta == 0), "iff failed"
                    dis = eased_disjuncts(kr, er, c_hi, DELTA_HI)
                    if Sigma < Delta:
                        assert Sigma > 0
                        undershoot_somewhere = True
                        # kill direction: all-eased-fail => undershoot (checked
                        # in the other branch); nothing to assert here
                    else:
                        # reduction soundness: a surviving pivot must satisfy
                        # at least one eased disjunct
                        assert any(dis), \
                            "survivor violates the deficit disjunction at %s %s" % (kr, er)
                    if not any(dis):
                        assert Sigma < Delta, "all-eased-fail pivot did not undershoot"
                if undershoot_somewhere:
                    killed += 1
                else:
                    survivors += 1
        assert n == n_expect, (K, A, n, n_expect)
        assert killed == kill_expect, (K, A, killed, kill_expect)
        assert closures == 0, "unexpected closing profile at (%d,%d)" % (K, A)
        print("leg B: PASS  cell (%d,%d): %d m=3 profiles, %d undershot, "
              "%d survivors, 0 closures, W in (%.4f, %.4f), letterwise x%d"
              % (K, A, n, killed, survivors, A - lgD_hi, W_hi, letterwise_checked))


# ----------------------------------------------------------------------
# Leg C: the twin (K, A) = (7, 11), Delta = -139
# ----------------------------------------------------------------------

def leg_c():
    K, A = 7, 11
    L = A - K
    Delta = 2**A - 3**K
    assert Delta == -139
    aD = -Delta
    n = closures = false_kills = 0
    closure_profiles = []
    for m in (1, 2, 3):
        for ks in compositions(K, m):
            for es in compositions(L, m):
                n += 1
                S = s_f1(list(ks), list(es), K)
                closed = S % aD == 0
                if closed:
                    closures += 1
                    closure_profiles.append((ks, es))
                for kr, er in rotations(list(ks), list(es)):
                    lift = lift_of_profile(list(kr), list(er), K)
                    S_rot = s_f1(list(kr), list(er), K)
                    assert lift == S_rot + Delta, "twin lift identity failed"
                    assert v2(lift) == kr[0]
                    Sigma = lift >> kr[0]
                    assert (S % aD == 0) == (Sigma % aD == 0)
                    if closed and 0 < Sigma < aD:
                        false_kills += 1
    assert n == 64, n
    assert closures == 2, closure_profiles
    assert set(closure_profiles) == {((4, 3), (1, 3)), ((3, 4), (3, 1))}, closure_profiles
    # the two 17-cycle rotations' grouped sums: 695 = 5*139 and 139 = 1*139
    sig = {}
    for ks, es in closure_profiles:
        lift = lift_of_profile(list(ks), list(es), K)
        sig[(ks, es)] = lift >> ks[0]
    assert sorted(sig.values()) == [139, 695], sig
    assert false_kills == 0
    # the corner kill inequality does not fire at the twin
    lgD_lo, lgD_hi = log2_brackets_of_int(aD)
    W_twin_hi = A - lgD_lo
    c_twin_hi = W_twin_hi + DELTA_HI
    bound = (1 + DELTA_HI + DELTA_HI * DELTA_HI) * c_twin_hi
    assert K < bound, "twin must NOT satisfy the kill inequality"
    print("leg C: PASS  twin (7,11) |Delta|=139: 64 profiles (m<=3), 2 closures "
          "= the 17-cycle m=2 rotations, grouped sums {139, 695}, 0 false kills;")
    print("        kill inequality does NOT fire: K = 7 < (1+d+d^2)(W_twin+d) "
          "~= %.2f  (W_twin ~= %.3f)" % (float(bound), float(W_twin_hi)))


# ----------------------------------------------------------------------
# Leg D: 27-case exact LP infeasibility at the corner (Fourier-Motzkin)
# ----------------------------------------------------------------------

def fm_infeasible(rows, nvars):
    """rows: list of (coeffs tuple, rhs) meaning sum c_i x_i <= rhs, Fractions.
    Returns True iff the system is infeasible (exact)."""
    for var in range(nvars):
        pos = [r for r in rows if r[0][var] > 0]
        neg = [r for r in rows if r[0][var] < 0]
        zer = [r for r in rows if r[0][var] == 0]
        new = list(zer)
        for cp_row in pos:
            for cn_row in neg:
                cp = cp_row[0][var]
                cn = -cn_row[0][var]
                coeffs = tuple(cn * a + cp * b
                               for a, b in zip(cp_row[0], cn_row[0]))
                rhs = cn * cp_row[1] + cp * cn_row[1]
                new.append((coeffs, rhs))
        # dedup / prune trivially redundant rows
        seen = {}
        pruned = []
        for coeffs, rhs in new:
            if all(c == 0 for c in coeffs):
                if rhs < 0:
                    return True          # 0 <= negative: infeasible
                continue                 # 0 <= nonnegative: drop
            g = None
            for c in coeffs:
                if c != 0:
                    g = c if g is None else g   # no normalization needed; dedup on exact key
            key = (coeffs, rhs)
            if key not in seen:
                seen[key] = True
                pruned.append((coeffs, rhs))
        rows = pruned
    return any(r[1] < 0 for r in rows)   # all-zero rows only by now


def survival_system(K, L, c_hi, d_hi):
    """The 27 eased survival systems at a fixed cell; yields (case_label, rows).

    Variables x = (k1, k2, k3, e1, e2, e3), all real, encoded as <= rows:
      -k_i <= -1, -e_i <= -1; sum k = K, sum e = L (two <= each);
      one chosen disjunct per pivot p in {1,2,3}:
        a_p: k_p + e_{p+1} + e_{p+2} - (d-1)(k_{p+1}+k_{p+2}) <= c
        b_p: k_p + e_{p+2} - (d-1) k_{p+2} <= c
        c_p: k_p <= c
    """
    dm1 = d_hi - 1
    base = []
    for i in range(6):
        e = [F(0)] * 6
        e[i] = F(-1)
        base.append((tuple(e), F(-1)))
    base.append(((F(1), F(1), F(1), F(0), F(0), F(0)), F(K)))
    base.append(((F(-1), F(-1), F(-1), F(0), F(0), F(0)), F(-K)))
    base.append(((F(0), F(0), F(0), F(1), F(1), F(1)), F(L)))
    base.append(((F(0), F(0), F(0), F(-1), F(-1), F(-1)), F(-L)))

    def cond(p, kind):
        # indices mod 3; variables k = 0..2, e = 3..5
        q, r = (p + 1) % 3, (p + 2) % 3
        co = [F(0)] * 6
        if kind == 'a':
            co[p] = F(1)
            co[3 + q] = F(1)
            co[3 + r] = F(1)
            co[q] = -dm1
            co[r] = -dm1
        elif kind == 'b':
            co[p] = F(1)
            co[3 + r] = F(1)
            co[r] = -dm1
        else:
            co[p] = F(1)
        return (tuple(co), c_hi)

    for c1 in 'abc':
        for c2 in 'abc':
            for c3 in 'abc':
                rows = base + [cond(0, c1), cond(1, c2), cond(2, c3)]
                yield c1 + c2 + c3, rows


def coarsen_up(x, bits=64):
    """smallest multiple of 2^-bits that is >= x (keeps FM arithmetic light)"""
    n = x * 2**bits
    num = n.numerator
    den = n.denominator
    q = -((-num) // den)
    return F(q, 2**bits)


def leg_d():
    d_hi = coarsen_up(DELTA_HI)
    results = {}
    cells = [(5, 8), (8, 13), (13, 21), (41, 65),
             (K_CORNER, A_CORNER)]
    for K, A in cells:
        L = A - K
        if (K, A) == (K_CORNER, A_CORNER):
            c_hi = coarsen_up(F(74) + d_hi)      # certified W < 74 (leg A)
        else:
            Delta = 2**A - 3**K
            lgD_lo, _ = log2_brackets_of_int(Delta)
            c_hi = coarsen_up(A - lgD_lo + d_hi)
        infeas = []
        feas = []
        for label, rows in survival_system(K, L, c_hi, d_hi):
            if fm_infeasible(rows, 6):
                infeas.append(label)
            else:
                feas.append(label)
        results[(K, A)] = (len(infeas), len(feas), feas)
        tag = "corner" if (K, A) == (K_CORNER, A_CORNER) else str((K, A))
        print("leg D: cell %s: %d/27 cases infeasible%s"
              % (tag, len(infeas),
                 "" if not feas else ", feasible: " + ",".join(feas)))
    n_inf, n_feas, _ = results[(K_CORNER, A_CORNER)]
    assert n_feas == 0, "corner survival system must be infeasible in all 27 cases"
    # cross-check: cells where all 27 cases are infeasible must have 100% undershoot
    for (K, A), (ni, nf, _) in results.items():
        if (K, A) in TOY_EXPECT and nf == 0:
            n_expect, kill_expect = TOY_EXPECT[(K, A)]
            assert n_expect == kill_expect, \
                "LP says all-kill at (%d,%d) but census disagrees" % (K, A)
    print("leg D: PASS  all 27 eased survival cases INFEASIBLE at the exact corner"
          " integers")
    print("        (hypotheses consumed: corner K, A exact; certified W < 74;"
          " certified log2 3 brackets; k_j, e_j >= 1)")


def main():
    leg_a()
    leg_b()
    leg_c()
    leg_d()
    print("RESULT PASS: m=3 corner undershoot kill reconstructed and verified"
          " (certified brackets; toy censuses 0/6, 117/126, 1386/1386,"
          " 197340/197340 reproduced with 0 closures; twin honest; corner"
          " 27-case deficit split infeasible)")


if __name__ == "__main__":
    sys.exit(main())

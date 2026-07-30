# The uniform area-2 case tree, checked exactly.
#
# Independent of the inherited probe and the inherited normalization search:
# own CF extraction (exact power comparisons), own standard words (the tree's
# recursion s_j = s_{j-1}^{a_j} s_{j-2}), own rho, own absolute-coordinate
# certificate formulation (the cut freedom is absorbed into the staircase
# shifts; everything below is cut-free).
#
# Coordinates: seams of the cyclic word are s in {1, ..., q}, where seam s
# moves height between e_{s-1} and e_s (seam q = the wrap seam between
# e_{q-1} and e_0, i.e. the raw seam 0).  For a seam s with sign d:
#     V(s, d) = E_s - [d = -1]   (E_q := p),      B(s) = q - 1 - s
# (so seam q has B = -1).  The collapsed integer for the pair
# ((s1, d1), (s2, d2)), s1 < s2, under the unit U (D' generically, D'' when
# a_j = 1) with staircase shift t = (t1, t2) is
#     C'(t) = sig0 * N0 * 2^(A0 - l) 3^(G0 - m)
#           + sgn(U) c_1 |U| 2^(V1 + p t1 - l) 3^(B1 - q t1 - m)
#           + sgn(U) c_2 |U| 2^(V2 + p t2 - l) 3^(B2 - q t2 - m),
# l = min A, m = min G; and D | rho(w') <=> D | C'(t) for every t (Lemma N).
# For U = D':  (sig0, N0, A0, G0) = ((-1)^j,     1,   p + p' - 2,  0).
# For U = D'': (sig0, N0, A0, G0) = ((-1)^(j-1), S_a, p' + p'' - 2, q''),
# by the two-step Wronskian lemma
#     rho_j D'' - rho'' D_j = (-1)^(j-1) 3^(q'') S_a 2^(p' + p'' - 2),
#     S_a = sum_{t<a} 3^((a-1-t) q') 2^(t p')   (S_1 = 1),
# which this script also verifies exactly at every level it runs.
#
# Checks per level:
#  (0) both Wronskian identities, exactly;
#  (1) the case-tree predicate: for every two-defect configuration
#      (s1 < s2, d1, d2) -- letter-valid or not -- at least one staircase
#      normalization T2/X2/H2 satisfies the EXACT size predicate
#          4 * N_k * 2^e_k * 3^f_k <= |D_j|   for all three monomials
#      and its PREDICTED nonvanishing witness (mod 2 / mod 3 / mod 4);
#  (2) soundness on a deterministic sample: rebuild the perturbed word,
#      compute rho directly, assert D does not divide it, assert the
#      equivalence D|C <-> D|rho of MY collapse integer, and assert
#      0 < |C'| < |D|;
#  (3) witness-lemma audit: a predicate-firing case whose predicted witness
#      fails is counted (wit_only_fail) and the first few are printed.
#
# Usage: uniform_check.py [--sample N] j [j ...]

import sys
from itertools import combinations, product

# ---------------------------------------------------------------- CF, exactly


def cf_and_convergents(depth):
    """Partial quotients and convergents of log2(3), by exact power comparison.

    Mediant walk: the next partial quotient is the largest a >= 1 keeping
    p_{k-1} + a p_k over q_{k-1} + a q_k on the opposite side of alpha from
    p_k/q_k; the side of p/q is decided exactly by 2^p vs 3^q.
    """
    cf = [1]                                # a_0 = 1: 2 <= 3 < 4
    conv = [(1, 1)]                         # p_0/q_0 = 1/1
    p0, q0 = 1, 0                           # formal p_{-1}/q_{-1}
    p1, q1 = 1, 1
    while len(conv) < depth + 1:
        s1 = 1 if (1 << p1) > 3 ** q1 else -1
        # incremental exact power comparison along the mediants
        X, Y = 1 << (p0 + 2 * p1), 3 ** (q0 + 2 * q1)
        Xs, Ys = 1 << p1, 3 ** q1
        a = 1
        while (1 if X > Y else -1) == -s1:
            a += 1
            X *= Xs
            Y *= Ys
        p0, q0, p1, q1 = p1, q1, p0 + a * p1, q0 + a * q1
        cf.append(a)
        conv.append((p1, q1))
    return cf, conv


CF, CONV = cf_and_convergents(12)


def word(j):
    """Standard word by the tree's recursion s_j = s_{j-1}^{a_j} s_{j-2}."""
    s = {0: (1,), 1: (2,)}
    for k in range(2, j + 1):
        s[k] = s[k - 1] * CF[k] + s[k - 2]
    return list(s[j])


def heights(w):
    E, h = [0], 0
    for e in w[:-1]:
        h += e
        E.append(h)
    return E                                # E_0 .. E_{q-1}


def rho(w):
    E, q = heights(w), len(w)
    return sum(3 ** (q - 1 - m) * (1 << E[m]) for m in range(q))


def say(s):
    print(s, flush=True)


# ------------------------------------------------------------------ level data

class Lv:
    def __init__(self, j):
        self.j = j
        self.p, self.q = CONV[j]
        self.pp, self.qp = CONV[j - 1]      # (p', q')
        self.p2, self.q2 = CONV[j - 2]      # (p'', q'')
        self.a = CF[j]
        self.w = word(j)
        assert len(self.w) == self.q and sum(self.w) == self.p
        self.E = heights(self.w)
        self.rho = rho(self.w)
        self.D = (1 << self.p) - 3 ** self.q
        self.aD = abs(self.D)
        self.D1 = (1 << self.pp) - 3 ** self.qp      # D'
        self.D2 = (1 << self.p2) - 3 ** self.q2      # D''
        self.S = sum(3 ** ((self.a - 1 - t) * self.qp) * (1 << (t * self.pp))
                     for t in range(self.a))         # S_{a_j}; S_1 = 1

    def wronskian_checks(self):
        rj1, rj2 = rho(word(self.j - 1)), rho(word(self.j - 2))
        one = (self.rho * self.D1 - rj1 * self.D
               == (-1) ** self.j * (1 << (self.p + self.pp - 2)))
        two = (self.rho * self.D2 - rj2 * self.D
               == (-1) ** (self.j - 1) * 3 ** self.q2 * self.S
               * (1 << (self.pp + self.p2 - 2)))
        return one, two

    def system(self):
        """(sig0, N0, A0, G0, unit) for the collapse this level uses."""
        if self.a == 1:
            return ((-1) ** (self.j - 1), self.S, self.pp + self.p2 - 2,
                    self.q2, self.D2)
        return ((-1) ** self.j, 1, self.p + self.pp - 2, 0, self.D1)


STAIR = ((0, 0), (1, 0), (1, 1))
CASE = {(0, 0): "T2", (1, 0): "X2", (1, 1): "H2"}


def vb(L, s, d):
    """(V, B) for seam s in {1..q} (seam q = wrap seam, E_q = p)."""
    V = (L.p if s == L.q else L.E[s]) - (1 if d == -1 else 0)
    return V, L.q - 1 - s


def collapse_C(L, s1, d1, s2, d2):
    """MY collapse integer C (t = (0,0), unnormalized) and its monomials."""
    sig0, N0, A0, G0, unit = L.system()
    su = 1 if unit > 0 else -1
    V1, B1 = vb(L, s1, d1)
    V2, B2 = vb(L, s2, d2)
    c1 = 1 if d1 == 1 else -1
    c2 = 1 if d2 == 1 else -1
    mono = [(sig0, N0, A0, G0),
            (c1 * su, abs(unit), V1, B1),
            (c2 * su, abs(unit), V2, B2)]
    return mono, (V1, V2, B1, B2)


def certify(L, mono, V1, V2):
    """All staircase cases passing the exact size predicate, with witnesses."""
    p, q, aD = L.p, L.q, L.aD
    out = []
    for t1, t2 in STAIR:
        ts = (0, t1, t2)
        A = [mono[k][2] + p * ts[k] for k in range(3)]
        G = [mono[k][3] - q * ts[k] for k in range(3)]
        lam, mu = min(A), min(G)
        e = [x - lam for x in A]
        f = [x - mu for x in G]
        ok = True
        for k in range(3):
            if (mono[k][1] << (e[k] + 2)) * 3 ** f[k] > aD:
                ok = False
                break
        if not ok:
            continue
        Cp = sum(mono[k][0] * mono[k][1] * (1 << e[k]) * 3 ** f[k]
                 for k in range(3))
        case = CASE[(t1, t2)]
        # principled witness rule (each branch is a provable lemma):
        #  W2: exactly one monomial with e_k = 0  -> C' odd          (mod 2)
        #  W3: exactly one monomial with f_k = 0  -> C' != 0 mod 3   (mod 3)
        #  W4: the e = 0 tie is the defect pair, its sum is 2 mod 4,
        #      and the remaining monomial has e >= 2 -> C' == +-2    (mod 4)
        ez = [k for k in range(3) if e[k] == 0]
        fz = [k for k in range(3) if f[k] == 0]
        if len(ez) == 1:
            wit = ("W2", Cp % 2 == 1)
        elif len(fz) == 1:
            wit = ("W3", Cp % 3 != 0)
        elif ez == [1, 2] and e[0] >= 2:
            pair = sum(mono[k][0] * mono[k][1] * 3 ** f[k] for k in (1, 2))
            wit = ("W4", pair % 4 == 2 and Cp % 4 == 2)
        else:
            wit = ("W0", False)
        out.append((case, Cp, wit))
    return out


def analytic_case(L, s1, s2, V1, V2):
    """The cover lemma's case tree, in exact integer form.

    Thresholds use K := log3(49 q_{j+1}) via 3^x >= 49 q_{j+1} comparisons
    (49 >= 3^3.543 ceils every derived constant).  Returns the predicted
    staircase case, or None when the level's Cond2/Cond2'' interlock fails
    for this configuration (should not happen when the level passes the
    integer Cond check).
    """
    q, qp, q2 = L.q, L.qp, L.q2
    qn = CONV[L.j + 1][1]
    th = 49 * qn
    g = s2 - s1

    def geK(x):                              # x >= K  <=>  3^x >= 49 q_{j+1}
        return x >= 0 and 3 ** x >= th

    if L.a >= 2:
        if geK(s1 - qp):
            return "T2"
        if geK(g - qp):
            return "X2"
        if V1 <= L.pp - 2 and geK(q - qp - g):
            return "H2"                      # branch a
        if V1 >= L.pp - 1 and geK(q - s2):
            return "H2"                      # branch b
        return None
    # a_j = 1: D''-collapse tree
    if geK(qp - s2):
        return "H2"                          # H2''
    if s2 >= qp and geK(q - q2 - g):
        return "T2"                          # T2'' beta
    if geK(g - q2):
        return "X2"                          # X2''
    if s2 <= qp - 1 and s1 >= 1 and 3 ** s1 >= 16 * qn:
        return "T2"                          # T2'' alpha
    return None


def cond_int(L):
    """Strengthened integer Cond2 / Cond2'': 3^margin >= (49 q_{j+1})^3."""
    qn = CONV[L.j + 1][1]
    rhs = (49 * qn) ** 3
    m = (L.q - 2 * L.qp) if L.a >= 2 else (L.qp - L.q2)
    return m >= 0 and 3 ** m >= rhs


def direct_ok(L, raw1, d1, raw2, d2, Cmono):
    """Rebuild perturbed word from RAW seams (0-based), rotate off the seams,
    and check: D does not divide rho, and D|C <-> D|rho."""
    q = L.q
    w = list(L.w)
    for s, d in ((raw1, d1), (raw2, d2)):
        w[(s - 1) % q] += d
        w[s] -= d
    cut = next(c for c in range(q) if c not in (raw1, raw2))
    rot = w[cut:] + w[:cut]
    r = rho(rot) % L.aD
    C = sum(sg * N * (1 << A) * 3 ** (G + q) for sg, N, A, G in Cmono)
    # (G + q >= 0 for all monomials here: G >= -1 - 3q is impossible in this
    #  t = 0 frame where G in [-1, q-1] or G0 in {0, q''}; shift by q keeps
    #  the integer exact and multiplies C by the unit 3^q mod D.)
    return r != 0, (r == 0) == (C % L.aD == 0)


def cond_check(depth=13):
    """Exact integer check of Cond2 / Cond2'' per level.

    Cond2(j)  (a_j >= 2):  q_j - 2 q_{j-1} >= 3 log3 q_{j+1} + 11
                     <=>   3^(q_j - 2 q_{j-1} - 11) >= q_{j+1}^3
    Cond2''(j) (a_j = 1):  q_{j-1} - q_{j-2} >= 3 log3 q_{j+1} + 12
                     <=>   3^(q_{j-1} - q_{j-2} - 12) >= q_{j+1}^3

    Returns True iff every level matches the proof's expected pattern:
    False at j = 4, 5 (those levels stand on the exhaustive scans),
    True at every 6 <= j <= depth.
    """
    cf, conv = cf_and_convergents(depth + 1)
    say("Cond2 / Cond2'' exact check per level (j = 4 .. depth):")
    say(f"  cf to depth {depth + 1}: {cf}")
    all_match = True
    for j in range(4, depth + 1):
        qj, qp, q2, qn = conv[j][1], conv[j - 1][1], conv[j - 2][1], \
            conv[j + 1][1]
        if cf[j] >= 2:
            m = qj - 2 * qp - 11
            ok = m >= 0 and 3 ** m >= qn ** 3
            say(f"  j={j:2d} a_j={cf[j]:2d}  Cond2:  q-2q'={qj - 2 * qp}"
                f"  >= 3log3(q_{{j+1}})+11 ~ {m >= 0 and ok}")
            all_match = all_match and (ok == (j >= 6))
        else:
            m = qp - q2 - 12
            ok = m >= 0 and 3 ** m >= qn ** 3
            say(f"  j={j:2d} a_j= 1  Cond2'': q'-q''={qp - q2}"
                f"  >= 3log3(q_{{j+1}})+12 ~ {ok}")
            all_match = all_match and (ok == (j >= 6))
    return all_match


def finite_scan(js=(3, 4, 5)):
    """Direct definition-first scan of the theorem's finite base.

    Every absolute seam pair x sign pair on the standard word (4 C(q,2)
    configurations; the rotation transport of Lemma C1(B) makes the fixed
    representative exhaustive over rotations): rebuild the perturbed
    letters, compute rho raw, test D | rho. Expected: j = 3 -> exactly the
    four recorded hits, none letter-valid; j = 4, 5 -> zero hits. Returns
    True iff every level matches.
    """
    say("finite base scan (definition-first, exhaustive):")
    all_ok = True
    for j in js:
        L = Lv(j)
        total = hits = valid_hits = 0
        for s1, s2 in combinations(range(1, L.q + 1), 2):
            for d1, d2 in product((1, -1), repeat=2):
                total += 1
                w = list(L.w)
                for s, d in ((s1, d1), (s2, d2)):
                    w[(s - 1) % L.q] += d
                    w[s % L.q] -= d
                if rho(w) % L.aD == 0:
                    hits += 1
                    if min(w) >= 1:
                        valid_hits += 1
        ok = (total == 4 * L.q * (L.q - 1) // 2
              and hits == (4 if j == 3 else 0) and valid_hits == 0)
        all_ok = all_ok and ok
        say(f"  j={j} configs={total} hits={hits}"
            f" letter_valid_hits={valid_hits} ok={ok}")
    return all_ok


def census(j, sample=997, stride=1):
    L = Lv(j)
    w1, w2 = L.wronskian_checks()
    use = "D''" if L.a == 1 else "D'"
    say(f"j={j} (p,q)=({L.p},{L.q}) a_j={L.a}  |D|={L.aD.bit_length()} bits"
        f"  |D'|={abs(L.D1).bit_length()}  |D''|={abs(L.D2).bit_length()}"
        f"  collapse={use}")
    say(f"  Wronskian one-step == L372(4): {w1}   two-step == lemma: {w2}")
    ci = cond_int(L)
    say(f"  Cond-int (3^margin >= (49 q_j+1)^3): {ci}"
        f"   [margin={L.q - 2 * L.qp if L.a >= 2 else L.qp - L.q2}]")
    total = closed = wit_only_fail = 0
    by_case = {}
    open_rows, witfail_rows = [], []
    checked = fails = 0
    ana_miss = ana_bad = 0
    ana_rows = []
    idx = 0
    for r1, r2 in combinations(range(L.q), 2):
        for d1, d2 in product((1, -1), repeat=2):
            idx += 1
            if stride > 1 and idx % stride:
                continue
            total += 1
            # map raw seams {0..q-1} to ordered seams {1..q}: raw 0 -> q
            if r1 == 0:
                s1, dd1, s2, dd2 = r2, d2, L.q, d1
            else:
                s1, dd1, s2, dd2 = r1, d1, r2, d2
            mono, (V1, V2, B1, B2) = collapse_C(L, s1, dd1, s2, dd2)
            rows = certify(L, mono, V1, V2)
            good = [r for r in rows if r[2][1]]
            if ci:
                pred = analytic_case(L, s1, s2, V1, V2)
                if pred is None:
                    ana_miss += 1
                    if len(ana_rows) < 6:
                        ana_rows.append(("miss", s1, s2, dd1, dd2, V1, V2))
                elif pred not in [r[0] for r in good]:
                    ana_bad += 1
                    if len(ana_rows) < 6:
                        ana_rows.append(("bad", pred, s1, s2, dd1, dd2))
            if rows and not good:
                wit_only_fail += 1
                if len(witfail_rows) < 6:
                    witfail_rows.append((s1, s2, dd1, dd2, V1, V2,
                                         [r[0] for r in rows]))
            if good:
                closed += 1
                case, Cp, wit = good[0]
                by_case[case] = by_case.get(case, 0) + 1
                if idx % sample == 0:
                    checked += 1
                    nz, equiv = direct_ok(L, r1, d1, r2, d2, mono)
                    if not (nz and equiv and 0 < abs(Cp) < L.aD):
                        fails += 1
            else:
                if len(open_rows) < 8:
                    open_rows.append((s1, s2, dd1, dd2, V1, V2, B1, B2))
    pct = 100.0 * closed / total
    note = f" (stride={stride} SAMPLE, not exhaustive)" if stride > 1 else ""
    say(f"  CLOSED-BY-PREDICATE {closed}/{total} = {pct:.6f}%{note}"
        f"   by case: {by_case}")
    say(f"  predicate-fired-but-witness-failed: {wit_only_fail}"
        + (f"   rows: {witfail_rows}" if witfail_rows else ""))
    say(f"  soundness sample: {checked} configs (direct rho nonzero,"
        f" D|C<->D|rho, 0<|C'|<|D|), failures={fails}")
    if ci:
        say(f"  ANALYTIC cover tree: uncovered={ana_miss}"
            f"  predicted-case-not-fired={ana_bad}"
            + (f"   rows: {ana_rows}" if ana_rows else ""))
    if open_rows:
        say(f"  OPEN first rows (s1,s2,d1,d2,V1,V2,B1,B2): {open_rows}")
    return closed == total and fails == 0 and (not ci or
                                               (ana_miss == 0 and
                                                ana_bad == 0))


if __name__ == "__main__":
    args = sys.argv[1:]
    sample, stride = 997, 1
    while args and args[0] in ("--sample", "--stride", "--conds"):
        if args[0] == "--conds":
            cond_check()
            args = args[1:]
            continue
        if args[0] == "--sample":
            sample = int(args[1])
        else:
            stride = int(args[1])
        args = args[2:]
    say("uniform area-2 case-tree check")
    say(f"CF of log2 3 (extracted exactly): {CF}")
    say(f"convergents: {CONV}")
    ok = True
    for j in [int(x) for x in args]:
        ok = census(j, sample=sample, stride=stride) and ok
    say("ALL-CLOSED: " + str(ok))
    sys.exit(0 if ok else 1)

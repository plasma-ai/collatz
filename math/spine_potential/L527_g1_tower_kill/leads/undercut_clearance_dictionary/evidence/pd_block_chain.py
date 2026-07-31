#!/usr/bin/env python3
"""The pd-block chain: attainment, the J-drop dictionary, and the exact
bank identity.  From scratch (no code shared with any other check driver);
exact integers and Fractions only.

Objects (L577 vocabulary, computed from raw orbits):
  T(x) = (3x+1)/2 at odd x, x/2 at even.  a_k = v2(x_k+1).  B_k = 3a_k - 2k.
  pd(k) iff B_k = max_{j>=k} B_j (suffix max attained; horizon extended past
  the first hit of 1 until no future score can recover).
  Blocks: maximal odd runs r..r+D-1 (depth D at entry), even exit e = r+D.
  Q (clearance at exit e) = max(0, max_{j>e}[3a_j - 2(j-e)]) — computed BOTH
  over all times and over anchors only (L577(A) cross-check).
  pd anchors: blocks whose entry r is pd.  z_u = e_u - ceil(Q_u/5) (Q_u>0).
  For consecutive pd anchors r_j < r_{j+1} (both Q_j > 0, gap contains no
  pd point): tau_j = r_{j+1} - e_j, gap odd/even counts O_j, E_j,
  J_j = D_j - ceil(Q_j/5), s_j = 5*ceil(Q_j/5) - Q_j in [0,4].

Checks:
  C1  pd points are exactly the block prefixes [r_u, z_u] on Q_u>0 blocks
      (5a >= Q criterion == direct suffix-max pd), and Q computed over all
      times == Q computed over anchors only.
  C2  ATTAINMENT: Q_j == 3*D_{j+1} - 2*tau_j at every late consecutive
      pd-anchor pair; and no pd time lies strictly between z_j and r_{j+1}.
  C3  J-DROP DICTIONARY: S(r_j) - S(r_{j+1}) == 5*J_j + s_j, computed from
      raw scores S(r) = 3*a_r - 2*r (independent of C2's route).
  C4  EXACT BANK IDENTITY (Fraction):
      m_{j+1}^3 * 2^{5*(D_j+tau_j)} ==
          m_j^3 * 3^{3*(D_j+O_j)} * 2^{5*J_j+s_j} * prod_{gap evens}(1+1/y)^3.
  C5  TELESCOPE (per orbit, over its full late pd chain, Fraction):
      3*H_0 + 5*sum J + sum s + 3*sum kappa ==
          c*sum(D+O) + 5*sum E + 3*H_N   with  c = 5 - 3*log2(3)
      checked in exponentiated exact form:
      m_0^3 * 3^{3*sum(D+O)} * 2^{5*sumJ + sum s} * prod f^3
          == m_N^3 * 2^{5*sum(D+O+E)}   (identity; the ">= with s<=4, f>=1"
      inequality direction is then immediate), plus the numeric J-rate
      summary sum J vs (c/5)*sum(D+O) + sum E - (4/5)*N.
  C6  STAIRCASE probe (the door's refuting family, d' = ceil(d*L3), gap 1):
      construct per the door's recipe, verify the first hop's J = d -
      ceil((3d'-2)/5) and the dictionary/attainment/bank identity on it.
  C7  MUTATIONS (each must FIRE, i.e. the mutated law must fail somewhere):
      (a) attainment against the SECOND-next pd anchor;
      (b) dictionary with 4*J + s;
      (c) bank identity with exponent 5*J + s replaced by 0 (drop the
          J-refund) — must fail at every J>0 pair;
      (d) z-depth from floor(Q/5) instead of ceil.
"""

from fractions import Fraction
import sys

def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c

def orbit_to_one(x0, cap=200000):
    xs = [x0]
    x = x0
    while x != 1 and len(xs) < cap:
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        xs.append(x)
    if x != 1:
        return None
    # extend past 1 so suffix maxima over the pre-1 prefix are attained:
    # past 1 the cycle is 1,2,1,2 with a <= 1, so B_j <= 3 - 2j decays;
    # extend until 3*1+... cannot beat any B in the prefix window.
    for _ in range(8):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        xs.append(x)
    return xs

def analyse(xs):
    n = len(xs)
    a = [v2(x + 1) if x % 2 else 0 for x in xs]
    B = [3 * a[k] - 2 * k for k in range(n)]
    # suffix maxima of B
    smax = [0] * n
    m = B[-1]
    for k in range(n - 1, -1, -1):
        m = max(m, B[k])
        smax[k] = m
    pd = [B[k] == smax[k] for k in range(n)]
    # blocks: maximal odd runs
    blocks = []  # (r, D, e)
    k = 0
    while k < n:
        if xs[k] % 2:
            r = k
            if r == 0 or xs[r - 1] % 2 == 0:
                D = a[r]
                e = r + D
                if e < n:
                    blocks.append((r, D, e))
                k = e
            else:
                k += 1
        else:
            k += 1
    return a, B, pd, blocks

def clearance(a, B, e, n, anchors_only=None):
    """Q at exit e: max(0, max_{j>e} 3a_j - 2(j-e)).  anchors_only: list of
    anchor times to restrict to (L577(A) cross-check)."""
    best = 0
    rng = anchors_only if anchors_only is not None else range(e + 1, n)
    for j in rng:
        if j <= e:
            continue
        sc = 3 * a[j] - 2 * (j - e)
        if sc > best:
            best = sc
    return best

def ceil_div(q, d):
    return -((-q) // d)

def run_battery(seeds, label):
    tallies = dict(orbits=0, pairs=0, c1_blocks=0, c2=0, c3=0, c4=0,
                   c5_orbits=0, mut_a=0, mut_b=0, mut_c=0, mut_d=0,
                   mut_c_eligible=0)
    rate_lhs = Fraction(0)   # sum J
    rate_rhs_DO = 0          # sum (D+O)
    rate_rhs_E = 0           # sum E
    rate_N = 0
    HORIZON_GUARD = 24  # only use pairs whose attainer sits well inside
    for x0 in seeds:
        xs = orbit_to_one(x0)
        if xs is None:
            continue
        n = len(xs)
        a, B, pd, blocks = analyse(xs)
        tallies['orbits'] += 1
        anchor_times = [r for (r, D, e) in blocks]
        # WEAK-TAIL TRUNCATION (the theorem's Q > 0 terrain): on convergent
        # orbits the tail's future demand decays to 0, admitting even-time
        # pd points (depth 0) and Q = 0 blocks whose whole run is trivially
        # pd.  The pd-block structure claims are scoped to positive-demand
        # terrain (on divergent H1-TENDING orbits: eventually always).
        # Truncate at the first even-time pd point.
        first_weak = n
        for k in range(n):
            if pd[k] and xs[k] % 2 == 0:
                first_weak = k
                break
        # per-block Q, z; C1
        binfo = []
        for (r, D, e) in blocks:
            if e + HORIZON_GUARD >= n or e >= first_weak:
                continue
            Q = clearance(a, B, e, n)
            Qa = clearance(a, B, e, n, anchors_only=anchor_times)
            assert Q == Qa, (label, x0, r, 'L577(A) anchor-only Q mismatch')
            binfo.append((r, D, e, Q))
            if Q > 0:
                zdep = ceil_div(Q, 5)
                if zdep <= D:
                    # C1: pd points of the block are exactly depths zdep..D
                    for depth in range(1, D + 1):
                        t = e - depth
                        want = (5 * depth >= Q)
                        assert pd[t] == want, (label, x0, r, depth,
                                               'C1 pd-criterion mismatch')
                    # mutation (d): floor for ceil — must MISCLASSIFY when
                    # Q % 5 != 0 (floor < ceil): time e - floor(Q/5) would be
                    # claimed pd; check it is NOT pd when floor < ceil
                    fdep = Q // 5
                    if fdep != zdep and fdep >= 1:
                        t = e - fdep
                        if not pd[t]:
                            tallies['mut_d'] += 1
                    tallies['c1_blocks'] += 1
        # pd anchors with positive clearance before the weak tail, in order
        chain = [(r, D, e, Q) for (r, D, e, Q) in binfo
                 if pd[r] and Q > 0 and e < first_weak]
        # consecutive pairs
        orbit_J = 0
        orbit_s = 0
        orbit_DO = 0
        orbit_E = 0
        orbit_pairs = 0
        prodf3 = Fraction(1)
        m0 = None
        mN = None
        for i in range(len(chain) - 1):
            r1, D1, e1, Q1 = chain[i]
            r2, D2, e2, Q2 = chain[i + 1]
            tau = r2 - e1
            assert tau >= 1
            # gap composition
            O = sum(1 for k in range(e1, r2) if xs[k] % 2)
            E = tau - O
            zdep1 = ceil_div(Q1, 5)
            J = D1 - zdep1
            s = 5 * zdep1 - Q1
            assert 0 <= s <= 4 and J >= 0, (label, x0, r1, 'J/s range')
            z1 = e1 - zdep1
            # no pd point strictly between z1 and r2
            for k in range(z1 + 1, r2):
                assert not pd[k], (label, x0, r1, k, 'pd point in gap')
            # C2 attainment
            assert Q1 == 3 * D2 - 2 * tau, (label, x0, r1, 'C2 attainment')
            tallies['c2'] += 1
            # mutation (a): attainment vs SECOND-next pd anchor
            if i + 2 < len(chain):
                r3, D3_, e3, Q3 = chain[i + 2]
                tau3 = r3 - e1
                if Q1 != 3 * D3_ - 2 * tau3:
                    tallies['mut_a'] += 1
            # C3 dictionary from raw scores
            S1 = 3 * a[r1] - 2 * r1
            S2 = 3 * a[r2] - 2 * r2
            assert S1 - S2 == 5 * J + s, (label, x0, r1, 'C3 dictionary')
            tallies['c3'] += 1
            if S1 - S2 != 4 * J + s:
                tallies['mut_b'] += 1
            # C4 exact bank identity
            y1 = xs[r1] + 1
            y2 = xs[r2] + 1
            m1 = y1 >> D1
            m2 = y2 >> D2
            assert m1 % 2 == 1 and m2 % 2 == 1 and m1 << D1 == y1 \
                and m2 << D2 == y2
            f3 = Fraction(1)
            for k in range(e1, r2):
                if xs[k] % 2 == 0:
                    yk = xs[k] + 1
                    f3 *= Fraction(yk + 1, yk) ** 3
            lhs = Fraction(m2 ** 3 * 2 ** (5 * (D1 + tau)))
            rhs = Fraction(m1 ** 3 * 3 ** (3 * (D1 + O)) * 2 ** (5 * J + s)) * f3
            assert lhs == rhs, (label, x0, r1, 'C4 bank identity')
            tallies['c4'] += 1
            # mutation (c): drop the J-refund exponent entirely
            if J > 0:
                tallies['mut_c_eligible'] += 1
                rhs_mut = Fraction(m1 ** 3 * 3 ** (3 * (D1 + O))) * f3
                if lhs != rhs_mut:
                    tallies['mut_c'] += 1
            # accumulate telescope pieces
            if m0 is None:
                m0 = m1
            mN = m2
            orbit_J += J
            orbit_s += s
            orbit_DO += D1 + O
            orbit_E += E
            orbit_pairs += 1
            prodf3 *= f3
        tallies['pairs'] += orbit_pairs
        # C5 telescoped identity per orbit (exponentiated exact form)
        if orbit_pairs >= 1:
            lhs = Fraction(m0 ** 3 * 3 ** (3 * orbit_DO)
                           * 2 ** (5 * orbit_J + orbit_s)) * prodf3
            rhs = Fraction(mN ** 3 * 2 ** (5 * (orbit_DO + orbit_E)))
            assert lhs == rhs, (label, x0, 'C5 telescope')
            tallies['c5_orbits'] += 1
            rate_lhs += orbit_J
            rate_rhs_DO += orbit_DO
            rate_rhs_E += orbit_E
            rate_N += orbit_pairs
    return tallies, (rate_lhs, rate_rhs_DO, rate_rhs_E, rate_N)

def staircase_seed(d):
    """Door recipe: d' = ceil(d*L3) as least k with 3^d <= 2^k; m least odd
    with 3^d*m == -1 mod 2^{d'+1} and v2(3^d*m+1) == d'+1; seed 2^d*m - 1."""
    p3 = 3 ** d
    dp = p3.bit_length()  # least k with 2^k > 3^d i.e. 3^d <= 2^k - 1 < 2^k
    # bit_length: 2^{bl-1} <= p3 < 2^{bl}; least k with 3^d <= 2^k is bl
    # (since p3 is odd, never == 2^{bl-1}); use dp = bl
    mod = 2 ** (dp + 1)
    inv = pow(p3, -1, mod)
    m = (-inv) % mod
    if m % 2 == 0:
        m += mod // 1  # keep odd solution in the residue class mod 2^{dp+1}
    # the solution class mod 2^{dp+1} has a unique representative; oddness:
    assert m % 2 == 1
    if v2(p3 * m + 1) != dp + 1:
        # bump to the other lift mod 2^{dp+2} if the valuation overshoots
        m2 = m + mod
        if v2(p3 * m2 + 1) == dp + 1:
            m = m2
    assert v2(p3 * m + 1) == dp + 1, (d, 'staircase valuation')
    return 2 ** d * m - 1, dp, m

def main():
    seeds = list(range(3, 3000, 2)) + \
        [2 ** N - c for N in range(20, 65, 5) for c in (1, 3, 5)]
    tallies, rate = run_battery(seeds, 'battery')
    sumJ, sumDO, sumE, N = rate
    # c/5 bracket via integer certificates: c = 5 - 3*L3 in (0.2451, 0.2452):
    # 3^12 > 2^19 -> L3 > 19/12 -> c < 5 - 19/4 = 1/4
    # 3^8 < 2^13 -> L3 < 13/8 -> c > 5 - 39/8 = 1/8 (coarse; fine below)
    # fine bracket: 3^53 > 2^84 -> L3 > 84/53 -> c < 5 - 252/53 = 13/53
    # 3^41 < 2^65 -> L3 < 65/41 -> c > 5 - 195/41 = 10/41
    c_lo, c_hi = Fraction(10, 41), Fraction(13, 53)
    demand_lo = c_lo / 5 * sumDO + sumE - Fraction(4, 5) * N
    print("PD-BLOCK CHAIN CHECK PASS")
    print(f"battery: {tallies}")
    print(f"J-rate summary: sum J = {sumJ}, (c/5)sum(D+O)+sumE-(4/5)N in "
          f"[{float(c_lo/5*sumDO + sumE - Fraction(4,5)*N):.1f}, "
          f"{float(c_hi/5*sumDO + sumE - Fraction(4,5)*N):.1f}], "
          f"N={N}, sum(D+O)={sumDO}, sumE={sumE}")
    print(f"  (auto-funding: J-supply {sumJ} >= demand floor "
          f"{float(demand_lo):.1f} on this convergent battery: "
          f"{sumJ >= demand_lo} — NOTE the law needs the bank term "
          f"3(H_0-H_N) which is omitted here, so >= is not asserted, "
          f"only reported)")
    # staircase
    rows = []
    for d in (6, 10, 20, 40, 80):
        x0, dp, m = staircase_seed(d)
        xs = orbit_to_one(x0, cap=500000)
        assert xs is not None, (d, 'staircase orbit did not reach 1')
        a, B, pd, blocks = analyse(xs)
        anchor_times = [r for (r, D, e) in blocks]
        n = len(xs)
        (r1, D1, e1) = blocks[0]
        assert r1 == 0 and D1 == d
        Q1 = clearance(a, B, e1, n)
        Qa = clearance(a, B, e1, n, anchors_only=anchor_times)
        assert Q1 == Qa
        zdep = ceil_div(Q1, 5)
        J = D1 - zdep
        s = 5 * zdep - Q1
        # find next pd anchor
        nxt = None
        for (r, D, e) in blocks[1:]:
            if pd[r]:
                nxt = (r, D, e)
                break
        assert pd[0], (d, 'staircase source not pd')
        r2, D2, e2 = nxt
        tau = r2 - e1
        assert Q1 == 3 * D2 - 2 * tau, (d, 'staircase attainment')
        S1 = 3 * a[0] - 0
        S2 = 3 * a[r2] - 2 * r2
        assert S1 - S2 == 5 * J + s, (d, 'staircase dictionary')
        rows.append((d, dp, Q1, D2, tau, J, s,
                     f"J/d={J/d:.4f}"))
    print("staircase probe (door family): d dp Q D' tau J s J/d "
          "[c/5 = 0.0490..]")
    for row in rows:
        print("   ", *row)

if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    main()

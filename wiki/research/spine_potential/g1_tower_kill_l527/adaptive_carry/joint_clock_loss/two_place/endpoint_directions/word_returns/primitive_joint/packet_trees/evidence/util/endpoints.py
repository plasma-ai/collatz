"""Two-endpoint source recovery, toll cancellation and fixed-window controls."""
import itertools
import math
from fractions import Fraction as F
from functools import reduce
from common import ex, leaves, node, records, require
def normalized(v):
    g = reduce(math.gcd, map(abs, v))
    if not g:
        return None
    v = tuple(x // g for x in v)
    if next(x for x in v if x) < 0:
        v = tuple(-x for x in v)
    return v

def window_hyperplanes(E):
    # Three coordinates = source and two complete tolls, a point in P^2.
    pts = []
    excess = []
    for i in range(len(E) - 1):
        e, f = E[i:i + 2]
        u = [3 ** (e["D"] + f["D"]) * e["m"],
             3 ** f["D"] * e["C"], (1 << e["K"]) * f["C"]]
        p = normalized(u)
        pts.append(p)
        g = reduce(math.gcd, u)
        h = max(p)
        # Theorem 2, T=S: exponent available BEFORE its eps*h and constant.
        lhs = math.prod(ex.out(t) for t in p) * ex.out(sum(p))
        excess.append(ex.lg(h) - ex.lg(lhs))
        require(ex.v(p[0], 3) - ex.v(p[1], 3) == e["D"], "first v3 gap")
        require(ex.v(p[1], 3) - ex.v(p[2], 3) == f["D"], "second v3 gap")
    unique = sorted(set(pts))
    small = {}
    for p, q in itertools.combinations(unique, 2):
        c = normalized((p[1] * q[2] - p[2] * q[1],
                        p[2] * q[0] - p[0] * q[2],
                        p[0] * q[1] - p[1] * q[0]))
        require(c is not None, "distinct projective points")
        if max(map(abs, c)) <= 1 << 20:
            if c not in small:
                on = [i for i, z in enumerate(unique) if sum(a * b for a, b in zip(c, z)) == 0]
                small[c] = on
    hits = [dict(coeff=list(c), distinct_points=len(on)) for c, on in small.items() if len(on) >= 4]
    return dict(windows=len(pts), distinct_points=len(unique),
                small_hyperplanes_through_two=len(small),
                four_point_hits=hits, max_pre_epsilon_excess=max(excess, default=None),
                positive_excess=sum(x > 1e-10 for x in excess))

def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))

def four_coordinate_hyperplanes(E):
    # Also run the n=3 convention in which three edges give a point in P^3.
    points, candidates = [], []
    for i in range(len(E) - 2):
        w = E[i:i + 3]
        ms, ns, ss = ex.hist(w)
        p = normalized([3 ** ss[-1] * ms[0]] + [
            (1 << ns[z]) * 3 ** (ss[-1] - ss[z + 1]) * w[z]["C"] for z in range(3)])
        points.append(p)
        # A nonzero coefficient of absolute value <=2^20 has v3 at most 12.
        # All ternary gaps >=13 preclude any such relation, without searching.
        if min(e["D"] for e in w) <= 12:
            candidates.append(p)
    unique = sorted(set(candidates))
    found, rank_two = {}, 0
    for rows in itertools.combinations(unique, 3):
        c = []
        for j in range(4):
            minor = [[r[k] for k in range(4) if k != j] for r in rows]
            c.append((-1) ** j * det3(*minor))
        c = normalized(c)
        if c is None:
            rank_two += 1
            continue
        if max(map(abs, c)) <= 1 << 20 and c not in found:
            on = [i for i, p in enumerate(unique) if sum(a * b for a, b in zip(c, p)) == 0]
            found[c] = on
    # A line containing four of these points has rank-two triples. This test
    # reports such triples explicitly instead of silently assuming full rank.
    hits = [dict(coeff=list(c), distinct_points=len(on)) for c, on in found.items() if len(on) >= 4]
    return dict(windows=len(points), valuation_eligible_distinct_points=len(unique),
                rank_two_triples=rank_two, small_planes_through_three=len(found), four_point_hits=hits)

def source_lattice_test():
    # Actual two complete unit gaps of depth two, from x=507.
    M, mj, mk, Nj, Sj, L, T = 127, 143, 161, 3, 2, 3, 2
    x = 4 * M - 1
    for b in [1, 1, 0, 1, 1, 0]:
        require(x % 2 == b, "actual witness parity")
        x = (3 * x + 1) // 2 if b else x // 2
    require(x == 4 * mk - 1, "actual witness endpoint")
    B0j = (mj << Nj) - 3 ** Sj * M
    Bjk = (mk << L) - 3 ** T * mj
    rj, bj, rk, bk = 1, 2, 1, 4
    Qj, Qk = (bj << Nj) - 3 ** Sj * rj, (bk << (Nj + L)) - 3 ** (Sj + T) * rk
    g = math.gcd(Qj, Qk)
    Lambda = (bk * rj << L) - 3 ** T * bj * rk
    Dj, Dk = rj * mj - bj * M, rk * mk - bk * M
    require(g == 7 and B0j == Bjk == 1, "lattice test parameters")
    rM, rmj, rmk = F(M) + F(1 << (Nj + L), g) * 6, F(mj) + F(3 ** Sj * (1 << L), g) * 6, F(mk) + F(3 ** (Sj + T), g) * 6
    d1, d2 = F(Dj) - F((1 << L) * Qj, g) * 6, F(Dk) - F(Qk, g) * 6
    require(d1.denominator == d2.denominator == 1, "integral defects")
    require(rM.denominator == 7, "nonintegral source")
    require(2 ** Nj * rmj == 3 ** Sj * rM + B0j and 2 ** L * rmk == 3 ** T * rmj + Bjk, "rational bank identities")
    for q in (rM, rmj, rmk):
        require(q > 0 and math.gcd(q.numerator * q.denominator, 6) == 1, "positive six-adic units")
    terms = [B0j * Lambda, -Qj * rk * Bjk, -Qk * int(d1), (1 << L) * Qj * int(d2)]
    require(sum(terms) == 0, "eliminated identity")
    for mask in range(1, (1 << 4) - 1):
        require(sum(t for i, t in enumerate(terms) if mask >> i & 1) != 0, "nondegenerate eliminated relation")
    # Exactly g residue classes on the integer-defect line; only t=0 mod g
    # recovers an ordinary source. Fixing t=6u preserves all mod-six units.
    for t in range(-21, 22):
        src = F(M) + F(1 << (Nj + L), g) * t
        require((src.denominator == 1) == (t % g == 0), "index g source lattice")
    return dict(actual_source=M, actual_banks=[M, mj, mk], Q=[Qj, Qk], common_residual_gcd=g,
                rational_source=str(rM), rational_banks=list(map(str, (rM, rmj, rmk))),
                integral_defects=[str(d1), str(d2)], four_terms=terms)

def toll_removal_test(E):
    # Source one; deliberately expensive endpoint shifts show that a prime-to-6
    # toll need not survive in the primitive TE relation. This does not give
    # cheap centers and does not claim to defeat a paid height inequality.
    ms, ns, ss = ex.hist(E)
    require(ms[0] == 1, "one source control")
    j, k = 2, min(8, len(E))
    L, T = ns[k] - ns[j], ss[k] - ss[j]
    Bj = (ms[j] << ns[j]) - 3 ** ss[j]
    Bk = (ms[k] << ns[k]) - 3 ** ss[k]
    B = (ms[k] << L) - 3 ** T * ms[j]
    # b_j, b_k prime to 3, with each ray denominator 1.
    t = next(t for t in range(1, 7) if (ms[j] + t * B) % 3 and (ms[k] + t * B) % 3
             and 1 + t * (2 ** L - 3 ** T) != 0)
    bj, bk = ms[j] + t * B, ms[k] + t * B
    qj, qk = (bj << ns[j]) - 3 ** ss[j], (bk << ns[k]) - 3 ** ss[k]
    lam = (bk << L) - 3 ** T * bj
    delta = -t * B
    terms = [Bj * lam, -qj * B, -qk * delta, (1 << L) * qj * delta]
    require(sum(terms) == 0, "toll cancellation identity")
    require(all(x % B == 0 for x in terms), "entire intervening toll divides TE terms")
    nondegenerate = all(sum(x for i, x in enumerate(terms) if mask >> i & 1) != 0
                        for mask in range(1, 15))
    require(nondegenerate, "toll-removal nondegeneracy")
    g = reduce(math.gcd, map(abs, terms))
    return dict(endpoints=[j, k], toll_bits=ex.lg(B), full_gcd_bits=ex.lg(g),
                toll=str(B), common_gcd=str(g), source_centers=[0, 0],
                endpoint_centers=[str(t * B), str(t * B)],
                height_cost_bits=ex.lg(t * B), nondegenerate=nondegenerate)

def native_controls():
    require(3 ** 60 < 2 ** 99 < 5 ** 60, "positive-three closing sign")
    # Shortcut negative cycle 5 -> 7 -> 10 -> 5, in y=x-1 coordinates.
    x = 5
    for expected in (7, 10, 5):
        x = (3 * x - 1) // 2 if x % 2 else x // 2
        require(x == expected, "native negative cycle")
    minus = [81, -9, -8]
    require(sum(minus) == 64, "signed two-reset identity")
    for mask in range(1, 8):
        require(sum(x for i, x in enumerate(minus) if mask >> i & 1) != 0, "signed nonzero subsums")
    # Shortcut five cycle in y=3x+1 coordinates, reset 32=25+7.
    x = 1
    for expected in (3, 8, 4, 2, 1):
        x = (5 * x + 1) // 2 if x % 2 else x // 2
        require(x == expected, "native five cycle")
    five = [625, 175, 224]
    require(sum(five) == 1024, "five two-reset identity")
    # Actual 1-cycle: all per-edge Q=1, but its charged-node count is N/2.
    # The constant cannot be dropped along repetitions of a fixed cycle.
    plus = [81, 27, 36, 48, 64]
    total, kappa, count = plus[0], 0, 0
    for b in plus[1:]:
        z = node(total, b)
        require(z["q"] == 1 and z["kappa"] == 2, "unit-cycle local price")
        kappa += z["kappa"]
        count += 1
        total += b
    require(total == 256 and kappa == 8 and count == 4, "cycle constant remains linear")
    return dict(negative_terms=minus, negative_total=64, five_terms=five, five_total=1024,
                plus_cycle_terms=plus, plus_cycle_N=8, plus_cycle_active_nodes=count,
                exact_closing_sign=True)

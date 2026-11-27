"""Exact source-first carry selection, native controls, and nonreturn witnesses."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
import json
from arithmetic import (need, carry, disc, orbit, decode, solve, clock_sum, block, cls, write_json)


def full_rank_first_test(w, v, rmax=3):
    xs, ys = orbit(w), orbit(v)
    n = len(w)
    tried = 0
    for r in range(2, rmax + 1):
        for cuts in combinations(range(1, n), r - 1):
            bounds = (0,) + cuts + (n,)
            B = [sum(v[:i]) for i in bounds]
            for phases in combinations(range(n), 2*r):
                tried += 1
                rows, rhs = [[1]*len(phases)], [1]
                for i in range(1, r):
                    rows.append([2**clock_sum(w, p, bounds[i]) for p in phases])
                    rhs.append(2**B[i])
                for i in range(r):
                    rows.append([2**clock_sum(w, p, bounds[i]) * carry(block(w, p, bounds[i], bounds[i+1])) for p in phases])
                    rhs.append(2**B[i] * carry(v[bounds[i]:bounds[i+1]]))
                alpha = solve(rows, rhs)
                if alpha is None or min(alpha) <= 0:
                    continue
                need(sum(alpha) == 1, "positive weights sum")
                need(sum(a*xs[p] for a, p in zip(alpha, phases)) == ys[0], "full-rank anchor")
                Q = lcm(*(a.denominator for a in alpha))
                need((cls(w)*Q) % cls(v) == 0, "class divisibility")
                return dict(w=w, v=v, bounds=bounds, phases=phases, alpha=alpha,
                            Q=Q, gcd_Q_D=gcd(Q, disc(v)), source_class=cls(w),
                            target_class=cls(v), source_max=max(xs), target_max=max(ys),
                            complete_peak=(max(ys) < max(xs)), tested=tried)
    return dict(w=w, v=v, found=False, tested=tried)


def reset_table():
    w = tuple(map(int, "1111312123"))
    v = tuple(map(int, "1131113212"))
    xs, ys = orbit(w, k=499), orbit(v, k=499)
    rows = [((0, 2), (112, 125), 237), ((0, 3), (560, 941), 1501),
            ((4, 9), (284, 315), 599), ((0, 1), (8, 71), 79),
            ((0, 2), (24, 371), 395), ((0, 3), (72, 1429), 1501),
            ((4, 9), (1117, 81), 1198), ((0, 2, 9), (1312, 1058, 1185), 3555),
            ((0, 1), (103, 845), 948), ((0, 2, 9), (502, 1868, 1185), 3555)]
    for i, (phases, nums, den) in enumerate(rows):
        al = [F(a, den) for a in nums]
        need(sum(al) == 1 and min(al) > 0, "reset positivity")
        need(sum(a*xs[p] for a, p in zip(al, phases)) == ys[i], "reset value")
        need(sum(a*2**w[p] for a, p in zip(al, phases)) == 2**v[i], "reset moment")
        need(gcd(den, disc(v)) == 1, "reset denominator payment")
        beta = [a*F(2**w[p], 2**v[i]) for a, p in zip(al, phases)]
        need(sum(a*xs[(p+1) % len(w)] for a, p in zip(beta, phases)) == ys[(i+1) % len(v)], "reset endpoint")
    return dict(w=w, v=v, rows=rows, source_max=max(xs), target_max=max(ys))


def bounded_rational_packets(n=80):
    """An infinite trapped positive reset path need not return.

    The formulas cover the whole interval [10000,20000); the finite run is
    a regression of their exact identities, not a proof by simulation.
    """
    w = tuple(map(int, "1111312123"))
    xs = orbit(w, k=499)
    z = F(20001, 2)
    records = []
    total = 0
    for i in range(n):
        if 3*z + 499 < 40000:
            b = 1
            phases = (0, 3)
            al = [(xs[3]-z)/(xs[3]-xs[0]), (z-xs[0])/(xs[3]-xs[0])]
        else:
            b = 2
            t = (3*z - 32897) / 36024
            phases = (0, 3, 9)
            al = [F(2, 3)*(1-t), F(2, 3)*t, F(1, 3)]
        need(10000 <= z < 20000, "trap interval")
        need(min(al) > 0 and sum(al) == 1, "trap positive weights")
        need(sum(a*xs[p] for a, p in zip(al, phases)) == z, "trap scalar identity")
        need(sum(a*2**w[p] for a, p in zip(al, phases)) == 2**b, "trap moment")
        need(all(gcd(a.denominator, disc(w)) == 1 for a in al), "trap denominators prime to source conductor")
        next_z = (3*z + 499)/2**b
        beta = [a*F(2**w[p], 2**b) for a, p in zip(al, phases)]
        need(sum(a*xs[(p+1) % len(w)] for a, p in zip(beta, phases)) == next_z, "trap endpoint")
        total += b
        need(next_z.denominator == 2**(1+total), "strict dyadic denominator growth")
        if i < 6:
            records.append(dict(z=z, b=b, phases=phases, alpha=al, next=next_z))
        z = next_z
    integer = 10007
    a = 0
    top = 3*integer + 499
    while top % 2 == 0:
        top //= 2
        a += 1
    need(a == 3 and top == 3815, "integer trap escape")
    def successor(x):
        t = 3*x+499
        while t % 2 == 0:
            t //= 2
        return t
    # First repair: keep exact integer valuations and ask for any invariant
    # section of this explicit interval, with no denominator dictionary.
    vertices = set(range(10001, 20000, 2))
    done, cycles = set(), []
    for start in sorted(vertices):
        z0, seq, pos = start, [], {}
        while z0 in vertices and z0 not in done and z0 not in pos:
            pos[z0] = len(seq)
            seq.append(z0)
            z0 = successor(z0)
        if z0 in pos:
            cycles.append(seq[pos[z0]:])
        done.update(seq)
    need(not cycles and done == vertices, "no integer invariant section in this trap")
    # Second repair: allow coarse excursions below the source hull while
    # keeping the full source maximum. This seed reaches a cycle, but that
    # entire cycle lies below the source hull and supplies no hull return.
    z0, seq, pos = integer, [], {}
    while 0 < z0 < max(xs) and z0 not in pos:
        pos[z0] = len(seq)
        seq.append(z0)
        z0 = successor(z0)
    need(z0 in pos, "coarse repair outcome")
    cycle = seq[pos[z0]:]
    need(max(cycle) == 3875 and max(cycle) < min(xs), "coarse repair lacks periodic hull boundary")
    return dict(interval=(10000, 20000), start=F(20001, 2), checked_steps=n,
                final_denominator_exponent=1+total, first_steps=records,
                exact_integer_escape=dict(start=integer, exponent=a, successor=top),
                integral_section=dict(vertices=len(vertices), cycles=cycles),
                coarse_repair=dict(seed=integer, preperiod=pos[z0], cycle=cycle, maximum=max(cycle)))


def rcd_degenerate():
    # Source prefix 11, weights (13,5,2)/20: all p=5 residues pay p.
    P = [(F(1), F(0)), (F(3, 2), F(1, 2)), (F(9, 4), F(5, 4))]
    al = [F(13, 20), F(5, 20), F(2, 20)]
    H = [sum(a*row[j] for a, row in zip(al, P)) for j in (0, 1)]
    need(H == [F(5, 4), F(1, 4)], "residue pin degeneracy")
    w = tuple(map(int, "11132121123211221"))
    need(disc(w) % 5 == 0 and cls(w) % 5 != 0, "actual p-integral source at a conductor prime")
    xs = orbit(w)
    y = sum(a*x for a, x in zip(al, xs))
    need(y.denominator % 5 != 0, "degenerate congruence is paid")
    need(sum(a*2**w[i] for i, a in enumerate(al)) == 2, "literal one-step moment")
    return dict(w=w, D=disc(w), source_class=cls(w), weights=al, H=H, p=5,
                observation="p cancels for every 5-integral input; no residue is pinned")


def carry_fiber():
    """Choose two moment boundaries, keep the first carry, decode the second."""
    w = tuple(map(int, "1111312123"))
    phases = (0, 1, 2, 7)
    direction = (F(4), F(3, 2), F(-17, 2), F(3))
    base = (0, 0, 1, 0)
    c1 = [carry(block(w, p, 0, 4)) for p in phases]
    c2 = [F(2**clock_sum(w, p, 4), 64)*carry(block(w, p, 4, 10)) for p in phases]
    need(sum(direction) == 0, "fiber weight sum")
    need(sum(a*2**clock_sum(w, p, 4) for a, p in zip(direction, phases)) == 0, "fiber moment")
    need(sum(a*b for a, b in zip(base, c1)) == 89, "fiber first carry base")
    need(sum(a*b for a, b in zip(direction, c1)) == 0, "fiber first carry fixed")
    need(sum(a*b for a, b in zip(base, c2)) == 2351, "fiber second carry base")
    need(sum(a*b for a, b in zip(direction, c2)) == -9555, "fiber second carry slope")
    # This is the first source-first candidate: a literal second block of
    # clock (6,10) is tested in increasing carry order in the feasible interval.
    found = []
    for C in range(1227, 2351):
        t = decode(C, 6, 10)
        if t is None:
            continue
        s = F(2351-C, 9555)
        al = [F(b)+s*d for b, d in zip(base, direction)]
        if min(al) <= 0:
            continue
        Q = lcm(*(a.denominator for a in al))
        v = tuple(map(int, "1131")) + t
        if gcd(Q, disc(w)) == 1 and max(orbit(v)) < max(orbit(w)):
            found.append(dict(s=s, alpha=al, C=C, v=v, Q=Q))
    need(any(row["s"] == F(2, 21) for row in found), "known source-first fiber witness")
    # Literal ordinary open realization of the corresponding 4-donor map.
    u = w+w
    A = sum(u)
    modulus = 2**(A+1)
    residue = ((2**A-carry(u))*pow(3**len(u), -1, modulus)) % modulus
    x = next(residue+t*modulus for t in range(21)
             if (17569*(residue+t*modulus)+10945) % 10752 == 0)
    path = [F(x)]
    for a in u:
        path.append((3*path[-1]+1)/2**a)
    v = tuple(map(int, "1131113212"))
    ys = [(17569*F(x)+10945)/10752]
    for a in v:
        ys.append((3*ys[-1]+1)/2**a)
    need(all(z.denominator == 1 and z.numerator % 2 for z in path+ys), "ordinary open realization")
    need(max(ys) < max(path[:11]), "ordinary window complete peak")
    need(ys[-1] != ys[0], "open window must not be called closed")
    return dict(phases=phases, alpha_direction=direction, first_carry=89,
                second_carry_base=2351, second_carry_slope=-9555, selected=found,
                ordinary_open=dict(x=x, y=ys[0], source_end=path[10], target_end=ys[-1],
                                   source_peak=max(path[:11]), target_peak=max(ys)))


def value_payment_control():
    w, v = (1, 1, 5), (1, 3, 3)
    xs, ys = orbit(w, 5), orbit(v, 5)
    al = (F(361, 420), F(7, 60), F(1, 42))
    need(sum(al) == 1 and sum(a*x for a, x in zip(al, xs)) == ys[0] == 17, "F13 value payment")
    need(sum(a*carry(w[p:]+w[:p], 5) for p, a in enumerate(al)) == carry(v, 5), "F13 literal full block")
    Q = lcm(*(a.denominator for a in al))
    need(gcd(Q, disc(v, 5)) == 3 and max(ys) < max(xs), "value payment despite shared conductor prime")
    return dict(q=5, source=xs, target=ys, alpha=al, Q=Q, D=disc(v, 5),
                explanation="The coefficient denominator contains 3, but the actual source combination is integer.")


def high_minimum_full_rank():
    U = tuple(map(int, "1111312123"))
    V = tuple(map(int, "1221131212"))
    w, v = U*4+(1,), V*4+(1,)
    phases, cut = (0, 1, 3, 7), 3
    B = sum(v[:cut])
    rows = [[1]*4, [2**clock_sum(w, p, cut) for p in phases],
            [carry(block(w, p, 0, cut)) for p in phases],
            [2**clock_sum(w, p, cut)*carry(block(w, p, cut, len(w))) for p in phases]]
    rhs = [1, 2**B, carry(v[:cut]), 2**B*carry(v[cut:])]
    al = solve(rows, rhs)
    need(al is not None and min(al) > 0, "high-minimum full-rank positivity")
    Q = lcm(*(a.denominator for a in al))
    xs, ys = orbit(w), orbit(v)
    need(min(xs) > 17 and max(ys) < max(xs), "high-minimum complete peak")
    need(gcd(Q, disc(w)) == 1 and cls(w) == cls(v), "high-minimum class payment")
    need(sum(a*xs[p] for a, p in zip(al, phases)) == ys[0], "high-minimum endpoint")
    return dict(w=w, v=v, cut=cut, phases=phases, alpha=al, Q=Q, source_class=cls(w),
                source_min=min(xs), source_max=max(xs), target_max=max(ys))


def compositions(n, total):
    if n == 1:
        if total >= 1:
            yield (total,)
        return
    for first in range(1, total-n+2):
        for rest in compositions(n-1, total-first):
            yield (first,)+rest


def source_first_plane(w, cut, phases, k=1):
    """One fixed source simplex, all literal carry pairs at its clock.

    No boundary graph is built: there is exactly one fixed split and one
    fixed donor tuple. The input is the source, not a chosen target cycle.
    """
    n, A = len(w), sum(w)
    rows = [[1]*4, [2**clock_sum(w, p, cut) for p in phases],
            [carry(block(w, p, 0, cut)) for p in phases],
            [2**clock_sum(w, p, cut)*carry(block(w, p, cut, n)) for p in phases]]
    inverse_columns = [solve(rows, [int(i == j) for i in range(4)]) for j in range(4)]
    if any(v is None for v in inverse_columns):
        return dict(w=w, cut=cut, phases=phases, singular=True)
    xs = orbit(w, k=k)
    counts = dict(words=0, positive=0, paid=0, peak=0)
    witnesses = []
    classes = {}
    for v in compositions(n, A):
        counts["words"] += 1
        B = sum(v[:cut])
        rhs = [1, 2**B, carry(v[:cut]), 2**B*carry(v[cut:])]
        al = [sum(rhs[j]*inverse_columns[j][i] for j in range(4)) for i in range(4)]
        if min(al) <= 0:
            continue
        counts["positive"] += 1
        Q = lcm(*(a.denominator for a in al))
        ys = orbit(v, k=k)
        need(sum(a*xs[p] for a, p in zip(al, phases)) == ys[0], "plane target endpoint")
        if gcd(Q, abs(disc(w))) != 1:
            continue
        counts["paid"] += 1
        need(cls(w) % cls(v) == 0, "plane paid class monotonicity")
        if min(ys) <= 0 or max(ys) >= max(xs):
            continue
        counts["peak"] += 1
        c = cls(v)
        classes[c] = classes.get(c, 0)+1
        if len(witnesses) < 5:
            witnesses.append(dict(v=v, alpha=al, Q=Q, target_class=c, source_max=max(xs), target_max=max(ys)))
    return dict(w=w, cut=cut, phases=phases, k=k, counts=counts, classes=classes, witnesses=witnesses)


def native_controls():
    out = []
    for label, word, q, k in [("M5", "12", 3, -1), ("M17", "1112114", 3, -1),
                              ("F13", "115", 5, 1), ("F17", "133", 5, 1),
                              ("negative3_5", "12", 3, 1), ("negative3_17", "1112114", 3, 1),
                              ("positive1", "2", 3, 1)]:
        w = tuple(map(int, word))
        xs = orbit(w, q, k)
        need(all(x.denominator == 1 and x.numerator % 2 for x in xs), "native ordinary control")
        for i, a in enumerate(w):
            need(q*xs[i] + k == 2**a*xs[(i+1) % len(w)], "native exponent")
        out.append(dict(label=label, q=q, k=k, w=w, states=xs))
    return out


def main():
    w = tuple(map(int, "1111312123"))
    result = dict(controls=native_controls(), reset=reset_table(), trap=bounded_rational_packets(),
                  degenerate_rcd=rcd_degenerate(), carry_fiber=carry_fiber(), value_payment=value_payment_control(),
                  high_minimum=high_minimum_full_rank())
    result["full_rank"] = [full_rank_first_test(w, tuple(map(int, v)))
                           for v in ("1131113212", "1221131212", "1113211132")]
    result["source_first_planes"] = [
        source_first_plane(w, 4, (0, 1, 2, 7), 499),
        source_first_plane(tuple(map(int, "12122")), 2, (0, 1, 3, 4), 13),
        source_first_plane(tuple(map(int, "1112114")), 3, (0, 1, 3, 6), -1),
    ]
    write_json("selection", result)
    print(json.dumps({"trap_steps": result["trap"]["checked_steps"], "full_rank": result["full_rank"],
                     "rcd": result["degenerate_rcd"], "fiber": result["carry_fiber"],
                     "value_payment": result["value_payment"], "planes": result["source_first_planes"]}, indent=2, default=str))


if __name__ == "__main__":
    main()

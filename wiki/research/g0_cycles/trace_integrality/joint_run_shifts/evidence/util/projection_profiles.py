"""Small exact first tests for the live supply repairs; no cycle census."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
import json
from common import HERE
from checks import require


def terms(e, multiplier=3):
    prefix = 0
    out = []
    for i, a in enumerate(e):
        out.append(2**prefix * multiplier**(len(e) - 1 - i))
        prefix += a
    return out


def states(e, forcing=1, multiplier=3):
    e = tuple(e)
    D = 2**sum(e) - multiplier**len(e)
    xs = [Fraction(forcing * sum(terms(e[i:] + e[:i], multiplier)), D)
          for i in range(len(e))]
    require(all(multiplier * xs[i] + forcing == 2**a * xs[(i + 1) % len(e)]
                for i, a in enumerate(e)), "literal cyclic rows")
    return xs


def period(e):
    return next(p for p in range(1, len(e) + 1) if len(e) % p == 0
                and all(a == e[i % p] for i, a in enumerate(e)))


def run_count(e):
    return sum(a == 1 and e[i - 1] != 1 for i, a in enumerate(e))


def polynomial_eval(e, at, modulus, derivative=False):
    s = 0
    total = 0
    for i, a in enumerate(e):
        n = len(e) - 1 - i
        if derivative:
            if n:
                total += pow(2, s, modulus) * n * pow(at, n - 1, modulus)
        else:
            total += pow(2, s, modulus) * pow(at, n, modulus)
        s += a
    return total % modulus


def subset_test(name, e, forcing, multiplier):
    ts = terms(e, multiplier)
    D = 2**sum(e) - multiplier**len(e)
    E = abs(D) // gcd(abs(D), forcing)
    xs = states(e, forcing, multiplier)
    require(all(x.denominator == 1 and int(x) % 2 for x in xs), "integer control")
    zeros = []
    for mask in range(1, 2**len(e) - 1):
        if sum(t for i, t in enumerate(ts) if mask >> i & 1) % E == 0:
            zeros.append(mask)
    return dict(name=name, e=e, forcing=forcing, multiplier=multiplier,
                D=D, admission_modulus=E, states=list(map(str, xs)),
                term_residues=[t % E for t in ts], proper_zero_masks=zeros)


def paired_test():
    e0 = tuple(a for t in (2, 3, 4, 5, 6) for a in (1, 1) + (2,) * t)
    e = e0[3:] + e0[:3]
    K = len(e)
    D = 2**sum(e) - 3**K
    forcing = D // 25
    xs = states(e, forcing)
    starts = [i for i in range(1, K-2) if e[i-1] == 2 and e[i:i+2] == (1, 1)]
    require(len(starts) == 5, "five paired runs")
    histogram = Counter()
    left_histogram = Counter()
    reducing = []
    for choices in product((-1, 0, 1), repeat=5):
        h = [0] * K
        for p, direction in zip(starts, choices):
            if direction == -1:
                h[p] = h[p+1] = -1
            elif direction == 1:
                h[p+1] = h[p+2] = 1
        v = tuple(e[i] + h[(i+1) % K] - h[i] for i in range(K))
        require(min(v) == 1 and max(v) == 2, "literal binary target")
        safe = (polynomial_eval(v, 8, 25) == 0
                and polynomial_eval(v, 3, 5, derivative=True) == 0)
        ys = states(v, forcing)
        if safe:
            require(all(y.denominator == 1 and int(y) % 2 for y in ys), "admission")
        strict = safe and (period(v), max(ys)) < (K, max(xs)) and period(v) > 1
        key = (run_count(v), safe, strict)
        histogram[key] += 1
        if all(c <= 0 for c in choices):
            left_histogram[key] += 1
        if safe and run_count(v) < run_count(e):
            reducing.append(dict(choices=choices, target=v, primitive_period=period(v),
                                 maximum=str(max(ys)), original_rank_strict=strict))
    require(sum(histogram.values()) == 243, "complete five-pair profile domain")
    require(sum(n for (_, safe, _), n in histogram.items() if safe) == 49, "49 full-safe")
    require(sum(n for (_, _, strict), n in histogram.items() if strict) == 12, "12 strict")
    require(all(m == 5 for (m, _, _) in left_histogram), "left-only preserves run count")
    require(histogram == Counter({(4, False, False): 21, (4, True, False): 6,
                                  (5, False, False): 173, (5, True, False): 31,
                                  (5, True, True): 12}), "complete nearest-profile rank table")
    return dict(source=e, forcing=forcing, D=D, source_runs=run_count(e),
                source_maximum=str(max(xs)), starts=starts,
                histogram=[dict(runs=k[0], full_safe=k[1], original_rank_strict=k[2], count=n)
                           for k, n in sorted(histogram.items())],
                left_histogram=[dict(runs=k[0], full_safe=k[1], original_rank_strict=k[2], count=n)
                                for k, n in sorted(left_histogram.items())],
                admitted_run_reductions=reducing)


def wider_pair_test():
    e0 = tuple(a for t in (2, 3, 4, 5, 6) for a in (1, 1) + (2,) * t)
    e = e0[3:] + e0[:3]
    K = len(e)
    D = 2**sum(e) - 3**K
    b = D // 25
    xs = states(e, b)
    starts = [i for i in range(K) if e[i] == 1 and e[i-1] == 2]
    counts = Counter()
    targets = set()
    hits = []
    for shifts in product(range(-2, 3), repeat=len(starts)):
        locations = [(p+d+j) % K for p, d in zip(starts, shifts) for j in (0, 1)]
        if len(set(locations)) != 10:
            continue
        counts["disjoint_profiles"] += 1
        v = tuple(1 if i in locations else 2 for i in range(K))
        if v in targets:
            continue
        targets.add(v)
        counts["unique_targets"] += 1
        safe = (polynomial_eval(v, 8, 25) == 0
                and polynomial_eval(v, 3, 5, derivative=True) == 0)
        if not safe:
            continue
        counts["full_safe"] += 1
        ys = states(v, b)
        require(all(y.denominator == 1 and int(y) % 2 for y in ys), "wider admission")
        p = period(v)
        strict = p > 1 and (p, max(ys)) < (K, max(xs))
        reduced_runs = run_count(v) * p // K
        counts["original_rank_strict"] += strict
        counts["runs_reduced"] += reduced_runs < run_count(e)
        if strict and reduced_runs < run_count(e):
            counts["both_reduced"] += 1
            hits.append(dict(shifts=shifts, target=v, primitive_period=p,
                             primitive_runs=reduced_runs, maximum=str(max(ys))))
    require(counts["both_reduced"] == 2, "two wider strict run reductions")
    require(dict(counts) == dict(disjoint_profiles=2625, unique_targets=2625,
                                 full_safe=524, original_rank_strict=66,
                                 runs_reduced=147, both_reduced=2),
            "complete wider-profile counts")
    certificate = verify_filter(e, hits[0]["target"], b)
    return dict(counts=dict(counts), hits=hits, certificate=certificate)


def verify_filter(e, v, b):
    import sympy as sp
    from math import lcm

    Y = sp.Symbol("Y")
    K, A = len(e), sum(e)
    D = 2**A - 3**K

    def polynomial(word):
        s = 0
        out = 0
        for i, a in enumerate(word):
            out += 2**s * Y**(K-1-i)
            s += a
        return sp.Poly(out, Y, domain=sp.QQ)

    z = {i for i in range(K) if e[i-1] == e[i] == 1}
    h = [int(i in z) for i in range(K)]
    f = tuple(e[i] + h[(i+1) % K] - h[i] for i in range(K))
    G = sp.Poly(Y**K - 2**A, Y, domain=sp.QQ)
    F = sp.rem(polynomial(v) * sp.invert(polynomial(f), G), G)
    require(sp.rem(F * polynomial(f) - polynomial(v), G).is_zero, "full polynomial identity")
    compact = (sp.Rational(1, 6) + Y/24 - Y**4/768) * sum((Y**6/1024)**j for j in range(5))
    require(F == sp.Poly(compact, Y, domain=sp.QQ), "compact signed period projection")
    cs = [Fraction(F.nth(i)) for i in range(K)]
    atminus = sum(c * (-2)**i for i, c in enumerate(cs)) / 5
    den = lcm(*(c.denominator for c in cs), atminus.denominator)
    require(gcd(den, D) == 1, "all source primes and powers preserved")
    xs, ys = states(e, b), states(v, b)
    W = []
    s = 0
    for a in e:
        W.append(2**s)
        s += a
    U = [Fraction(w * 2**d) for w, d in zip(W, h)]
    J = [u * ((3*x-b)/5 if i in z else (6*x-b)/5) for i, (u, x) in enumerate(zip(U, xs))]
    V, H = [Fraction(0)] * K, [Fraction(0)] * K
    for c in cs:
        V = [a+c*u for a, u in zip(V, U)]
        H = [a+c*j for a, j in zip(H, J)]
        U = U[1:] + [2**A*U[0]]
        J = J[1:] + [2**A*J[0]]
    s = 0
    expected = []
    for a in v:
        expected.append(2**s)
        s += a
    require(V == expected, "literal forcing from complete source")
    require(H == [w*y for w, y in zip(V, ys)], "every target cofactor coordinate")
    require(period(e) == 30 and period(v) == 6, "original primitive rank")
    require(tuple(v) == (2, 1, 1, 2, 2, 2) * 5, "literal repeated target")
    folded = sp.rem(polynomial(f), sp.Poly(Y**6-1024, Y, domain=sp.QQ)).mul_ground(sp.Rational(1, 2**40))
    B = sp.Poly(sp.Rational(1, 6) + Y/24 - Y**4/768, Y, domain=sp.QQ)
    Ru = sp.Poly(Y**5 + 4*Y**4 + 8*Y**3 + 16*Y**2 + 64*Y + 256, Y, domain=sp.QQ)
    require(sp.rem(B*folded-Ru, sp.Poly(Y**6-1024, Y, domain=sp.QQ)).is_zero,
            "six-dimensional identity behind the period projection")
    primitive_numerators = [sum(terms(tuple(v[i:6]) + tuple(v[:i]))) for i in range(6)]
    require(2**10 - 3**6 == 295, "primitive target determinant")
    require(295 // gcd(295, primitive_numerators[0]) == 59, "primitive target denominator")
    return dict(virtual_source=f, coefficients=list(map(str, cs)),
                compact_filter="(1/6 + Y/24 - Y^4/768) * sum_(j=0)^4 (Y^6/1024)^j",
                folded_virtual_polynomial=str(folded.as_expr()),
                at_minus_two_over_five=str(atminus), denominator=str(den),
                gcd_D=gcd(den, D), negative_coefficients=sum(c<0 for c in cs),
                target_states=list(map(str, ys)), source_period=period(e), target_period=period(v))


def main():
    controls = [subset_test(*row) for row in [
        ("minus5", (1, 2), -1, 3),
        ("minus17", (1, 1, 1, 2, 1, 1, 4), -1, 3),
        ("negative5", (1, 2), 1, 3),
        ("negative17", (1, 1, 1, 2, 1, 1, 4), 1, 3),
        ("five_least", (1, 4), 1, 5),
        ("five13", (1, 1, 5), 1, 5),
        ("five17", (1, 3, 3), 1, 5),
    ]]
    require(controls[4]["proper_zero_masks"] == [], "minimal two-term zero mod 7")
    require([len(row["proper_zero_masks"]) for row in controls] == [2, 0, 2, 0, 0, 0, 0],
            "all reported proper-subsum counts")
    out = dict(controls=controls, pair_profiles=paired_test(), wider_pairs=wider_pair_test())
    (HERE / "projection_profiles.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(dict(controls=controls, pair_histogram=out["pair_profiles"]["histogram"],
                          wider_pairs=out["wider_pairs"]), indent=2))


if __name__ == "__main__":
    main()

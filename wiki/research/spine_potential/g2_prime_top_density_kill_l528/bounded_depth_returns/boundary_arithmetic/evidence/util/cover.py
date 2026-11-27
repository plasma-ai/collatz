"""Complete disjoint parameter-cylinder cover through 10**19."""

from collections import Counter
from functools import lru_cache
from .core import need, affine, val
from .dense import lift_parameter, word_cylinder
from .modular import future_mod


def zmod(a, M):
    mod = 1 << (M + 1)
    num = 7 * (pow(3, 3 * a + 2, mod) - 1) % mod
    need(num % 2 == 0, "even family numerator")
    return (num // 2) * pow(11, -1, 1 << M) % (1 << M)


@lru_cache(None)
def slope_base(M, delta):
    # Delta Z / 2^M = 7*3^(3a+2)*(3^(3P)-1)/(11*2^(M+1)).
    # P=5*2^(M-1); the latter quotient is odd by exact LTE.
    period = 5 * (1 << (M - 1))
    mod = 1 << (M + delta + 1)
    q = (pow(3, 3 * period, mod) - 1) % mod
    need(q % (1 << (M + 1)) == 0, "slope valuation lower bound")
    quotient = q >> (M + 1)
    need(quotient % 2 == 1, "slope valuation exact")
    return (7 * quotient * pow(11, -1, 1 << delta)) % (1 << delta)


def refine(a, M, r, newM):
    delta = newM - M
    need(delta in (3, 4), "only three or four extra parameter bits")
    unit = slope_base(M, delta) * pow(3, 3 * a + 2, 1 << delta) % (1 << delta)
    z = zmod(a, newM)
    need((r - z) % (1 << M) == 0, "child lies in parent cylinder")
    digit = (((r - z) >> M) * pow(unit, -1, 1 << delta)) % (1 << delta)
    result = a + digit * 5 * (1 << (M - 1))
    need(zmod(result, newM) == r, "independent exact modular refinement")
    need(
        result % 10 == 6 and 6 <= result < 5 * (1 << (newM - 1)),
        "least admissible positive parameter",
    )
    return result


def count(a, period, top):
    return 0 if a > top else (top - a) // period + 1


def cover(top):
    # Node: prescribed complete blocks (T,O,E), terminal depth e,
    # least parameter a, and exact cylinder precision M=T+e+1.
    stack = []
    initial = 0
    for e in (2, 3):
        r, M = word_cylinder((), e)
        a = lift_parameter(r, M)
        initial += count(a, 5 * (1 << (M - 1)), top)
        stack.append((0, 0, 0, e, a, M))
    nodes = leaves = refinements = exit_parameters = leaf_parameters = 0
    max_future = -1
    record = None
    max_exit_time = 0
    max_precision = 0
    histogram = Counter()
    while stack:
        T, O, E, e, a, M = stack.pop()
        period = 5 * (1 << (M - 1))
        population = count(a, period, top)
        if not population:
            continue
        nodes += 1
        max_precision = max(max_precision, M)
        need(T < 4 * a, "all noncontinuing members obey the strong Q bound")
        if period > top:
            need(population == 1, "singleton cylinder")
            ans = None
            for bits in (128, 256, 512, 1024, 4096):
                ans = future_mod(a, bits)
                if ans is not None:
                    break
            need(ans is not None, "finite proof requires an actual exit")
            need(
                ans["initial_in_D"] and ans["time"] >= T,
                "singleton realizes its prefix",
            )
            need(ans["time"] < 4 * a, "singleton strong Q bound")
            leaves += 1
            leaf_parameters += 1
            histogram[ans["time"]] += 1
            if ans["time"] > max_future:
                max_future = ans["time"]
                record = {"a": a, **ans}
            continue
        tt = T + e + 1
        oo = O + e
        ee = 3**e * E + (1 << (T + e))
        child_population = 0
        for f in (2, 3):
            mm = tt + f + 1
            modulus = 1 << mm
            residue = ((1 << (tt + f)) - ee) * pow(3**oo, -1, modulus) % modulus
            aa = refine(a, M, residue, mm)
            refinements += 1
            child_population += count(aa, 5 * (1 << (mm - 1)), top)
            if aa <= top:
                stack.append((tt, oo, ee, f, aa, mm))
        exits = population - child_population
        need(exits >= 0, "disjoint children occupy part of the parent")
        exit_parameters += exits
        if exits:
            histogram[T] += exits
        if exits:
            max_exit_time = max(max_exit_time, T)
    need(
        exit_parameters + leaf_parameters == initial,
        "exact parameter coverage accounting",
    )
    need(sum(histogram.values()) == initial, "future-time accounting")
    if record is not None:
        # Independent affine verification of the complete longest future
        # and the following exit; only a small exact dyadic residue is used.
        a = record["a"]
        w = record["word"]
        tt, oo, ee = affine(w)
        start = zmod(a, tt + 8)
        numerator = 3**oo * start + ee
        need(numerator % (1 << tt) == 0, "witness word integrality")
        current = (numerator >> tt) % 256
        d = val(current, 2)
        need(d in (2, 3), "longest future has terminal D anchor")
        yy = (3**d * current + (1 << d)) >> (d + 1)
        need(yy % 16 not in (4, 8, 12), "following block exits D")
        need(tt == record["time"], "witness time sum")
        for length in range(len(w)):
            jj, kk, cc = affine(w[:length])
            y = ((3**kk * start + cc) >> jj) % (1 << (tt + 8 - jj))
            need(val(y, 2) == w[length], "independent depth sequence")
        record["terminal_depth"] = d
        record["affine_exit_checked"] = True
    result = {
        "max_a": top,
        "parameters_in_D": initial,
        "nodes": nodes,
        "singleton_leaves": leaves,
        "refinements": refinements,
        "group_exit_parameters": exit_parameters,
        "leaf_parameters": leaf_parameters,
        "max_group_exit_time": max_exit_time,
        "max_cylinder_precision": max_precision,
        "max_singleton_future": max_future,
        "max_future_witness": record,
        "future_time_counts": dict(sorted(histogram.items())),
        "all_futures_finite": True,
        "all_futures_lt_4a": True,
        "proof_method": "complete disjoint residue-class tree with exact singleton exits",
    }
    return result


def run():
    small = cover(10000)
    direct = [(a, future_mod(a)) for a in range(6, 10001, 10)]
    need(all(r is not None for a, r in direct), "short direct futures terminate")
    direct = [(a, r) for a, r in direct if r["initial_in_D"]]
    need(small["parameters_in_D"] == len(direct), "short exhaustive cardinality")
    need(all(r["time"] < 4 * a for a, r in direct), "short exhaustive bound")
    need(
        dict(Counter(r["time"] for a, r in direct)) == small["future_time_counts"],
        "short exhaustive future-time distribution",
    )
    result = cover(10**19)
    need(result["parameters_in_D"] == 750000000000000000, "full initial population")
    need(
        result["nodes"] == 431382 and result["singleton_leaves"] == 123094,
        "declared finite tree coverage",
    )
    need(
        result["max_singleton_future"] == 85 and result["max_group_exit_time"] == 58,
        "declared maximum complete future",
    )
    need(result["max_cylinder_precision"] == 65, "declared precision bound")
    result["small_exhaustive_parameters"] = len(direct)
    return result

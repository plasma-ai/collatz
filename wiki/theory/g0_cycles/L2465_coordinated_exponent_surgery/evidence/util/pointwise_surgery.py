"""Whole-conductor first tests for coordinated exponent-row changes."""

from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd


from closure_calculus import require


def numerator(es, multiplier=3):
    n = a = 0
    for e in es:
        require(e >= 1, "nonpositive exponent")
        n = multiplier * n + 2**a
        a += e
    return n, 2**a - multiplier ** len(es)


def odd_cycle(es, multiplier=3, sign=1):
    n, delta = numerator(es, multiplier)
    x = F(sign * n, delta)
    start = x
    values = []
    for e in es:
        require(x > 0 and x.numerator % 2 and x.denominator % 2, "literal positive odd input")
        values.append(x)
        x = (multiplier * x + sign) / 2**e
    require(x == start, "periodic rational closure")
    return values


def from_macros(word):
    return sum(((1, 2) if ch == "A" else (1, 1, 3) for ch in word), ())


@dataclass(frozen=True)
class Move:
    left: int
    right: int
    amount: int
    correction: int


def moves(es):
    k = len(es)
    a = 0
    terms = []
    for i, e in enumerate(es):
        terms.append(3 ** (k - i - 1) * 2**a)
        a += e
    result = []
    for left in range(k - 1):
        block = 0
        for right in range(left + 1, k):
            block += terms[right]
            for d in range(1, es[right]):
                result.append(Move(left, right, d, (2**d - 1) * block))
            for d in range(1, es[left]):
                require(block % 2**d == 0, "negative move carry divisibility")
                result.append(Move(left, right, -d, block // 2**d - block))
    return result


def apply_moves(es, selected):
    fs = list(es)
    for move in selected:
        fs[move.left] += move.amount
        fs[move.right] -= move.amount
    require(min(fs) > 0, "target exponents")
    return tuple(fs)


def surgery(word, es=None):
    es = from_macros(word) if es is None else es
    n, delta = numerator(es)
    g = gcd(n, delta)
    source_values = odd_cycle(es)
    e_source = sum(e > 1 for e in es)
    edits = moves(es)
    admitted = []
    for move in edits:
        fs = apply_moves(es, (move,))
        nt, dt = numerator(fs)
        require(dt == delta and nt - n == move.correction, "one-transfer identity")
        if nt % g == 0:
            admitted.append(move)
    residues = {}
    for move in edits:
        residues.setdefault(move.correction % g, []).append(move)
    pairs = savings = equal_rank_minimum = 0
    witnesses = []
    for first in edits:
        for second in residues.get((-first.correction) % g, ()):
            # Disjoint closed index intervals give four changed rows and
            # independent cumulative-exponent corrections.
            if first.right >= second.left:
                continue
            fs = apply_moves(es, (first, second))
            nt, dt = numerator(fs)
            require(dt == delta, "two-transfer counts")
            require(nt == n + first.correction + second.correction, "two-transfer additivity")
            require(nt % g == 0, "two-transfer full-gcd admission")
            pairs += 1
            e_target = sum(e > 1 for e in fs)
            yvals = odd_cycle(fs)
            if e_target < e_source:
                savings += 1
            if e_target == e_source and min(yvals) < min(source_values):
                equal_rank_minimum += 1
            kind = "exit" if e_target < e_source else "minimum" if e_target == e_source and min(yvals) < min(source_values) else None
            if kind is not None and kind not in [w["kind"] for w in witnesses]:
                witnesses.append({"kind": kind, "first": [first.left, first.right, first.amount],
                                  "second": [second.left, second.right, second.amount],
                                  "target_exponents": list(fs), "target_N": nt,
                                  "target_gcd": gcd(nt, delta),
                                  "source_exits": e_source, "target_exits": e_target,
                                  "source_minimum": str(min(source_values)),
                                  "target_minimum": str(min(yvals))})
    return {"source": word, "K": len(es), "A": sum(es), "N": n, "Delta": delta,
            "g": g, "single_transfers": len(edits), "admitted_single_transfers": len(admitted),
            "admitted_disjoint_double_transfers": pairs, "strict_exit_savings": savings,
            "equal_exit_minimum_savings": equal_rank_minimum, "witnesses": witnesses}


def coprime_rank_trap():
    k, a = 25, 46
    require(gcd(k, a) == 1, "coprime totals")
    best = None
    candidates = divisible = 0
    for r in range(1, k):
        for s in range(1, a - k):
            bits = "1" * r + "0" * s + "1" * (k - r) + "0" * (a - k - s)
            ones = [i for i, ch in enumerate(bits) if ch == "1"]
            es = tuple(ones[i + 1] - ones[i] for i in range(k - 1)) + (a - ones[-1],)
            n, delta = numerator(es)
            formula = 3**k - 2**k + (2**s - 1) * (2**r * 3**(k-r) - 2**k)
            require(n == formula and n >= 3**k - 2**(k-1), "two-exit minimum formula")
            candidates += 1
            if n % 23:
                continue
            divisible += 1
            value = min(odd_cycle(es))
            item = (value, es, bits)
            if best is None or item < best:
                best = item
    require(best is not None, "rank trap existence")
    require((3**k - 2**k) % 23 == 19, "one-exit numerator obstruction")
    require((2**a - 3**k) % 23 == 0, "source conductor residue")
    result = surgery(best[2], best[1])
    require(result["strict_exit_savings"] == 0 and result["equal_exit_minimum_savings"] == 0, "rank trap census")
    result["minimal_23_class_minimum"] = str(best[0])
    result["exponents"] = list(best[1])
    result["two_exit_presentations"] = candidates
    result["two_exit_presentations_divisible_by_23"] = divisible
    # This coprime count cell is inside the positive-cycle sector and has
    # minimum above 33.  The exact all-two-exit minimum formula, rather than
    # an enormous target census, supplies the same formal rank obstruction.
    large_k, large_a = 6185, 9803
    large_n = 3**large_k - 2**(large_k - 1)
    large_delta = 2**large_a - 3**large_k
    large_g = gcd(large_n, large_delta)
    require(gcd(large_k, large_a) == 1, "large coprime counts")
    require(large_k % 11 == 3 and large_a % 11 == 2, "large count residues")
    require(large_n > 33 * large_delta > 0, "large positive minimum")
    require(large_g % 23 == 0 and large_g < large_delta, "large proper gcd")
    require(large_n < 2**18433 * large_delta, "large coarse minimum bound")
    result["analytic_large_rank_trap"] = {"K": large_k, "A": large_a,
        "g": large_g, "minimum_integer_part": large_n // large_delta,
        "numerator_formula": "3^K - 2^(K-1)",
        "exponent_word": "1^(K-2), 2, A-K"}
    return result


def offset_identity(es, fs, multiplier, sign):
    require(len(es) == len(fs), "phase count")
    xs, ys = odd_cycle(es, multiplier, sign), odd_cycle(fs, multiplier, sign)
    hs = [(x - y) / 2 for x, y in zip(xs, ys)]
    for i, (e, f) in enumerate(zip(es, fs)):
        ni = (i + 1) % len(es)
        require(2 ** (f + 1) * hs[ni] == (2**f - 2**e) * xs[ni] + 2 * multiplier * hs[i], "pointwise row")
    return xs, ys, hs


def native_controls():
    minus_es = (1, 1, 1, 2, 1, 1, 4) * 2
    minus_fs = (1, 2) * 7
    x, y, h = offset_identity(minus_es, minus_fs, 3, -1)
    require(min(x) == 17 and min(y) == 5, "minus native cycles")
    require(all(z.denominator == 1 and z > 0 for z in h), "minus integral positive offsets")
    five_es, five_fs = (1, 3, 3), (1, 1, 5)
    xx, yy, hh = offset_identity(five_es, five_fs, 5, 1)
    require(xx == [F(17), F(43), F(27)] and yy == [F(13), F(33), F(83)], "multiplier-five native cycles")
    require(hh == [F(2), F(5), F(-28)], "same-count crossing control")
    n1, d1 = numerator(five_es, 5)
    n2, d2 = numerator(five_fs, 5)
    require((n1, n2, d1, d2) == (51, 39, 3, 3), "five transfer conductor")
    # Every local target row is positive and integral, but source closure
    # cannot substitute for target closure.  A concrete control source is
    # the plus-five cycle through seventeen, with a trial target at fifteen.
    trial = [15]
    exponents = []
    for _ in range(3):
        value = 5 * trial[-1] + 1
        exp = 0
        while value % 2 == 0:
            value //= 2
            exp += 1
        trial.append(value)
        exponents.append(exp)
    require(trial == [15, 19, 3, 1], "ordinary nonclosing trial")
    return {"minus_source_divisions": sum(minus_es), "minus_target_divisions": sum(minus_fs),
            "minus_offsets": [str(z) for z in h],
            "five_source": [str(z) for z in xx], "five_target": [str(z) for z in yy],
            "five_offsets": [str(z) for z in hh],
            "five_nonclosing_trial": trial, "five_trial_exponents": exponents}

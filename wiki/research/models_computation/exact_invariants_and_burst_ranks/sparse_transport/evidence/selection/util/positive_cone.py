"""Exact first test: real-positive Padé forms outside a negative source relation.

Full saturated kernels; original n,R,m fixed across orders for each pattern.
No all-order cone or norm theorem is inferred. The 2/3 negative binary control
has an exact infinite integer remainder recursion and must not be excluded.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json
import random
import sys

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
UTIL = ROOT / "wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/util"
sys.path.insert(0, str(UTIL))
import balanced as b

sys.set_int_max_str_digits(0)


def trim(v):
    v = list(v)
    while len(v) > 1 and v[-1] == 0:
        v.pop()
    return v


def linear(a, c, u, v):
    return [u*x+v*y for x, y in zip(a, c)]


def forms(bits, r):
    d, j = 2*r, 3*r+1
    matrix = [[bits[t-i] for i in range(d+1)] for t in range(d+1, j)]
    basis = b.full_integer_basis(matrix)
    pairs = []
    for den in basis:
        conv = [sum(den[i]*bits[t-i] for i in range(min(t, d)+1))
                for t in range(len(bits))]
        num = conv[:d+1]
        b.m.require(all(v == 0 for v in conv[d+1:j]), "formal contact in saturated kernel")
        pairs.append((den, num))
    return pairs


def candidate(den, num, q, order):
    common = gcd(*(den+num))
    den, num = [x//common for x in den], [x//common for x in num]
    qval, pval = b.polynomial_value(den, q), b.polynomial_value(num, q)
    if qval < 0:
        den, num, qval, pval = [-x for x in den], [-x for x in num], -qval, -pval
    if not (qval > 0 and pval > 0):
        return None
    den, num = trim(den), trim(num)
    degree = max(len(den), len(num))-1
    norm = sum(map(abs, den))+sum(map(abs, num))
    a, bb = q.denominator, q.numerator
    binary_precision = b.m.vp(bb, 2)*order
    # Integer comparison, no floating inference: 2^precision/(a^d*norm).
    height_cost = a**degree*norm
    surplus_bits = binary_precision-(height_cost-1).bit_length()
    return dict(Q=den, P=num, degree=degree, order=order, norm=norm,
                qval=str(qval), pval=str(pval), surplus_bits=surplus_bits,
                real_tail_dominance=qval > 2*sum(map(abs, den))*q**order/(1-q))


def choose(pairs, q, order):
    hits = []
    for den, num in pairs:
        got = candidate(den, num, q, order)
        if got is not None:
            hits.append(got)
    # Test the repair of a basis missing the cone: small combinations of two rows.
    if not hits:
        for i, (qd, pd) in enumerate(pairs):
            for qe, pe in pairs[i+1:]:
                for u in range(-4, 5):
                    for v in range(1, 5):
                        got = candidate(linear(qd, qe, u, v), linear(pd, pe, u, v), q, order)
                        if got is not None:
                            hits.append(got)
    if not hits:
        return None
    return max(hits, key=lambda hit: (hit["surplus_bits"], -hit["norm"]))


def negative_binary_control(length):
    target, digits = -1, []
    value = target
    for _ in range(length):
        digit = value % 2
        digits.append(digit)
        nxt, rem = divmod(3*(value-digit), 2)
        b.m.require(rem == 0 and nxt < 0, "negative binary target recursion")
        value = nxt
    b.m.require(b.polynomial_value(digits, F(2,3))-target == -F(2,3)**length*value,
                "negative binary control finite identity")
    return digits


def main():
    length = 64
    rng = random.Random(126503)
    random_bits = [1]+[rng.randrange(2) for _ in range(length-1)]
    increasing = []
    for count in range(1, 20):
        increasing.extend([1]*count+[0])
    patterns = dict(random=random_bits, thue_morse=[1-(i.bit_count()%2) for i in range(length)],
                    increasing=increasing[:length], negative_2_over_3=negative_binary_control(length))
    results = []
    for name, bits in patterns.items():
        b.m.require(bits[0] == 1, "positive real binary value")
        src = b.source_test(bits, replay=True)
        beta = F(int(src["alpha_numerator"]), int(src["alpha_denominator"]))
        rows = []
        for r in (1, 2, 4, 8, 12, 16):
            pairs = forms(bits, r)
            chosen = choose(pairs, b.Q, 3*r+1)
            b.m.require(chosen is not None, "sampled positive real kernel form exists")
            qval, pval = F(chosen["qval"]), F(chosen["pval"])
            integer = beta.denominator*b.A**chosen["degree"]*(qval*beta-pval)
            b.m.require(integer.denominator == 1 and integer < 0,
                        "real sign excludes zero on the unchanged original")
            precision = 63*chosen["order"]
            b.m.require(integer.numerator % 2**precision == 0, "actual source contact divisibility")
            hbeta = max(abs(beta.numerator), beta.denominator)
            upper = hbeta*b.A**chosen["degree"]*chosen["norm"]
            b.m.require(abs(integer) <= upper, "integer height bound")
            b.m.require(2**precision <= upper, "existing finite source is not falsely excluded")
            chosen["r"] = r
            chosen["source_adjusted_surplus_bits"] = precision-(upper-1).bit_length()
            if name == "negative_2_over_3":
                control = choose(pairs, F(2,3), chosen["order"])
                b.m.require(control is not None, "control positive cone test")
                ci = 3**control["degree"]*(-F(control["qval"])-F(control["pval"]))
                b.m.require(ci.denominator == 1 and ci < 0, "control signed integer form")
                b.m.require(ci.numerator % 2**control["order"] == 0, "control contact divisibility")
                b.m.require(control["surplus_bits"] <= 0, "negative binary control has no contradictory surplus")
                chosen["control"] = control
            rows.append(chosen)
        results.append(dict(pattern=name, original=src, forms=rows))
        print(name, [(row['r'],row['norm'],row['surplus_bits'],row['real_tail_dominance']) for row in rows], flush=True)
    out = dict(standing="finite first test; uniform positive-cone norm supplier open",
               cases=results, checks=b.m.CHECKS)
    (OUTPUT / "positive_cone.json").write_text(json.dumps(out, indent=2)+'\n')
    print('checks',b.m.CHECKS)


if __name__ == '__main__':
    main()

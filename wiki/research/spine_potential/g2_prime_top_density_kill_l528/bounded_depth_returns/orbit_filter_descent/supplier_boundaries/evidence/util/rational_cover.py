"""Construct a killing word for one finite rational coefficient cover.

The accompanying argument proves existence for every finite rational cover.
This first test constructs all rational exceptional intersections exactly,
then verifies the finite reduction and a rational sample of start states.
"""

from collections import deque
from fractions import Fraction as F
import json
from pathlib import Path
import sympy as sp
from util.first_tests import follow as normalized_follow, step as normalized_step, val2

X = sp.Symbol("X")
FUNCTIONS = (sp.Integer(0), X - 1, X**2, -1 / (X + 2))
MULTIPLIER, CONSTANT = (3, 1)


def require(condition, message):
    """Keep mathematical checks active under python -O."""
    if not condition:
        raise ValueError(message)


def output_path(name):
    target = Path(__file__).resolve().parents[1] / "output" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


def step(state, e):
    return normalized_step(state, e, MULTIPLIER, CONSTANT)


def follow(state, word):
    return normalized_follow(state, word, MULTIPLIER, CONSTANT)


def rational(value):
    value = sp.cancel(value)
    return F(int(value.p), int(value.q))


def valid(state):
    a, b = state
    return a > 0 and a.numerator % 2 and a.denominator % 2 and b.denominator % 2


def covered(state):
    a, b = state
    return any(
        (
            sp.cancel(
                f.subs(X, sp.Rational(a.numerator, a.denominator))
                - sp.Rational(b.numerator, b.denominator)
            )
            == 0
            for f in FUNCTIONS
        )
    )


def descriptor(f):
    numerator, denominator = sp.fraction(sp.cancel(f))
    quotient, remainder = sp.div(numerator, denominator, X)
    poly = sp.Poly(quotient, X)
    if poly.degree() >= 2:
        return ("nonaffine", val2(rational(poly.LC())))
    if remainder:
        coefficient = sp.Poly(remainder, X).LC() / sp.Poly(denominator, X).LC()
        return ("nonaffine", val2(rational(coefficient)))
    return ("affine", rational(quotient.coeff(X)))


def kill_r_slopes(slopes):
    remaining = set(slopes)
    word = ""
    while remaining:
        start = min(remaining)
        queue = deque([(start, "")])
        seen = {start}
        escape = None
        while queue and escape is None:
            r, prefix = queue.popleft()
            for e in (0, 1):
                rr = (MULTIPLIER**e * r - CONSTANT * e) / 2
                if rr not in slopes:
                    escape = prefix + str(e)
                    break
                if rr not in seen:
                    seen.add(rr)
                    queue.append((rr, prefix + str(e)))
        require(escape is not None, "A finite closed r-set would contradict halving.")
        new = set()
        for r in remaining:
            for e in map(int, escape):
                r = (MULTIPLIER**e * r - CONSTANT * e) / 2
                if r not in slopes:
                    break
            else:
                new.add(r)
        require(len(new) < len(remaining), "len(new) < len(remaining)")
        remaining = new
        word += escape
    return word


def generic_killer():
    descriptors = [descriptor(f) for f in FUNCTIONS]
    valuations = [value for kind, value in descriptors if kind == "nonaffine"]
    count = max(valuations) - min(valuations) + 1 if valuations else 0
    slopes = {value for kind, value in descriptors if kind == "affine"}
    return "0" * count + kill_r_slopes(slopes)


def exceptions():
    points = set()
    for f in FUNCTIONS:
        for g in FUNCTIONS:
            for e in (0, 1):
                for delta in (0, 1):
                    scale = sp.Rational(MULTIPLIER) ** (delta - e)
                    difference = sp.cancel(
                        (
                            MULTIPLIER**delta * f
                            + CONSTANT * delta
                            - CONSTANT * e * scale * X
                        )
                        / 2
                        - g.subs(X, scale * X)
                    )
                    if difference == 0:
                        continue
                    numerator, _ = sp.fraction(difference)
                    for root in sp.polys.polytools.ground_roots(numerator, X):
                        a = rational(root)
                        b_value = f.subs(X, root)
                        if not b_value.is_Rational:
                            continue
                        state = (a, rational(b_value))
                        if not valid(state):
                            continue
                        target, actual_delta = step(state, e)
                        if actual_delta == delta and covered(target):
                            points.add(state)
    return points


def escape_from(state):
    queue = deque([(state, "")])
    seen = {state}
    while queue:
        current, word = queue.popleft()
        if current == (F(1), F(0)) or not covered(current):
            return word
        require(len(seen) <= 20000, "Exploratory search cap exceeded.")
        for e in (0, 1):
            target, _ = step(current, e)
            if target not in seen:
                seen.add(target)
                queue.append((target, word + str(e)))
    raise AssertionError("Nonidentity complete finite rational cover found.")


def retained_path(state, word):
    if state == (F(1), F(0)):
        return False
    for e in map(int, word):
        state, _ = step(state, e)
        if state == (F(1), F(0)) or not covered(state):
            return False
    return True


def main():
    u = generic_killer()
    exceptional = exceptions()
    bank = {follow(point, u[j:])[0] for point in exceptional for j in range(len(u))}
    bank = {point for point in bank if covered(point) and point != (F(1), F(0))}
    initial_bank = set(bank)
    v = ""
    while bank:
        escape = escape_from(min(bank))
        require(escape, "escape")
        bank = {
            follow(point, escape)[0] for point in bank if retained_path(point, escape)
        }
        v += escape
    word = u + v
    sampled = set()
    for k in range(4):
        for p in range(1, 4 * 3**k, 2):
            a = F(p, 3**k)
            for f in FUNCTIONS:
                b = rational(f.subs(X, sp.Rational(a.numerator, a.denominator)))
                state = (a, b)
                if not valid(state) or state in sampled:
                    continue
                require(
                    not retained_path(state, word), "not retained_path(state, word)"
                )
                sampled.add(state)
    report = {
        "M": MULTIPLIER,
        "c": CONSTANT,
        "functions": list(map(str, FUNCTIONS)),
        "generic_word": u,
        "exceptional_points": [list(map(str, point)) for point in sorted(exceptional)],
        "finite_bank": [list(map(str, point)) for point in sorted(initial_bank)],
        "finite_bank_killer": v,
        "whole_word": word,
        "sampled_states": len(sampled),
    }
    return report


if __name__ == "__main__":
    reports = []
    for MULTIPLIER, CONSTANT in ((3, 1), (3, -1), (5, 1)):
        reports.append(main())
    output_path("rational_cover.json").write_text(json.dumps(reports, indent=2) + "\n")
    print(json.dumps(reports))

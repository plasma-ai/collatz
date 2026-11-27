"""Exact first tests for finite nonvertical algebraic coefficient covers."""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import sympy as sp

A, B = sp.symbols("A B")


def require(condition, message):
    """Keep mathematical checks active under python -O."""
    if not condition:
        raise ValueError(message)


def output_path(name):
    target = Path(__file__).resolve().parents[1] / "output" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


def normal(p):
    return sp.Poly(sp.expand(p), A, B, domain=sp.QQ).monic().as_expr()


def image(p, e, delta, q, c):
    return normal(
        p.subs(
            {
                A: sp.Rational(q) ** (e - delta) * A,
                B: (2 * B - c * delta + c * e * A) / q**delta,
            },
            simultaneous=True,
        )
    )


def step(state, e, q, c):
    a, b = state
    delta = (e + b.numerator) % 2
    aa = a * F(q) ** (delta - e)
    bb = (q**delta * b + c * delta - c * aa * e) / 2
    require(
        aa > 0 and aa.numerator % 2 and aa.denominator % 2,
        "aa > 0 and aa.numerator % 2 and aa.denominator % 2",
    )
    require(bb.denominator % 2, "bb.denominator % 2")
    return ((aa, bb), delta)


def parity_representative(word):
    n = x = 0
    p = 1
    for t, e in enumerate(word):
        if x % 2 != e:
            n += 2**t
            x += p
        if e:
            x = (3 * x + 1) // 2
            p *= 3
        else:
            x //= 2
    return n


def literal_pair(state, word, q, c):
    a, b = state
    n = x = 0
    power = 1
    for t, e in enumerate(word):
        if x % 2 != e:
            n += 2**t
            x += power
        x = (q * x + c) // 2 if e else x // 2
        power *= q**e
    modulus = sp.ilcm(a.denominator, b.denominator)
    modulus = int(modulus)
    aa, bb = (int(a * modulus), int(b * modulus))
    g = int(sp.igcd(aa, modulus))
    if bb % g:
        return None
    denominator = modulus // g
    residue = (
        0
        if denominator == 1
        else -bb // g * pow(aa // g, -1, denominator) % denominator
    )
    lift = (
        0
        if denominator == 1
        else (residue - n) * pow(2 ** len(word), -1, denominator) % denominator
    )
    n += 2 ** len(word) * lift
    stride = 2 ** len(word) * denominator
    while n <= 0 or a * n + b <= 0:
        n += stride
    y = a * n + b
    require(y.denominator == 1, "y.denominator == 1")
    return (n, int(y))


def run(q, c):
    seed = B**2 - A
    polynomials = list(
        dict.fromkeys(
            map(
                normal,
                [
                    B,
                    B - A + 1,
                    seed,
                    image(seed, 0, 0, q, c),
                    image(seed, 0, 1, q, c),
                    image(seed, 1, 0, q, c),
                ],
            )
        )
    )
    ncurves = len(polynomials)
    for p in polynomials:
        require(sp.degree(p, B) > 0, "sp.degree(p, B) > 0")
        require(len(sp.factor_list(p)[1]) == 1, "len(sp.factor_list(p)[1]) == 1")
        require(sp.factor_list(p)[1][0][1] == 1, "sp.factor_list(p)[1][0][1] == 1")
    index = {p: i for i, p in enumerate(polynomials)}
    edges = {}
    for i, p in enumerate(polynomials):
        for e, delta in product((0, 1), repeat=2):
            target = image(p, e, delta, q, c)
            if target in index:
                edges[i, e, delta] = index[target]
    word = [0] * ncurves + [1] + [0] * ncurves
    current = set(range(ncurves))
    sizes = [len(current)]
    for e in word:
        current = {
            edges[i, e, delta]
            for i in current
            for delta in (0, 1)
            if (i, e, delta) in edges
        }
        sizes.append(len(current))
    require(not current, "not current")
    states = set()
    for p in range(-9, 10, 2):
        for d in (1, 3, 5, 7):
            b = F(p, d)
            states.add((b * b, b))
    for p in (1, 3, 5, 7, 9):
        for d in (1, 3, 5, 7, 9):
            a = F(p, d)
            states.add((a, F(0)))
            states.add((a, a - 1))
    for state in tuple(states):
        for e in (0, 1):
            target, _ = step(state, e, q, c)
            if any(
                (
                    p.subs(
                        {
                            A: sp.Rational(target[0].numerator, target[0].denominator),
                            B: sp.Rational(target[1].numerator, target[1].denominator),
                        }
                    )
                    == 0
                    for p in polynomials
                )
            ):
                states.add(target)
    literal_count = 0
    actual_steps = 0
    for start in sorted(states):
        pair = literal_pair(start, word, q, c)
        if pair is None:
            continue
        x, y = pair
        state = start
        possible = {
            i
            for i, p in enumerate(polynomials)
            if p.subs(
                {
                    A: sp.Rational(state[0].numerator, state[0].denominator),
                    B: sp.Rational(state[1].numerator, state[1].denominator),
                }
            )
            == 0
        }
        require(possible, "possible")
        for e in word:
            require(
                x > 0 and y > 0 and (x % 2 == e), "x > 0 and y > 0 and (x % 2 == e)"
            )
            require(y == state[0] * x + state[1], "y == state[0] * x + state[1]")
            state, delta = step(state, e, q, c)
            require(delta == y % 2, "delta == y % 2")
            x = (q * x + c) // 2 if e else x // 2
            y = (q * y + c) // 2 if delta else y // 2
            possible = {edges[i, e, delta] for i in possible if (i, e, delta) in edges}
            require(y == state[0] * x + state[1], "y == state[0] * x + state[1]")
            actual_steps += 1
        require(not possible, "not possible")
        literal_count += 1
    eigencharacter_tests = 0
    for length in range(1, 8):
        for outputs in product((0, 1), repeat=length):
            qcount = sum(outputs)
            if not qcount:
                continue
            chars = {
                (qcount * (i + j), -length * j) for i in range(7) for j in range(7 - i)
            }
            require(len(chars) == 28, "len(chars) == 28")
            eigencharacter_tests += 1
    vertical_start = (F(1), F(2 ** len(word)))
    vertical_pair = literal_pair(vertical_start, word, q, c)
    require(vertical_pair is not None, "vertical_pair is not None")
    vx, vy = vertical_pair
    vertical_state = vertical_start
    for e in word:
        require(
            vy == vertical_state[0] * vx + vertical_state[1],
            "vy == vertical_state[0] * vx + vertical_state[1]",
        )
        vertical_state, delta = step(vertical_state, e, q, c)
        require(delta == e, "delta == e")
        require(
            vertical_state[0] == 1 and vertical_state[1] != 0,
            "vertical_state[0] == 1 and vertical_state[1] != 0",
        )
        vx = (q * vx + c) // 2 if e else vx // 2
        vy = (q * vy + c) // 2 if delta else vy // 2
    require(vy == vx + vertical_state[1], "vy == vx + vertical_state[1]")
    return dict(
        q=q,
        c=c,
        curves=list(map(str, polynomials)),
        generic_edges=[
            dict(start=i, input=e, output=d, target=j)
            for (i, e, d), j in sorted(edges.items())
        ],
        generic_killing_word="".join(map(str, word)),
        possible_curve_counts=sizes,
        sampled_rational_states=len(states),
        literal_pairs=literal_count,
        literal_steps=actual_steps,
        zero_cycle_character_tests=eigencharacter_tests,
        vertical_word_witness=dict(
            length=len(word),
            start_intercept=str(vertical_start[1]),
            end_intercept=str(vertical_state[1]),
        ),
    )


def main():
    result = [run(q, c) for q, c in ((3, 1), (3, -1), (5, 1))]
    output_path("algebraic_cover.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            [
                {
                    key: row[key]
                    for key in (
                        "q",
                        "c",
                        "generic_killing_word",
                        "possible_curve_counts",
                        "sampled_rational_states",
                        "literal_pairs",
                        "literal_steps",
                        "zero_cycle_character_tests",
                    )
                }
                for row in result
            ],
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

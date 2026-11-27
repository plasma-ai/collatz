"""Exact first tests for the word-complete transport repairs.

This is exploratory author evidence, not an infinite coverage certificate.
No source is asserted divergent. Finite ordinary lifts test the local algebra.
"""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def require(condition, message):
    """Keep mathematical checks active under python -O."""
    if not condition:
        raise ValueError(message)


def output_path(name):
    target = Path(__file__).resolve().parents[1] / "output" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


def step(state, e, multiplier=3, constant=1):
    a, b = state
    require(
        a > 0 and a.numerator % 2 and a.denominator % 2,
        "a > 0 and a.numerator % 2 and a.denominator % 2",
    )
    require(b.denominator % 2, "b.denominator % 2")
    delta = (e + b.numerator) % 2
    aa = a * F(multiplier) ** (delta - e)
    bb = (multiplier**delta * b + constant * delta - constant * aa * e) / 2
    require(
        aa.denominator % 2 and bb.denominator % 2,
        "aa.denominator % 2 and bb.denominator % 2",
    )
    return ((aa, bb), delta)


def follow(state, word, multiplier=3, constant=1):
    out = []
    for e in word:
        state, delta = step(state, int(e), multiplier, constant)
        out.append(str(delta))
    return (state, "".join(out))


def val2(x):
    x = F(x)
    require(x, "x")
    a, b = (abs(x.numerator), x.denominator)
    return (a & -a).bit_length() - (b & -b).bit_length()


def poly_image(coefficients, e, delta, multiplier=3, constant=1):
    """Coefficients of B' as a polynomial in A'."""
    factor = F(multiplier) ** (delta - e)
    out = [
        F(multiplier**delta, 2) * value / factor**i
        for i, value in enumerate(coefficients)
    ]
    out += [F(0)] * max(0, 2 - len(out))
    out[0] += F(constant * delta, 2)
    out[1] -= F(constant * e, 2)
    return out


def polynomial_tests():
    tests = 0
    for multiplier, constant in ((3, 1), (3, -1), (5, 1)):
        for degree in (2, 3, 4):
            coefficients = [F(i + 1, 3 ** (i + 1)) for i in range(degree + 1)]
            for e, delta in product((0, 1), repeat=2):
                result = poly_image(coefficients, e, delta, multiplier, constant)
                require(
                    val2(result[-1]) == val2(coefficients[-1]) - 1,
                    "val2(result[-1]) == val2(coefficients[-1]) - 1",
                )
                require(
                    result[-1]
                    == coefficients[-1]
                    * F(multiplier) ** (degree * e - (degree - 1) * delta)
                    / 2,
                    "result[-1] == coefficients[-1] * F(multiplier) ** (degree * e - (degree - 1) * delta) / 2",
                )
                tests += 1
        for r, s in ((F(0), F(0)), (F(2, 3), F(-5, 9)), (F(-2), F(4))):
            for e, delta in product((0, 1), repeat=2):
                result = poly_image([s, r], e, delta, multiplier, constant)
                require(
                    result[1] == (multiplier**e * r - constant * e) / 2,
                    "result[1] == (multiplier ** e * r - constant * e) / 2",
                )
                tests += 1
    return tests


def one_counter_tests():
    rows = []
    for multiplier, constant in ((3, 1), (3, -1), (5, 1)):
        a, b = (F(1, 9), F(1))
        first01 = (multiplier * b + constant - 2 * constant * a) / 4
        first10 = (multiplier * b - constant * a + 2 * constant) / 4
        require(
            first01 - first10 == -F(constant, 4) * (a + 1),
            "first01 - first10 == -F(constant, 4) * (a + 1)",
        )
        up_inverse = (F(1, multiplier), F(-constant, multiplier))
        down_inverse = (F(multiplier), F(constant))
        require(
            step(up_inverse, 0, multiplier, constant)[0] == (F(1), F(0)),
            "step(up_inverse, 0, multiplier, constant)[0] == (F(1), F(0))",
        )
        require(
            step(down_inverse, 1, multiplier, constant)[0] == (F(1), F(0)),
            "step(down_inverse, 1, multiplier, constant)[0] == (F(1), F(0))",
        )
        rows.append(
            {
                "M": multiplier,
                "c": constant,
                "identity_up_preimage": list(map(str, up_inverse)),
                "identity_down_preimage": list(map(str, down_inverse)),
            }
        )
    return rows


def third_depth_test():
    states = {(F(13, 9), F(-25, 9)), (F(13, 27), F(-34, 27))}
    result = {}
    for depth in range(1, 13):
        rows = []
        for state in sorted(states):
            target, word = follow(state, "1" * depth + "0")
            rows.append(
                {
                    "start": list(map(str, state)),
                    "target": list(map(str, target)),
                    "word": word,
                    "in_states": target in states,
                }
            )
        result[str(depth)] = rows
    accepted = [
        int(d) for d, rows in result.items() if all((row["in_states"] for row in rows))
    ]
    require(accepted == [2, 3], "accepted == [2, 3]")
    return {"accepted_depths_through_12": accepted, "transitions": result}


def literal_lifts():
    checked = 0
    for multiplier, constant in ((3, 1), (3, -1), (5, 1)):
        for n in range(3, 60):
            m = max(1, n // 2)
            x, y = (n, m)
            state = (F(1), F(m - n))
            for _ in range(40):
                require(y == state[0] * x + state[1], "y == state[0] * x + state[1]")
                e = x % 2
                state, delta = step(state, e, multiplier, constant)
                require(delta == y % 2, "delta == y % 2")
                x = (multiplier * x + constant) // 2 if e else x // 2
                y = (multiplier * y + constant) // 2 if delta else y // 2
                require(x > 0 and y > 0, "x > 0 and y > 0")
                checked += 1
    return checked


def reset_increment_test():
    gamma = F(2, 3) ** 12 / 4
    rows = []
    for r in range(13):
        y = 2**r - 1 if r else 2
        p = F(2, 7)
        initial = F(y + 1) / p + gamma / p
        for e in [1] * r + [0]:
            require(y % 2 == e, "y % 2 == e")
            y = (3 * y + 1) // 2 if e else y // 2
            p *= F(3, 2) if e else F(1, 2)
        increment = F(y + 1) / p + gamma / p - initial
        predicted = ((1 + 2 * gamma) * F(2, 3) ** r - gamma) / F(2, 7)
        require(
            increment == predicted and increment > 0,
            "increment == predicted and increment > 0",
        )
        rows.append({"r": r, "increment": str(increment)})
    return rows


def depth_deleted_source():

    def t(x):
        return (3 * x + 1) // 2 if x % 2 else x // 2

    def d(x):
        return val2(F(x + 1))

    rows = []
    for r in (3, 5, 7, 9, 15, 31):
        m = (2 ** (r + 2) - 5) // 3
        n = 2 * m + 1
        x2, y2 = (t(t(n)), t(t(m)))
        x4 = t(t(x2))
        require(d(n) == 2 and d(m) == 1, "d(n) == 2 and d(m) == 1")
        require((n + 1) // 4 == (m + 1) // 2, "(n + 1) // 4 == (m + 1) // 2")
        require(y2 == 2**r - 1 and d(x2) == 0, "y2 == 2 ** r - 1 and d(x2) == 0")
        require(
            x4 == 3 * 2 ** (r - 1) - 1 and d(x4) == r - 1,
            "x4 == 3 * 2 ** (r - 1) - 1 and d(x4) == r - 1",
        )
        require(
            (x4 + 1) // 2 ** d(x4) == 3 < (n + 1) // 4,
            "(x4 + 1) // 2 ** d(x4) == 3 < (n + 1) // 4",
        )
        rows.append(
            {
                "r": r,
                "n": n,
                "m": m,
                "x2": x2,
                "y2": y2,
                "scope": "not a global stable minimum: x4 has smaller odd part",
            }
        )
    return rows


def pointwise_clock_edges():
    rows = []
    for n in (4, 6, 10):
        y = n - 1
        target = n // 2 - 1
        k = 0
        while y != target:
            y = (3 * y + 1) // 2 if y % 2 else y // 2
            k += 1
            require(k < 100, "k < 100")
        require(k > 1, "k > 1")
        rows.append(
            {
                "x": n,
                "y": n - 1,
                "x_next": n // 2,
                "y_next": target,
                "output_advance": k,
            }
        )
    return rows


def h2_formal_prefix():
    words = ["".join(w) for length in range(1, 6) for w in product("01", repeat=length)]
    tape = ""
    anchors = []
    for i, word in enumerate(words, 1):
        anchors.append(len(tape))
        tape += "1110" + "110" * (i * i + 2) + word + "0"
    depth = [0] * (len(tape) + 1)
    for j in range(len(tape) - 1, -1, -1):
        depth[j] = depth[j + 1] + 1 if tape[j] == "1" else 0
    envelope = 0
    anchor_set = set(anchors)
    checked = 0
    for j in range(len(tape) - 1, -1, -1):
        envelope = max(3 * depth[j], envelope - 2)
        if j in anchor_set:
            require(depth[j] == 3 and envelope == 9, "depth[j] == 3 and envelope == 9")
            checked += 1
    require(checked == len(words), "checked == len(words)")
    return {
        "enumerated_words": len(words),
        "prefix_length": len(tape),
        "checked_depth_three_anchors": checked,
        "scope": "formal tape only; no infinite ordinary positive integer realizer",
    }


def main():
    report = {
        "polynomial_coefficient_identities": polynomial_tests(),
        "one_counter_controls": one_counter_tests(),
        "third_depth": third_depth_test(),
        "literal_affine_steps": literal_lifts(),
        "reset_increments": reset_increment_test(),
        "depth_deleted_source": depth_deleted_source(),
        "pointwise_clock_edges": pointwise_clock_edges(),
        "formal_h2": h2_formal_prefix(),
    }
    path = output_path("first_tests.json")
    path.write_text(json.dumps(report, indent=2) + "\n")
    print(
        json.dumps(
            {key: value for key, value in report.items() if key != "third_depth"}
        )
    )


if __name__ == "__main__":
    main()

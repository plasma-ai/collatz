"""Exact first tests for finite algebraic asynchronous companions.

This checks identities and finite ordinary histories, not the existence of
divergent orbits or the universal curve-rigidity argument. No assertions are
used, so the checks also run under Python -O.
"""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from math import factorial
import json


def require(value, message):
    if not value:
        raise RuntimeError(message)


def affine(word, multiplier=3, offset=1):
    a, b = Q(1), Q(0)
    for bit in word:
        a = a * (multiplier if bit == "1" else 1) / 2
        b = (multiplier * b + offset) / 2 if bit == "1" else b / 2
    return a, b


def compose(f, g):
    return f[0] * g[0], f[0] * g[1] + f[1]


def inverse(f):
    return 1 / f[0], -f[1] / f[0]


def commutator(f, g):
    return compose(compose(compose(f, g), inverse(f)), inverse(g))


def step(n, multiplier=3, offset=1):
    return (multiplier * n + offset) // 2 if n & 1 else n // 2


def realize(word):
    a, b = affine(word)
    modulus = 2 ** len(word)
    aa, bb = int(a * modulus), int(b * modulus)
    residue = (-bb * pow(aa, -1, modulus)) % modulus
    n = residue + modulus
    x = n
    for bit in word:
        require(x % 2 == int(bit), "wrong positive word realization")
        x = step(x)
    return n


def sq_pole(x):
    return (x + 1) ** 2 - 1


def check_square():
    # Four rational points suffice to check these degree-two identities;
    # the displayed coefficient computations are independently checked too.
    for x in [Q(-7, 3), Q(0), Q(1), Q(91, 8)]:
        require(sq_pole((3 * x + 1) / 2) == (9 * sq_pole(x) + 5) / 4,
                "square pole failed on 1 -> 11")
        require(sq_pole(x / 2) - sq_pole(x) / 4 == x / 2,
                "wrong even-step square-pole residual")
    f, g = affine("11"), affine("00")
    out_f, out_g = affine("1"), affine("0")
    ci, co = commutator(f, g), commutator(out_f, out_g)
    require(ci == (Q(1), Q(15, 16)), "wrong input commutator")
    require(co == (Q(1), Q(1, 4)), "wrong output commutator")
    forced_slope = co[1] / ci[1]
    require(forced_slope == Q(4, 15), "wrong forced translation slope")
    require(forced_slope * f[0] != out_f[0] * forced_slope,
            "root curve unexpectedly has a compatible affine slope")
    result = {
        "input_loops": ["11", "00"],
        "output_loops": ["1", "0"],
        "input_commutator": list(map(str, ci)),
        "output_commutator": list(map(str, co)),
        "forced_line_slope": str(forced_slope),
        "odd_loop_slope_residual": str(forced_slope * (f[0] - out_f[0])),
        "square_odd_identity": "R(T_1(x))=T_11(R(x)), R=(x+1)^2-1",
        "square_even_residual": "R(T_0(x))-T_00(R(x))=x/2",
    }
    controls = {}
    for multiplier, offset in [(3, 1), (3, -1), (5, 1)]:
        a, b = affine("11", multiplier, offset), affine("00", multiplier, offset)
        c, d = affine("1", multiplier, offset), affine("0", multiplier, offset)
        controls[f"{multiplier}x{offset:+d}"] = {
            "input_translation": str(commutator(a, b)[1]),
            "output_translation": str(commutator(c, d)[1]),
        }
    result["controls"] = controls
    return result


def check_asynchronous_b():
    maps = {2: (Q(17, 32), Q(-75, 32)),
            3: (Q(51, 64), Q(-133, 64))}
    lag = {2: 0, 3: 1}
    outputs = {2: "110", 3: "0111"}
    for d, e in product((2, 3), repeat=2):
        inp, out = "1" * d + "0", outputs[e]
        require(compose(maps[e], affine(inp)) == compose(affine(out), maps[d]),
                "incorrect block conjugacy")
        require(len(out) - len(inp) == lag[e] - lag[d], "bad clock coboundary")
        require(out.count("1") - inp.count("1") == lag[e] - lag[d],
                "bad odd-count coboundary")
    histories, edges, unequal_edges = 0, 0, 0
    samples = []
    for core in product((2, 3), repeat=8):
        depths = core + (2, 2)
        inp = "".join("1" * d + "0" for d in depths)
        n = realize(inp)
        a, b = maps[core[0]]
        m = a * n + b
        require(m.denominator == 1 and 0 < m < n, "unpaid original source")
        m = int(m)
        xs, ys = n, m
        input_time = output_time = input_ones = output_ones = 0
        for i, d in enumerate(core):
            e = depths[i + 1]
            a, b = maps[d]
            require(ys == a * xs + b, "wrong companion at cut")
            iw, ow = "1" * d + "0", outputs[e]
            for bit in iw:
                require(xs % 2 == int(bit), "wrong input branch")
                xs = step(xs)
            for bit in ow:
                require(ys % 2 == int(bit), "wrong output branch")
                ys = step(ys)
            input_time += len(iw)
            output_time += len(ow)
            input_ones += iw.count("1")
            output_ones += ow.count("1")
            require(output_time - input_time == lag[e] - lag[core[0]],
                    "wrong cumulative clock lag")
            require(output_ones - input_ones == lag[e] - lag[core[0]],
                    "wrong cumulative count lag")
            a, b = maps[e]
            require(ys == a * xs + b, "wrong end companion")
            unequal_edges += len(iw) != len(ow)
            edges += 1
        histories += 1
        if len(samples) < 3 or core == (3,) * 8:
            samples.append({"depths": list(core), "n": n, "m": m,
                            "last_x": xs, "last_y": ys,
                            "input_time": input_time, "output_time": output_time})
    return {"histories": histories, "edges": edges, "unequal_clock_edges": unequal_edges,
            "samples": samples}


def check_periodic_centers():
    # A word's affine fixed point is its actual periodic 2-adic seed.
    # Check the congruences without replacing it by a positive integer orbit.
    checked = 0
    for length in range(1, 10):
        for bits in product("01", repeat=length):
            word = "".join(bits)
            a, b = affine(word)
            p = b / (1 - a)
            require(p.denominator % 2 == 1, "even fixed-point denominator")
            for power in (1, 2, 3):
                repeated = word * power
                aa, bb = affine(repeated)
                modulus = 2 ** len(repeated)
                residue = (p.numerator * pow(p.denominator, -1, modulus)) % modulus
                require((int(aa * modulus) * residue + int(bb * modulus)) % modulus == 0,
                        "periodic fixed point not in its word cylinder")
                x = residue
                for bit in repeated:
                    require(x % 2 == int(bit), "fixed-point parity prefix incorrect")
                    x = step(x)
                checked += 1
    # Distinct return centers force the translation step of the argument.
    f, g = affine("110"), affine("1110")
    require(f[1] / (1 - f[0]) == -5, "wrong 110 center")
    require(g[1] / (1 - g[0]) == Q(-19, 11), "wrong 1110 center")
    require(commutator(f, g) == (Q(1), Q(-9, 32)), "wrong mixed-depth translation")
    return {"word_power_checks": checked, "mixed_depth_centers": ["-5", "-19/11"],
            "mixed_depth_translation": "-9/32"}


def check_resultants_and_height():
    import sympy as sp

    X, Y = sp.symbols("X Y")
    P = X - Y**2 - 2 * Y
    Q_even = X - Y**2 - 4 * Y
    resultant = sp.resultant(P, Q_even, Y)
    require(resultant == -4 * X, "wrong square-root even-edge resultant")
    fixtures = 0
    for m in range(1, 257):
        x, y = m * (m + 2), m
        while y % 2:
            require(x % 2 == 1 and step(x) % 2 == 1, "wrong root odd pair")
            x, y = step(step(x)), step(y)
            require(x == y * (y + 2), "root relation failed before first even bit")
        require(x % 4 == 0, "root even input is not 00")
        xx, yy = step(step(x)), step(y)
        require(yy * (yy + 2) - xx == y // 2 > 0,
                "square-root failure not paid at the actual first even bit")
        fixtures += 1

    words = ["0", "1", "00", "11", "110", "1110"]
    polynomials = [P, Y - 2 * X - 3, Y**2 + X * Y - X**3 + 5]
    height_checks = 0
    resultant_checks = 0
    for polynomial in polynomials:
        D = sp.Poly(polynomial, X, Y).total_degree()
        H = sum(abs(int(c)) for c in sp.Poly(polynomial, X, Y).coeffs())
        for iw, ow in product(words, repeat=2):
            ai, bi = affine(iw)
            ao, bo = affine(ow)
            Li, Lo = len(iw), len(ow)
            clear = 2 ** (D * (Li + Lo))
            changed = sp.Poly(sp.expand(clear * polynomial.subs({
                X: sp.Rational(ai.numerator, ai.denominator) * X + sp.Rational(bi.numerator, bi.denominator),
                Y: sp.Rational(ao.numerator, ao.denominator) * Y + sp.Rational(bo.numerator, bo.denominator),
            }, simultaneous=True)), X, Y)
            require(all(c.q == 1 for c in changed.coeffs()), "uncleared denominator")
            B = H * 6 ** (D * (Li + Lo))
            require(sum(abs(int(c)) for c in changed.coeffs()) <= B, "edge height bound failed")
            rr = sp.Poly(sp.resultant(polynomial, changed.as_expr(), Y), X)
            bound = factorial(2 * D) * B ** (2 * D)
            require(sum(abs(int(c)) for c in rr.coeffs()) <= bound, "resultant height bound failed")
            height_checks += 1
            resultant_checks += not rr.is_zero
    return {"first_even_resultant": str(resultant), "positive_root_fixtures": fixtures,
            "edge_height_checks": height_checks, "nonzero_resultants": resultant_checks,
            "bound": "x > 1+(2D)! [H*6^(D*(L_in+L_out))]^(2D) forces an exact curve identity"}


def check_positive_offsets():
    x, y = 8, 25
    a, b = Q(3), Q(1)
    values = []
    for _ in range(4):
        delta = b + 1 - a
        require(y == a * x + b and b > 0 and delta < 0,
                "positive offset / negative pole-gap fixture failed")
        values.append({"x": x, "y": y, "a": str(a), "b": str(b), "delta": str(delta)})
        eps, tau = x % 2, y % 2
        anew = a * Q(3) ** (tau - eps)
        bnew = (3**tau * b + tau - anew * eps) / 2
        x, y = step(x), step(y)
        a, b = anew, bnew
    # This is only a finite compatible witness, not a divergent source.
    return values


def main():
    result = {"square_and_root_first_tests": check_square(),
              "literal_asynchronous_B": check_asynchronous_b(),
              "periodic_center_checks": check_periodic_centers(),
              "resultant_and_original_integer_tests": check_resultants_and_height(),
              "positive_offset_negative_gap": check_positive_offsets(),
              "scope": "Exact finite tests; the universal rigidity and H2 transfer require the written proof."}
    destination = Path(__file__).resolve().parents[1] / "output" / "asynchronous_companions.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

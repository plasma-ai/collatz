"""Exact binary enumeration and checks of fractional-digit counterexamples."""

from fractions import Fraction as F
from itertools import combinations
import json

import flint
import z3

from binary_cones import solve
from common import BASE, require
from finite import alpha_gamma

RATIOS = ((9, 8, 3), (243, 128, 106), (2187, 2048, 139))


def solver_for(parameters):
    d, a, b, c = parameters
    e = [z3.Bool(f"e_{i}") for i in range(3 * d)]
    solver = z3.Solver()
    solver.set(timeout=3000, random_seed=0)
    for i in range(2 * d):
        solver.add(
            z3.PbEq(
                [
                    (e[i + d], 1),
                    (e[i + a], 1),
                    (z3.Not(e[i + b]), 1),
                    (z3.Not(e[i + c]), 1),
                    (z3.Not(e[i]), 1),
                ],
                3,
            )
        )
    solver.add(z3.Or(e[:d]))
    return solver, e


def polynomial(parameters):
    d, a, b, c = parameters
    f = [0] * (d + 1)
    f[0], f[d], f[a], f[b], f[c] = -1, 1, 1, -1, -1
    return f


def fractional_and_empty():
    inputs = json.loads((BASE / "assets/fractional_digits.json").read_text())
    require(len(inputs) == 5, "five specified interval-digit counterexamples")
    for record in inputs:
        p, q, lower = (record[key] for key in ("p", "q", "lower"))
        parameters = record["parameters"]
        d = parameters[0]
        f = polynomial(parameters)
        w = list(map(F, record["digits"]))
        require(
            len(w) == 3 * d and all(0 <= x <= 1 for x in w),
            "fractional digits in the closed unit interval",
        )
        require(
            all(sum(f[j] * w[i + j] for j in range(d + 1)) == 0 for i in range(2 * d)),
            "exact fractional digit contacts",
        )
        alpha, gamma = alpha_gamma(f, w, p, q)
        source = -F(gamma, alpha)
        require(source >= lower, "zero reading exceeds native initial bound")
        states = [source]
        for digit in w:
            states.append((p * states[-1] + (p - q) * digit) / q)
        require(all(x > 0 for x in states), "all fractional states positive")
        require(
            all(
                sum(f[j] * states[i + j] for j in range(d + 1)) == 0
                for i in range(2 * d + 1)
            ),
            "all fractional state contacts",
        )
        scale = F(lower, source)
        require(all(0 <= scale * x <= 1 for x in w), "scaled digit bounds")
        require(
            any((scale * x).denominator != 1 for x in states),
            "scaled source bound does not supply integer endpoints",
        )
        binary = solve(p, q, lower, parameters)
        require(
            binary["binary_counts"][-1] == 1,
            "complete binary enumeration contains only zero",
        )
    control = solve(2187, 2048, 139, [9, 6, 1, 4])
    require(
        control["binary_counts"][-1] == 6 and len(control["positive"]) == 5,
        "occupied binary control has five positive readings",
    )
    require(
        F(control["maximum_source"])
        == F(141342017679791077014095527936, 50429095204865091494101063253),
        "exact maximum of the occupied control",
    )
    count = 0
    for block in json.loads((BASE / "assets/empty_cones.json").read_text()):
        for parameters in block["parameters"]:
            solver, _ = solver_for(parameters)
            require(solver.check() == z3.unsat, "nonzero cone is empty")
            count += 1
    require(count == 100, "all original empty-cone inputs audited")


def census(extended=False):
    tested = occupied = words = 0
    maximum = F(0)
    for d in range(19, 27) if extended else range(4, 19):
        for b, c in combinations(range(1, d), 2):
            for a in range(1, d):
                if a in (b, c):
                    continue
                parameters = [d, a, b, c]
                f = polynomial(parameters)
                alphas = [
                    sum(f[j] * p**j * q ** (d - j) for j in range(d + 1))
                    for p, q, _ in RATIOS
                ]
                if extended and all(value >= 0 for value in alphas):
                    continue
                tested += 1
                solver, e = solver_for(parameters)
                local = 0
                while True:
                    result = solver.check()
                    require(result != z3.unknown, "binary census returns a decision")
                    if result == z3.unsat:
                        break
                    require(local < 128, "binary census model cap not exhausted")
                    model = solver.model()
                    w = [
                        int(z3.is_true(model.eval(v, model_completion=True))) for v in e
                    ]
                    require(any(w[:d]), "nonzero initial state")
                    require(
                        all(
                            sum(f[j] * w[i + j] for j in range(d + 1)) == 0
                            for i in range(2 * d)
                        ),
                        "binary recurrence equations",
                    )
                    H = [[w[i + j] for j in range(d)] for i in range(2 * d + 1)]
                    require(flint.fmpz_mat(H).rank() == d, "occupied cone full rank")
                    for p, q, lower in RATIOS:
                        alpha, gamma = alpha_gamma(f, w, p, q)
                        require(alpha != 0, "nonzero geometric reading denominator")
                        source = -F(gamma, alpha)
                        require(source < lower, "occupied reading below native bound")
                        if p in (9, 243):
                            require(source < 0, "first two native readings negative")
                        else:
                            maximum = max(maximum, source)
                    local += 1
                    solver.add(z3.Or([e[i] != bool(w[i]) for i in range(d)]))
                occupied += bool(local)
                words += local
        print("Binary census through degree", d, "tested", tested, flush=True)
    if extended:
        require(
            (tested, occupied, words) == (8710, 0, 0),
            "complete sign-selected degree 19 through 26 census",
        )
    else:
        require(
            (tested, occupied, words) == (9180, 18, 69),
            "complete degree 4 through 18 census",
        )
        require(
            maximum == F(141342017679791077014095527936, 50429095204865091494101063253),
            "exact maximum over all occupied words",
        )
    return dict(tested=tested, occupied=occupied, words=words, maximum=str(maximum))

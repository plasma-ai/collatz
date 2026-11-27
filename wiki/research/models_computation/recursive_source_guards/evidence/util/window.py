"""Exact terminal windows and periodic-return checks, with no huge 3**A.

The finite input domains and expected native words are retained in assets.
Every output is recomputed. Cap exhaustion fails, never certifies absence.
"""

import json
from collections import Counter, deque
from fractions import Fraction as F
from pathlib import Path

from tools import Checker

CHECKER = Checker(quiet=True)
ASSETS = Path(__file__).resolve().parents[1] / "assets"
N0, DN = 181549864782, 188286357654
A0, DA = 2 * N0 // 3 + 2, 2 * DN // 3


def require(condition, name):
    if not CHECKER.check(name, bool(condition)):
        raise RuntimeError(name)


def native(y, constant, steps, d=0):
    modulus = 1 << (steps + 4)
    z = (pow(3, d, modulus) * y + constant) % modulus
    odd = 0
    states, bits = [(odd, constant)], []
    for i in range(steps):
        bit = z & 1
        bits.append(bit)
        if bit:
            odd += 1
            constant = 3 * constant + (1 << i)
            z = (3 * z + 1) // 2
        else:
            z //= 2
        states.append((odd, constant))
    return states, bits


def first_hit(y, steps):
    source, sbits = native(y, -10, steps)
    best = None
    for d in range(-steps, steps + 1):
        companion, cbits = native(y, -1, steps, d)
        for t, ((o, c), (p, q)) in enumerate(zip(source, companion)):
            if best is not None and t >= best["t"]:
                break
            if c == q and o == d + p:
                require(t > 0, "distinct initial constants")
                e = d + companion[t - 1][0] - source[t - 1][0]
                defect = (F(companion[t - 1][1]) - F(3)**e * source[t - 1][1]) / 2**(t - 1)
                best = dict(t=t, d=d, o=o, p=p, c=c,
                            source_word="".join("O" if b else "E" for b in sbits[:t]),
                            companion_word="".join("O" if b else "E" for b in cbits[:t]),
                            gate=[e, str(defect), sbits[t - 1]],
                            last_source_odd=max(i for i, b in enumerate(sbits[:t]) if b))
                break
    return best


def affine(word, constant):
    odd = 0
    for i, letter in enumerate(word):
        require(letter in "EO", "word alphabet")
        if letter == "O":
            odd += 1
            constant = 3 * constant + 2**i
    return odd, constant


def rational_step(x):
    require(x.denominator % 2 == 1, "odd rational denominator")
    return (3 * x + 1) / 2 if x.numerator % 2 else x / 2


def rank(x):
    while x % 2 == 0:
        x //= 2
    value, v = x + 1, 0
    while value % 3 == 0:
        value //= 3
        v += 1
    return value * 2**v


def window_checks(data):
    require(3**53 > 2**84 and 3**63 < 2**100 and 6**100 < 2**259,
            "exact logarithmic bounds")
    margin = F(56, 53) - 1 - F(19583, 350000)
    require(margin == F(data["window"]["exact_N_margin"]) > 0, "positive rank separation")
    require(F(168, 53) - 1 - F(148, 100) == F(914, 1325), "rank separation constant")
    require(DA % 8 == 4 and rank(4) == 2 and rank(4) != 5, "normalization and exponent step")
    for j, expected, next_odd in [(0, data["window"]["j0_hit"], 229),
                                  (8, data["exit"]["hit"], 537)]:
        A = A0 + DA * j
        t = expected["t"]
        y = pow(3, A, 1 << (t + 4))
        require(first_hit(y, t) == expected, f"complete first-match certificate j={j}")
        require(affine(expected["source_word"], -10) == (expected["o"], expected["c"]),
                "source affine composition")
        require(affine(expected["companion_word"], -1) == (expected["p"], expected["c"]),
                "companion affine composition")
        require(expected["o"] == expected["d"] + expected["p"], "matching coefficient")
        require(expected["gate"] == [-1, "-1/3", 0], "second absorption gate")
        _, bits = native(pow(3, A, 1 << (next_odd + 5)), -10, next_odd + 1)
        require(next(i for i in range(t, next_odd + 1) if bits[i]) == next_odd,
                "next odd checkpoint")
        guard = 1 << (t - 4)
        for multiplier in [1, 3]:
            lifted = pow(3, A + DA * guard * multiplier, 1 << (t + 4))
            require(native(lifted, -10, t)[1] == bits[:t], "full word guard lift")
        half = pow(3, A + DA * (guard // 2), 1 << (t + 4))
        require(native(half, -10, t)[1] != bits[:t], "half guard changes source word")
        strong = 1 << (next_odd - 3)
        lifted = pow(3, A + DA * strong, 1 << (next_odd + 5))
        require(native(lifted, -10, next_odd + 1)[1] == bits, "strengthened odd-checkpoint guard")
        N = N0 + DN * j
        require(next_odd < N // 35 and A + t < N - 3 and A - t > 1,
                "window and original-rank inequalities")
    require(226 + 228 < N0 // 35, "even-alias counterexample in window")
    require((4 * pow(3, A0 - 4, 3) - 1) % 3 == 2, "even alias not a pure ternary power")
    require(F(1) - F(4, 3) == -F(1, 3) and 4 // 2 == (3 + 1) // 2,
            "positive second-gate calibration")
    exit_data = data["exit"]
    A = A0 + DA * exit_data["j"]
    require(A == exit_data["A"], "exit exponent")
    residue = (35 * pow(3, A, 512) - 363) % 512
    require(residue == 256, "exact first exit valuation eight")
    states, bits = native(pow(3, A, 1 << 13), -10, 9)
    require("".join("O" if b else "E" for b in bits) == exit_data["exit_word"], "native exit word")
    require(list(states[9]) == exit_data["exit_state"], "exact exit affine state")


def cycle_checks(data):
    for row in data["window"]["rational_cycles"]:
        k, bits = row["k"], row["bits"]
        den = 3**k - 2**(k + 1)
        x = -F(3**k - 2**k, den)
        y, z = x + 10, x
        require(str(x) == row["x"] and str(y) == row["Y"] and 0 < y < 9, "rational cycle input")
        for i in range(k + 1):
            require(z.numerator % 2 == int(i < k), "native negative-cycle letter")
            z = rational_step(z)
            require(z < -1, "cycle remains below grammar floor")
        require(z == x and row["period"] == k + 1, "exact negative cycle return")
        a = 2
        for r in range(4, bits):
            mod = 1 << (r + 1)
            want = y.numerator * pow(y.denominator, -1, mod) % mod
            if pow(3, a, mod) != want:
                a += 1 << (r - 2)
            require(pow(3, a, mod) == want, "exact binary exponent lift")
        jmod = 1 << (bits - 4)
        j = ((a - A0) // 4 * pow(DA // 4, -1, jmod)) % jmod
        require(a == row["A_residue"] and j == row["original_j"], "retained original lift")
        mod = 1 << bits
        ym = y.numerator * pow(y.denominator, -1, mod) % mod
        require(pow(3, A0 + DA * j, mod) == ym, "actual original power residue")
        states, word = native(ym, -10, bits)
        require(all(c < -(1 << t) for t, (_, c) in enumerate(states)), "all lifted constants below floor")
        require(all(b == int(i % (k + 1) < k) for i, b in enumerate(word)), "whole lifted native word")
    for row in data["periodic"]:
        length, cap = row["period"], row["cap"]
        x = F(65, 2**length - 81)
        y = x + 10
        require(str(x) == row["source_fixed_point"] and str(y) == row["Y"], "positive periodic input")
        mod = 1 << (cap + 4)
        ym = y.numerator * pow(y.denominator, -1, mod) % mod
        hit = first_hit(ym, cap)
        states, bits = native(ym, -10, cap)
        require(all(b == int(i % length < 4) for i, b in enumerate(bits)), "positive native period")
        require(next((t for t, (_, c) in enumerate(states) if c >= 0), None) == row["first_nonnegative"],
                "first nonnegative constant")
        require((None if hit is None else [hit["t"], hit["d"]]) == row["first_hit"],
                "complete finite periodic compiler")


def return_checks(data):
    X, Y = F(13, 35), F(363, 35)
    rows = []
    for d in range(-80, 81):
        y, x = F(3)**d * Y - 1, X
        p = o = 0
        seen = {}
        row = {"d": d}
        for t in range(20001):
            e = d + p - o
            if y == x:
                row.update(outcome="formal_merge" if e == 0 else "wrong_coefficient_merge", t=t, e=e)
                break
            key = (y, t % 8)
            if key in seen:
                old_t, old_p, old_o = seen[key]
                row.update(outcome="disjoint_cycle", t=t, period=t-old_t,
                           e_increment=(p-old_p)-(o-old_o), representative=str(y))
                break
            seen[key] = (t, p, o)
            p += y.numerator % 2
            o += x.numerator % 2
            y, x = rational_step(y), rational_step(x)
        else:
            raise RuntimeError("rational return cap exhausted; no conclusion")
        rows.append(row)
        y = F(3)**d * Y - 1
        defect = y - F(3)**d * X
        z, p, constant = y, 0, 0
        for i in range(8):
            if z.numerator % 2:
                p += 1
                constant = 3 * constant + 2**i
            z = rational_step(z)
        ep = d + p - 4
        dp = (F(3)**p * defect + constant - 65 * F(3)**ep) / 256
        require(dp == z - F(3)**ep * X, "eight-letter return against direct orbit")
    require(rows == data["return_cases"], "all-time finite-palette certificates")
    require(Counter(r["outcome"] for r in rows) == {"wrong_coefficient_merge": 18, "disjoint_cycle": 143},
            "all return inputs certified")
    require(max(r["t"] for r in rows) == 921, "latest all-time certificate")
    require(all(r["e"] != 0 and r["e"] % 12 == 0 for r in rows if "e" in r), "nonzero coefficient defects")
    require(next(k for k in range(1, 13) if pow(3, k, 35) == 1) == 12, "exact order modulo35")
    for e in [-12, 0, 60]:
        defect = (1 - F(3)**e) * X
        require((81 * defect + 65 - 65 * F(3)**e) / 256 == defect, "nonabsorbing fixed-state formula")
    guard = data["return_guard"]
    require(363 * pow(35, -1, 256) % 256 == guard["Y_residue"] == 25, "period-eight residue")
    require([j for j in range(16) if pow(3, A0 + DA * j, 256) == 25] == [8], "original entry guard")
    x = F(3**guard["calibration_A"] - 10)
    require(x == guard["calibration_start"], "small integer calibration start")
    for i in range(8):
        require(x.numerator % 2 == int(i < 4), "small integer calibration letter")
        x = rational_step(x)
    require(x == guard["calibration_end"], "small integer calibration endpoint")
    require(81 * 3 < 256 and 3**5 < 2**8, "conditional contracting-run inequalities")


def modular_checks(data):
    rows = []
    for modulus in [5, 7, 11, 13, 17, 19, 25, 35, 49, 121]:
        order, value = 1, 3 % modulus
        while value != 1:
            value = value * 3 % modulus
            order += 1
        starts = [(d, (10 * pow(3, d, modulus) - 1) % modulus, 0) for d in range(order)]
        queue, seen = deque((s, 0) for s in starts), set(starts)
        inv2, found = pow(2, -1, modulus), None
        while queue:
            (e, defect, phase), length = queue.popleft()
            if e == 0 and defect == 0:
                found = length
                break
            source_bit = int(phase < 4)
            for companion_bit in [0, 1]:
                ne = (e + companion_bit - source_bit) % order
                if source_bit == companion_bit:
                    nd = defect * inv2 if source_bit == 0 else (3 * defect + 1 - pow(3, e, modulus)) * inv2
                elif source_bit:
                    nd = (defect - pow(3, ne, modulus)) * inv2
                else:
                    nd = (3 * defect + 1) * inv2
                state = (ne, nd % modulus, (phase + 1) % 8)
                if state not in seen:
                    seen.add(state)
                    queue.append((state, length + 1))
        rows.append(dict(modulus=modulus, exponent_period=order,
                         first_overapproximate_hit=found, states_seen=len(seen)))
    require(rows == data["modular"], "odd-modulus overapproximation first tests")


def run(which="all"):
    data = json.loads((ASSETS / "window_inputs.json").read_text())
    window_checks(data)
    if which == "all":
        cycle_checks(data)
        return_checks(data)
        modular_checks(data)
    controls = json.loads((ASSETS / "control_cycles.json").read_text())
    require(len(controls) == 4, "four complete controls")
    for row in controls:
        cycle, a, b = row["cycle"], row["A"], row["B"]
        require(F(row["positive_mass"]) > 0, "control mass stays positive")
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            require(((a * x + b) // 2 if x % 2 else x // 2) == y, "complete native control cycle")
    require((3 * 3 + 1) // 2 % 2 == 1 and (3 * 3 - 1) // 2 % 2 == 0
            and (5 * 3 + 1) // 2 % 2 == 0, "literal plus-three OO guard")
    return CHECKER.finish()

"""Fully reduced actual-pair congruences and literal clock controls."""

from fractions import Fraction as F
from itertools import product
from math import gcd

from .core import (
    DEPOSITS,
    OUTPUTS,
    SOURCES,
    exit_length,
    guarded_source,
    native,
    orbit,
    rational_step,
    reduced,
    require,
    source_lift,
    valuation,
)


def literal_cylinders():
    checked, negative, integral = 0, None, None
    largest_slack = 0
    for code in product((0, 1), repeat=9):
        r = source_lift(code)
        guarded_source(r, code)
        z, y, k = r, (13 * r - DEPOSITS[code[0]]) // 128, 0
        for t in range(56):
            n, d, _ = reduced(z, y, k)
            a = F(n, d)
            require(d % 2 == 1 and gcd(abs(n), d) == 1, "complete reduction")
            require(a == z - F(128, 13) * F(3) ** k * y, "actual pair shadow")
            depth = 7 + valuation(y)
            require(valuation(z - a) == depth, "exact binary agreement length")
            if k < 0 and negative is None:
                negative = {
                    "source": r,
                    "clock": t,
                    "z": z,
                    "y": y,
                    "k": k,
                    "shadow": str(a),
                }
            if d == 1 and integral is None:
                integral = {"source": r, "clock": t, "shadow": str(a)}
            length = exit_length(a, t % 7)
            if length is not None and length < 63 - t:
                require(length >= depth, "exit respects actual source agreement")
                if (t + depth) % 7 != 2:
                    require(length == depth, "exact exit away from choice position")
                largest_slack = max(largest_slack, length - depth)
            b, e = int(z % 2 == 0), int(y % 2 == 0)
            zp, yp, kp = native(z), native(y), k + b - e
            nn, dd, _ = reduced(zp, yp, kp)
            require(
                F(nn, dd) == rational_step(a) - F(64, 13) * F(3) ** kp * (1 - e),
                "reduced next residue uses both actual branches",
            )
            require(
                valuation(yp) == (valuation(y) - 1 if e else valuation(y + 1) - 1),
                "literal even decrement or odd reset",
            )
            z, y, k = zp, yp, kp
            checked += 1
    require(checked == 28672, "all nine-symbol cylinders and 56 clocks")
    require(
        negative is not None and integral is not None, "sign and reduction controls"
    )
    require(largest_slack == 11, "finite switch-slack control")
    return {
        "clocks": checked,
        "negative_literal_k": negative,
        "integral_shadow": integral,
        "largest_observed_slack": largest_slack,
    }


def sharp_states():
    expected = {
        (58100, 7): (1, 4, "-340/13", 5, 12),
        (4333054444307495012356700, 63): (12, 2968996, "-380031316/13", 13, 20),
        (4333054444307495012356700, 70): (10, 5636452, "-721465684/13", 6, 13),
    }
    rows = []
    for r, code in SOURCES:
        guarded_source(r, code)
        output = (13 * r - DEPOSITS[int(code[0])]) // 128
        z, y, k = r, output, 0
        for t in range(7 * len(code)):
            if (output, t) in expected:
                n, d, _ = reduced(z, y, k)
                a = F(n, d)
                carry = F(3) ** k * y - F(13 * z - DEPOSITS[int(code[t // 7])], 128)
                depth, length = valuation(y), exit_length(a)
                require(
                    (k, carry, str(a), depth, length) == expected[output, t],
                    "unchanged sharp cancellation witness",
                )
                require(length < 7 * len(code) - t, "exit lies inside source guard")
                rows.append(
                    {
                        "source": r,
                        "output": output,
                        "clock": t,
                        "k": k,
                        "carry": str(carry),
                        "shadow": str(a),
                        "depth": depth,
                        "exit": length,
                    }
                )
            k += int(z % 2 == 0) - int(y % 2 == 0)
            z, y = native(z), native(y)
    require(len(rows) == 3, "all three sharp cancellations")
    direct = []
    for r, wanted in (
        (28, {5: (72, 9, 2, 9), 6: (108, 5, 3, 27)}),
        (448, {22: (1535, 4617, -1, 4), 39: (693, 81, 2, 36), 40: (347, 41, 2, 22)}),
    ):
        zs, oz = orbit(r, 41)
        ys, oy = orbit(r // 2, 40)
        for t, target in wanted.items():
            k = oz[t] - oy[t - 1]
            carry = F(3) ** k * ys[t - 1] - zs[t]
            require(
                (zs[t], ys[t - 1], k, carry) == target, "direct output clock is t-1"
            )
            direct.append(
                {
                    "source": r,
                    "source_clock": t,
                    "output_clock": t - 1,
                    "z": zs[t],
                    "y": ys[t - 1],
                    "k": k,
                    "carry": str(carry),
                }
            )
    return {"sharp": rows, "direct": direct}


def forcing_and_resets():
    rows = []
    for output in OUTPUTS:
        values, counts = orbit(output, 200)
        total, multiplicative = F(output), F(output)
        for t, y in enumerate(values[:-1]):
            if y % 2:
                total += F(2**t, 3 ** counts[t])
                multiplicative *= F(y + 1, y)
            require(
                total
                == multiplicative
                == F(values[t + 1] * 2 ** (t + 1), 3 ** counts[t + 1]),
                "forcing sum uses clock before the odd branch",
            )
        checked = 0
        for anchor in range(35):
            for length in range(2, 70):
                for split in {1, length // 2, length - 1}:
                    height = F(values[anchor + length] ** 3, 4**length)
                    reset_height = F(
                        values[anchor + length] ** 3, 4 ** (length - split)
                    )
                    require(
                        reset_height == 4**split * height, "full height reset factor"
                    )
                    gain = F(3 ** (counts[anchor + length] - counts[anchor]), 2**length)
                    prefix = F(3 ** (counts[anchor + split] - counts[anchor]), 2**split)
                    reset_gain = F(
                        3 ** (counts[anchor + length] - counts[anchor + split]),
                        2 ** (length - split),
                    )
                    require(reset_gain == gain / prefix, "full product reset factor")
                    for k in range((length - split) // 7 + 1):
                        a = anchor + split
                        chi_start = F(5 * a, 7) - counts[a]
                        chi_end = F(5 * (a + 7 * k), 7) - counts[a + 7 * k]
                        require(
                            chi_end - chi_start
                            == 5 * k - counts[a + 7 * k] + counts[a],
                            "count reset has its own literal baseline",
                        )
                    checked += 1
        require(checked == 7035, "complete declared reset grid")
        rows.append({"output": output, "reset_splits": checked})
    return rows

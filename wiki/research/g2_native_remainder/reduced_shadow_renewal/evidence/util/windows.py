"""An all-length ordinary obstruction and finite checks of priced repairs."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path

from .core import (
    DEPOSITS,
    OUTPUTS,
    SOURCES,
    before_cycle,
    exit_length,
    guarded_source,
    orbit,
    qualifies,
    require,
    source_lift,
    valuation,
)


def restart():
    code = (
        (Path(__file__).resolve().parent.parent / "assets" / "restart_code.txt")
        .read_text()
        .strip()
    )
    require(len(code) == 61 and set(code) == {"0", "1"}, "canonical 61-symbol witness")
    r = source_lift(code)
    output = (13 * r - DEPOSITS[int(code[0])]) // 128
    require(2 <= output < r, "originally paid output")
    guarded_source(r, code)
    ys, oy = orbit(output, 420)
    zs, oz = orbit(r, 420)
    differences = [a - b for a, b in zip(oz, oy, strict=True)]
    require(
        min(differences[::7]) >= 0, "this finite synchronized path has nonnegative K"
    )
    anchor, v = 378, ys[378]
    require(
        (differences[378], differences[420]) == (20, 11), "nine-unit restart drawdown"
    )
    carry = F(3) ** differences[anchor] * v - F(
        13 * zs[anchor] - DEPOSITS[int(code[54])], 128
    )
    shadow = F(DEPOSITS[int(code[54])] - 128 * carry, 13)
    require(carry == 9040159962668812, "actual coupled carry")
    require(shadow == F(-1157140475221607800, 13), "fully reduced actual shadow")
    require(
        valuation(v) == 19 and exit_length(shadow) == 26,
        "guarded literal depth and exit",
    )
    rows = []
    for b, c, deadline, defect in ((2, 2, 14, -4), (8, 8, 42, -9), (8, 43, 42, -9)):
        bound = 50 + (21 * (b + c) + 1) // 2
        failures = [
            7 * k for k in range(1, 7) if 5 * k - oy[anchor + 7 * k] + oy[anchor] < -b
        ]
        require(failures[0] == deadline, "first failed lower count prefix")
        require(
            5 * (deadline // 7) - oy[anchor + deadline] + oy[anchor] == defect,
            "exact failed defect",
        )
        require(
            v**3 > 2 ** (bound + 5 * (deadline - 1)),
            "height fails at every length before the permanent count failure",
        )
        require(
            not any(qualifies(ys, anchor, n, b, c) for n in range(1, 43)),
            "literal finite cross-check of analytic all-length exclusion",
        )
        rows.append(
            {"b": b, "c": c, "C": bound, "deadline": deadline, "defect": defect}
        )
    first_odd = next(n for n in range(1, 43) if ys[anchor + n] % 2)
    require(
        first_odd == 19 and oy[anchor + 19] - oy[anchor] == 19,
        "first odd endpoint and its actual product",
    )
    needed = (ys[anchor + 19] ** 3 - 1).bit_length() - 38
    require(needed == 1322, "minimum integer endpoint height exponent")
    require(qualifies(ys, anchor, 19, 8, 114), "full local repair price works")
    require(not qualifies(ys, anchor, 19, 8, 113), "one lower allowance fails")
    return {
        "code": code,
        "source": r,
        "output": output,
        "anchor": anchor,
        "anchor_value": v,
        "k": 20,
        "final_k": 11,
        "carry": str(carry),
        "shadow": str(shadow),
        "excluded_parameters": rows,
        "first_odd": 19,
        "minimum_C": needed,
        "repaired_b": 8,
        "repaired_c": 114,
        "gain": str(F(3**19, 2**19)),
    }


def half_floor():
    rows = []
    for output in OUTPUTS:
        values, cycle = before_cycle(output)
        checked = 0
        for anchor in range(cycle):
            floor = (values[anchor] + 1) // 2
            count = 0
            for length in range(1, len(values) - anchor):
                count += int(values[anchor + length - 1] % 2 == 0)
                if values[anchor + length] < floor:
                    break
                if length % 7 == 0:
                    require(
                        3 * count >= 11 * (length // 7) - 3,
                        "uniform c=1 uses actual output half-floor and no repetition",
                    )
                    checked += 1
        rows.append(
            {
                "output": output,
                "prefixes": checked,
                "future_cycle_floor": min(values[cycle:]),
            }
        )
    require(
        [row["prefixes"] for row in rows] == [0, 28, 11, 86, 439],
        "full stated half-floor controls",
    )
    return rows


def recoded_windows_and_phases():
    rows = []
    codes = (
        (0, 1) * 100,
        (1, 0, 0, 1) * 50,
        tuple(i.bit_count() % 2 for i in range(200)),
    )
    require(243**11 > 1152 * 128**11, "universal gain payment after 77 steps")
    for code in codes:
        r = source_lift(code)
        w = (17 * r - 60 + 20 * code[0]) // 32
        values, counts = orbit(w, 7 * (len(code) - 1))
        for anchor in range(14):
            for k in range((len(values) - 1 - anchor) // 7 + 1):
                require(
                    abs(5 * k - counts[anchor + 7 * k] + counts[anchor]) <= 2,
                    "every tested phase has the same two-unit count bound",
                )
        rows.append(
            {"source_bits": r.bit_length(), "guarded_output_letters": len(values) - 1}
        )
    for r, code in SOURCES:
        w = (17 * r - 60 + 20 * int(code[0])) // 32
        _, counts = orbit(w, 7 * (len(code) - 1))
        require(
            all(counts[t + 7] - counts[t] == 5 for t in range(0, len(counts) - 7, 7)),
            "known ordinary recoding fixtures",
        )
    phases = []
    expected = {
        (0, 0): (1, F(17, 64), F(-7, 16)),
        (0, 1): (1, F(17, 64), F(-7, 16)),
        (1, 0): (8, F(4131, 8192), F(-159, 1024)),
        (1, 1): (5, F(459, 1024), F(-39, 128)),
    }
    for s, t in product((0, 1), repeat=2):
        r = source_lift((s, t, 0, 1))
        w = (17 * r - 60 + 20 * s) // 32
        values, _ = orbit(w, 8)
        h, slope, intercept = expected[s, t]
        require(values[h] == slope * r + intercept, "one-time W phase price")
        if s == 0:
            u = (13 * r - 12) // 16
            us, _ = orbit(u, 3)
            require(values[1] == F(34 * r - 56, 128), "first advertised W phase")
            require(values[2] == F(51 * r - 84, 128), "second advertised W phase")
            require(us[2] == F(78 * r - 8, 128), "first advertised U phase")
            require(us[3] == F(117 * r - 12, 128), "second advertised U phase")
        phases.append(
            {
                "pair": f"{s}{t}",
                "clock": h,
                "slope": str(slope),
                "intercept": str(intercept),
            }
        )
    return {"count_controls": rows, "phases": phases}

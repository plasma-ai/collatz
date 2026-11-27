"""Exact adjacent-pair cone checks, returns and native counterexamples."""

from fractions import Fraction
from .common import bind, require


def T(n, a=3, c=1):
    return (a * n + c) // 2 if n % 2 else n // 2


def first_return(X, Y, a=3, c=1, cap=3000):
    require(X % 2 == 0 and Y == X + 1, "X % 2 == 0 and Y == X + 1")
    h = 0
    wx, wy = ("", "")
    seen = set()
    for t in range(1, cap + 1):
        ex, ey = (X % 2, Y % 2)
        h += ex - ey
        wx += "O" if ex else "E"
        wy += "O" if ey else "E"
        X, Y = (T(X, a, c), T(Y, a, c))
        if a == 3 and c == 1:
            require(h <= 0, "h <= 0")
            require(
                h == 0 or 3 ** (-h) * (X + 1) >= Y + 1,
                "h == 0 or 3 ** (-h) * (X + 1) >= Y + 1",
            )
        if h == 0:
            if a == 3 and c == 1:
                require(X >= Y, "X >= Y")
            return {"time": t, "X": X, "Y": Y, "B": X - Y, "wx": wx, "wy": wy}
        if (X, Y, h) in seen:
            return {"periodic_nonreturn": [X, Y, h], "time": t}
        seen.add((X, Y, h))
    return {"capped": True}


def run(checker):
    bind(checker)
    transitions = 0
    for s in range(1, 7):
        for D in range(-30, 3**s):
            for X in range(1, 31):
                Y = 3**s * X + D
                if Y <= 0:
                    continue
                ex, ey = (X % 2, Y % 2)
                sn = s + ey - ex
                Dn = T(Y) - 3**sn * T(X)
                require(Dn <= 3**sn - 1, "Dn <= 3 ** sn - 1")
                if sn == 0:
                    require(T(X) >= T(Y), "T(X) >= T(Y)")
                transitions += 1
    returned = []
    nonreturn = 0
    for X in range(2, 20001, 2):
        result = first_return(X, X + 1)
        require("capped" not in result, "'capped' not in result")
        if "B" in result:
            returned.append((X, result))
        else:
            nonreturn += 1
    worst = max(returned, key=lambda z: Fraction(z[1]["B"], z[0]))
    largest = max(returned, key=lambda z: z[1]["B"])
    negative_control = first_return(4, 5, c=-1)
    five_control = first_return(2, 3, a=5)
    require(
        negative_control["B"] < 0 and five_control["B"] < 0,
        "negative_control['B'] < 0 and five_control['B'] < 0",
    )
    actual = first_return(1345210, 1345211)
    require(
        (actual["time"], actual["B"]) == (15, 4),
        "(actual['time'], actual['B']) == (15, 4)",
    )
    out = {
        "cone_transition_tests": transitions,
        "adjacent_sources": 10000,
        "returned": len(returned),
        "periodic_nonreturns": nonreturn,
        "worst_defect_ratio": worst,
        "largest_defect": largest,
        "unit_defect_original_return": actual,
        "three_minus_control": negative_control,
        "five_plus_control": five_control,
    }
    require(transitions == 37972, "cone transition panel domain")
    require(len(returned) == 8376 and nonreturn == 1624, "adjacent return census")
    require(largest[0] == 4346 and largest[1]["B"] == 310, "large defect witness")
    return out

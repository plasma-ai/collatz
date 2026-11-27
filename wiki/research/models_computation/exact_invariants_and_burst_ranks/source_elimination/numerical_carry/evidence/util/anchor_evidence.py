"""Exact finite power-anchor charge tests; no universal termination claim."""
from fractions import Fraction as F
from pathlib import Path
import json


def need(p, message):
    if not p:
        raise RuntimeError(message)


def positive_anchor(k):
    x = 3**k - 1
    tau = odds = 0
    seen = set()
    while x != 1:
        need(x not in seen and tau < 20000, "positive anchor unresolved")
        seen.add(x)
        if x % 2:
            x = (3 * x + 1) // 2
            odds += 1
        else:
            x //= 2
        tau += 1
    return {"k": k, "tau": tau, "odds": odds, "J": 2 * k + 2 * odds - tau}


def step(x):
    need(x.denominator % 2 == 1, "odd reduced denominator")
    return ((3*x+1)/2, "O") if x.numerator % 2 else (x/2, "E")


def rational_anchor(h):
    x = F(1, 3**h)-1
    tau = omega = 0
    first = None
    word = ""
    seen = set()
    while True:
        if x.denominator == 1 and first is None:
            first = {"value": x.numerator, "tau": tau, "omega": omega}
        if x in (0, 1):
            return {"h": h, "first": first, "terminal": int(x), "tau": tau,
                    "omega": omega, "J": -2*h+2*omega-tau if x == 1 else None,
                    "word": word if h <= 6 else None}
        need(x not in seen and tau < 100000, "rational anchor unresolved")
        seen.add(x)
        x, letter = step(x)
        word += letter
        tau += 1
        omega += letter == "O"


def run(checker, output: Path, quick: bool = False):
    positive = [positive_anchor(k) for k in range(1, 528)]
    target = {"k": 527, "tau": 3880, "odds": 1921, "J": 1016}
    checker.check("complete positive anchor bank", len(positive) == 527 and positive[-1] == target)
    checker.check("no earlier positive anchor has target charge", all(r["J"] != 1016 for r in positive[:-1]))
    checker.check("positive charge partition", len({r["J"] for r in positive}) == 41)
    rational = [rational_anchor(h) for h in range(1, 257)]
    checker.check("all finite denominators clear at their h-th O", all(r["first"] is not None and r["first"]["omega"] == r["h"] for r in rational))
    checker.check("smallest nonbinary first integer", [r["first"]["value"] for r in rational[:6]] == [0, 1, 1, 1, 1, 4])
    checker.check("literal first nonbinary witness", rational[5]["word"] == "EEEOEEOEOEOOOEE" and (rational[5]["tau"], rational[5]["omega"], rational[5]["J"]) == (15, 6, -15))
    for h in range(2, 256, 2):
        even = F(1, 3**h)-1
        odd = F(1, 3**(h+1))-1
        e1, a = step(even)
        e2, b = step(e1)
        o1, c = step(odd)
        o2, d = step(o1)
        need(a+b == "EE" and c+d == "EO" and e2 == o2 == even/4, "native adjacent rational merger")
        lhs, rhs = rational[h-1], rational[h]
        need(lhs["first"]["value"] == rhs["first"]["value"] and lhs["first"]["tau"] == rhs["first"]["tau"], "adjacent first integers and clearing clocks")
        need(lhs["tau"] == rhs["tau"] and lhs["J"] == rhs["J"], "adjacent resolved charges")
    resolved = [r for r in rational if r["terminal"] == 1]
    checker.check("exact rational finite scope", rational[0]["terminal"] == 0 and len(resolved) == 255)
    checker.check("finite rational charges miss target", all(r["J"] != 1016 for r in resolved))
    checker.check("finite rational charge extrema", min(r["J"] for r in resolved) == -518 and max(r["J"] for r in resolved) == -5)
    checker.check("finite first integer maximum", max(r["first"]["value"] for r in rational) == 880)
    result = {"positive": positive, "rational": rational,
              "scope": "all positive anchors1..527 and rational anchors1..256 only; no all-anchor convergence or sign theorem"}
    output.mkdir(parents=True, exist_ok=True)
    (output / "anchors.json").write_text(json.dumps(result, indent=2) + "\n")
    return result

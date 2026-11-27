"""First-left-one precision window and actual ordinary release states.

No asserts: all finite obligations remain active under python -O.
"""

from outputs import output_path
import sys
import json

from paid_common import EDGES
from cylinders import cover


def require(ok, tag):
    if not ok:
        raise RuntimeError(tag)


def nu(n):
    require(n != 0, "zero valuation")
    return (abs(n) & -abs(n)).bit_length() - 1


def lift(word, mod3=1):
    A = rho = 0
    for a in word:
        rho = 3 * rho + (1 << A)
        A += a
    modulus = 1 << (A + 1)
    X = ((1 << A) - rho) * pow(3 ** len(word), -1, modulus) % modulus
    X += modulus * ((mod3 - X) * pow(modulus, -1, 3) % 3)
    if X <= 0:
        X += 3 * modulus
    return X


def actual_releases():
    results = []
    safe_frozen = 0
    checked_rows = 0
    for m in range(1, 17):
        e = 24 * m + 3
        for p in (0, 3):
            cv = cover(e, 2, p, max_depth=50, cap=100000, retain=True)
            require(cv["complete"], ("cover incomplete", m, p))
            for leaf in cv["certificate"]:
                w = [int(a) for a in leaf["word"]]
                if 1 not in w:
                    continue
                j = w.index(1)
                phase = p
                for a in w:
                    phase = EDGES[phase][a]
                T = leaf["stop"]["rows"]
                # Choose the extremal expanding paired continuation, retaining
                # the exact cylinder that already forces the right failure.
                while len(w) < T:
                    a = (1, 1, 2, 2)[phase]
                    w.append(a)
                    phase = EDGES[phase][a]
                X = lift(w)
                Y = (1 << e) * X - ((2 * (1 << e) + 103) // 17)
                require(X % 3 == 1 and X > 0 and Y > 0, "ordinary reset input")
                original_X = (4 * X - 1) // 3
                original_L = (3 * (1 << e) - 143) // 17
                original_Y = (1 << e) * original_X + original_L
                require(3 * original_L + 1 < 1 << e, "positive crossing seed")
                require(
                    nu(3 * original_X + 1) == 2 and nu(3 * original_Y + 1) == 2,
                    "native crossing",
                )
                require((3 * original_Y + 1) // 4 == Y, "reset identity")
                require(nu(X - 1) == 2 * j + 1, "first one exact cylinder")
                x, y, d, M, Bsum = X, Y, e, ((2 * (1 << e) + 103) // 17), 0
                lp, rp = p, 3
                released = False
                for t in range(1, T + 1):
                    a, b = nu(3 * x + 1), nu(3 * y + 1)
                    require(
                        a == w[t - 1] and a in EDGES[lp] and b in EDGES[rp],
                        "paired lift",
                    )
                    x = (3 * x + 1) >> a
                    y = (3 * y + 1) >> b
                    M = (3 * M + (1 << d) - 1) >> b
                    d += a - b
                    Bsum += b
                    lp, rp = EDGES[lp][a], EDGES[rp][b]
                    require(y == (1 << d) * x - M, "ordinary pair equation")
                    checked_rows += 1
                    if t > j:
                        r = t - j
                        Q = Bsum - e - 2 * j
                        require(
                            2 * d >= max(2 * e - r - 2, 3 * r - 2 * Q - 2),
                            "clock bounds",
                        )
                        if Q <= 2:
                            require(M < 1 << (2 * d), "frozen window cone")
                            safe_frozen += 1
                        if 11 * e - 5 * Q > 80:
                            require(M < 1 << (2 * d), "extended window cone")
                        if not released and Q > 2:
                            released = True
                            results.append(
                                {
                                    "m": m,
                                    "e": e,
                                    "phase": p,
                                    "first_one": j,
                                    "t": t,
                                    "r": r,
                                    "Q": Q,
                                    "d": d,
                                    "M": M,
                                    "subcone": M < 1 << d,
                                    "X": X,
                                    "Y": Y,
                                    "left": "".join(map(str, w[:t])),
                                    "right_cut": y,
                                }
                            )
    return {
        "checked_rows": checked_rows,
        "frozen_rows": safe_frozen,
        "releases": results,
    }


def symbolic_inequalities():
    # Finite counterexample tests of the constants; the proof is algebraic.
    checked = 0
    for e in range(7, 100):
        for r in range(1, 100):
            if r <= 4:
                require(2 * e - r - 2 >= 8, "short suffix debt floor")
            else:
                require(6 + 4 * r <= 9 * r - 18, "long suffix exponent")
            for Q in (2, 3, 4, e // 2, e, 2 * e):
                if 11 * e - 5 * Q > 80:
                    # Multiply d-(4+r/8) by eight, keeping integers.
                    require(
                        max(8 * e - 4 * r - 8, 12 * r - 8 * Q - 8) > 32 + r,
                        ("extended bound", e, r, Q),
                    )
                    checked += 1
    return checked


def restart_witness():
    """Replay the exact ordinary witness named in L8632, independently of covers."""
    X = 4772441958067558273
    Y = 10746583912000187867124963495317257
    e = 51
    M = (2 * (1 << e) + 103) // 17
    sx = 6363255944090077697
    sl = 397376437709153
    sy = (1 << e) * sx + sl
    require(sx > 0 and sy > 0 and 0 < 3 * sl + 1 < 1 << e, "witness positive seed")
    require(nu(3 * sx + 1) == nu(3 * sy + 1) == 2, "witness native crossing")
    require((3 * sx + 1) // 4 == X and (3 * sy + 1) // 4 == Y, "witness seed endpoints")
    left = "222122112211221122112211221122112211221"
    right = "211221122112211221122112211221122222211"
    x, y, d, p, q = X, Y, e, 3, 3
    A = B = 0
    require(nu(X - 1) == 7 and ((X - 1) // 128) % 3 == 0, "witness first one")
    for index, (aa, bb) in enumerate(zip(left, right), 1):
        a, b = int(aa), int(bb)
        require(nu(3 * x + 1) == a and nu(3 * y + 1) == b, "witness actual exponents")
        require(a in EDGES[p] and b in EDGES[q], "witness grammar")
        numerator = 3 * M + (1 << d) - 1
        require(numerator % 2**b == 0, "witness integer carry")
        M = numerator // 2**b
        d += a - b
        x = (3 * x + 1) // 2**a
        y = (3 * y + 1) // 2**b
        A += a
        B += b
        p, q = EDGES[p][a], EDGES[q][b]
        require(y == (1 << d) * x - M and 0 < M < 1 << (2 * d), "witness cone")
        require(
            B - e - 6 <= 2 if index < 39 else B - e - 6 == 3, "first buffered release"
        )
    require(len(left) == len(right) == 39 and A == B == 60, "witness counts")
    require(
        (x, y, d, M)
        == (
            16775282768488137047,
            37774578612598938151827055399128293,
            51,
            109866875747054363,
        ),
        "witness endpoint",
    )
    require(M > 48 * (1 << d), "restart fails")
    require(nu(3 * y + 1) not in EDGES[q], "next right row is forbidden")
    return {
        "X": X,
        "Y": Y,
        "seed_X": sx,
        "seed_L": sl,
        "left": left,
        "right": right,
        "ending_X": x,
        "ending_Y": y,
        "ending_d": d,
        "ending_M": M,
    }


if __name__ == "__main__":
    result = actual_releases()
    result["constant_tests"] = symbolic_inequalities()
    result["restart_witness"] = restart_witness()
    require(
        result["checked_rows"] == 10101 and result["frozen_rows"] == 9954,
        "declared ordinary replay scope",
    )
    require(
        len(result["releases"]) == 9
        and all(not z["subcone"] for z in result["releases"]),
        "nine actual large-height releases",
    )
    for z in result["releases"]:
        height = max(0, (z["M"] - 1).bit_length() - z["d"])
        require(z["M"] <= 1 << (z["d"] + height), "exact height price")
        require(11 * z["d"] - 20 > 80 + 16 * height, "paid height continuation")
        z["height_price"] = height
    output_path("division_window.json").write_text(json.dumps(result, indent=2) + "\n")
    print("ordinary native rows:", result["checked_rows"])
    print("frozen rows:", result["frozen_rows"])
    print("actual releases:", len(result["releases"]))
    bad = [z for z in result["releases"] if not z["subcone"]]
    print("releases outside strong subcone:", len(bad))
    if bad:
        z = min(bad, key=lambda v: (v["m"], v["t"]))
        print(
            "first strong-subcone reset counterexample:",
            {k: v for k, v in z.items() if k not in ("X", "Y")},
        )
    print("constant tests:", result["constant_tests"])

"""Exact finite author checks for L1133 and its return-map controls.

Full coverage: 0<=y<=4095 and four chart pairs; all affine candidates allowed
by the proved cross-row clock constraints; three positive rational cycles,
four positive affine-map controls and three negative return states. The
universal rational-function classification is a written proof, not a finite
sample conclusion. All inputs are literal; this program writes no files.
Run from the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/evidence/main.py
"""

import json
from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(ok, message):
    if not checker.check(message, bool(ok)):
        raise ValueError(message)


def residue(x, m):
    x = F(x)
    return x.numerator * pow(x.denominator, -1, m) % m


def shortcut(x, a=3, c=1):
    x = F(x)
    return (a * x + c) / 2 if residue(x, 2) else x / 2


def iterate(x, length, a=3, c=1):
    for _ in range(length):
        x = shortcut(x, a, c)
    return x


def induced(y):
    y = F(y)
    if residue(y, 2):
        return (3 * y + 1) / 2
    if residue(y, 4) == 0:
        return 3 * y / 4
    return (y - 2) / 4


def clock(y):
    return 1 if residue(y, 2) else 2


def chart(y, even_shift, odd_shift):
    if residue(y, 2):
        return (9 * y + 7) / 2 if odd_shift else 3 * y + 2
    return (3 * y + 2) / 2 if even_shift else 3 * y + 2


def affine_word(word):
    slope, offset = F(1), F(0)
    for bit in word:
        slope = slope * (3 if bit else 1) / 2
        offset = (offset * (3 if bit else 1) + bit) / 2
    return slope, offset


def edge_words(a_source, b_source, a_target, b_target, slope, offset):
    # The proof bounds each candidate clock by three.
    result = []
    for length in range(4):
        for word in product((0, 1), repeat=length):
            p, q = affine_word(word)
            if p * a_source == a_target * slope and p * b_source + q == a_target * offset + b_target:
                result.append("".join(map(str, word)))
    return result


def cycle_from_word(word):
    p, q = affine_word(tuple(map(int, word)))
    start = q / (1 - p)
    points = []
    x = start
    for bit in map(int, word):
        require(residue(x, 2) == bit, "word parity")
        points.append(x)
        x = shortcut(x)
    require(x == start, "word closure")
    return points


def check_cycle(points, a=3, c=1):
    points = list(map(F, points))
    for i, x in enumerate(points):
        require(shortcut(x, a, c) == points[(i + 1) % len(points)], "control cycle")
    return points


def return_cycle(points, modulus, residue_class, a=3, c=1):
    selected = [x for x in points if residue(x, modulus) == residue_class]
    require(bool(selected), "empty return section")
    coordinates = [(x - residue_class) / modulus for x in selected]
    for i, x in enumerate(selected):
        z = shortcut(x, a, c)
        length = 1
        while residue(z, modulus) != residue_class:
            z = shortcut(z, a, c)
            length += 1
            require(length <= len(points), "no return")
        require(z == selected[(i + 1) % len(selected)], "return order")
    return coordinates


def run():
    for n in range(4096):
        y = F(n)
        sy = induced(y)
        require(sy.denominator == 1 and sy >= 0, "integer return domain")
        require(iterate(3 * y + 2, clock(y)) == 3 * sy + 2, "return identity")
        if clock(y) == 2:
            require(residue(shortcut(3 * y + 2), 3) == 1, "first return minimality")
        for even_shift, odd_shift in product((0, 1), repeat=2):
            initial_shift = odd_shift if residue(y, 2) else even_shift
            final_shift = odd_shift if residue(sy, 2) else even_shift
            require(chart(y, even_shift, odd_shift) == iterate(3 * y + 2, initial_shift), "chart phase formula")
            length = clock(y) + final_shift - initial_shift
            require(0 <= length <= 3, "chart clock")
            require(iterate(chart(y, even_shift, odd_shift), length) == chart(sy, even_shift, odd_shift), "two-chart identity")

    # Exact candidate list from the two cross-edge slope products:
    # k_third+k_odd=1 and length_third+length_odd=3.
    candidates = []
    edges = [
        (0, 0, F(3, 4), F(0), "0 mod 8"),
        (0, 1, F(3, 4), F(0), "4 mod 8"),
        (0, 0, F(1, 4), F(-1, 2), "2 mod 8"),
        (0, 1, F(1, 4), F(-1, 2), "6 mod 8"),
        (1, 0, F(3, 2), F(1, 2), "1 mod 4"),
        (1, 1, F(3, 2), F(1, 2), "3 mod 4"),
    ]
    for A in (1, 2):
        for k in (0, 1):
            for length in range(4):
                if k > length or 1 - k > 3 - length:
                    continue
                B = F(12 * A * 3**k, 2**length)
                charts = [(F(3 * A, 2), F(A)), (B / 2, B / 2 - 1)]
                matches = []
                for source, target, p, q, label in edges:
                    ws = edge_words(*charts[source], *charts[target], p, q)
                    if not ws:
                        break
                    matches.append({"class": label, "words": ws})
                else:
                    candidates.append({"A": A, "B": str(B), "edges": matches})
    require({(x["A"], x["B"]) for x in candidates} == {(1, "6"), (1, "9"), (2, "6"), (2, "9")}, "chart classification candidates")

    require(len(candidates) == 4, "four distinct chart pairs")

    rational = [check_cycle([F(x, 5) for x in row]) for row in ((19, 31, 49, 76, 38), (23, 37, 58, 29, 46))]
    far_word = "1101110011000111100010101111101111111010111001111100001110101101001101110"
    require(len(far_word) == 73 and far_word.count("1") == 46, "far-word cell")
    require(2**73 - 3**46 == 581794846086789331463, "far-word conductor")
    rational.append(cycle_from_word(far_word))
    rational_returns = []
    for points in rational:
        ys = return_cycle(points, 3, 2)
        for i, y in enumerate(ys):
            require(induced(y) == ys[(i + 1) % len(ys)], "rational induced control")
        rational_returns.append({"length": len(points), "return_length": len(ys), "coordinates": list(map(str, ys)) if len(points) < 10 else None, "minimum": str(min(ys))})

    require(rational_returns[0]["coordinates"] == ["3/5", "7/5", "13/5", "22/5"], "first rational return")
    require(rational_returns[1]["coordinates"] == ["9/5", "16/5", "12/5"], "second rational return")
    require(rational_returns[2]["return_length"] == 53, "far-word return length")
    require(rational_returns[2]["minimum"] == "10946975507387920473129/581794846086789331463", "far-word return minimum")

    minus_cycles = [check_cycle(row, 3, -1) for row in ((5, 7, 10), (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34))]
    minus_returns = []
    for points in minus_cycles:
        ys = return_cycle(points, 3, 1, 3, -1)
        for i, y in enumerate(ys):
            sy = 3 * y / 2 if residue(y, 2) == 0 else (y - 1) / 4 if residue(y, 4) == 1 else (3 * y - 1) / 4
            require(sy == ys[(i + 1) % len(ys)], "negative-offset return")
        minus_returns.append(list(map(str, ys)))

    five_cycles = [check_cycle(row, 5, 1) for row in ((13, 33, 83, 208, 104, 52, 26), (17, 43, 108, 54, 27, 68, 34))]
    five_returns = [list(map(str, return_cycle(points, 5, 3, 5, 1))) for points in five_cycles]
    require(minus_returns == [["2", "3"], ["8", "12", "18", "27", "20", "30", "45", "11"]], "minus return coordinates")
    require(five_returns == [["2", "6", "16", "41"], ["8", "21", "13"]], "five return coordinates")
    require(induced(F(-1)) == -1 and induced(F(-3)) == -4 and induced(F(-4)) == -3, "negative states")

    print(json.dumps({"integer_formula_range": [0, 4095], "two_chart_candidates": candidates, "rational_returns": rational_returns, "minus_returns": minus_returns, "five_returns": five_returns, "classification_scope": "The finite checks supplement the written rational-function proof; no cycle exclusion is asserted."}, indent=2))


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    try:
        run()
    except ValueError as error:
        checker.check("construction failed", False, str(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())

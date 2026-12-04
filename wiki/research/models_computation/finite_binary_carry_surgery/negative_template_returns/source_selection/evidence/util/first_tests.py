"""Exact first tests, not a certificate for an unbounded Collatz assertion."""

import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from util.checks import require, save

HERE = Path(__file__).resolve().parent


def step(x, q=1, base=3):
    return x // 2 if x % 2 == 0 else (base * x + q) // 2


def affine(word, base=3):
    a, c, b = (1, 0, 1)
    for bit in word:
        if bit:
            a, c = (base * a, base * c + b)
        b *= 2
    return (a, b, c)


def crossing(x, q=1, cap=10000):
    source = x
    word = []
    a, b = (1, 1)
    for _ in range(cap):
        bit = x % 2
        word.append(bit)
        a *= 3 if bit else 1
        b *= 2
        x = step(x, q)
        if a < b:
            aa, bb, cc = affine(word)
            require((a, b) == (aa, bb), "(a, b) == (aa, bb)")
            require(b * x == a * source + q * cc, "b * x == a * source + q * cc")
            return (word, x, a, b, cc)
    raise AssertionError((source, q, "no crossing within cap"))


def primitive_cycle(m, q):
    word, rows = ([], [])
    x = m
    for _ in range(10000):
        rows.append(x)
        word.append(x % 2)
        x = step(x, q)
        if x == m:
            require(min(rows) == m, "min(rows) == m")
            require(len(set(rows)) == len(rows), "len(set(rows)) == len(rows)")
            return (word, rows)
    raise AssertionError((m, q, "not a cycle"))


def v2(n):
    return None if n == 0 else (abs(n) & -abs(n)).bit_length() - 1


def admissible_counts(limit):
    live = {0: 1}
    crossings = {}
    for n in range(1, limit + 1):
        nxt = defaultdict(int)
        count = 0
        for k, value in live.items():
            for bit in (0, 1):
                kk = k + bit
                if 3**kk < 2**n:
                    count += value
                else:
                    nxt[kk] += value
        crossings[n] = count
        live = nxt
    return crossings


def residue_test():
    counts = admissible_counts(60)
    hist = Counter()
    small = []
    windows = (32, 256, 4096, 65536)
    for source in range(1, max(windows) + 1):
        word, y, a, b, c = crossing(source)
        n, k = (len(word), sum(word))
        for width in windows:
            if source <= width:
                hist[n, width] += 1
        if source > 1 and source <= k * a // (3 * (b - a)):
            small.append(
                {
                    "x": source,
                    "N": n,
                    "K": k,
                    "y": y,
                    "H": k * a // (3 * (b - a)),
                    "fixed": str(Fraction(c, b - a)),
                    "word": "".join(map(str, word)),
                }
            )
        require(source == 1 or y < source, "source == 1 or y < source")
    distributions = []
    for n in range(1, 31):
        if not counts[n]:
            continue
        row = {"N": n, "admissible": counts[n]}
        for width in windows:
            if width <= 2**n:
                row[str(width)] = [
                    hist[n, width],
                    str(Fraction(counts[n] * width, 2**n)),
                ]
        distributions.append(row)
    return {"distribution": distributions, "size_window_survivors": small}


def controls():
    index = Path(__file__).resolve().parents[1] / "assets" / "control_cycles.txt"
    result = []
    for line in index.read_text().splitlines():
        fields = dict((t.split("=", 1) for t in line.split() if "=" in t))
        q, m = (int(fields["q"]), int(fields["m"]))
        word, rows = primitive_cycle(m, q)
        p = len(word)
        a, b, c = affine(word)
        d = b - a
        require(m * d == q * c, "m * d == q * c")
        prefix, y, ap, bp, cp = crossing(m, q)
        n, k = (len(prefix), sum(prefix))
        require(n <= p and prefix == word[:n], "n <= p and prefix == word[:n]")
        dp = bp - ap
        aq, bq, cq = affine(word[n:])
        dq = bq - aq
        delta = y - m
        require(
            delta >= 0 and 3 * bp * delta < q * ap * k,
            "delta >= 0 and 3 * bp * delta < q * ap * k",
        )
        require(d == aq * dp + bp * dq, "d == aq * dp + bp * dq")
        require(
            math.gcd(dp, d) == math.gcd(dp, dq), "math.gcd(dp, d) == math.gcd(dp, dq)"
        )
        require(
            d * delta == q * (dq * cp - dp * cq), "d * delta == q * (dq * cp - dp * cq)"
        )
        require(m == Fraction(q * c, d), "m == Fraction(q * c, d)")
        denominator = d // math.gcd(d, c)
        require(denominator == q, "denominator == q")
        recs, low, aa, bb = ([], Fraction(1), 1, 1)
        prev = m
        positive_increases = 0
        for j, bit in enumerate(word, 1):
            aa *= 3 if bit else 1
            bb *= 2
            lam = Fraction(aa, bb)
            if lam < low:
                low = lam
                row = rows[j % p]
                positive_increases += max(0, row - prev)
                recs.append([j, row, row - prev])
                prev = row
        require(
            recs[-1][0] == p and recs[-1][1] == m,
            "recs[-1][0] == p and recs[-1][1] == m",
        )
        require(
            all((3 * (r[1] - m) < q * sum(word) for r in recs)),
            "all((3 * (r[1] - m) < q * sum(word) for r in recs))",
        )
        result.append(
            {
                "q": q,
                "m": m,
                "period": p,
                "N": n,
                "K": k,
                "delta": delta,
                "v2_delta": v2(delta),
                "det_gcd": math.gcd(dp, d),
                "q0": denominator,
                "records": recs,
            }
        )
    return result


def main():
    res = {"residues": residue_test(), "controls": controls()}
    save("first_tests.json", json.dumps(res, indent=2) + "\n")

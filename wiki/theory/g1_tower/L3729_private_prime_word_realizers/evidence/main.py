"""Exact private-prime realizers and original/character graph-scope witnesses.

Run: uv run --no-sync python
wiki/theory/g1_tower/L3729_private_prime_word_realizers/evidence/main.py
Allow a few seconds and well under 1 GiB. Standard-library integer arithmetic
and the repository Checker only. Default and --quick check identical finite
coverage: three complete word realizers, all private-prime incidences,
both four-state primitive kernels and restricted complete Grams, and six
anchor profiles with exact all-prior-toll tests. No output files or numerical
quadrature. The general CRT proof is separate.
"""

from collections import Counter
from itertools import combinations
import json
from math import gcd, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

checker = Checker(quiet=True)
HERE = Path(__file__).resolve().parent


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def orbit(n, a, c, N):
    xs = []
    for _ in range(N):
        require(n > 0, "positive integer orbit")
        xs.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return xs


def remove_shared(value, other):
    while (common := gcd(value, other)) > 1:
        value //= common
    return value


def anchor_profile(xs, a, c):
    starts = [t for t, x in enumerate(xs) if x % 2 and (t == 0 or xs[t - 1] % 2 == 0)]
    marks = [(a - 2) * xs[t] + c for t in starts]
    cores = []
    for mark in marks:
        core = remove_shared(mark, 2 * a)
        cores.append(core)
    private = 0
    for i, core in enumerate(cores):
        residue = 1
        for j, other in enumerate(cores):
            if j != i:
                residue = residue * other % core
        private += remove_shared(core, residue) > 1
    odd_prefix = [0]
    for x in xs:
        odd_prefix.append(odd_prefix[-1] + x % 2)
    tolls, novel = [], 0
    for k, (t, core) in enumerate(zip(starts, cores)):
        residue = 1
        for toll in tolls:
            residue = residue * toll % core
        novel += remove_shared(core, residue) > 1
        for i in range(k):
            ell = t - starts[i]
            odd = odd_prefix[t] - odd_prefix[starts[i]]
            toll = (1 << ell) * marks[k] - a ** odd * marks[i]
            require(toll != 0, "nonzero inter-anchor toll")
            tolls.append(abs(toll))
    return len(starts), private, novel, cores


def main():
    evidence_parser(__doc__).parse_args()
    data = json.loads((HERE / "assets/witnesses.json").read_text())
    require([(r["a"], r["c"]) for r in data["private_prime_CRT"]] == [(3, 1), (3, -1), (5, 1)], "map controls")
    require([r["source"] for r in data["private_prime_CRT"]] ==
            ["17844869398649", "60392822751111", "31619099181063"], "displayed CRT sources")
    for row in data["private_prime_CRT"]:
        word = list(map(int, row["word"]))
        require(row["word"] == "10110111011110", "entire prescribed word")
        xs = orbit(int(row["source"]), row["a"], row["c"], len(word))
        require([x % 2 for x in xs] == word, "ordinary source realizes every parity")
        starts = [t for t in range(len(xs)) if t == 0 or word[t] != word[t - 1]]
        marks = [(row["a"] - 2) * xs[t] + row["c"] * word[t] for t in starts]
        require(list(map(str, marks)) == row["block_marks"] and len(marks) == 8, "all block marks")
        primes = row["private_primes"]
        require(len(set(primes)) == len(marks), "distinct private primes")
        for i, p in enumerate(primes):
            require(p >= 2 and all(p % d for d in range(2, isqrt(p) + 1)), "prime incidence certificate")
            require(gcd(p, 2 * row["a"] * (row["a"] - 2)) == 1, "prime outside branch units")
            require([j for j, z in enumerate(marks) if z % p == 0] == [i], "exactly one incident block")
    for n, wanted, degree, offdiag in ((25, [-29, 26, 35, -32], 61, 1), (57, [-65, 58, 79, -72], 137, 0)):
        xs = orbit(n, 3, 1, 4)
        require([x % 2 for x in xs] == [1, 0, 1, 1], "common four-state word")
        A, C = xs[0] - 2 * xs[1] + xs[2], 2 * xs[0] - 3 * xs[1] + xs[3]
        common = gcd(A, C)
        u, v = -C // common, A // common
        r = [u + 2 * v, -2 * u - 3 * v, u, v]
        require(r == wanted and gcd(*r) == 1, "primitive integer relation")
        require(sum(r) == sum(t * e for t, e in enumerate(r)) == sum(x * e for x, e in zip(xs, r)) == 0, "length-time-space kernel")
        require(sum(e for e in r if e > 0) == degree and A != 0, "first nondiagonal moment and rank three")
        marks = [xs[0] + 1, xs[1], xs[2] + 1]
        cores = []
        for z in marks:
            for p in (2, 3):
                while z % p == 0:
                    z //= p
            cores.append(z)
        require(all(z > 1 for z in cores) and all(gcd(x, y) == 1 for x, y in combinations(cores, 2)), "full character rank")
        original = Counter((t, x) for t, x in enumerate(xs))
        shifted = Counter((t + 1, x + 13) for t, x in enumerate(xs))
        overlap = sum(value * shifted[key] for key, value in original.items())
        require(overlap == offdiag and sum(original.values()) + 1 == 5, "complete two-direction Gram")
        shifts = [(3, xs[3] - xs[0])] * 3 + [(2, xs[2] - xs[0])] * 2
        t, x, legal = 0, 0, True
        for dt, dx in shifts:
            t, x = t + dt, x + dx
            legal = legal and t >= 0 and x >= 0
        require((t, x) == (13, (25 - n) // 8) and legal == (n == 25), "original bidisk path boundary")
    require(len(data["anchor_profiles"]) == 6, "all retained anchor tests")
    for row in data["anchor_profiles"]:
        xs = orbit(int(row["n"]), row["a"], row["c"], row["N"])
        count, private, novel, cores = anchor_profile(xs, row["a"], row["c"])
        require([count, private, novel] == row["counts"], "private components and all-prior-toll novelty")
        if row["N"] == 1890:
            word = [b for k in range(1, 61) for b in [1] * k + [0]]
            require([x % 2 for x in xs] == word, "sixty complete staircase blocks")
            require(private == count == 60, "all sixty anchor cores have private primes")
            for p in (5, 7, 11, 13, 17, 19, 59):
                require(sum(core % p == 0 for core in cores) >= 3, "repeated prime sharing despite full independence")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())

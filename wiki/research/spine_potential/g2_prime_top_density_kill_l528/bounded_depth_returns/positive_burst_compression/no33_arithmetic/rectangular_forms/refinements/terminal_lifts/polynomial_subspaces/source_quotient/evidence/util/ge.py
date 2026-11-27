import json
import math
from fractions import Fraction
from itertools import product

from common import require

"""Exact finite GE_bin motif algebra; finite residues are not infinite sources."""
motifs = {0: "1110110", 1: "1101110"}
constants = {}
for bit, word in motifs.items():
    a = 1
    b = 0
    den = 1
    for parity in word:
        if parity == "1":
            a *= 3
            b = 3 * b + den
        den *= 2
    require(a == 243 and den == 128, "a == 243 and den == 128")
    constants[bit] = b
require(constants == {0: 251, 1: 287}, "constants == {0: 251, 1: 287}")
print(json.dumps(dict(constants=constants, multiplier="243/128")), flush=True)
prefixes = [("", 0)]
for n in range(1, 9):
    new = []
    minimum = None
    for word, C in prefixes:
        for bit in (0, 1):
            CC = 243 * C + constants[bit] * 128 ** (n - 1)
            ww = word + str(bit)
            mod = 128**n
            r = -CC * pow(243**n, -1, mod) % mod
            x = r
            for parity in "".join((motifs[int(s)] for s in ww)):
                require(x % 2 == int(parity), "x % 2 == int(parity)")
                x = (3 * x + 1) // 2 if x % 2 else x // 2
            require(128**n * x == 243**n * r + CC, "128 ** n * x == 243 ** n * r + CC")
            require(x > r > 0, "x > r > 0")
            # Complete the last even tail by choosing the odd-endpoint lift.
            lift = int(x % 2 == 0)
            complete_source = r + lift * mod
            complete_end = x + lift * 243**n
            y = complete_source
            for parity in "".join(motifs[int(s)] for s in ww):
                require(y % 2 == int(parity), "complete-tail realizer parity")
                y = (3 * y + 1) // 2 if y % 2 else y // 2
            require(
                y == complete_end and y % 2 == 1, "odd endpoint and complete final tail"
            )
            require(
                128**n * y == 243**n * complete_source + CC,
                "complete-tail original identity",
            )
            cycle_source = Fraction(-CC, 243**n - 128**n)
            require(cycle_source < 0, "cycle_source < 0")
            new.append((ww, CC))
            if minimum is None or r < minimum[0]:
                minimum = (r, ww)
    prefixes = new
    print(
        json.dumps(
            dict(
                blocks=n,
                prefixes=len(new),
                least_positive_representative=minimum[0],
                word=minimum[1],
            )
        ),
        flush=True,
    )
cases = 0
for N in range(1, 6):
    for bits in product((0, 1), repeat=N):
        depths = [d for bit in bits for d in ((2, 3) if bit else (3, 2))]
        m = [0]
        D = [0]
        for d in depths:
            m.append(m[-1] + d)
            D.append(D[-1] + d + 1)
        require(m[-1] == 5 * N and D[-1] == 7 * N, "m[-1] == 5 * N and D[-1] == 7 * N")
        costs = {}
        for a in range(2 * N):
            for b in range(a + 1, 2 * N + 1):
                C = sum(
                    (
                        (3 ** depths[j] - 2 ** depths[j])
                        * 2 ** (D[j] - D[a])
                        * 3 ** (m[b] - m[j + 1])
                        for j in range(a, b)
                    )
                )
                require(C % 2 == 1 and C % 3, "C % 2 == 1 and C % 3")
                require(
                    9 * C >= 5 * 3 ** (m[b] - m[a]), "9 * C >= 5 * 3 ** (m[b] - m[a])"
                )
                G = sum(
                    (
                        (3 ** depths[j] - 2 ** depths[j])
                        * 2 ** D[j]
                        * 3 ** (m[-1] - m[j + 1])
                        for j in range(a, b)
                    )
                )
                require(
                    G == 2 ** D[a] * 3 ** (m[-1] - m[b]) * C,
                    "G == 2 ** D[a] * 3 ** (m[-1] - m[b]) * C",
                )
                costs[a, b] = C
        for mask in range(1 << 2 * N - 1):
            cuts = [0] + [i for i in range(1, 2 * N) if mask >> i - 1 & 1] + [2 * N]
            k = len(cuts) - 1
            P = math.prod((costs[a, b] for a, b in zip(cuts, cuts[1:])))
            require(9**k * P >= 5**k * 243**N, "9 ** k * P >= 5 ** k * 243 ** N")
            if k == 2 * N:
                require(P == 95**N, "P == 95 ** N")
            cases += 1
print(json.dumps(dict(kind="complete_burst_grouping", cases=cases)), flush=True)

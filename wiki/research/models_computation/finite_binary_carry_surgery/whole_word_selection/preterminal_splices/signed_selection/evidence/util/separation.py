"""Complete offset-71 positive-shift exclusion, including uncapped terminating tails."""

from .common import require
from .common import cycle, word, splice, canonical_seed


def T(x):
    return (3 * x + 71) // 2 if x % 2 else x // 2


def small_cycles(M):
    found = {}
    for x in range(1, M):
        path, seen = ([], {})
        while 0 < x < M and x not in seen:
            seen[x] = len(path)
            path.append(x)
            x = T(x)
        if x in seen:
            c = path[seen[x] :]
            found[min(c)] = c
    return found


def classify(y):
    path, seen = ([], {})
    while y not in seen and y != 1:
        if y >= 10**15 or len(path) >= 100000:
            raise AssertionError("Unresolved seed orbit: cannot certify exclusion")
        seen[y] = len(path)
        path.append(y)
        y = T(y)
    if y == 1:
        return ("one", 1, max(path + [1]), len(path))
    return ("cycle", min(path[seen[y] :]), max(path), len(path))


def main():
    src = cycle(31, 71)
    ws, M = (word(src), max(src))
    require(M == 496 and ws == "1011110000", "M == 496 and ws == '1011110000'")
    cycles = small_cycles(M)
    require(set(cycles) == {29, 71}, "set(cycles) == {29, 71}")
    print(
        "complete-smaller-native-cycles",
        [(m, max(c)) for m, c in sorted(cycles.items())],
    )
    tgt = cycle(29, 71)
    require(
        word(tgt) == "1101101000" and max(tgt) == 262,
        "word(tgt) == '1101101000' and max(tgt) == 262",
    )
    require(
        (262 - 3).bit_length() - 1 == (M - 1).bit_length() - 1 == 8,
        "(262 - 3).bit_length() - 1 == (M - 1).bit_length() - 1 == 8",
    )
    candidates, seeds = ([], set())
    wt = word(tgt)
    for j, Z in enumerate(tgt):
        if Z % 2 == 0:
            continue
        w = wt[j:] + wt[:j]
        for lu in range(1, 9):
            U, R = (w[:lu], w[lu:])
            if not 1 <= len(R) <= 8:
                continue
            if not any(((ws[i:] + ws[:i]).startswith(R) for i in range(len(ws)))):
                continue
            for y in range(Z - 2**lu, 1, -(2**lu)):
                require(y % 2 == 1, "y % 2 == 1")
                z = y
                for b in U:
                    require(z % 2 == int(b), "z % 2 == int(b)")
                    z = T(z)
                candidates.append((Z, U, R, y, z))
                seeds.add(y)
    verdicts = {y: classify(y) for y in sorted(seeds)}
    require(
        candidates
        == [
            (79, "101101", "0001", 15, 151),
            (151, "1010001", "101", 23, 52),
            (131, "1000110", "110", 3, 50),
        ],
        "every positive-shift seed candidate, with exact endpoints",
    )
    require(
        {y: v[1] for y, v in verdicts.items()} == {3: 29, 15: 29, 23: 31},
        "actual nonterminating seed cycles",
    )
    require(verdicts[3][2] == 3988, "uncapped seed-tail height")
    require(
        candidates and all((v[0] != "one" for v in verdicts.values())),
        "candidates and all((v[0] != 'one' for v in verdicts.values()))",
    )
    print("all-positive-t-seed-candidates", candidates)
    print("seed-orbit-classification", verdicts)
    print(
        "No positive-t splice with a nonalternating target word exists for this native source, even after removing the seed-tail height cap."
    )
    U = word(tgt)[:-1]
    e, y, c = canonical_seed(U, 71)
    signed = splice(71, src, len(src) - 1, U, y=y)
    require(
        signed["target"] == tgt and signed["h"] == 2,
        "signed['target'] == tgt and signed['h'] == 2",
    )
    require(
        signed["Delta"] == 781 and signed["J"] == 1562,
        "signed['Delta'] == 781 and signed['J'] == 1562",
    )
    require(
        signed["t"] < 0 and signed["in_interval"],
        "signed['t'] < 0 and signed['in_interval']",
    )
    print("signed-t-repair", signed, "seed_exponent", e)

"""Bounded-history recoding games and exact constant/pulse controls."""

from fractions import Fraction as F
from itertools import combinations, product

from .core import (
    DEPOSITS,
    WORDS,
    first_word,
    guarded_source,
    native,
    require,
    source_lift,
)


def five_one_deposits():
    answer = {}
    for zeros in combinations(range(7), 2):
        word = "".join("0" if j in zeros else "1" for j in range(7))
        deposit = 0
        for j, bit in enumerate(word):
            deposit = 3 * deposit if bit == "1" else deposit + 2**j
        answer[deposit] = word
    require(
        len(answer) == 21 and (min(answer), max(answer)) == (96, 729),
        "all native five-one deposits",
    )
    return answer


def ceiling(x):
    return -((-x.numerator) // x.denominator)


def game(p, q, source_deposits, output_deposits, depth, numerator):
    """Greatest safe set of (future context, bounded intercept) states.

    Each input continuation must have a surviving legal output successor.
    Multiple intercepts per context are allowed; the state retains history.
    These finite denominator grids do not classify all bounded recodings.
    """
    modulus = q**depth
    alpha = F(numerator, modulus)
    source_low = -F(max(source_deposits), p - q)
    source_high = -F(min(source_deposits), p - q)
    output_low = -F(max(output_deposits), p - q)
    output_high = -F(min(output_deposits), p - q)
    lower = modulus * (output_low - alpha * source_high)
    upper = modulus * (output_high - alpha * source_low)
    domains = {}
    for word in product((0, 1), repeat=depth):
        residue = 0
        for s in reversed(word):
            residue = (q * residue - source_deposits[s]) * pow(p, -1, modulus) % modulus
        initial = -numerator * residue % modulus
        domains[word] = set(
            range(
                initial + modulus * ceiling(F(lower - initial, modulus)),
                initial + modulus * ((upper - initial) // modulus) + 1,
                modulus,
            )
        )
    edges = {}
    for word, values in domains.items():
        for intercept in values:
            for s in (0, 1):
                following = word[1:] + (s,)
                candidates = []
                for deposit in output_deposits:
                    value = (
                        modulus * deposit
                        - numerator * source_deposits[word[0]]
                        + p * intercept
                    )
                    if value % q == 0 and value // q in domains[following]:
                        candidates.append(value // q)
                edges[word, intercept, s] = tuple(candidates)
                if (p, q) == (243, 128):
                    require(len(candidates) <= 1, "unique actual native successor")
    while True:
        following_domains = {
            word: {
                intercept
                for intercept in values
                if all(
                    any(
                        value in domains[word[1:] + (s,)]
                        for value in edges[word, intercept, s]
                    )
                    for s in (0, 1)
                )
            }
            for word, values in domains.items()
        }
        if following_domains == domains:
            break
        domains = following_domains
    return all(domains.values()), domains


def self_recoding_games():
    rows = []
    for name, p, q, deposits, depths in (
        ("GE_3", 9, 8, (0, 1), range(1, 4)),
        ("GE_11", 2187, 2048, (0, 1), range(1, 2)),
        ("GE_bin", 243, 128, DEPOSITS, range(1, 3)),
    ):
        for depth in depths:
            modulus = q**depth
            winners = [
                a
                for a in range(1, modulus)
                if game(p, q, deposits, deposits, depth, a)[0]
            ]
            require(not winners, "no contracting self-recoding on declared finite grid")
            require(
                game(p, q, deposits, deposits, depth, modulus)[0], "identity control"
            )
            require(
                game(p, q, deposits, deposits, depth, p * q ** (depth - 1))[0],
                "forward shift control",
            )
            rows.append(
                {
                    "language": name,
                    "depth": depth,
                    "scales": modulus - 1,
                    "winners": winners,
                }
            )
    return rows


def five_one_games():
    deposits = five_one_deposits()
    rows = []
    expected = {1: ["17/32", "13/16"], 2: ["17/32", "13/16", "459/512"]}
    for depth in (1, 2):
        modulus = 128**depth
        winners = []
        for a in range(1, modulus):
            yes, domains = game(243, 128, DEPOSITS, deposits, depth, a)
            if yes:
                winners.append(
                    {
                        "slope": str(F(a, modulus)),
                        "states": sum(map(len, domains.values())),
                    }
                )
        require(
            [row["slope"] for row in winners] == expected[depth],
            "complete declared all-five-one scale grid",
        )
        rows.append({"depth": depth, "scales": modulus - 1, "winners": winners})
    for depth in range(1, 9):
        require(
            not game(243, 128, DEPOSITS, deposits, depth, 13 * 128 ** (depth - 1))[0],
            "designated slope has no bounded-history strategy in declared grid",
        )
    edges = {}
    for n in range(-729, -95):
        word, endpoint = first_word(F(n, 115))
        next_n = 115 * endpoint
        if word.count("1") == 5 and next_n.denominator == 1 and -729 <= next_n <= -96:
            edges[n] = int(next_n)
    alive = set(edges)
    while True:
        following = {n for n in alive if edges[n] in alive}
        if following == alive:
            break
        alive = following
    fixed = {n for n in alive if edges[n] == n}
    require(len(alive) == 31 and len(fixed) == 21, "constant rational graph counts")
    require(
        all(edges[n] in fixed for n in alive), "one-block absorption into fixed points"
    )
    return {
        "grids": rows,
        "designated_depths": list(range(1, 9)),
        "constant_graph": {str(n): edges[n] for n in sorted(alive)},
    }


def designated_slope_barrier():
    constants = []
    for c in DEPOSITS:
        good = []
        for n in range(-729, -95):
            if (n + c) % 115:
                continue
            word, _ = first_word(F(n, 115))
            constants.append({"c": c, "n": n, "word": word, "ones": word.count("1")})
            if word.count("1") == 5:
                good.append(n)
        require(good == [-c], "constant source forces its own rational output")
    switches = []
    for depth in (1, 2, 4, 8, 16, 32):
        length = depth + 1
        code = (0,) * length + (1, 0)
        r = source_lift(code)
        guarded_source(r, code)
        z, y, k = r, (13 * r - 172) // 128, 0
        require(2 <= y < r, "positive ordinary one-time remainder price")
        output = y
        for i in range(length):
            word, _ = first_word(y)
            require(
                word == (WORDS[0] if i < length - 1 else "1111000"),
                "late first switch has four actual output ones",
            )
            for _ in range(7):
                k += int(z % 2 == 0) - int(y % 2 == 0)
                z, y = native(z), native(y)
        require(
            k == 1 and 3 * y - F(13 * z - 136, 128) == 1,
            "exact first-switch count and carry",
        )
        switches.append(
            {
                "depth": depth,
                "source": r,
                "output": output,
                "guard": "".join(map(str, code)),
            }
        )
    return {"constants": constants, "ordinary_switches": switches}

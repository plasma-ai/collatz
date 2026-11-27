"""Exact deterministic checks for the stated ordinary-word domains."""

from fractions import Fraction as F
from itertools import product
from .words import affine, actual, admissible, zero_witness, word_from_reverse
from .histories import replay, history, first_meeting
from .checks import require

TAU = "111111101001100"
V = "011011000101101"
GE = ("1101110", "1110110")
H = F(287, 115)


def direct_tape_only(tape):
    """Enumerate words, independently of reverse-tree code.

    A paid word with k <= o has length < T. Deleting initial even bits
    increases price and preserves k, so it is enough to start with 1.
    """
    o, c = affine(tape)
    tested = priced = 0
    hits = []
    for length in range(1, len(tape)):
        for rest in product("01", repeat=length - 1):
            w = "1" + "".join(rest)
            k, cw = affine(w)
            tested += 1
            if k > o or 3**k * 2 ** len(tape) <= 3**o * 2**length:
                continue
            priced += 1
            if (2**length * c - 2 ** len(tape) * cw) % 3**k == 0:
                hits.append(w)
    return dict(tested=tested, price_eligible=priced, hits=hits)


def least_source(tape, modulus):
    o, c = affine(tape)
    binary = 2 ** len(tape)
    r = -c * pow(3**o, -1, binary) % binary
    return r + binary * (-r * pow(binary, -1, modulus) % modulus)


def packet_tests():
    o, c = affine(TAU)
    kv, cv = affine(V)
    require(
        (o, c, kv, cv) == (10, 68137, 8, 74698),
        "(o, c, kv, cv) == (10, 68137, 8, 74698)",
    )
    require(cv - c == 3**kv, "cv - c == 3 ** kv")
    require(admissible(TAU), "admissible(TAU)")
    direct = direct_tape_only(TAU)
    require(not direct["hits"], "not direct['hits']")
    require(
        all((zero_witness(TAU, j) is None for j in range(4))),
        "all((zero_witness(TAU, j) is None for j in range(4)))",
    )
    hit = zero_witness(TAU, 4)
    require(hit is not None, "hit is not None")
    require(
        word_from_reverse(hit["reverse_exponents"]) == "1" * 6 + V,
        "word_from_reverse(hit['reverse_exponents']) == '1' * 6 + V",
    )
    cases = []
    for h in range(3, 18):
        n0 = least_source(TAU, 3 ** (h - 2))
        for lift in range(4):
            n = n0 + lift * 2**15 * 3 ** (h - 2)
            m = 2**h * (n // 3 ** (h - 2)) - 1
            t, x = actual(n, 15)
            w, y = actual(m, 15 + h)
            require(
                t == TAU and w == "1" * h + V and (x == y) and (m > 0),
                "t == TAU and w == '1' * h + V and (x == y) and (m > 0)",
            )
            ratio = F(3 ** (h - 2), 2**h)
            require((ratio > 1) == (h >= 6), "(ratio > 1) == (h >= 6)")
            require(
                F(3 ** (8 + h), 2 ** (15 + h)) / F(3**10, 2**15) == ratio,
                "F(3 ** (8 + h), 2 ** (15 + h)) / F(3 ** 10, 2 ** 15) == ratio",
            )
            rem, s = (n, 0)
            while rem % 3 == 0:
                s += 1
                rem //= 3
            require(h <= s + 2, "h <= s + 2")
            require(3 ** (h - 2) <= n, "3 ** (h - 2) <= n")
            cases.append(dict(h=h, n=n, m=m, endpoint=x, ratio=str(ratio)))
    continuations = []
    for blocks in product(GE, repeat=2):
        t = TAU + "".join(blocks)
        n = least_source(t, 81)
        m = 64 * (n // 81) - 1
        require(
            actual(n, len(t)) == (t, actual(m, len(t) + 6)[1]),
            "actual(n, len(t)) == (t, actual(m, len(t) + 6)[1])",
        )
        require(
            actual(m, len(t) + 6)[0] == "1" * 6 + V + "".join(blocks),
            "actual(m, len(t) + 6)[0] == '1' * 6 + V + ''.join(blocks)",
        )
        require(zero_witness(t, 0) is None, "zero_witness(t, 0) is None")
        require(zero_witness(t, 4) is not None, "zero_witness(t, 4) is not None")
        continuations.append(dict(tape=t, n=n, m=m))
    originals = []
    for f in replay()["histories"]:
        n = f["original"]
        hs, _ = history(n)
        stop = f["entry_steps"] + 7 * f["K"]
        starts = [t for t in range(stop - 14) if actual(hs[t][0], 15)[0] == TAU]
        require(not starts, "not starts")
        originals.append(
            dict(
                K=f["K"],
                original=n,
                retained_steps=stop,
                packet_pattern_occurrences=starts,
            )
        )
    controls = []
    n = least_source(TAU, 81)
    for a, b in ((3, 1), (3, -1), (5, 1)):
        o, c = affine(TAU, a, b)
        k, cw = affine("1" * 6 + V, a, b)
        controls.append(
            dict(
                a=a,
                b=b,
                native_gain=str(F(a ** (k - o), 64)),
                required_intercept=str(F(64 * c - cw, a**k)),
            )
        )
    require(
        controls[-1]["required_intercept"] == "-1845064867/6103515625",
        "controls[-1]['required_intercept'] == '-1845064867/6103515625'",
    )
    return dict(
        tape=TAU,
        base_companion_word=V,
        direct_tape_only=direct,
        minimal_excess=4,
        literal_cases=cases,
        GE_extensions=continuations,
        original_tests=originals,
        controls=controls,
    )


def protected_entries():
    rows = []
    for f in replay()["histories"]:
        tau, _ = actual(f["original"], f["entry_steps"])
        o, c = affine(tau)
        clocks = [j for j, b in enumerate(tau) if b == "1"] + [len(tau)]
        exponents = [b - a for a, b in zip(clocks, clocks[1:])]
        require(set(exponents) <= {1, 2}, "set(exponents) <= {1, 2}")
        bounds = []
        for j, a in enumerate(exponents):
            if a == 2:
                tail = tau[clocks[j + 1] :]
                oo, cc = affine(tail)
                bounds.append(F(cc, 3**oo) + F(2 ** len(tail), 3**oo) * H)
        S = F(c, 3**o) + F(2 ** len(tau), 3**o) * H
        require(max(bounds) < 4, "max(bounds) < 4")
        require(S < 3, "S < 3")
        require(S - 1 + F(2, 3) ** o < 2, "S - 1 + F(2, 3) ** o < 2")
        require(admissible(tau), "admissible(tau)")
        rows.append(
            dict(
                K=f["K"],
                tape=tau,
                exponents=exponents,
                after_two_suffix_bounds=list(map(str, bounds)),
                total_forcing_bound=str(S),
                zero_scale_bound=str(S - 1 + F(2, 3) ** o),
            )
        )
    require(
        H - 1 + F(2, 3) ** 5 < 2 and F(319, 115) < 4,
        "H - 1 + F(2, 3) ** 5 < 2 and F(319, 115) < 4",
    )
    return rows


def small_formal_sources():
    out = []
    for m in (1, 3, 5):
        hs, cycle = history(m)
        odds = [(x, str(p)) for x, p in hs if x % 2]
        require(cycle[0] in (1, 2), "cycle[0] in (1, 2)")
        require(
            max((p for x, p in hs if x % 2), default=F(1)) <= F(3, 2),
            "max((p for x, p in hs if x % 2), default=F(1)) <= F(3, 2)",
        )
        out.append(dict(source=m, odd_history=odds))
    return out

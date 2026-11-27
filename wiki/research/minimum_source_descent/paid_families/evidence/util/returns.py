"""Exact checks for paid Z9 returns, entries, exits and the stated B trap.

Standard library only.  Checks remain active under -O.  Finite integer realizers check
coefficient/parity claims; they do not assert an infinite ordinary source.
"""

from .checks import need
from fractions import Fraction as F
import json
import random


def info(word, mult=3, constant=1):
    carry = odds = 0
    for j, bit in enumerate(word):
        if bit == "1":
            carry = mult * carry + constant * 2**j
            odds += 1
    return len(word), odds, carry


def expand(blocks):
    return "".join("110" if c == "A" else "101" for c in blocks)


def step(x, mult=3, constant=1):
    return (mult * x + constant) // 2 if x % 2 else x // 2


def follow(x, word, mult=3, constant=1):
    for bit in word:
        need((x % 2 == int(bit)), (x, bit))
        x = step(x, mult, constant)
    return x


def source(word):
    length, odds, carry = info(word)
    residue = -carry * pow(3, -odds, 2**length) % 2**length
    return residue or 2**length


def edge(w, head, old, new, mult=3, constant=1):
    n, o, c = info(w, mult, constant)
    m, j, ch = info(head, mult, constant)
    p, q = old
    pp, qq = new
    need((F(mult**j, 2**m) * p == pp * F(mult**o, 2**n)), 'exact obligation: F(mult ** j, 2 ** m) * p == pp * F(mult ** o, 2 ** n)')
    need((F(mult**j, 2**m) * q + F(ch, 2**m) == pp * F(c, 2**n) + qq), 'exact obligation: F(mult ** j, 2 ** m) * q + F(ch, 2 ** m) == pp * F(c, 2 ** n) + qq')


G = (F(5, 6), F(19, 6))
G0 = (F(5, 6), F(1, 2))
COMP = (F(5, 2), F(15, 2))
ENTRY = (F(5, 8), F(17, 8))


def return_word(d, k, exit_word=False):
    need((d in (3, 4) and k >= 0), 'exact obligation: d in (3, 4) and k >= 0')
    blocks = "A" * d + "BB" + "A" * k + "BBAB" + ("BB" if exit_word else "AA")
    first = "1" * (3 * d) + ("010" if d == 3 else "000")
    tail = "101110101010" + ("011001" if exit_word else "100001")
    head = first + "111" + "011" * k + tail
    return blocks, head


def entrance(d, kind):
    need((d >= 1), 'exact obligation: d >= 1')
    suffixes = {"BAAA": "101100001111", "BBAA": "101000110111",
                "BABAA": "101100100110111"}
    return "A" * d + kind, "111" + "011" * (d - 1) + suffixes[kind]


def state(e, h):
    den = 2 * 3**max(-e, 0)
    return F(5 * 3**max(e, 0), den), F(h, den)


def literal_case(blocks, head, old, new, native, realizer=0):
    # One more leading1 makes every final Z9 boundary odd.
    word = expand(blocks) + "1"
    n = source(word)
    period = 2**len(word)
    n += period * ((native - n) * pow(period, -1, 3) % 3)
    n += 3 * period * realizer
    b = old[0] * n + old[1]
    need((b.denominator == 1 and 0 < b < n), 'exact obligation: b.denominator == 1 and 0 < b < n')
    x = follow(n, expand(blocks))
    y = follow(int(b), head)
    need((y == new[0] * x + new[1]), 'exact obligation: y == new[0] * x + new[1]')
    ns, os, _ = info(expand(blocks))
    nh, oh, _ = info(head)
    price = new[0] * F(3**os, 2**ns) / F(3**oh, 2**nh)
    need((price == old[0]), 'exact obligation: price == old[0]')
    return 1


def native_cycle(n, mult, constant):
    x = n
    seen = set()
    word = ""
    while x not in seen:
        seen.add(x)
        word += str(x % 2)
        x = step(x, mult, constant)
    need((x == n), 'exact obligation: x == n')
    length, odds, _ = info(word, mult, constant)
    clock = F(mult**odds, 2**length)
    need(((clock > 1) if mult == 3 else (clock < 1)), 'exact obligation: clock > 1 if mult == 3 else clock < 1')
    return dict(mult=mult, constant=constant, n=n, word=word,
                clock=str(clock), completion="zero" if clock > 1 else "infinite")


def main():
    edges = 0
    for sign in (1, -1):
        def signed(s):
            return s[0], sign * s[1]

        for d in (3, 4):
            edge(expand("A" * d + "B"), "1" * (3 * d) + ("010" if d == 3 else "000"),
                 signed(G), signed((F(15, 2), F(71, 2))), constant=sign)
            edges += 1
        path = [
            ("B", "111", (F(15, 2), F(71, 2)), (F(45, 2), F(205, 2))),
            ("A", "011", (F(45, 2), F(205, 2)), (F(45, 2), F(205, 2))),
            ("B", "101", (F(45, 2), F(205, 2)), (F(45, 2), F(193, 2))),
            ("B", "110", (F(45, 2), F(193, 2)), (F(45, 2), F(179, 2))),
            ("A", "101", (F(45, 2), F(179, 2)), (F(45, 2), F(175, 2))),
            ("B", "010", (F(45, 2), F(175, 2)), (F(15, 2), F(53, 2))),
            ("AA", "100001", (F(15, 2), F(53, 2)), G),
            ("BB", "011001", (F(15, 2), F(53, 2)), COMP),
            ("A", "110", COMP, COMP),
            ("B", "011", COMP, COMP),
            ("A", "1", ENTRY, G),
            ("A", "111", G0, (F(5, 2), F(5, 2))),
            ("A", "011", (F(5, 2), F(5, 2)), (F(5, 2), F(5, 2))),
        ]
        for w, h, old, new in path:
            edge(expand(w), h, signed(old), signed(new), constant=sign)
            edges += 1
        for d in (1, 3, 7, 31):
            for kind in ("BAAA", "BBAA", "BABAA"):
                w, h = entrance(d, kind)
                edge(expand(w), h, signed(G0), signed(G), constant=sign)
                need((info(h)[:2] == info(expand(w))[:2]), 'exact obligation: info(h)[:2] == info(expand(w))[:2]')
                edges += 1

    count = 0
    rng = random.Random(20261029)
    for trial in range(40):
        blocks = head = ""
        for _ in range(rng.randrange(1, 8)):
            w, h = return_word(rng.choice((3, 4)), rng.choice((0, 1, 2, 7, 40)))
            blocks += w
            head += h
        end = G
        if trial % 2:
            w, h = return_word(rng.choice((3, 4)), rng.randrange(8), True)
            blocks += w
            head += h
            end = COMP
            tail = "".join(rng.choice("AB") for _ in range(8))
            blocks += tail
            head += "".join("110" if c == "A" else "011" for c in tail)
        edge(expand(blocks), head, G, end)
        count += literal_case(blocks, head, G, end, 1, trial % 3)
        for kind in ("BAAA", "BBAA", "BABAA"):
            w, h = entrance(rng.choice((1, 3, 7, 31)), kind)
            edge(expand(w + blocks), h + head, G0, end)
            count += literal_case(w + blocks, h + head, G0, end, 0, trial % 3)
        for native in (0, 1, 2):
            edge(expand("A" + blocks), "1" + head, ENTRY, end)
            count += literal_case("A" + blocks, "1" + head, ENTRY, end, native, trial % 3)

    # Exact long-B trap, including its two original-source entrance heads.
    S, U = state(-2, -55), state(-4, -65)
    for h, out in ((-51, "011110010011"), (-53, "110010110011")):
        edge(expand("AAAB"), out, state(-1, h), S)
        for realizer in range(3):
            count += literal_case("AAAB", out, state(-1, h), S, h % 3, realizer)
    edge(expand("B"), "110", S, S)
    edge(expand("A"), "000", S, U)
    edge(expand("B"), "011", U, state(-4, 125))
    edge(expand("A"), "110", U, state(-4, 25))
    for m in range(4, 42, 2):
        V = state(-m, 25)
        hp = 5 * (19 + 3**m) // 4
        need((4 * hp == 5 * (19 + 3**m) and hp > 35), 'exact obligation: 4 * hp == 5 * (19 + 3 ** m) and hp > 35')
        edge(expand("A"), "000", V, state(-m - 2, 25))
        edge(expand("B"), "110", V, state(-m, hp))

    # Rebuild the common-return slope with native5 carries.
    rows = []
    for k in (0, 1):
        w, h = return_word(3, k)
        ns, os, cs = info(expand(w), 5)
        nh, oh, ch = info(h, 5)
        need(((ns, os) == (nh, oh)), 'exact obligation: (ns, os) == (nh, oh)')
        rows.append((cs, 5**os - 2**ns, ch))
    c, d, h = rows[0]
    cc, dd, hh = rows[1]
    slope = F(h * dd - hh * d, c * dd - cc * d)
    offset = (slope * c - h) / d
    need((slope == F(-19226214252213, 1290144389506490) < 0), 'exact obligation: slope == F(-19226214252213, 1290144389506490) < 0')
    for k in (0, 1):
        w, h = return_word(3, k)
        edge(expand(w), h, (slope, offset), (slope, offset), mult=5)
    five_companion = (F(7, 2), F(35, 34))
    edge("110", "110", five_companion, five_companion, mult=5)
    edge("101", "011", five_companion, five_companion, mult=5)
    need((119 % 17 == 0 and 35 % 17 == 1), 'exact obligation: 119 % 17 == 0 and 35 % 17 == 1')
    cycles = [native_cycle(n, 3, -1) for n in (1, 5, 17)]
    cycles += [native_cycle(n, 5, 1) for n in (1, 13, 17)]
    print(json.dumps(dict(symbolic_edges=edges, literal_integer_heads=count,
                          original_prices=["5/6", "5/8"],
                          native_five_return_slope=str(slope), cycles=cycles), indent=2))


if __name__ == "__main__":
    main()

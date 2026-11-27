"""Separate bitwise decider for the supplied dyadic endpoint, author check."""

import json
from collections import Counter
from itertools import product
from pathlib import Path
from time import monotonic

from checks import need

OWNER = Path(__file__).resolve().parents[1]
HERE = OWNER / "output"
ASSETS = OWNER.parents[1] / "ancestor_bridges/evidence/assets"


def carry(word):
    a = c = 0
    for i, bit in enumerate(word):
        if bit:
            a += 1
            c = 3 * c + (1 << i)
    return (a, c)


def decode(total, count, length, powers):
    bits = []
    while length:
        if count == 0:
            return bits + [0] * length if total == 0 else None
        if count > length or total <= 0:
            return None
        bit = total % 2
        if bit:
            total -= powers[count - 1]
            count -= 1
        total //= 2
        bits.append(bit)
        length -= 1
    return bits if total == 0 and count == 0 else None


started = monotonic()
for length in range(1, 13):
    seen = {}
    powers = [3**a for a in range(length + 1)]
    for bits in product((0, 1), repeat=length):
        a, c = carry(bits)
        need((a, c) not in seen, "check_bridge: (a, c) not in seen")
        seen[a, c] = bits
        need(
            decode(c, a, length, powers) == list(bits),
            "check_bridge: decode(c, a, length, powers) == list(bits)",
        )
    if length <= 7:
        for a in range(length + 1):
            for c in range(3**length - 2**length + 2):
                answer = decode(c, a, length, powers)
                need(
                    (answer is not None) == ((a, c) in seen),
                    "check_bridge: (answer is not None) == ((a, c) in seen)",
                )
d = json.loads((ASSETS / "shadow.json").read_text())
num, den = (int(d[k], 16) for k in ("shadow_numerator_hex", "shadow_denominator_hex"))
length = den.bit_length() - 1
need(
    den == 1 << length and num % 2 and (length == 2251),
    "check_bridge: den == 1 << length and num % 2 and (length == 2251)",
)
phases = [-1, -5, -7, -10, -17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34]
powers = [3**a for a in range(length + 1)]
solutions = []
counts = Counter()
for c in phases:
    for a in range(length + 1):
        word = decode(num - powers[a] * c, a, length, powers)
        counts[c] += 1
        if word is not None:
            aa, cc = carry(word)
            need(
                aa == a and powers[a] * c + cc == num,
                "check_bridge: aa == a and powers[a] * c + cc == num",
            )
            solutions.append({"phase": c, "odds": a, "word": "".join(map(str, word))})
need(not solutions, "check_bridge: not solutions")
result = {
    "length": length,
    "checked_per_phase": dict(counts),
    "solutions": solutions,
    "exhaustive_small_lengths": 12,
    "absent_carry_check_lengths": 7,
    "seconds": round(monotonic() - started, 3),
}
(HERE / "check_bridge.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))

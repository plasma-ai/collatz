"""Exact finite test of an H2, word-complete formal tape with polynomial growth.

The infinite construction explicitly has no nonnegative integer realizer:
one new binary source digit is forced to one at each insertion stage. Every
finite prefix has positive ordinary lifts. No divergent integer is exhibited.
"""

from itertools import product
import json
from pathlib import Path


def require(condition, message):
    """Keep mathematical checks active under python -O."""
    if not condition:
        raise ValueError(message)


def output_path(name):
    target = Path(__file__).resolve().parents[1] / "output" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


class Tape:
    def __init__(self):
        self.word = []
        self.odd_count = 0
        self.pnum = 1
        self.residue = 0
        self.endpoint = 0

    @property
    def t(self):
        return len(self.word)

    def append(self, e):
        t = self.t
        if self.endpoint % 2 != e:
            self.residue += 1 << t
            self.endpoint += self.pnum
        require(self.endpoint % 2 == e, "self.endpoint % 2 == e")
        self.endpoint = (3 * self.endpoint + 1) // 2 if e else self.endpoint // 2
        self.word.append(e)
        self.odd_count += e
        self.pnum *= 3**e
        require(0 <= self.residue < 1 << self.t, "0 <= self.residue < 1 << self.t")

    def block(self, word):
        for e in word:
            self.append(e)

    def filler(self):
        threshold = (self.t + 1) ** 4 << self.t
        self.block((1, 1, 0) if self.pnum < threshold else (1, 0))

    def in_band(self):
        threshold = (self.t + 1) ** 4 << self.t
        return 3 * self.pnum >= 2 * threshold and 8 * self.pnum <= 9 * threshold


def main():
    tape = Tape()
    for _ in range(512):
        tape.block((1, 1, 0))
    initial_threshold = (tape.t + 1) ** 4 << tape.t
    require(
        initial_threshold <= tape.pnum < initial_threshold << 128,
        "initial_threshold <= tape.pnum < initial_threshold << 128",
    )
    require(
        10 * 9 * 4097**4 > 11 * 8 * 4100**4, "10 * 9 * 4097 ** 4 > 11 * 8 * 4100 ** 4"
    )
    stages = []
    for i in range(16, 48):
        while tape.t < i**3:
            tape.filler()
        require(i**3 <= tape.t <= i**3 + 2, "i ** 3 <= tape.t <= i ** 3 + 2")
        require(tape.in_band(), "tape.in_band()")
        start = tape.t
        diagonal = 1 - tape.endpoint % 2
        tape.append(diagonal)
        require(tape.residue >> start & 1, "tape.residue >> start & 1")
        j = i - 15
        universal = [int(e) for e in bin(j + 1)[3:]]
        require(
            len(universal) <= i.bit_length() - 1, "len(universal) <= i.bit_length() - 1"
        )
        tape.block(universal + [0])
        stages.append(
            dict(
                i=i,
                source_bit_position=start,
                diagonal=diagonal,
                universal="".join(map(str, universal)),
                anchor=tape.t,
            )
        )
    tape.append(0)
    word = tape.word
    depth = [0] * len(word)
    envelope = [0] * len(word)
    for t in range(len(word) - 1, -1, -1):
        depth[t] = 1 + (depth[t + 1] if t + 1 < len(word) else 0) if word[t] else 0
        envelope[t] = max(3 * depth[t], envelope[t + 1] - 2 if t + 1 < len(word) else 0)
    require(depth[0] == 2 and envelope[0] == 6, "depth[0] == 2 and envelope[0] == 6")
    for row in stages:
        require(envelope[row["anchor"]] <= 6, "envelope[row['anchor']] <= 6")
        require(
            tape.residue >> row["source_bit_position"] & 1,
            "tape.residue >> row['source_bit_position'] & 1",
        )
        row["finite_envelope"] = envelope[row["anchor"]]
    lift = next((k for k in (1, 2, 3) if (tape.residue + (k << len(word))) % 3 == 0))
    source = tape.residue + (lift << len(word))
    u0 = (source + 1) // 4
    x = source
    pnum = 1
    first_insertion = stages[0]["source_bit_position"]
    for t, e in enumerate(word):
        require(x > 0 and x % 2 == e, "x > 0 and x % 2 == e")
        require((x + 1) % (1 << depth[t]) == 0, "(x + 1) % (1 << depth[t]) == 0")
        require((x + 1 >> depth[t]) % 2, "(x + 1 >> depth[t]) % 2")
        require(x + 1 >> depth[t] >= u0, "x + 1 >> depth[t] >= u0")
        if depth[t] <= 2:
            require(pnum << 2 - depth[t] >= 1 << t, "pnum << 2 - depth[t] >= 1 << t")
        else:
            require(pnum >= 1 << t + depth[t] - 2, "pnum >= 1 << t + depth[t] - 2")
        if t >= first_insertion:
            require(16 * pnum >= (t + 1) ** 3 << t, "16 * pnum >= (t + 1) ** 3 << t")
            require(pnum <= 16 * (t + 1) ** 5 << t, "pnum <= 16 * (t + 1) ** 5 << t")
        x = (3 * x + 1) // 2 if e else x // 2
        pnum *= 3**e
    require(
        x == tape.endpoint + lift * tape.pnum, "x == tape.endpoint + lift * tape.pnum"
    )
    rendered = "".join(map(str, word))
    for length in range(1, 5):
        for bits in product("01", repeat=length):
            require("".join(bits) in rendered, "''.join(bits) in rendered")
    result = dict(
        length=len(word),
        odd_count=tape.odd_count,
        positive_lift_bits=source.bit_length(),
        positive_lift_mod3=source % 3,
        all_words_through_length=4,
        source_envelope=envelope[0],
        anchor_count=len(stages),
        max_anchor_envelope=max((row["finite_envelope"] for row in stages)),
        maximum_depth=max(depth),
        polynomial_bounds="(t+1)^3/16 <= P(t) <= 16*(t+1)^5",
        polynomial_bound_from=first_insertion,
        leading_forward_minimum_checked_through=len(word) - 1,
        stages=stages,
    )
    output_path("polynomial_tape.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "stages"}, indent=2))


if __name__ == "__main__":
    main()

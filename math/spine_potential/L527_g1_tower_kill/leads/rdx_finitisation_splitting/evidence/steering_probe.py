#!/usr/bin/env python3
"""Exact-integer probe of the steering lemma on the burst--cooldown class.

Legs (every check exit-determining; assertions name their content):
  (1) the frontier-digit identity eta_N = omega_N XOR parity(T^N(R_N))
      against the independent cylinder/modular-inverse residue on
      pseudo-random words, plus the ghost (1^inf -> nu = -1) and the
      (10)^inf -> nu = 1 rational anchor;
  (2) the 9-cycle steered build with alternating digit prescriptions:
      all prescriptions verified INDEPENDENTLY off the cylinder residue,
      strict anchor-score descent (all anchors pd in-word), both gap
      branches exercised, dips and growing episodes present, DIV* gauge
      floors growing at the decisions, the full prefix realized by a
      genuine positive integer;
  (3) two-gap freedom: the unsteered all-29 and all-30 variants both
      keep strict descent;
  (4) the mutation control: common zeros 29 -> 27 breaks descent at the
      cooldown-to-entry hop (the boundary is g >= 28).

Finite evidence only: prefixes and a terminating lift; class membership
of the infinite steered words is the candidate proof's, not the probe's.
"""

from __future__ import annotations

import json
import random


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def ceil_log2_pow3(d: int) -> int:
    return (3**d - 1).bit_length()


def cylinder_residue(word: list[int]) -> int:
    c = 0
    ones = 0
    for k, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << k)
            ones += 1
    modulus = 1 << len(word)
    return (-c * pow(pow(3, ones, modulus), -1, modulus)) % modulus


def digits_by_frontier(word: list[int]) -> list[int]:
    y = 0
    p3 = 1
    out = []
    for bit in word:
        eta = bit ^ (y & 1)
        y = shortcut(y + eta * p3)
        if bit:
            p3 *= 3
        out.append(eta)
    return out


def frontier_identity_checks(samples: int, length: int) -> None:
    rng = random.Random(0)
    for _ in range(samples):
        word = [rng.randint(0, 1) for _ in range(length)]
        etas = digits_by_frontier(word)
        r = cylinder_residue(word)
        got = [(r >> k) & 1 for k in range(length)]
        assert etas == got, "frontier digits disagree with cylinder residue"
    ghost = digits_by_frontier([1] * 64)
    assert ghost == [1] * 64, "1^inf must give all-ones digits (nu = -1)"
    ten = digits_by_frontier([1, 0] * 32)
    assert ten == [1] + [0] * 63, "(10)^inf must give nu = 1"


class Steered:
    """Emit the steered burst--cooldown word, one letter at a time."""

    def __init__(self) -> None:
        self.word: list[int] = []
        self.y = 0
        self.p3 = 1
        self.decisions: list[tuple[int, int, int]] = []

    def emit(self, bit: int) -> int:
        eta = bit ^ (self.y & 1)
        self.y = shortcut(self.y + eta * self.p3)
        if bit:
            self.p3 *= 3
        self.word.append(bit)
        return eta

    def emit_entry(self, entry: int) -> None:
        for _ in range(entry - 1):
            self.emit(1)
        self.emit(0)


def build_steered(cycles: int, entry: int = 20, zeros: int = 29,
                  steer: bool = True) -> Steered:
    s = Steered()
    s.emit(1)
    s.emit_entry(entry)
    for j in range(1, cycles + 1):
        d = entry
        for _ in range(j + 3):
            d = ceil_log2_pow3(d)
            for _ in range(d):
                s.emit(1)
            s.emit(0)
        s.emit(1)
        for _ in range(zeros):
            s.emit(0)
        if steer:
            want = 1 if j % 2 == 1 else 0
            omega = want ^ (s.y & 1)
            position = len(s.word)
            got = s.emit(omega)
            assert got == want, "steered digit missed its prescription"
            s.decisions.append((position, want, zeros if omega else zeros + 1))
            if omega == 0:
                s.emit(1)
        else:
            s.emit(1)
        s.emit_entry(entry)
    return s


def anchors_of(word: list[int]) -> list[tuple[int, int]]:
    out = []
    k = 0
    n = len(word)
    while k < n:
        if word[k]:
            rho = k
            while k < n and word[k]:
                k += 1
            out.append((rho, k - rho))
        else:
            k += 1
    return out


def anchor_quantities(anchors: list[tuple[int, int]]) -> tuple[list[int], list[int]]:
    scores = [3 * d - 2 * rho for rho, d in anchors]
    q = []
    for i, (rho, d) in enumerate(anchors[:-1]):
        e = rho + d
        q.append(max(0, max(3 * db - 2 * (rb - e) for rb, db in anchors[i + 1:])))
    return scores, q


def gauge_floors_at(word: list[int], positions: list[int]) -> list[int]:
    want = set(positions)
    c = 0
    p3 = 1
    out = {}
    for k, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << k)
            p3 *= 3
        if k in want:
            out[k] = (p3 + c).bit_length() - 1 - (k + 1)
    return [out[p] for p in positions]


def realizes_prefix(seed: int, word: list[int]) -> bool:
    x = seed
    for bit in word:
        if (x & 1) != bit:
            return False
        x = shortcut(x)
    return True


def main() -> int:
    frontier_identity_checks(samples=50, length=120)

    cycles = 9
    s = build_steered(cycles)
    n = len(s.word)
    anchors = anchors_of(s.word)
    scores, q = anchor_quantities(anchors)

    assert len(s.decisions) == cycles, "one decision per cycle"
    r = cylinder_residue(s.word)
    for position, want, _ in s.decisions:
        assert (r >> position) & 1 == want, (
            "cylinder residue contradicts a prescribed digit")
    wants = [w for _, w, _ in s.decisions]
    assert wants == [1, 0] * 4 + [1], "alternating prescription pattern"
    gaps = {g for _, _, g in s.decisions}
    assert gaps == {29, 30}, "both gap branches must be exercised"

    assert all(scores[i] > scores[i + 1] for i in range(len(scores) - 1)), (
        "strict anchor-score descent (all anchors pd) failed")
    dips = [v for v in q if v <= 2]
    assert len(dips) == 2 * cycles, "one burst-top and one cooldown dip per cycle"
    episode_lengths = []
    run = 0
    for v in q:
        if v > 2:
            run += 1
        elif run:
            episode_lengths.append(run)
            run = 0
    if run:
        episode_lengths.append(run)
    assert episode_lengths[: cycles] == [j + 3 for j in range(1, cycles + 1)], (
        "maximal Q>2 episode lengths must grow as the schedule j+3")

    floors = gauge_floors_at(s.word, [p for p, _, _ in s.decisions])
    assert all(floors[i] < floors[i + 1] for i in range(len(floors) - 1)), (
        "DIV* gauge floors must grow at the decisions")
    assert floors[0] >= 149, "first-decision gauge floor at least 149 bits"

    lift = cylinder_residue(s.word) or (1 << n)
    assert realizes_prefix(lift, s.word), (
        "cylinder lift must realize the steered prefix as a positive integer")

    for zeros in (29, 30):
        u = build_steered(3, zeros=zeros, steer=False)
        a = anchors_of(u.word)
        sc, _ = anchor_quantities(a)
        assert all(sc[i] > sc[i + 1] for i in range(len(sc) - 1)), (
            f"two-gap freedom: unsteered gap-{zeros} variant must descend")

    m = build_steered(3, zeros=27, steer=False)
    a27 = anchors_of(m.word)
    sc27, _ = anchor_quantities(a27)
    assert any(sc27[i] <= sc27[i + 1] for i in range(len(sc27) - 1)), (
        "mutation control: the gap-27 variant must break strict descent")

    print(json.dumps({
        "letters": n,
        "anchors": len(anchors),
        "decisions": s.decisions,
        "dips_q_le_2": len(dips),
        "episode_lengths": episode_lengths,
        "gauge_floors_at_decisions": floors,
        "lift_bits": lift.bit_length(),
    }, indent=2))
    print("steering probe green: identity, prescriptions (independent),"
          " descent, dips/episodes, gauge growth, lift, two-gap freedom,"
          " gap-27 mutation fired")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

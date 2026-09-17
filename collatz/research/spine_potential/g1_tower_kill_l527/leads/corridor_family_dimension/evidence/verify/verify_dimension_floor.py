#!/usr/bin/env python3
"""Independent exact verifier for subject 3 (LEMMA A / THEOREM B / COROLLARY C).

This file imports none of the author's evidence code.  The block geometry is
rebuilt from the pinned prose (d_q = 6q + 24, greedy maximal m by monotone
binary search on the exact power inequality), the control family frees ALL
cell slots per LEMMA A, and the pd decision is a full suffix scan that
iterates every position with start <= p (no early break).

Baseline:
    python3 verify_dimension_floor.py

Firing input (must exit nonzero):
    python3 verify_dimension_floor.py --phi1=110
"""

from __future__ import annotations

import argparse
from decimal import Decimal, getcontext
from fractions import Fraction
import random


SEED = 33_527_106
CELLS = {0: (1, 0, 0), 1: (0, 1, 0)}


def last_true(predicate) -> int:
    if not predicate(0):
        raise AssertionError("defining inequality already false at zero")
    lo, hi = 0, 1
    while predicate(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if predicate(mid):
            lo = mid
        else:
            hi = mid
    return lo


def build_family_word(max_q: int, control_bits, cells=CELLS):
    """One member w_c: every one of the m_i cell slots takes control_bits()."""

    word: list[int] = []
    geometry: list[tuple[int, int]] = []
    starts: list[int] = []
    cell_starts: list[int] = []
    n = 0
    power3 = 1
    for q in range(1, max_q + 1):
        d = 6 * q + 24
        for _rank in range(1 << q):
            anchored = power3 * pow(3, d)
            base_exponent = n + d + 1

            def admissible(m: int) -> bool:
                return (anchored * pow(3, m)).bit_length() > base_exponent + 3 * m

            m = last_true(admissible)
            starts.append(n)
            word.extend([1] * d)
            word.append(0)
            for _slot in range(m):
                cell_starts.append(len(word))
                word.extend(cells[control_bits()])
            n = len(word)
            power3 = anchored * pow(3, m)
            geometry.append((d, m))
            if not (power3.bit_length() > n and 3 * power3 < (1 << (n + 3))):
                raise AssertionError(("boundary-band", q, n, m))
    return tuple(word), tuple(geometry), tuple(starts), tuple(cell_starts)


def lemma_a_check(max_q: int):
    """Control-blindness plus per-member certificates over own control streams."""

    members = []
    for tag in range(8):
        rng = random.Random(SEED + tag)
        members.append(("rng%d" % tag, lambda rng=rng: rng.randrange(2)))
    members.append(("all0", lambda: 0))
    members.append(("all1", lambda: 1))

    reference = None
    pd_reference = None
    for tag, stream in members:
        word, geometry, starts, cell_starts = build_family_word(max_q, stream)
        if reference is None:
            reference = (geometry, starts, cell_starts, len(word))
        elif (geometry, starts, cell_starts, len(word)) != reference:
            raise AssertionError(("geometry-not-control-blind", tag))

        # P_N >= 1 at every position and v <= 1 at every cell-zone position.
        power3 = 1
        in_anchor = [False] * len(word)
        for (d, m), s in zip(geometry, starts):
            for j in range(d):
                in_anchor[s + j] = True
        for pos, letter in enumerate(word):
            if letter:
                power3 *= 3
            if power3.bit_length() <= pos + 1:
                raise AssertionError(("P-below-1", tag, pos))
        depth = [0] * (len(word) + 1)
        for pos in range(len(word) - 1, -1, -1):
            depth[pos] = depth[pos + 1] + 1 if word[pos] else 0
        for pos in range(len(word)):
            if not in_anchor[pos] and depth[pos] > 1:
                raise AssertionError(("cell-zone-run", tag, pos, depth[pos]))

        # pd set by full suffix scan (every future position inspected), on the
        # prefix whose future is complete relative to the last built anchor.
        stop = starts[-1]
        score = [3 * depth[pos] - 2 * pos for pos in range(len(word))]
        pd_set = []
        running = None
        for pos in range(len(word) - 1, -1, -1):
            running = score[pos] if running is None else max(running, score[pos])
            if pos < stop and score[pos] == running:
                pd_set.append(pos)
        pd_set.reverse()
        if pd_reference is None:
            pd_reference = pd_set
        elif pd_set != pd_reference:
            raise AssertionError(("pd-set-not-control-blind", tag))
        if any(depth[p] == 0 for p in pd_set):
            raise AssertionError(("zero-depth-pd", tag))

        # Closed form (9): pd positions are anchor offsets with 5j <= delta_i.
        expected = []
        for (d, m), s, (d2, _m2) in zip(geometry, starts, geometry[1:]):
            delta = 5 * d + 2 + 6 * m - 3 * d2
            if delta <= 0:
                raise AssertionError(("anchor-descent", tag, s, delta))
            expected.extend(s + j for j in range(d) if 5 * j <= delta)
        expected = [p for p in expected if p < stop]
        if pd_set != expected:
            raise AssertionError(("pd-closed-form", tag, pd_set[:5], expected[:5]))

        # DIV* deposit: 8*carry grows past blocks*power3 (one >1/8 per block).
        power3, carry, deposits = 1, 0, 0
        ends = {s + d + 1 + 3 * m for (d, m), s in zip(geometry, starts)}
        for pos, letter in enumerate(word):
            if letter:
                carry = 3 * carry + (1 << pos)
                power3 *= 3
            if pos + 1 in ends:
                deposits += 1
        if 8 * carry <= deposits * power3:
            raise AssertionError(("S-growth", tag, deposits))
    return reference, len(members), len(pd_reference)


def slot_flip_check(max_q: int) -> int:
    """Flipping one control slot changes exactly that cell's first two letters."""

    rng = random.Random(SEED)
    checked = 0
    bits = []

    def replay(flip_at: int | None):
        it = iter(range(10**9))

        def stream():
            i = next(it)
            while len(bits) <= i:
                bits.append(rng.randrange(2))
            b = bits[i]
            return 1 - b if i == flip_at else b

        return build_family_word(max_q, stream)

    word0, geometry0, starts0, cell_starts0 = replay(None)
    for slot in range(0, len(cell_starts0), 7):
        word1, geometry1, starts1, cell_starts1 = replay(slot)
        if (geometry1, starts1, cell_starts1) != (geometry0, starts0, cell_starts0):
            raise AssertionError(("flip-moved-geometry", slot))
        diff = [i for i in range(len(word0)) if word0[i] != word1[i]]
        s = cell_starts0[slot]
        if diff != [s, s + 1]:
            raise AssertionError(("flip-support", slot, diff[:4], s))
        checked += 1
    return checked


def theorem_b_check(max_q: int):
    """f(N)/N at plateau ends climbs toward lambda/(2 log2 3), gap shrinking."""

    getcontext().prec = 60
    lg3 = Decimal(3).ln() / Decimal(2).ln()
    lam = lg3 - 1
    target = lam / (2 * lg3)
    # Exact algebra in x = log2 3 with rational coefficients:
    # gamma + 3*lambda = (3 - x) + 3(x - 1) = 2x, and
    # lambda/(2x) = (x-1)/(2x) = 1/2 - 1/(2x).
    ga, gb = Fraction(3), Fraction(-1)          # gamma  = 3 - x
    la, lb = Fraction(-1), Fraction(1)          # lambda = x - 1
    sa, sb = ga + 3 * la, gb + 3 * lb
    if (sa, sb) != (Fraction(0), Fraction(2)):
        raise AssertionError(("gamma+3lambda", sa, sb))
    if abs(target - (Decimal("0.5") - 1 / (2 * lg3))) > Decimal(10) ** -50:
        raise AssertionError("half-identity")
    if str(target)[:11] != "0.184535123":
        raise AssertionError(("dim-value", str(target)[:14]))

    _word, geometry, starts, _cell_starts = build_family_word(max_q, lambda: 0)
    ratios = []
    boundary = 0
    slots_before = 0
    for (d, m), s in zip(geometry, starts):
        boundary = s + d + 1 + 3 * m
        slots_before += m
        ratios.append(Fraction(slots_before, boundary))
    last = ratios[-1]
    gaps = [target - Decimal(r.numerator) / Decimal(r.denominator) for r in ratios]
    if not all(g > 0 for g in gaps):
        raise AssertionError("ratio-overshoot")
    if not gaps[-1] < gaps[len(gaps) // 2] < gaps[0]:
        raise AssertionError(("gap-not-shrinking", gaps[0], gaps[-1]))
    return len(geometry), float(last), float(target), float(gaps[-1])


def nu_residue(word) -> int:
    """Own ledger: R_N = -C_N * 3^{-O_N} mod 2^N."""

    carry, power3, n = 0, 1, len(word)
    for pos, letter in enumerate(word):
        if letter:
            carry = 3 * carry + (1 << pos)
            power3 *= 3
    modulus = 1 << n
    return (-carry * pow(power3, -1, modulus)) % modulus


def corollary_c_check(trials: int, length: int):
    """Isometry: first-difference position n gives 2-adic valuation exactly n;
    and x mod 2^N round-trips through its parity word (bijection levelwise)."""

    rng = random.Random(SEED + 99)
    for trial in range(trials):
        w = [rng.randrange(2) for _ in range(length)]
        # prefix compatibility along one word
        prev = None
        for cut in range(1, length + 1):
            r = nu_residue(w[:cut])
            if prev is not None and (r - prev) % (1 << (cut - 1)):
                raise AssertionError(("prefix-compat", trial, cut))
            prev = r
        n = rng.randrange(length - 1)
        w2 = list(w)
        w2[n] ^= 1
        r1, r2 = nu_residue(w), nu_residue(w2)
        val = ((r1 - r2) % (1 << length)) | (1 << length)
        v2 = (val & -val).bit_length() - 1
        if v2 != n:
            raise AssertionError(("valuation", trial, n, v2))
        # round trip: x mod 2^N fixes the first parities; nu(parity word) = x
        bits = length
        x = rng.randrange(1 << bits)
        y, parities = x, []
        for _step in range(bits // 2):
            b = y & 1
            parities.append(b)
            y = (3 * y + 1) // 2 % (1 << bits) if b else y // 2
        r = nu_residue(parities)
        if (r - x) % (1 << (bits // 2)):
            raise AssertionError(("round-trip", trial, x))
    return trials


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phi1", default="010")
    args = parser.parse_args()
    if args.phi1 != "010":
        CELLS[1] = tuple(int(ch) for ch in args.phi1)
    reference, member_count, pd_count = lemma_a_check(5)
    flips = slot_flip_check(3)
    blocks, ratio, target, gap = theorem_b_check(9)
    trials = corollary_c_check(40, 96)
    geometry = reference[0]
    print(
        "PASS dimension_floor_disjoint "
        f"seed={SEED} members={member_count} blocks_lemmaA={len(geometry)} "
        f"pd_positions={pd_count} slot_flips={flips} isometry_trials={trials}"
    )
    print(f"THEOREM_B blocks={blocks} f/N={ratio:.6f} target={target:.6f} gap={gap:.6f}")
    print("CHECKS=6 FAILURES=0")


if __name__ == "__main__":
    main()

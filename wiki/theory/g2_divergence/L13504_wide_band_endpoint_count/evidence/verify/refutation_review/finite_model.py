#!/usr/bin/env python3
"""Reviewer's finite-model attacks on clause (a) of L13504.

A. Exhaustive endpoint counts. For Y = 2^j and one band [L, R L) with
   [L, R L) meeting [Y, 2Y), and k = ceil((4/3) log3 Y) (least k with
   3^(3k) >= 2^(4j)), count the distinct z_k in [Y, 2Y) over all paths of
   length k whose k + 1 values all lie in the band (no bad step). This is
   the eps k < 1 regime; the value window [Y^(1-rho), Y^(1+rho)] is NOT
   imposed, so the count is an upper bound for the admissible count there.
B. Lemma 3.2 on true clean blocks: for j = 8, 10, 12, 16, 20 and every band
   tried, an evenly spaced sample of at most about 200 surviving paths; every
   window of length m <= k of each is checked against the set of cell records
   of length m (exact), together with the word conditions on its labels. The
   threshold Z_m = m / (3 gamma_m ln 2) is computed in floating point.
C. The step from equal bin sums to (8.1) at a finite size (Y = 3^27), on the
   inner piece I_1 of a record whose advances are those of the phase u = 1.3
   at every position, over all 3^r toll strings of the piece.
D. The two-site carry example of section 4: which widths realize its record.
E. The size from which Lemma 7.1 (ii)'s explicit inequality holds (theta = 1/100).
F. Lemma 2.1, (2.1), (2.2) for every j, Lemma 2.2 and Lemma 3.1 (i)-(iii) on
   every path of 16 steps from every odd start below 2^14, in one band system
   of each width (one with a non-integer edge, one containing the cycle 1),
   bad edges and negative advances included. Exact rational arithmetic.
G. A width-5 record with two pairs of words of equal chart sum (equality of
   integers) and unequal toll sums at some site, if one exists for m <= 8.

Usage: nice -n 19 <repository>/.venv/bin/python -I finite_model.py
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction
from itertools import product

import numpy as np

ALPHA = math.log2(3)
D_R = {5: 285 / (360 * ALPHA), 8: 354 / (360 * ALPHA)}
TOLLS = (4, 2, 1)


def cut_points(m: int, width: int) -> list[Fraction]:
    """Return the sorted cut points u in [1, 2) of length m."""
    points = set()
    for i in range(m + 1):
        p3 = 3**i
        points.add(Fraction(1 << (p3 - 1).bit_length(), p3))
        if width == 5:
            den = 4 * p3
            p = 0
            while (5 << p) < den:
                p += 1
            points.add(Fraction(5 << p, den))
    return sorted(points)


def record_at(u: Fraction, m: int, width: int) -> tuple[tuple, tuple]:
    """Return (advances, caps) of the phase u at length m."""
    num, den = u.numerator, u.denominator
    floors = [((num * 3**i) // den).bit_length() - 1 for i in range(m + 1)]
    advances = tuple(floors[i + 1] - floors[i] for i in range(m))
    caps = tuple(
        2 if 4 * num * 3**i < (width * den) << floors[i] else 1 for i in range(m)
    )
    return advances, caps


def cell_record_set(m: int, width: int) -> set:
    """Return the set of records of the cells of length m."""
    cuts = cut_points(m, width)
    out = set()
    for j, left in enumerate(cuts):
        right = cuts[j + 1] if j + 1 < len(cuts) else Fraction(2)
        out.add(record_at((left + right) / 2, m, width))
    return out


def z_threshold(m: int, width: int) -> float:
    """Return Z_m = m / (3 gamma_m ln 2) (floating point, experiment only)."""
    phases = [(-i * ALPHA) % 1 for i in range(m + 1)]
    if width == 5:
        phases += [(math.log2(1.25) - i * ALPHA) % 1 for i in range(m + 1)]
    phases.sort()
    gaps = [b - a for a, b in zip(phases, phases[1:], strict=False)]
    gaps.append(1 - phases[-1] + phases[0])
    return 1.0001 * m / (3 * min(gaps) * math.log(2))


def clock(j: int) -> int:
    """Return k = ceil((4/3) log3 2^j), exactly."""
    k = 0
    while 3 ** (3 * k) < 2 ** (4 * j):
        k += 1
    return k


def survivors(low: int, width: int, k: int) -> tuple[np.ndarray, np.ndarray]:
    """Return (starts, ends) of the paths of length k inside [low, width low)."""
    start = low | 1
    z = np.arange(start, width * low, 2, dtype=np.int64)
    origin = z.copy()
    for _ in range(k):
        n = 3 * z + 1
        z = n // (n & -n)
        keep = (z >= low) & (z < width * low)
        z, origin = z[keep], origin[keep]
    return origin, z


def path_data(z0: int, low: int, width: int, k: int):
    """Return values, advances, labels and true caps of the path from z0."""
    values, exps = [z0], []
    for _ in range(k):
        n = 3 * values[-1] + 1
        e = (n & -n).bit_length() - 1
        values.append(n >> e)
        exps.append(e)
    labels = [(z // low).bit_length() - 1 for z in values]
    advances = [exps[i] - labels[i] + labels[i + 1] for i in range(k)]
    caps = [2 if 4 * z < (width * low) << b else 1 for z, b in zip(values, labels, strict=True)]
    return values, advances, labels, caps


def part_a_b() -> None:
    """Endpoint counts and Lemma 3.2 on true clean blocks."""
    for width in (5, 8):
        print(f'--- width {width}: d_R = {D_R[width]:.5f}')
        record_sets: dict[int, set] = {}
        z_m = {m: z_threshold(m, width) for m in range(1, 40)}
        windows_checked = windows_failed = small_failed = small_checked = 0
        for j in range(8, 22):
            y = 1 << j
            k = clock(j)
            best = (0, 0)
            # lower edges: a geometric grid across (Y / R, 2Y), plus the two
            # edges that make the band end at 2Y or start at Y
            lows = {int(round(y / width * (2 * width) ** (t / 48))) for t in range(1, 48)}
            lows |= {y, -(-2 * y // width)}
            lows = sorted(lo for lo in lows if y // width < lo < 2 * y)
            for low in lows:
                origin, ends = survivors(low, width, k)
                inside = (ends >= y) & (ends < 2 * y)
                count = np.unique(ends[inside]).size
                best = max(best, (count, low))
                if j in (8, 10, 12, 16, 20):
                    starts = np.unique(origin)
                    stride = max(1, starts.size // 200)
                    for z0 in starts[::stride].tolist():
                        values, adv, labels, caps = path_data(z0, low, width, k)
                        for m in range(1, k + 1):
                            if m not in record_sets:
                                record_sets[m] = cell_record_set(m, width)
                            for i0 in range(k - m + 1):
                                rec = (tuple(adv[i0:i0 + m]), tuple(caps[i0:i0 + m]))
                                word = all(
                                    labels[i0 + i] <= caps[i0 + i] for i in range(m)
                                ) and all(
                                    labels[i0 + i + 1] < labels[i0 + i] + adv[i0 + i]
                                    for i in range(m - 1)
                                )
                                if min(values[i0:i0 + m + 1]) >= z_m[m]:
                                    windows_checked += 1
                                    windows_failed += (rec not in record_sets[m]) or not word
                                else:
                                    small_checked += 1
                                    small_failed += rec not in record_sets[m]
            count, low = best
            ratio = count / y ** D_R[width]
            expo = math.log(count) / math.log(y) if count > 1 else float('nan')
            print(f'j = {j:2d}  k = {k:2d}  bands tried = {len(lows):2d}  max endpoints = '
                  f'{count:6d} (L = {low})  count / Y^d_R = {ratio:.4f}  '
                  f'log count / log Y = {expo:.4f}')
        print(f'width {width}: Lemma 3.2 windows above Z_m checked = {windows_checked}, '
              f'not a cell record or labels not a word = {windows_failed}')
        print(f'width {width}: windows below Z_m = {small_checked}, '
              f'not a cell record = {small_failed}')
        print(f'width {width}: Z_m for m = 1, 6, 12, 18: '
              + ', '.join(f'{z_m[m]:.1f}' for m in (1, 6, 12, 18)))


def part_c() -> None:
    """Bins against numerators on one inner piece at Y = 3^27."""
    n = 27
    k = -(-4 * n // 3)
    theta = Fraction(1, 100)
    d = math.ceil(theta * n)
    r = k // 4 - 2 * d
    s = (k // 4) + d  # inner piece I_1
    t = s + r
    q = 3**k
    big_m = -(-q // 3**n)
    # record: advances of the phase u = 1.3 at every position (a clean path)
    u = Fraction(13, 10)
    adv, _ = record_at(u, k, 8)
    partial = [0]
    for a in adv:
        partial.append(partial[-1] + a)
    p_mod = 3**t
    d_pow = 1 << (partial[k] - partial[s] + 2)
    d_inv = pow(d_pow, -1, p_mod)
    strings = np.array(list(product(TOLLS, repeat=r)), dtype=object)
    weights = [3 ** (t - 1 - i) * (1 << (partial[i] - partial[s] + 2)) for i in range(s, t)]
    numerators = [sum(w * int(x) for w, x in zip(weights, row, strict=True)) for row in strings]
    bins = np.array([(d_inv * b % p_mod) * big_m // p_mod for b in numerators], dtype=np.int64)
    nums = np.array(numerators, dtype=np.int64)
    bin_sums = ((bins[:, None] + bins[None, :]) % big_m).ravel()
    num_sums = (nums[:, None] + nums[None, :]).ravel()
    _, c_bins = np.unique(bin_sums, return_counts=True)
    _, c_nums = np.unique(num_sums, return_counts=True)
    _, c_joint = np.unique(num_sums * big_m + bin_sums, return_counts=True)
    en_bins = sum(int(h) ** 2 for h in c_bins)
    en_nums = sum(int(h) ** 2 for h in c_nums)
    joint = sum(int(h) ** 2 for h in c_joint)
    # one explicit witness: two pairs with equal bin sums and unequal numerator sums
    order = np.lexsort((num_sums, bin_sums))
    sb, sn = bin_sums[order], num_sums[order]
    hit = np.flatnonzero((sb[1:] == sb[:-1]) & (sn[1:] != sn[:-1]))[0]
    pair_a, pair_b = divmod(int(order[hit]), len(nums)), divmod(int(order[hit + 1]), len(nums))
    l1, l2 = pair_a
    l3, l4 = pair_b
    w = numerators[l1] + numerators[l2] - numerators[l3] - numerators[l4]
    jj = [int(bins[x]) for x in (l1, l2, l3, l4)]
    assert (jj[0] + jj[1] - jj[2] - jj[3]) % big_m == 0 and w != 0
    w_max = 2 * int(nums.max()) - 2 * int(nums.min())
    y = 3**n
    rhs = float(y) ** (-float(theta) / 2) * min(p_mod, d_pow, big_m)
    print(f'C: Y = 3^{n}, k = {k}, d = {d}, r = {r}, piece [{s}, {t}), M = {big_m},'
          f' P = 3^{t}, D = 2^{partial[k] - partial[s] + 2}')
    print(f'C: strings = {len(strings)}; quadruples with j1+j2 = j3+j4 (mod M) = {en_bins}')
    print(f'C: of which with B1+B2 = B3+B4: {joint}; with w != 0: {en_bins - joint}')
    print(f'C: quadruples with B1+B2 = B3+B4 (any bins) = {en_nums}')
    print(f'C: witness strings {tuple(strings[l1])}, {tuple(strings[l2])}, '
          f'{tuple(strings[l3])}, {tuple(strings[l4])}: bins {jj}, w = {w}')
    print(f'C: largest |w| = {w_max} against Y^(-theta/2) min(P, D, M) = {rhs:.1f}')


def part_d() -> None:
    """Records of length 2 with first advance 1 and both caps 2."""
    for width in (5, 8):
        recs = cell_record_set(2, width)
        hit = [rec for rec in recs if rec[0][0] == 1 and rec[1] == (2, 2)]
        print(f'D: width {width}: length-2 records with a_0 = 1 and caps (2, 2): {hit}')


def part_e() -> None:
    """Least log2 Y at which 256 r Y^(-4 theta / 5) <= Y^(-theta / 2), theta = 1/100."""
    theta = 0.01
    lo = 10
    while True:
        n = lo / ALPHA
        k = math.ceil(4 * n / 3)
        r = k // 4 - 2 * math.ceil(theta * n)
        if r >= 1 and math.log2(256 * r) - 0.8 * theta * lo <= -0.5 * theta * lo:
            break
        lo += 10
    print(f'E: Lemma 7.1 (ii) explicit inequality first holds near log2 Y = {lo}')


def floor_log2(x: Fraction) -> int:
    """Return floor(log2 x) for a positive rational x."""
    f = x.numerator.bit_length() - x.denominator.bit_length()
    return f if Fraction(2) ** f <= x else f - 1


def part_f() -> None:
    """Lemmas 2.1, 2.2 and 3.1 on true paths in band systems with a bad edge."""
    systems = {
        5: [Fraction(5, 2), Fraction(26), Fraction(263), Fraction(2700)],
        8: [Fraction(1), Fraction(17), Fraction(300), Fraction(5000)],
    }
    steps = 16
    for width, lows in systems.items():
        assert lows[0] >= 1 and all(b >= 2 * width * a for a, b in zip(lows, lows[1:]))
        ok = True
        paths = negative = bad = clean = residues = 0
        for z0 in range(1, 1 << 14, 2):
            values, exps = [z0], []
            for _ in range(steps):
                n = 3 * values[-1] + 1
                e = (n & -n).bit_length() - 1
                values.append(n >> e)
                exps.append(e)
            band = []
            for z in values:
                hit = [lo for lo in lows if lo <= z < width * lo]
                band.append(hit[0] if hit else None)
            labels = [floor_log2(z / lo) if lo else 0 for z, lo in zip(values, band, strict=True)]
            tolls = [4 >> b for b in labels]
            v = [t * z for t, z in zip(tolls, values, strict=True)]
            adv = [exps[i] - labels[i] + labels[i + 1] for i in range(steps)]
            part = [0]
            for a in adv:
                part.append(part[-1] + a)
            for i in range(steps):
                ok &= Fraction(2) ** adv[i] * v[i + 1] == 3 * v[i] + tolls[i]
                ok &= adv[i] >= -1
                negative += adv[i] == -1
                same = band[i] is not None and band[i] == band[i + 1]
                if same:
                    clean += 1
                    lo = band[i]
                    w_floor = floor_log2(values[i] / lo)
                    ok &= adv[i] == floor_log2(Fraction(3 * values[i] + 1) / lo) - w_floor
                    ok &= adv[i] in (1, 2) and labels[i + 1] < labels[i] + adv[i]
                    if labels[i] == 2:
                        ok &= 4 * values[i] < width * lo * 4
                else:
                    bad += 1
            for j in range(steps + 1):
                for i in range(j, steps + 1):
                    ok &= part[i] - part[j] >= i - j - 2
                lhs = 2 ** (part[steps] - part[j] + 2) * v[steps]
                rhs = 4 * 3 ** (steps - j) * v[j] + sum(
                    3 ** (steps - 1 - i) * 2 ** (part[i] - part[j] + 2) * tolls[i]
                    for i in range(j, steps)
                )
                ok &= lhs == rhs
            q = 3**steps
            if v[steps] < q:
                residues += 1
                total = sum(3 ** (steps - 1 - i) * 2 ** (part[i] + 2) * tolls[i] for i in range(steps))
                ok &= total * pow(2 ** (part[steps] + 2), -1, q) % q == v[steps]
            paths += 1
        print(f'F: width {width}: {paths} paths of {steps} steps; edges clean {clean}, bad {bad},'
              f' advance -1 on {negative}; least residue checked on {residues}; all hold: {ok}')


def part_g() -> None:
    """A width-5 instance of equal chart sums with unequal toll sums."""
    for m in range(2, 9):
        cuts = cut_points(m, 5)
        for j, left in enumerate(cuts):
            right = cuts[j + 1] if j + 1 < len(cuts) else Fraction(2)
            adv, caps = record_at((left + right) / 2, m, 5)
            partial = [0]
            for a in adv:
                partial.append(partial[-1] + a)
            words = [w for w in product(range(3), repeat=m)
                     if all(w[i] <= caps[i] for i in range(m))
                     and all(w[i + 1] < w[i] + adv[i] for i in range(m - 1))]
            seen: dict[int, tuple] = {}
            for w1 in words:
                for w2 in words:
                    tolls = tuple(TOLLS[x] + TOLLS[y] for x, y in zip(w1, w2, strict=True))
                    chart = sum(3 ** (m - 1 - i) * (tolls[i] << partial[i]) for i in range(m))
                    if chart in seen and seen[chart][0] != tolls:
                        print(f'G: width 5, m = {m}, record {adv}, {caps}: words {seen[chart][1]}'
                              f' + {seen[chart][2]} and {w1} + {w2} have chart sum {chart},'
                              f' toll sums {seen[chart][0]} and {tolls}')
                        return
                    seen.setdefault(chart, (tolls, w1, w2))
    print('G: no width-5 instance found up to m = 8')


def main() -> int:
    """Run every part."""
    part_g()
    part_f()
    part_d()
    part_e()
    part_c()
    part_a_b()
    return 0


if __name__ == '__main__':
    sys.exit(main())

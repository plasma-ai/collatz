"""Exact finite controls for the folded norm and the signed rotation filter.

The owning main.py documents the domains. This helper writes no files.
Integer carry evaluation is separate from the coarse source coordinates.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb

from tools import Checker


def carry(word: tuple[int, ...]) -> int:
    """Evaluate the literal sum from its suffix weights."""
    return sum(bit * 2**i * 3**sum(word[i + 1:]) for i, bit in enumerate(word))


def cell(length: int, weight: int) -> list[tuple[int, tuple[int, ...]]]:
    """Enumerate each specified binary word once with its carry."""
    result = []
    for positions in combinations(range(length), weight):
        word = tuple(int(i in positions) for i in range(length))
        result.append((carry(word), word))
    return result


def symmetric(value: int, modulus: int) -> int:
    """Return the centered representative for an odd positive modulus."""
    residue = value % modulus
    return residue if 2 * residue < modulus else residue - modulus


def folded_checks(checks: Checker) -> None:
    """Check actual folded products, restrictions and signed row capacities."""
    preimages = norms = signed = addresses = True
    singleton_seen = complex_seen = False
    for length, weight in ((6, 3), (12, 7), (16, 9), (20, 12), (22, 13), (24, 14)):
        a, d = length // 2, 2**length - 3**weight
        for crossing in (False, True):
            j = weight // 2 - int(crossing)
            if crossing:
                k2 = weight - j
                left, right = cell(a - 2, j), cell(a, k2 - 1)
                fs = [(3**k2 * s + 2 ** (a - 2) * 3 ** (k2 - 1)) % d for s, _ in left]
                gs = [-2 ** (a - 1) * s % d for s, _ in right]
            else:
                left, right = cell(a, j), cell(a, weight - j)
                fs = [3 ** (weight - j) * (2 * s - 3 * (2**a - 3**j)) % d
                      for s, _ in left]
                gs = [-2**a * (2 * s - 3 * (2**a - 3 ** (weight - j))) % d
                      for s, _ in right]
            maximum = 2 ** (length - weight) * (3**weight - 2**weight)
            if crossing:
                maximum //= 2
            lifts = maximum // d + 1
            nv = len(right)
            # Full input, a true prefix restriction, and a singleton.
            restrictions = (range(len(left)),
                            [i for i, (_, word) in enumerate(left) if word[:2] == left[0][1][:2]],
                            [0])
            for width in (2, 2 ** (length.bit_length() - 1)):
                circle = 2 ** (length + 1)
                grid = circle // width
                for indices in restrictions:
                    selected = list(indices)
                    singleton_seen |= len(selected) == 1
                    coarse, refined, differences = Counter(), Counter(), Counter()
                    real, imag, fine_real, fine_imag = Counter(), Counter(), Counter(), Counter()
                    input_energy = 0
                    for i in selected:
                        _, u = left[i]
                        hr, hi = 1 + i % 3, i % 5 - 2
                        complex_seen |= hi != 0
                        input_energy += hr * hr + hi * hi
                        for vindex, (sv, v) in enumerate(right):
                            f, g = fs[i], gs[vindex]
                            y = -g % circle
                            z, r = (f // width + y // width) % grid, f % width + y % width
                            coarse[z] += 1
                            refined[z, r] += 1
                            differences[f - g] += 1
                            sign = 1 if (i + sv) % 2 == 0 else -1
                            real[z] += sign * hr
                            imag[z] += sign * hi
                            fine_real[z, r] += sign * hr
                            fine_imag[z, r] += sign * hi
                            word = (0, *u, 1, *v) if crossing else u + v
                            original = carry(word)
                            addresses &= (f == g) == (original % d == 0)
                            addresses &= (f == g) == ((z, r) in ((0, 0), (grid - 1, width)))
                            numerator = original // 2 if crossing else 2 * original
                            addresses &= (f - g - numerator) % d == 0
                    count = len(selected) * nv
                    preimages &= (max(differences.values()) <= lifts
                                  and max(refined.values()) <= lifts
                                  and max(coarse.values()) <= 2 * width * lifts)
                    mu = Counter(fs[i] // width for i in selected)
                    convolution_energy = sum(n * n for n in coarse.values())
                    norms &= convolution_energy <= 2 * width * lifts * count
                    norms &= convolution_energy <= 2 * width * lifts * nv * sum(n * n for n in mu.values())
                    signed &= sum(real[z] ** 2 + imag[z] ** 2 for z in coarse) <= 2 * width * lifts * nv * input_energy
                    signed &= sum(fine_real[zr] ** 2 + fine_imag[zr] ** 2 for zr in refined) <= lifts * nv * input_energy
    checks.check('folded integer lift and coarse preimage bounds for both literal products', preimages)
    checks.check('folded norms for full, prefix and singleton left restrictions', norms and singleton_seen)
    checks.check('signed Gaussian-integer labelled kernels retain both coarse and refined bounds',
                 signed and complex_seen)
    checks.check('exact two-entry folded closing mask retains every tested original word', addresses)

    thresholds = all((6 * a * (a // 2 + 1)) ** 40 <= 2**a for a in range(1024, 4097, 2))
    for length in (1024, 2048, 4096):
        a, k = length // 2, 3 * length // 5
        nv = comb(a, k - k // 2)
        maximum = 2 ** (length - k) * (3**k - 2**k)
        d = 2**length - 3**k
        lifts = maximum // d + 1
        width = 2 ** (length.bit_length() - 1)
        thresholds &= (7 * k > 4 * length and d >= 2 ** (length - 1)
                       and (2 * width * lifts) ** 20 * 2**length <= nv**20)
    checks.check('polynomial absorption threshold and exact large-cell norm inequalities', thresholds)


def rotation_filter_checks(checks: Checker, witness: dict) -> None:
    """Recompute rotations and the complete retained (24,14) product."""
    exact = recurrence = grouped = True
    true_closure_seen = False
    for length in range(2, 13, 2):
        a = length // 2
        for k in range(1, length + 1):
            d, j = 2**length - 3**k, k // 2
            for width in (2, 4):
                radius, steps = 2 * width - 1, width.bit_length()
                if d <= 5 * radius:
                    continue
                circle, grid = 2 ** (length + 1), 2 ** (length + 1) // width
                counts, signed, boundary = [0] * (steps + 1), [0] * steps, [0] * steps
                for (su, u), (sv, v) in product(cell(a, j), cell(a, k - j)):
                    word = u + v
                    f = 3 ** (k - j) * (2 * su - 3 * (2**a - 3**j)) % d
                    g = -2**a * (2 * sv - 3 * (2**a - 3 ** (k - j))) % d
                    z = (f // width + (-g % circle) // width) % grid
                    kept = z in (0, grid - 1)
                    closes = carry(word) % d == 0
                    true_closure_seen |= closes
                    e = symmetric(2 * carry(word), d)
                    initial_e, initial_kept = e, kept
                    prefix_weight, prefix_ratio = 0, Fraction(1)
                    if kept:
                        counts[0] += 1
                        exact &= e == f - g and abs(e) <= radius
                    for i in range(steps):
                        rotated = word[i + 1:] + word[:i + 1]
                        after = symmetric(2 * carry(rotated), d)
                        bit = word[i]
                        if kept:
                            signed[i] += 1 if e % 2 == 0 else -1
                            boundary[i] += e % 2 == 0 and 3**bit * abs(e) > 2 * radius
                            predicted = e % 2 == 0 and 3**bit * abs(e) <= 2 * radius
                            exact &= predicted == (abs(after) <= radius)
                            if predicted:
                                exact &= 2 * after == 3**bit * e
                        kept &= abs(after) <= radius
                        prefix_weight += bit
                        prefix_ratio = min(prefix_ratio, Fraction(2**(i + 1), 3**prefix_weight))
                        grouped &= kept == (initial_kept and initial_e % 2**(i + 1) == 0
                                            and abs(initial_e) * prefix_ratio.denominator
                                            <= radius * prefix_ratio.numerator)
                        counts[i + 1] += kept
                        e = after
                    exact &= kept == closes
                recurrence &= all(2 * counts[i + 1] == counts[i] + signed[i] - 2 * boundary[i]
                                  for i in range(steps))
                recurrence &= 2**steps * counts[-1] == counts[0] + sum(
                    2**i * (signed[i] - 2 * boundary[i]) for i in range(steps))
    checks.check('rotation-band zero filter and signed recurrence through length 12',
                 exact and recurrence and true_closure_seen)
    checks.check('grouped rotation survivors retain both divisibility and the prefix maximum', grouped)

    length, k, a, j, width, circle, radius = (witness[key] for key in
                                             ('A', 'K', 'a', 'j', 'width', 'L0', 'R'))
    d, grid, steps = 2**length - 3**k, circle // width, width.bit_length()
    left, right = cell(a, j), cell(a, k - j)
    fs = [3 ** (k - j) * (2 * s - 3 * (2**a - 3**j)) % d for s, _ in left]
    gs = [-2**a * (2 * s - 3 * (2**a - 3 ** (k - j))) % d for s, _ in right]
    bins, survivors = Counter(), []
    for i, (_, u) in enumerate(left):
        for vindex, (_, v) in enumerate(right):
            z = (fs[i] // width + (-gs[vindex] % circle) // width) % grid
            bins[z] += 1
            if z in (0, grid - 1):
                survivors.append((u, v, fs[i], gs[vindex]))
    u, v = tuple(map(int, witness['u'])), tuple(map(int, witness['v']))
    f, g = witness['f'], witness['g']
    n = len(left) * len(right)
    counts, signed, boundary = [len(survivors)] + [0] * steps, [0] * steps, [0] * steps
    residuals = []
    for i in range(steps + 1):
        word = u + v
        residuals.append(symmetric(2 * carry(word[i:] + word[:i]), d))
    kept = True
    for i in range(steps):
        e = residuals[i]
        bit = (u + v)[i]
        signed[i] += int(kept) * (1 if e % 2 == 0 else -1)
        boundary[i] += kept and e % 2 == 0 and 3**bit * abs(e) > 2 * radius
        kept &= abs(residuals[i + 1]) <= radius
        counts[i + 1] += kept
    mu = Counter(fvalue // width for fvalue in fs)
    norm_ratio = Fraction(sum(nz * nz for nz in bins.values()), len(right)**2 * sum(nx * nx for nx in mu.values()))
    checks.check('complete central (24,14) folded address and five-step retention witness',
                 d == witness['D'] and n == witness['N'] and 7 * k > 4 * length
                 and d >= 2 ** (length - 1) and d > 5 * radius
                 and survivors == [(u, v, f, g)]
                 and (carry(u), carry(v), carry(u + v)) == (witness['Su'], witness['Sv'], witness['S'])
                 and carry(u + v) == 9 * d + 8 and f - g == 16
                 and f % width + (-g % circle) % width == witness['r']
                 and (f // width + (-g % circle) // width) % grid == witness['z']
                 and residuals == witness['residuals'] and counts == witness['survivor_counts']
                 and signed == witness['signed_counts'] and boundary == witness['boundary_counts']
                 and norm_ratio == Fraction(witness['norm_ratio_squared']))
    checks.check('mutation: unbiased next-residual parity loses four real survivor steps',
                 all(2 * counts[i + 1] > counts[i] for i in range(4))
                 and counts[0] + sum(2**i * (signed[i] - 2 * boundary[i]) for i in range(steps)) == 0)

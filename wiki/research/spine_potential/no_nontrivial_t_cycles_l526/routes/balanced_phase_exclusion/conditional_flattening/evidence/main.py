"""Exact controls for central coarse flattening and its address interface.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/main.py

All binary words through length 12 for rotations and counts; joint tables
through length 10; protected-prefix tables through A=24; retained (6,3),
(22,13), (24,14), (34,20), (36,22) and (40,24) witnesses; the first thin fiber;
folded restrictions, signed kernels and exact rotation filters; integer
parameter bounds through A=4096 on the domains in evidence/_index.md.
Fixed-sum source laws, conditioned translations and affine renewal
operators use the exact domains stated there. Arithmetic is integer,
Fraction or pairs of Fractions for Gaussian rationals. Dependencies
are the standard library and repository tools.
Default and --quick have identical coverage. Expected runtime: a few minutes.
Finite tests corroborate the proofs, not an asymptotic signed estimate.
"""

from __future__ import annotations

import json
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb
from pathlib import Path

from util.folded_checks import folded_checks, rotation_filter_checks
from util.renewal_checks import renewal_checks

from tools import Checker, evidence_parser


def carry(word: tuple[int, ...]) -> int:
    """Evaluate the affine numerator in chronological bit order."""
    value = 0
    for i, bit in enumerate(word):
        value = 3**bit * value + bit * 2**i
    return value


@cache
def words(length: int, weight: int) -> tuple[tuple[int, ...], ...]:
    """Return a whole fixed-weight cell, including the two singleton cells."""
    if not 0 <= weight <= length:
        return ()
    return tuple(tuple(int(i in positions) for i in range(length))
                 for positions in combinations(range(length), weight))


@cache
def carries(length: int, weight: int) -> tuple[int, ...]:
    return tuple(carry(w) for w in words(length, weight))


def energy(counts: Counter) -> Fraction:
    total = counts.total()
    return Fraction(sum(n * n for n in counts.values()), total * total)


def literal(start: int, length: int) -> tuple[int, tuple[int, ...]]:
    value, bits = start, []
    for _ in range(length):
        bit = value % 2
        bits.append(bit)
        value = (3 * value + 1) // 2 if bit else value // 2
    return value, tuple(bits)


def rotation_checks(checks: Checker) -> None:
    cover = incidence = weight_maximum = repeated = True
    repeated_seen = False
    for length in range(2, 13, 2):
        a = length // 2
        for k in range(1, length + 1):
            j = k // 2
            cell = words(length, k)
            central = [w for w in cell if sum(w[:a]) == j]
            nc = comb(a, j) * comb(a, k - j)
            weight_maximum &= len(central) == nc
            weight_maximum &= (a + 1) * nc >= comb(length, k)
            for w in cell:
                orbit = {w[s:] + w[:s] for s in range(length)}
                hits = sum(sum(v[:a]) == j for v in orbit)
                cover &= hits > 0 and len(orbit) <= length * hits
                if len(orbit) < length:
                    repeated_seen = True
                    repeated &= hits > 0
            d = 2**length - 3**k
            if d > 0:
                h = sum(carry(w) % d == 0 for w in cell)
                hc = sum(carry(w) % d == 0 for w in central)
                incidence &= hc <= h <= length * hc
                q = Fraction(d * h, len(cell))
                qc, p = Fraction(d * hc, nc), Fraction(nc, len(cell))
                incidence &= p * qc <= q <= length * p * qc
    checks.check('central rotation cover on every even cell through length 12', cover)
    checks.check('central hypergeometric weight and normalized count inequality',
                 incidence and weight_maximum)
    checks.check('short rotation orbits retained by the same cover', repeated and repeated_seen)


def coarse_control(checks: Checker, control: dict) -> None:
    length, k, a = (control[key] for key in ('A', 'K', 'a'))
    width, wrong_width = control['window'], control['wrong_window']
    d, n = 2**length - 3**k, comb(length, k)
    bins, true_wrong, rounded_wrong = Counter(), Counter(), Counter()
    sum_energies, weights = [], []
    exact = children = True
    for j in range(a + 1):
        left = [3 ** (k - j) * c for c in carries(a, j)]
        right = [2**a * c for c in carries(length - a, k - j)]
        law = Counter()
        true_fiber, rounded_fiber = Counter(), Counter()
        for x, y in product(left, right):
            exact &= (x + y) // width == x // width + y // width
            law[(x + y) // width] += 1
            true_fiber[(x + y) // wrong_width] += 1
            rounded_fiber[x // wrong_width + y // wrong_width] += 1
        weights.append(Fraction(len(left) * len(right), n))
        sum_energies.append(energy(law))
        bins.update(law)
        true_wrong.update(true_fiber)
        rounded_wrong.update(rounded_fiber)
        if j in (1, 2):
            children &= energy(Counter(x // width for x in left)) == Fraction(1, 3)
            children &= energy(Counter(y // width for y in right)) == Fraction(1, 3)
        if j == 1:
            children &= energy(true_fiber) == Fraction(19, 81)
            children &= energy(rounded_fiber) == Fraction(5, 27)
    checks.check('prescribed (6,3) weights, all fibers and coarse energies',
                 weights == [Fraction(x, control['weight_denominator'])
                             for x in control['weights']]
                 and sum_energies == list(map(Fraction, control['sum_energies']))
                 and exact and children)
    checks.check('full coarse mixture and both retained closing carries',
                 bins == Counter(dict(control['mixture_bins']))
                 and energy(bins) == Fraction(9, 100)
                 and sorted(c for c in carries(length, k) if c % d == 0)
                 == control['closing_carries']
                 and max(carries(length, k)) < control['normalization'])
    checks.check('mutation: omitted quotient carry changes the width-16 law',
                 true_wrong != rounded_wrong
                 and energy(true_wrong) == Fraction(control['true_energy_at_wrong_window'])
                 and energy(rounded_wrong) == Fraction(control['rounded_energy_at_wrong_window']))


def joint_checks(checks: Checker) -> None:
    prefixes = conditional = covariance = rounding = True
    nonzero_covariance = False
    for length in range(2, 11):
        a, b = length // 2, length - length // 2
        width = 2**a
        for k in range(length + 1):
            for j in range(max(0, k - b), min(a, k) + 1):
                alpha = 3 ** (k - j)
                us, vs = carries(a, j), carries(b, k - j)
                nu, nv = len(us), len(vs)
                rmap = {alpha * s % width: s for s in us}
                prefixes &= len(rmap) == nu
                table = Counter((alpha * s % width, alpha * s // width + v)
                                for s, v in product(us, vs))
                quotient = Counter()
                for (_, z), multiplicity in table.items():
                    quotient[z] += multiplicity
                norm = Fraction()
                for r, s in rmap.items():
                    row = Counter({z: c for (rr, z), c in table.items() if rr == r})
                    conditional &= row == Counter(alpha * s // width + v for v in vs)
                    for z, multiplicity in quotient.items():
                        entry = Fraction(table[r, z], nu * nv)
                        independent = Fraction(multiplicity, nu * nu * nv)
                        norm += (entry - independent) ** 2
                covariance &= norm == (1 - nv * energy(quotient)) / (nu * nv)
                nonzero_covariance |= norm > 0
                for t in range(a + 1):
                    groups = defaultdict(set)
                    for w in words(a, j):
                        groups[alpha * carry(w) % 2**t].add(w[:t])
                    prefixes &= all(len(group) == 1 for group in groups.values())
                    for remainder, group in groups.items():
                        prefix = next(iter(group))
                        actual = {w[t:] for w in words(a, j)
                                  if alpha * carry(w) % 2**t == remainder}
                        conditional &= actual == set(words(a - t, j - sum(prefix)))
                for t in (a, a + 1):
                    w = 2**t
                    true = Counter((alpha * s + 2**a * v) // w for s, v in product(us, vs))
                    rounded = Counter(alpha * s // w + 2**a * v // w
                                      for s, v in product(us, vs))
                    rounding &= energy(true) <= 2 * energy(rounded)
                    rounding &= energy(rounded) <= 2 * energy(true)
    checks.check('all dyadic prefix fibers and their exact suffix laws through length 10',
                 prefixes and conditional)
    checks.check('joint-table covariance identity, including singleton factors',
                 covariance and nonzero_covariance)
    checks.check('two-sided square-norm rounding comparison on actual fibers', rounding)


def parameter_checks(checks: Checker) -> None:
    entropy = support = gain = True
    for length in range(32, 257, 2):
        a = length // 2
        for k in range(4 * length // 7 + 1, length + 1):
            if 3**k >= 2**length:
                break
            j, alpha = k // 2, 3 ** (k - k // 2)
            nu, nv = comb(a, j), comb(a, k - j)
            t, big_m = length // 4, (11 * length + 7) // 8
            support &= 2 ** (length - k) * (3**k - 2**k) < 2**big_m
            gain &= alpha > 2**t
            gain &= ((a + 1) * min(nu, nv)) ** 10 >= 2 ** (9 * a)
            gain &= ((a + 1) * min(nu, nv)) ** 5 >= 2 ** (length + 5 * t)
            if length >= 128:
                preimages = (2**a + alpha - 1) // alpha
                for block in (1, 2, 4, 8, 16, 32):
                    if length < 8 * block:
                        continue
                    m0 = (7 * length + 7) // 8
                    m = block * ((m0 + block - 1) // block)
                    entropy &= m <= length and a + m >= big_m
                    entropy &= nu**4 >= preimages**4 * 2**m
                    entropy &= nv**4 >= 2**m
    checks.check('integer support and quarter-window gain constants through A=256',
                 support and gain)
    checks.check('half-window min-entropy bounds at all declared finite block lengths', entropy)

    thin = True
    for n in range(1, 65):
        thin &= 3 ** (12 * n - 1) > 2 ** (12 * n)
        thin &= 2 ** (10 * n) * (3 ** (14 * n) - 2 ** (14 * n)) < 2 ** (33 * n)
        thin &= 2 ** (24 * n) - 3 ** (14 * n) > 2 ** (24 * n - 1)
    alpha, width = 3**11, 2**12
    left = [alpha * s // width for s in carries(12, 3)]
    right = carries(12, 11)
    summed = Counter(x + y for x, y in product(left, right))
    checks.check('first thin fiber attains its positive-convolution lower bound',
                 thin and len(set(left)) == 220 and len(right) == 12
                 and len(summed) == 2640 and energy(summed) == Fraction(1, 2640)
                 and energy(Counter(left)) == Fraction(1, 220))


def protected_prefix_checks(checks: Checker) -> None:
    identities = norms = aggregates = True
    for length in range(12, 25, 2):
        a = length // 2
        for k in range(4 * length // 7 + 1, length):
            j = k // 2
            if 3**k >= 2**length or 3 * (k - j) > 2 * a:
                continue
            alpha = 3 ** (k - j)
            nu, nv = comb(a, j), comb(a, k - j)
            h = length // 16
            width = 2**h
            for t in range(length // 8 + 1):
                remainder_set = set()
                average, joint_energy = Fraction(), Fraction()
                for prefix in product((0, 1), repeat=t):
                    tail_length, tail_weight = a - t, j - sum(prefix)
                    np = comb(tail_length, tail_weight)
                    c, r = divmod(alpha * 3**tail_weight * carry(prefix), 2**t)
                    remainder_set.add(r)
                    law = Counter()
                    residue_prefix = defaultdict(set)
                    for suffix in words(tail_length, tail_weight):
                        s = carry(suffix)
                        identities &= alpha * carry(prefix + suffix) == r + 2**t * (c + alpha * s)
                        residue_prefix[(c + alpha * s) % width].add(suffix[:h])
                        for v in carries(a, k - j):
                            true = (c + alpha * s + 2**tail_length * v) // width
                            identities &= true == (c + alpha * s) // width + 2 ** (tail_length - h) * v
                            law[true] += 1
                    identities &= all(len(group) == 1 for group in residue_prefix.values())
                    norms &= energy(law) <= Fraction(width, np * nv)
                    weight = Fraction(np, nu)
                    average += weight * energy(law)
                    joint_energy += weight * weight * energy(law)
                identities &= len(remainder_set) == 2**t
                aggregates &= average <= Fraction(2**t * width, nu * nv)
                aggregates &= joint_energy <= Fraction(width, nu * nv)
    checks.check('protected-prefix composition and additional residue addresses through A=24', identities)
    checks.check('conditional coarse energies and both weighted aggregate bounds', norms and aggregates)

    parameters = 3**12 > 2**19
    for length in range(32, 257, 2):
        a, h = length // 2, length // 16
        for k in range(4 * length // 7 + 1, length):
            if 3**k >= 2**length:
                break
            j = k // 2
            nv = comb(a, k - j)
            for t in range(length // 8 + 1):
                tail_length = a - t
                for i in range(t + 1):
                    tail_weight = j - i
                    np = comb(tail_length, tail_weight)
                    parameters &= tail_length <= 3 * tail_weight and 9 * tail_weight <= 8 * tail_length
                    parameters &= ((tail_length + 1) * np) ** 2 >= 2**tail_length
                    parameters &= ((a + 1) * min(np, nv)) ** 8 >= 2 ** (length + 8 * h)
            if length >= 128:
                parameters &= (a + 1) ** 16 <= 2**length
    checks.check('uniform prefix entropy, gain and A=128 threshold through A=256', parameters)


def located_transfer_checks(checks: Checker) -> None:
    transfer = True
    for a, k in ((3, 3), (5, 6), (6, 7), (8, 10)):
        j, d, beta = k // 2, 2 ** (2 * a) - 3**k, 2**a
        alpha = 3 ** (k - j)
        us, vs = carries(a, j), carries(a, k - j)
        nc = len(us) * len(vs)
        full = [alpha * s + beta * v for s, v in product(us, vs)]
        left = [alpha * (2 * s - 3 * (beta - 3**j)) % d for s in us]
        right = [-beta * (2 * v - 3 * (beta - 3 ** (k - j))) % d for v in vs]
        for t in (1, a // 2, a):
            width = 2**t
            if width >= d:
                continue
            n = (d + width - 1) // width
            endpoints = [i * d // n for i in range(n + 1)]
            sizes = [y - x for x, y in zip(endpoints, endpoints[1:], strict=False)]
            f = Counter(bisect_right(endpoints, x) - 1 for x in left)
            g = Counter(bisect_right(endpoints, x) - 1 for x in right)
            overlap = d * sum((Fraction(f[i] * g[i], nc * sizes[i]) for i in f), Fraction())
            wmin, wmax = min(sizes), max(sizes)
            low = (2 * min(full) - (wmax - 1) + d - 1) // d
            high = (2 * max(full) + (wmax - 1)) // d
            bands = max(0, high - low + 1)
            marginal = Counter(s // width for s in full)
            transfer &= overlap * overlap <= Fraction(d * d * 2 * bands, wmin * wmin) * energy(marginal)
            transfer &= overlap * overlap <= Fraction(d * d * 2 * bands * width, wmin * wmin * nc)
            transfer &= overlap <= Fraction(d * bands * wmax, wmin * nc)
    checks.check('located overlap transfer with all wraps and both interval endpoints', transfer)


def even_address_witness(checks: Checker, witness: dict) -> None:
    a, k, j = (witness[key] for key in ('a', 'K', 'j'))
    d, width, alpha = 2 ** (2 * a) - 3**k, 2**a, 3 ** (k - j)
    n, z, r = (witness[key] for key in ('n', 'quotient', 'remainder'))
    wr, wq, wv = (tuple(map(int, witness[key])) for key in
                  ('remainder_word', 'other_word', 'right_word'))
    sr, sq, sv = map(carry, (wr, wq, wv))
    right = set(carries(a, j))
    exact = (2 * a == witness['A'] and 2 * j == k
             and (d, width, alpha) == tuple(witness[key] for key in ('D', 'window', 'alpha'))
             and (sr, sq, sv) == tuple(witness[key] for key in
                                      ('remainder_carry', 'other_carry', 'right_carry'))
             and sum(wr) == sum(wq) == sum(wv) == j
             and divmod(n * d, width) == (z, r)
             and alpha * sr % width == r and alpha * sq // width + sv == z
             and z - alpha * sr // width not in right
             and literal(n, a) == (20, wr) and literal(20, a)[0] == 2)
    checks.check('even-K central involution regime also has an incompatible marginal address',
                 exact and 7 * k > 8 * a and d > 2 ** (2 * a - 1))


def protected_address_witness(checks: Checker, witness: dict) -> None:
    a, k, j, t, h = (witness[key] for key in ('a', 'K', 'j', 't', 'h'))
    d, alpha, width = 2 ** (2 * a) - 3**k, 3 ** (k - j), 2**h
    n, r, z, e, other_e = (witness[key] for key in ('n', 'r', 'z', 'e', 'other_e'))
    prefix = tuple(map(int, witness['prefix']))
    u, v, ue = (tuple(map(int, witness[key])) for key in
                ('other_word', 'right_word', 'e_word'))
    tail_length, tail_weight = a - t, j - sum(prefix)
    c, prefix_r = divmod(alpha * 3**tail_weight * carry(prefix), 2**t)
    su, sv = carry(u), carry(v)
    np, nv = comb(tail_length, tail_weight), comb(a, k - j)
    exact = (2 * a == witness['A'] and k == 2 * j and d == witness['D']
             and alpha == witness['alpha'] and (np, nv) == (witness['Np'], witness['Nv'])
             and sum(u) == sum(v) == sum(ue) == j and u[:t] == ue[:t] == prefix
             and (su, sv) == (witness['other_carry'], witness['right_carry'])
             and prefix_r == r and n * d == r + 2**t * (width * z + e)
             and alpha * su + 2**a * sv == r + 2**t * (width * z + other_e)
             and (c + alpha * carry(ue[t:])) % width == e)
    e_counts = Counter((c + alpha * s) % width for s in carries(tail_length, tail_weight))
    e_mass = Fraction(e_counts[e], np)
    # The four exact integers in this coarse column determine its whole
    # joint support. A modular lookup replaces a quadratic pair search.
    left_by_remainder = {alpha * s % 2**a: s for s in carries(a, j)}
    right = set(carries(a, k - j))
    column = {}
    for candidate_e in range(width):
        full_s = r + 2**t * (width * z + candidate_e)
        left_s = left_by_remainder.get(full_s % 2**a)
        if left_s is not None:
            right_s = (full_s - alpha * left_s) // 2**a
            if right_s in right:
                column[candidate_e] = (left_s, right_s)
    conditional_product_mass = e_mass * Fraction(len(column), np * nv)
    checks.check('protected-prefix norm scale still forbids independent next-address replacement',
                 exact and t == 2 * a // 8 and h == 2 * a // 16
                 and d > 2 ** (2 * a - 1) and 7 * k > 8 * a
                 and e_mass == Fraction(witness['e_mass'])
                 and column == {other_e: (su, sv)} and e not in column
                 and conditional_product_mass == Fraction(4, 15 * np * nv)
                 and sum(literal(n, a)[1]) == 10 != j)


def translated_grid_checks(checks: Checker) -> None:
    """Check integer pullbacks, conductor folding and full-pair bookkeeping.

    The finite grids test geometry, not the source theorem's large-block
    hypothesis or the open one-child incidence mean.
    """
    d, width, circle = 37, 8, 256
    fs = {9 * (2 * s - 15) % d for s in carries(3, 1)}
    gs = {-8 * (2 * s + 3) % d for s in carries(3, 2)}
    ys = {(-g) % circle for g in gs}
    mu, nu = Counter(f // width for f in fs), Counter(y // width for y in ys)
    eta = Counter((f // width + y // width) % (circle // width)
                  for f, y in product(fs, ys))
    located = Fraction(eta[0] + eta[circle // width - 1], 9)
    checks.check('folded coarse gain retains the literal (6,3) closing pair and flat charge',
                 fs == {11, 12, 31} and gs == {1, 7, 12} and ys == {244, 249, 255}
                 and energy(mu) == energy(nu) == Fraction(5, 9)
                 and eta == Counter({0: 4, 1: 1, 2: 2, 31: 2})
                 and energy(eta) == Fraction(25, 81) and located == Fraction(2, 3)
                 and sum(f == g for f, g in product(fs, gs)) == 1)

    def interval(start: int, size: int) -> set[int]:
        return {(start + x) % circle for x in range(size)}

    reflection = incidence = terminal = True
    regular_transitions = 0
    for tau_f, tau_y in product((0, 3, 7), (0, 5, 11)):
        df, dy = width * tau_f, width * tau_y
        sf = {(width * (f // width) + df) % circle for f in fs}
        sy = {(width * (y // width) + dy) % circle for y in ys}
        previous = None
        for size in (256, 128, 64, 32, 16, 8):
            f_cells = {i: interval(i * size - df, size) for i in {x // size for x in sf}}
            g_cells = {i: interval(dy + 1 - (i + 1) * size, size)
                       for i in {x // size for x in sy}}
            for f in fs:
                i = ((width * (f // width) + df) % circle) // size
                reflection &= f in f_cells[i]
            for g in gs:
                y = (-g) % circle
                i = ((width * (y // width) + dy) % circle) // size
                original = interval(i * size - dy, size)
                reflection &= g_cells[i] == {(-x) % circle for x in original}
                reflection &= g in g_cells[i]
            count = sum(bool(x & y) for x, y in product(f_cells.values(), g_cells.values()))
            value = Fraction(d * count, size * len(f_cells) * len(g_cells))
            if previous is not None:
                old_size, old_count, old_value = previous
                f_children, y_children = defaultdict(set), defaultdict(set)
                for x in sf:
                    f_children[x // old_size].add(x // size)
                for x in sy:
                    y_children[x // old_size].add(x // size)
                rs = {len(v) for v in f_children.values()}
                vs = {len(v) for v in y_children.values()}
                if len(rs) == len(vs) == 1:
                    r, v = next(iter(rs)), next(iter(vs))
                    regular_transitions += 1
                    incidence &= count <= 2 * min(r, v) * old_count
                    incidence &= value <= Fraction(4, max(r, v)) * old_value
            previous = size, count, value
        terminal &= count == 2
    f = g = 12
    y = (-g) % circle
    left_cell = interval(width * (f // width), width)
    reflected_cell = interval(1 - width * (y // width + 1), width)
    sharp = Fraction(d * bool(left_cell & reflected_cell), width)
    checks.check('both translated integer grids, the +1 reflection and conductor before padding',
                 reflection and incidence and terminal and regular_transitions > 0
                 and (-99) % d == (-136) % d == 12
                 and (-99) % circle != (-136) % circle)
    checks.check('coarse terminal-width factor is sharp for a retained trivial closing word',
                 (carry((0, 1, 0)), carry((1, 0, 1))) == (2, 7)
                 and f == g and y == 244 and sharp == Fraction(37, 8) and width * sharp == d)

    def heavy_bins(points: set[int], w: int, reflect: bool = False) -> set[int]:
        bins = defaultdict(set)
        for x in points:
            bins[((-x) % circle if reflect else x) // w].add(x)
        selected = set()
        for index in sorted(bins):
            selected.update(bins[index])
            if 2 * len(selected) >= len(points):
                break
        return selected

    cover = True
    for j, w in product(range(4), (1, 2, 8)):
        first = {3 ** (3 - j) * (2 * s - 3 * (8 - 3**j)) % d for s in carries(3, j)}
        second = {-8 * (2 * s - 3 * (8 - 3 ** (3 - j))) % d for s in carries(3, 3 - j)}
        all_pairs = set(product(first, second))
        pending, emitted = [(first, second)], set()
        while pending:
            old_mass = sum(len(u) * len(v) for u, v in pending)
            following = []
            for u, v in pending:
                x, y = heavy_bins(u, w), heavy_bins(v, w, reflect=True)
                packet = set(product(x, y))
                cover &= not (emitted & packet)
                emitted.update(packet)
                if u - x:
                    following.append((u - x, v))
                if v - y:
                    following.append((x, v - y))
            new_mass = sum(len(u) * len(v) for u, v in following)
            cover &= 4 * new_mass <= 3 * old_mass
            pending = following
        cover &= emitted == all_pairs
    checks.check('full rectangular peel retains all pairs, singleton fibers and exact layer mass', cover)


def affine_control_checks(checks: Checker) -> None:
    """Retain actual offsets and the positive/negative consumer fences."""
    def run(start: int, length: int, offset: int) -> tuple[int, tuple[int, ...]]:
        value, bits = start, []
        for _ in range(length):
            bit = value % 2
            bits.append(bit)
            value = (3 * value + offset) // 2 if bit else value // 2
        return value, tuple(bits)

    def centered_identity(word: tuple[int, ...]) -> bool:
        a = len(word) // 2
        u, v = word[:a], word[a:]
        delta = 2**len(word) - 3**sum(word)
        du, dv = 2**len(u) - 3**sum(u), 2**len(v) - 3**sum(v)
        return (2 * carry(word) - 3 * delta
                == 3**sum(v) * (2 * carry(u) - 3 * du)
                + 2**a * (2 * carry(v) - 3 * dv))

    positive = negative = True
    for repeat in range(1, 9):
        length = 2 * repeat
        end, word = run(1, length, 1)
        d = 2**length - 3**repeat
        positive &= end == 1 and word == (1, 0) * repeat and carry(word) == d
        positive &= 7 * repeat < 4 * length and centered_identity(word)
        if repeat >= 3:
            positive &= d >= 2 ** (length - 1)
    checks.check('positive trivial repetitions remain outside the lower strip fence', positive)

    _, base = run(-17, 11, 1)
    for repeat in (1, 2, 4, 8):
        length, weight = 11 * repeat, 7 * repeat
        end_plus, plus = run(-17, length, 1)
        end_minus, minus = run(17, length, -1)
        d = 2**length - 3**weight
        s = carry(plus)
        negative &= (end_plus, end_minus) == (-17, 17) and plus == minus == base * repeat
        negative &= sum(plus) == weight and d < 0 and d * (-17) == s and d * 17 == -s
        negative &= centered_identity(plus) and s % abs(d) == 0
    checks.check('negative cycle and positive 3x-1 twin survive even repetitions with actual offsets',
                 negative and sum(base) == 7 and carry(base) == 2363
                 and 2**11 - 3**7 == -139)
    end, other = run(1, 3, 5)
    checks.check('changing the affine offset can change the literal closing residue condition',
                 end == 1 and other == (1, 0, 0) and carry(other) == 1
                 and (5 * carry(other)) % 5 == 0 and carry(other) % 5 != 0
                 and centered_identity(other))


def address_witness(checks: Checker, witness: dict) -> None:
    length, k, a, j = (witness[key] for key in ('A', 'K', 'a', 'j'))
    d, width, alpha = 2**length - 3**k, 2**a, 3 ** (k - j)
    us, vs = carries(a, j), carries(a, k - j)
    nu, nv = len(us), len(vs)
    n, z, r = (witness[key] for key in ('n', 'quotient', 'remainder'))
    wr, wq, wv = (tuple(map(int, witness[key])) for key in
                  ('remainder_word', 'other_word', 'right_word'))
    sr, sq, sv = map(carry, (wr, wq, wv))
    exact = (d == witness['D'] and width == witness['window'] and alpha == witness['alpha']
             and nu == witness['Nu'] and nv == witness['Nv']
             and (sr, sq, sv) == tuple(witness[key] for key in
                                      ('remainder_carry', 'other_carry', 'right_carry'))
             and sum(wr) == sum(wq) == j and sum(wv) == k - j
             and divmod(n * d, width) == (z, r)
             and alpha * sr % width == r and alpha * sq // width + sv == z)
    required = z - alpha * sr // width
    checks.check('central incompatible-address witness has the declared literal carries', exact)
    checks.check('independent marginals invent a closing address absent from the joint table',
                 required == witness['absent_right_carry'] and required not in vs
                 and literal(n, a) == (4, wr) and literal(4, a)[0] == 2)

    rmap = {alpha * s % width: s for s in us}
    quotients = Counter(alpha * s // width + v for s, v in product(us, vs))
    # An independent remainder can extend the last occupied quotient bin
    # beyond the true carry maximum. Cover that Cartesian support as well.
    product_max = width * max(quotients) + max(rmap)
    lattice, product_mass, actual = [], Fraction(), 0
    for candidate in range(1, product_max // d + 1):
        q, rr = divmod(candidate * d, width)
        if rr in rmap and q in quotients:
            lattice.append([candidate, quotients[q]])
            product_mass += Fraction(quotients[q], nu * nu * nv)
            actual += q - alpha * rmap[rr] // width in vs
    checks.check('all product-marginal lattice points and their exact spurious mass',
                 lattice == witness['product_lattice_points']
                 and product_mass == Fraction(witness['product_closing_mass']) and actual == 0)
    max_n = (2 ** (length - k) * (3**k - 2**k)) // d
    closing = [(x, bits) for x in range(1, max_n + 1)
               for endpoint, bits in (literal(x, length),) if endpoint == x and sum(bits) == k]
    checks.check('complete (22,13) integer fixed-point interval, with justified endpoint',
                 max_n == witness['full_cell_integer_bound'] and not closing
                 and 7 * k > 4 * length and d > 2 ** (length - 1))

    left = Counter(alpha * (2 * s - 3 * (width - 3**j)) % d for s in us)
    right = Counter(-width * (2 * v - 3 * (width - 3 ** (k - j))) % d for v in vs)
    size = d // 2
    proportion = Fraction(size, d)
    f0 = Fraction(sum(c for x, c in left.items() if x < size), nu)
    g0 = Fraction(sum(c for x, c in right.items() if x < size), nv)
    increment = (f0 - proportion) * (g0 - proportion) / (proportion * (1 - proportion))
    overlap = d * (f0 * g0 / size + (1 - f0) * (1 - g0) / (d - size))
    checks.check('located central overlap has the stated positive first refinement',
                 f0 == Fraction(witness['first_left_mass'])
                 and g0 == Fraction(witness['first_right_mass'])
                 and increment == Fraction(witness['first_increment']) > 0
                 and overlap - 1 == increment)


def rejection_checks(checks: Checker) -> None:
    """Compare a nontrivial two-child rejection recurrence with literal words."""

    def local_bad(length: int, k: int, left_weight: int) -> bool:
        # Both constant parent states stop exactly. On mixed states reject
        # the extreme left fiber at lengths at least four.
        return length >= 4 and 0 < k < length and left_weight == length // 2

    def rejects(word: tuple[int, ...]) -> bool:
        length, k = len(word), sum(word)
        if length <= 1 or k in (0, length):
            return False
        a = length // 2
        return local_bad(length, k, sum(word[:a])) or rejects(word[:a]) or rejects(word[a:])

    @cache
    def recurrence(length: int, k: int) -> Fraction:
        if length <= 1 or k in (0, length):
            return Fraction()
        a, b = length // 2, length - length // 2
        result = Fraction()
        for i in range(max(0, k - b), min(a, k) + 1):
            p = Fraction(comb(a, i) * comb(b, k - i), comb(length, k))
            lbad, rbad = recurrence(a, i), recurrence(b, k - i)
            result += p if local_bad(length, k, i) else p * (lbad + rbad - lbad * rbad)
        return result

    exact = True
    positive_seen = False
    for length in range(1, 13):
        for k in range(length + 1):
            observed = Fraction(sum(rejects(w) for w in words(length, k)), comb(length, k))
            exact &= observed == recurrence(length, k)
            positive_seen |= 0 < observed < 1
    checks.check('full two-child exceptional-mass recurrence against all words through 12',
                 exact and positive_seen)


def main() -> int:
    evidence_parser(__doc__).parse_args()
    witnesses = json.loads((Path(__file__).parent / 'assets' / 'witnesses.json').read_text())
    checks = Checker()
    rotation_checks(checks)
    coarse_control(checks, witnesses['coarse_control'])
    joint_checks(checks)
    parameter_checks(checks)
    protected_prefix_checks(checks)
    located_transfer_checks(checks)
    address_witness(checks, witnesses['incompatible_address'])
    even_address_witness(checks, witnesses['even_incompatible_address'])
    protected_address_witness(checks, witnesses['protected_incompatible_address'])
    translated_grid_checks(checks)
    folded_checks(checks)
    rotation_filter_checks(checks, witnesses['folded_rotation_address'])
    renewal_checks(checks, witnesses['endpoint_order'])
    affine_control_checks(checks)
    rejection_checks(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())

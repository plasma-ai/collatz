# evidence: manual
"""Independent finite checks for the focused signed max-plus reading.

Standard library only. Run with python -I -S; no author checker is imported.
The finite domains and analytic interpretations are recorded in the report.
Default run covers every check and takes a few seconds.
"""

from __future__ import annotations

import json
import random
import sys
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

Weights = tuple[tuple[tuple[tuple[int, int], ...], ...], ...]
Record = dict[str, int | str]


def require(condition: bool, message: str) -> None:
    """Raise on a failed obligation, including under optimized Python."""
    if not condition:
        raise RuntimeError(message)


def isolation() -> None:
    """Reject site initialization or a checkout on the import path."""
    root = Path.cwd().resolve()
    for entry in sys.path:
        path = Path(entry).resolve()
        require(not path.is_relative_to(root), 'Checkout is on sys.path')
        require('.worktrees' not in path.parts, 'A worktree is on sys.path')
        require(
            'site-packages' not in path.parts, 'Site initialization was not disabled'
        )
    require(bool(sys.flags.isolated and sys.flags.no_site), 'Use python -I -S')


def step(n: int, multiplier: int = 3, increment: int = 1) -> int:
    """Apply the specified shortcut integer map."""
    return n // 2 if n % 2 == 0 else (multiplier * n + increment) // 2


def parities(n: int, length: int) -> tuple[int, ...]:
    """Read parities by direct positive or zero integer iteration."""
    result = []
    for _ in range(length):
        result.append(n % 2)
        n = step(n)
    return tuple(result)


def lift(bits: tuple[int, ...]) -> int:
    """Lift one parity cylinder by direct iteration, without modular inverses."""
    n = 0
    for j, bit in enumerate(bits):
        if parities(n, j + 1)[-1] != bit:
            n += 1 << j
        require(parities(n, j + 1) == tuple(bits[: j + 1]), 'Parity lift failed')
    return n


def check_swaps() -> dict[str, int]:
    """Invert exhaustive parity tables and test every adjacent swap."""
    count = 0
    for size in range(2, 10):
        by_word = {parities(n, size): n for n in range(1 << size)}
        require(len(by_word) == 1 << size, 'Parity coding is not bijective')
        for word, n in by_word.items():
            for j in range(size - 1):
                if word[j : j + 2] != (0, 1):
                    continue
                changed = (*word[:j], 1, 0, *word[j + 2 :])
                difference = by_word[changed] - n
                # Multiply instead of constructing the inverse-residue formula.
                require(
                    (difference * 3 ** (sum(word[:j]) + 1) - (1 << j)) % (1 << size)
                    == 0,
                    'Adjacent-swap identity failed',
                )
                count += 1
    return {'parity_max_length': 9, 'swaps': count}


def energy(atoms: list[int], size: int, width: int) -> Fraction:
    """Compute cyclic interval energy by pair-distance overlaps."""
    # Pair-distance overlap, unlike the supplied moving-window implementation.
    overlap = 0
    for x in atoms:
        for y in atoms:
            d = (x - y) % size
            overlap += max(width - d, 0) + max(width - size + d, 0)
    return Fraction(overlap, len(atoms) ** 2) - Fraction(width**2, size)


def check_smoothing() -> list[Record]:
    """Test subgroup averages and adversarial dependent translations."""
    rows = []
    for pairs, b, gap in ((1, 1, 1), (2, 1, 1), (2, 2, 1)):
        size = 1 << (2 * pairs + b + gap + 1)
        cell = size >> b
        slack = cell >> gap
        width = cell + slack
        group = []
        w = 1
        while w not in group:
            group.append(w)
            w = (3 * w) % size
        require(w == 1 and len(group) == size // 4, 'Multiplier group size')
        for coset in (1, 5):
            for mask in range(1 << pairs):
                coefficients = [
                    ((1 << (2 * j)) * (2 * j + 3))
                    for j in range(pairs)
                    if mask >> j & 1
                ]
                qsum = Fraction(0)
                tvsum = Fraction(0)
                translations = set()
                for base in group:
                    multiplier = coset * base % size
                    atoms = [
                        sum(c * bit * multiplier for c, bit in zip(coefficients, coins))
                        % size
                        for coins in product((0, 1), repeat=len(coefficients))
                    ]
                    q = energy(atoms, size, width)
                    # Check Q directly as well, without using translation invariance.
                    direct = sum(
                        (
                            Fraction(
                                sum((x - t) % size < width for x in atoms), len(atoms)
                            )
                            - Fraction(width, size)
                        )
                        ** 2
                        for t in range(size)
                    )
                    require(q == direct, 'Overlap expansion')
                    best = Fraction(-1)
                    best_shift = None
                    for translation in range(size):
                        cells = Counter(
                            ((x + translation) % size) // cell for x in atoms
                        )
                        tv = sum(
                            max(Fraction(cells[k], len(atoms)) - Fraction(1, 1 << b), 0)
                            for k in range(1 << b)
                        )
                        excess = max(tv - Fraction(1, 1 << gap), 0)
                        require(
                            excess**2 <= Fraction(1 << b, slack + 1) * q,
                            'Translated cell inequality',
                        )
                        # A multiplier-dependent, worst-case translate, including ties.
                        if tv > best or (tv == best and translation == multiplier):
                            best, best_shift = tv, translation
                    translations.add(best_shift)
                    tvsum += best
                    qsum += q
                qmean = qsum / len(group)
                expected = Fraction(1, 1 << len(coefficients)) * (
                    width - Fraction(width**2, size)
                )
                require(qmean == expected, 'Energy averaged over multiplier coset')
                excess = max(tvsum / len(group) - Fraction(1, 1 << gap), 0)
                require(
                    excess**2 <= Fraction(1 << b, slack + 1) * qmean,
                    'Dependent-translation average',
                )
                rows.append(
                    {
                        'pairs': pairs,
                        'b': b,
                        'gap': gap,
                        'coset': coset,
                        'mask': mask,
                        'energy': str(qmean),
                        'translations': len(translations),
                    }
                )
    return rows


def fixture() -> Weights:
    """Specify two interacting recurrent weighted components exactly."""
    # States 0,1 form A; 2,3 form B. A can enter B on digit 1.
    # Every edge flips phase. Initial states {A0,B1}; finals {A0,B0}.
    return (
        (((1, 9),), ((0, 1),), ((3, 0),), ((2, 4),)),
        (((1, 1), (3, 0)), ((0, 9), (2, 0)), ((3, 2),), ((2, 0),)),
    )


def advance(values: dict[int, int], digit: int, weights: Weights) -> dict[int, int]:
    """Advance all finite path values by one digit."""
    out = {}
    for source, value in values.items():
        for target, weight in weights[digit][source]:
            out[target] = max(out.get(target, value + weight), value + weight)
    return out


def propagate(
    values: dict[int, int], word: tuple[int, ...], weights: Weights
) -> dict[int, int]:
    """Propagate finite values along the given digit word."""
    for digit in word:
        values = advance(values, digit, weights)
    return values


def scalar(word: tuple[int, ...], weights: Weights) -> int:
    """Evaluate the fixed initial and final rows of the example."""
    out = propagate({0: 0, 3: 0}, word, weights)
    accepted = [value for state, value in out.items() if state in (0, 2)]
    require(bool(accepted), 'Fixture lost finiteness')
    return max(accepted)


def component_entries(
    word: tuple[int, ...], component: tuple[int, ...], weights: Weights
) -> list[int]:
    """Compute every finite entry restricted to one component."""
    entries = []
    for state in component:
        values = {state: 0}
        for digit in word:
            values = {
                q: w
                for q, w in advance(values, digit, weights).items()
                if q in component
            }
        require(bool(values), 'A component was killed')
        entries.extend(values.values())
    return entries


def check_interacting_components() -> list[Record]:
    """Check sparse rates, output eligibility, and periodic support steering."""
    weights = fixture()
    expected_rows = ({0, 2}, {1, 3}, {2}, {3})
    for q in range(4):
        require(
            set(propagate({q: 0}, (1, 1), weights)) == expected_rows[q],
            'Idempotent row',
        )
    recurrent = ({0, 2, 3}, {1, 2, 3})
    for phase, states in enumerate(recurrent):
        for digit in (0, 1):
            require(
                set(advance(dict.fromkeys(states, 0), digit, weights))
                == recurrent[1 - phase],
                'Support period two',
            )
    rows = []
    for length in (2, 4, 8, 12):
        square_a = square_b = 0
        min_a = max_a = min_b = max_b = 0
        for word in product((0, 1), repeat=length):
            a = component_entries(word, (0, 1), weights)
            b = component_entries(word, (2, 3), weights)
            x = sum(
                (1 if j % 2 == 0 else -1) * (2 * bit - 1) for j, bit in enumerate(word)
            )
            require(max(a) - min(a) == 8 * abs(x), 'Component A spread formula')
            require(max(b) - min(b) == 3 * abs(x), 'Component B spread formula')
            square_a += (max(a) - min(a)) ** 2
            square_b += (max(b) - min(b)) ** 2
            min_a += min(a)
            max_a += max(a)
            min_b += min(b)
            max_b += max(b)
            scalar(word, weights)
            odd = (*word, 0)
            require(
                scalar(odd, weights) == propagate({3: 0}, odd, weights)[2],
                'Odd length must exclude the fast component at the output',
            )
        denominator = 1 << length
        require(square_a == denominator * 64 * length, 'A second moment')
        require(square_b == denominator * 9 * length, 'B second moment')
        require(min_a + max_a == denominator * 10 * length, 'A mean center')
        require(min_b + max_b == denominator * 3 * length, 'B mean center')
        rows.append(
            {
                'length': length,
                'words': denominator,
                'A_mean_min': str(Fraction(min_a, denominator)),
                'B_mean_min': str(Fraction(min_b, denominator)),
                'A_mean_spread_square': 64 * length,
                'B_mean_spread_square': 9 * length,
            }
        )
    # Once in the terminal support cycle, all intervening words of the same
    # length have the same effect. This tests alignment without synchronization.
    for length in range(9):
        for word in product((0, 1), repeat=length):
            for free_length in range(2, 6):
                if (free_length + length) % 2:
                    continue
                for v in product((0, 1), repeat=free_length):
                    out = propagate(dict.fromkeys(recurrent[1], 0), v + word, weights)
                    require(set(out) == recurrent[1], 'Minimum-configuration steering')
    for copies in (1, 4, 16):
        word = (0, 0, 1, 1) * copies
        full = [
            value
            for state in range(4)
            for value in propagate({state: 0}, word, weights).values()
        ]
        require(
            max(full) - min(full) >= 14 * copies,
            'Reducible products must retain unequal rates',
        )
        require(
            scalar((*word, 0), weights) == 6 * copies + 4,
            'An occupied fast component must not contribute through an ineligible output row',
        )
    return rows


def check_endpoint_pieces() -> list[Record]:
    """Count both endpoint marginal laws on the same free-bit cylinder."""
    rows = []
    length = 14
    count = 1 << length
    for odd_count in (2, 4, 6, 7):
        a = 3**odd_count
        for offset in (0, 17, count - 1):
            low = set()
            high = Counter()
            for v in range(count):
                z = a * (3 * count + v) + offset
                low.add(z % count)
                high[z // count] += 1
            require(len(low) == count, 'Low endpoint piece is not a bijection')
            for delta in (1, 2, 3):
                retained = a.bit_length() - 1 - delta
                if retained < 1:
                    continue
                period = 1 << retained
                residues = Counter()
                for h, number in high.items():
                    residues[h % period] += number
                tv = (
                    sum(
                        abs(Fraction(residues[r], count) - Fraction(1, period))
                        for r in range(period)
                    )
                    / 2
                )
                bound = 2 * Fraction(period, a) + 2 * Fraction(a, count)
                require(tv <= bound, 'High endpoint piece counting bound')
                rows.append(
                    {
                        'odd': odd_count,
                        'offset': offset,
                        'delta': delta,
                        'TV': str(tv),
                        'bound': str(bound),
                    }
                )
    return rows


def check_nontrivial_steering() -> Record:
    """Check a constant steering probability strictly between zero and one."""
    # A second interacting-component support: 0 swaps phase and 1 fixes it,
    # while 1 also permits A_i -> B_i. The terminal support chain is aperiodic;
    # exactly half of each free-prefix cylinder steers to the minimum state.
    weights = (
        (((1, 0),), ((0, 0),), ((3, 0),), ((2, 0),)),
        (((0, 0), (2, 0)), ((1, 0), (3, 0)), ((2, 0),), ((3, 0),)),
    )
    start = {1: 0, 2: 0, 3: 0}
    count = 0
    for middle_length in range(7):
        for middle in product((0, 1), repeat=middle_length):
            for free_length in (2, 3, 6):
                matched = 0
                for free in product((0, 1), repeat=free_length):
                    final = propagate(start, free + middle + (1,), weights)
                    matched += set(final) == set(start)
                require(
                    matched == 1 << (free_length - 1),
                    'Steering mass must be exactly one half',
                )
                count += 1
    return {
        'middle_words': 127,
        'prefix_length_choices': 3,
        'cylinders': count,
        'steering_mass': '1/2',
    }


def check_segments() -> list[Record]:
    """Construct, replay, and evaluate two exact matched integer segments."""
    rng = random.Random(5580)
    weights = fixture()
    rows = []
    for numerator, denominator, shift in ((1, 2, 10), (3, 4, 0)):
        s, r, count = 2, 3, 512
        eta = parities(r, s)
        sigma = tuple(int(rng.randrange(denominator) < numerator) for _ in range(count))
        m = s + count
        word = eta + sigma + eta
        residue = lift(word)
        free_length = 3 * m
        while (free_length + m) % 2:
            free_length += 1
        q = 3 * (1 << free_length) + rng.getrandbits(free_length)
        source = q * (1 << (m + s)) + residue
        endpoint = source
        residual_endpoint = residue
        observed = []
        for _ in range(m):
            require(endpoint > 1, 'Segment reached excluded small boundary')
            observed.append(endpoint % 2)
            endpoint = step(endpoint)
            residual_endpoint = step(residual_endpoint)
        odd = sum(observed)
        require(tuple(observed) == word[:m], 'Positive integer parity mismatch')
        require(source % (1 << s) == r == endpoint % (1 << s), 'Common suffix mismatch')
        require(
            endpoint == 3**odd * q * (1 << s) + residual_endpoint,
            'Affine endpoint mismatch',
        )
        require(
            0 <= residual_endpoint < (1 << (s + 1)) * 3**odd, 'Residual endpoint bound'
        )
        source_word = tuple(map(int, bin(source)[3:]))
        end_word = tuple(map(int, bin(endpoint)[3:]))
        source_h = scalar(source_word, weights)
        end_h = scalar(end_word, weights)
        source_g = source_h - shift * len(source_word)
        end_g = end_h - shift * len(end_word)
        alpha = Fraction(3, 2) - shift
        require(
            set(propagate({0: 0, 3: 0}, source_word, weights)) == {1, 2, 3},
            'Source is not in its minimum configuration',
        )
        require(alpha * (len(source_word) - len(end_word)) < 0, 'Wrong signed drift')
        require(
            source_g - end_g
            == source_h - end_h - shift * (len(source_word) - len(end_word)),
            'Shift was not subtracted at both actual lengths',
        )
        # These two explicit fixtures are concrete failures of weak descent;
        # the asymptotic theorem is proved separately in the report.
        require(source_g < end_g, 'Chosen fixture does not witness failed descent')
        rows.append(
            {
                'bias': f'{numerator}/{denominator}',
                'm': m,
                'odd': odd,
                'even': m - odd,
                'shift': shift,
                'alpha': str(alpha),
                'source_digits': len(source_word),
                'end_digits': len(end_word),
                'source_h': source_h,
                'end_h': end_h,
                'source_g': source_g,
                'end_g': end_g,
                'source': str(source),
                'endpoint': str(endpoint),
            }
        )
    return rows


def check_controls() -> dict[str, object]:
    """Check signed one-state certificates and two cycles above the boundary."""
    for n in range(2, 4097):
        require(
            (3 * n + 1).bit_length() - n.bit_length() >= 1,
            'Expanding-only negative-length certificate',
        )
        if n % 2 == 0:
            require(
                n.bit_length() - (n // 2).bit_length() == 1,
                'Even-only positive-length certificate',
            )
    cycles = ((3, -1, (5, 7, 10)), (5, 1, (13, 33, 83, 208, 104, 52, 26)))
    for multiplier, increment, cycle in cycles:
        require(all(n >= 2 for n in cycle), 'Control cycle touches excluded boundary')
        require({n % 2 for n in cycle} == {0, 1}, 'Control cycle misses a parity')
        for i, n in enumerate(cycle):
            require(
                step(n, multiplier, increment) == cycle[(i + 1) % len(cycle)],
                'Control cycle edge',
            )
    return {
        'certificate_starts': 4095,
        'cycles': [list(cycle) for _, _, cycle in cycles],
    }


def main() -> None:
    """Run every independent finite check and print its reproducible result."""
    isolation()
    result = {
        'swaps': check_swaps(),
        'smoothing': check_smoothing(),
        'interacting_components': check_interacting_components(),
        'endpoint_pieces': check_endpoint_pieces(),
        'nontrivial_steering': check_nontrivial_steering(),
        'segments': check_segments(),
        'controls': check_controls(),
    }
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

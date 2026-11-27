"""The finite full-conductor binary-placement test, not its open theorem."""

from math import comb, gcd

from .exact import (binary_word, carry, necklaces, orbit_max_numerator,
                    require, source_word)


def phi(number):
    return sum(gcd(i, number) == 1 for i in range(1, number + 1))


def necklace_count(total, count):
    return sum(phi(d) * comb((total + count) // d - 1, count // d - 1)
               for d in range(1, gcd(total, count) + 1)
               if total % d == 0 and count % d == 0) // count


def cells(quick):
    base = [(total, count) for count in (2, 4, 6, 8)
            for total in range(3, 19, 3) if total >= count
            and 2 ** (3 * total + 2 * count) > 3 ** (2 * total + count)]
    if not quick:
        base += [(total, 10) for total in (12, 15, 18, 21, 24)]
    return base


def run(quick=False):
    source_count = target_count = 0
    for total, count in cells(quick):
        length, divisions = 2 * total + count, 3 * total + 2 * count
        determinant = 2 ** divisions - 3 ** length
        sources = []
        for runs, run_period in necklaces(count, total):
            if run_period != count:
                continue
            word = source_word(runs)
            numerator = carry(word)
            common = gcd(determinant, numerator)
            inverse_carry = carry(binary_word(runs))
            require(9 * numerator == 7 * inverse_carry + 2 * determinant,
                    'aligned dictionary carry identity')
            if inverse_carry % common == 0:
                continue
            require(common < determinant, 'finite census has no ordinary unit source')
            sources.append((common, orbit_max_numerator(word, determinant)))
        divisors = {g for g, _ in sources}
        best = dict.fromkeys(divisors)
        enumerated = 0
        for shifted, run_period in necklaces(count, total + count):
            word = binary_word(tuple(r - 1 for r in shifted))
            numerator = carry(word)
            maximum = orbit_max_numerator(word, determinant)
            rank = length * run_period // count, maximum
            enumerated += 1
            for common in divisors:
                if numerator % common == 0 and (best[common] is None
                                                or rank < best[common]):
                    best[common] = rank
        require(enumerated == necklace_count(total, count),
                f'Burnside target count R={total}, N={count}')
        require(all(best[g] is not None and best[g] < (length, maximum)
                    for g, maximum in sources),
                f'full-conductor rank descent R={total}, N={count}')
        source_count += len(sources)
        target_count += enumerated
        print(f'R={total}, N={count}: {len(sources)} singular sources, '
              f'{enumerated} binary necklaces; pass', flush=True)
    expected = (2564, 90705) if quick else (89312, 6007232)
    require((source_count, target_count) == expected, 'complete declared census totals')
    print(f'Census: {source_count} singular sources, {target_count} target necklaces.')

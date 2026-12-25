#!/usr/bin/env python3
"""Checks for L15000 (the threshold 1 - tau for long cores above a floor).

S sends an odd x to the odd part of 3x + 1 and b is the bit length. The claim
is asymptotic: its hypothesis is a slope that fails, and no such slope is
known, so no instance of clause (b) can be tested. The program checks steps of
the proof, in integers and fractions only.

Checks:

1. The constants: the margin 4 - 9/a - 1/16, the gap test 16 g <= 7 j, the
   comparison of 1 - tau with the two exponents of L13529(b), the constant of
   L13795 and the bound 1/(2 - log2 3) < 3.
2. The exponent of the final count at explicit sizes of the root, with the
   constant of L13795 and with that of L5432.
3. The side branch: the parents with exponents 2 to 7, the 2^r integers above
   a nonperiodic parent, and that no odd x <= Y meets two of them.
4. The shortened starts: their size, their primality to 3 and how many starts
   share one of them.
5. The construction at finite size, on real orbits: planted lists that pass at
   3, 5/2 and 7/3 and no more than 1/20 above, first roots that move down,
   predecessor paths as long as (10) of the proof allows, and for every head
   the absence of a repeat, the suffix scores, the gap count and the floor.
   Every second head has a gap at each arc and nearly the full size 2^(H-1).
   The length 16 b(x) is out of reach and is not tested. As controls, longer
   paths break the gap count and the scores, and a periodic parent makes the
   test for a repeat fail.
6. The number of targets in the double count of clause (c). The double count
   itself has nothing to test: each start meets one term at each clock.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L15000_depth_count_threshold_one_half/evidence/main.py
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction as F

from tools import Checker, evidence_parser

# binary logarithm of the constant that L13795 gives for the property P(1, 1)
SHIFT = 3750000000
LOG_D = SHIFT + 2**27


def step(x: int) -> tuple[int, int]:
    """Return the next odd term after the odd x and the exponent of 2 removed."""
    z = 3 * x + 1
    e = (z & -z).bit_length() - 1
    return z >> e, e


def parent(y: int, e: int) -> int | None:
    """Return (2^e y - 1)/3 when it is an integer."""
    z = (y << e) - 1
    return z // 3 if z % 3 == 0 else None


def periodic(x: int) -> bool:
    """Decide whether the odd x lies on a cycle, for x whose orbit reaches 1."""
    while x != 1:
        y, _ = step(x)
        if y == 1:
            return False
        x = y
    return True


def check_constants(checker: Checker) -> None:
    """Check the constants of the statement and of the proof."""
    edge = F(16, 7)
    checker.check(
        'the margin 4 - 9/a - 1/16 is 0 at a = 16/7 and positive above',
        4 - 9 / edge - F(1, 16) == 0
        and all(4 - 9 / (edge + F(1, k)) > F(1, 16) for k in (1, 10, 10**6)),
    )
    checker.check('9/4 < 16/7 < 7/3', F(9, 4) < edge < F(7, 3))
    checker.check(
        '4j - 9g >= j/16 exactly when 16g <= 7j',
        all(
            (4 * j - 9 * g >= F(j, 16)) == (16 * g <= 7 * j)
            for j in range(1, 200)
            for g in range(j)
        ),
    )
    grid = [F(k, 1000) for k in range(1, 1000)]
    checker.check(
        '1 - tau exceeds (21/32)(1 - tau) and 1 - (25/11) tau on (0, 1)',
        all(1 - t > F(21, 32) * (1 - t) and 1 - t > 1 - F(25, 11) * t for t in grid),
    )
    checker.check(
        'at tau = 1/2: 0.96446 is 0.636335 above 21/64 and 0.46446 above 1/2',
        F(21, 32) / 2 == F(21, 64)
        and F(48223, 50000) - F(21, 64) == F(636335, 10**6)
        and F(48223, 50000) - F(1, 2) == F(46446, 10**5),
    )
    checker.check(
        'the exponent of the constant is 3884217728 < 2^32',
        LOG_D == 3884217728 < 2**32,
    )
    checker.check('27 < 32, so 1/(2 - log2 3) < 3', 3**3 < 2**5)


def final_exponent(
    alpha: F, beta: F, log_d: int, tau: F, eta: F, bits: int
) -> tuple[F, F] | None:
    """Return H and a lower bound for log2(N/H)/H at a root of the given size."""
    h = eta * bits / tau // 1
    # the property is applied at X = 2^(H - 1), which must be at least D v
    if h - 1 < log_d + bits:
        return None
    loss = log_d + 2 * int(h).bit_length()
    return F(h), (alpha * (h - 1) - beta * bits - loss) / h


def check_exponent(checker: Checker) -> None:
    """Check the arithmetic of the final count at explicit sizes of the root."""
    tau, one = F(1, 2), F(1)
    good, passed, old = True, True, True
    for eta in (F(9, 10), F(99, 100), F(999, 1000)):
        limit = 1 - tau / eta
        last = None
        for power in range(11, 19):
            bits = 10**power
            value = final_exponent(one, one, LOG_D, tau, eta, bits)
            if value is None:
                good = False
                continue
            h, low = value
            # b(v) < tau (H + 1)/eta bounds the loss at the root
            good &= bits < tau * (h + 1) / eta
            # the bound rises to 1 - tau/eta and never passes 1 - tau
            good &= low < limit < 1 - tau
            good &= last is None or low > last
            good &= limit - low < F(3 * LOG_D, bits)
            last = low
            # the count of L5432 has the exponents 21/32 and the constant 2^46
            weak = final_exponent(F(21, 32), F(21, 32), 46, tau, eta, bits)
            old &= weak is not None and weak[1] < F(21, 32) * limit < F(21, 64)
        passed &= last is not None and last > F(21, 64)
    checker.check('the bound of the count rises to 1 - tau/eta at tau = 1/2', good)
    checker.check('with L13795 the bound passes 21/64 at tau = 1/2', passed)
    checker.check('with the count of L5432 it stays below 21/64', old)
    checker.check(
        'a root of 10^9 bits is too small for L13795 at tau = 1/2',
        final_exponent(one, one, LOG_D, tau, F(999, 1000), 10**9) is None,
    )


def unit_parents(y: int) -> list[int]:
    """Return the parents of y prime to 3 with exponents from 2 to 7."""
    found = (parent(y, e) for e in range(2, 8))
    return [p for p in found if p is not None and p % 3]


def side_branch(y: int, depth: int) -> tuple[int, list[int]]:
    """Return a nonperiodic parent t of y and 2^depth integers above it."""
    t = next(p for p in unit_parents(y) if not periodic(p))
    level = [t]
    for _ in range(depth):
        level = [p for u in level for p in unit_parents(u)[:2]]
    return t, level


def check_branch(checker: Checker, top: int, bounds: tuple[int, ...]) -> None:
    """Check section 3 of the proof on every small odd y prime to 3."""
    parents, distinct, unmet, low = True, True, True, True
    for y in range(1, top, 2):
        if y % 3 == 0:
            continue
        units = unit_parents(y)
        parents &= len(units) == 2 and all(
            step(p)[0] == y and p >= y and p.bit_length() <= y.bit_length() + 6
            for p in units
        )
        parents &= sum(periodic(p) for p in units) <= 1
        for bound in bounds:
            depth = bound.bit_length()
            t, level = side_branch(y, depth)
            members = set(level)
            distinct &= len(members) == 2**depth > bound
            met: set[int] = set()
            for x in range(1, bound + 1, 2):
                hits, z = set(), x
                while True:
                    if z in members:
                        hits.add(z)
                    if z == 1:
                        break
                    z, _ = step(z)
                unmet &= len(hits) <= 1
                met |= hits
            free = members - met
            unmet &= bool(free) and all(v > bound for v in free)
            for v in free:
                z, count = v, 0
                low &= v.bit_length() <= y.bit_length() + 6 * (depth + 1)
                while z != t:
                    low &= z >= y
                    z, _ = step(z)
                    count += 1
                low &= count == depth and step(t)[0] == y
    checker.check(f'every odd y < {top} prime to 3 has two parents as stated', parents)
    checker.check('the branch has 2^r distinct members and 2^r > Y', distinct)
    checker.check('no odd x <= Y meets two members, and one member is not met', unmet)
    checker.check('the branch has r + 1 terms from y on and the stated size', low)


def check_shortening(checker: Checker, top: int) -> None:
    """Check the shortened starts below 2^(H-1) for every H up to a bound."""
    good, most = True, 0
    for h in range(2, top + 1):
        half = 2 ** (h - 1)
        share: dict[int, int] = {}
        for x in range(1, half, 2):
            u = step(x)[0] if x % 3 == 0 else x
            good &= u % 3 != 0 and u < 2 * half
            share[u] = share.get(u, 0) + 1
        most = max(share.values())
        good &= most <= h
    checker.check(f'at most H starts share a shortened start, H <= {top}', good)
    checker.check('the bound is not vacuous: some start is shared', most > 2)


def start_of_word(word: list[int], lift: int) -> int:
    """Return an integer whose first shortcut parities are the word."""
    value, image, power = 0, 0, 1
    # keep T^i(value + k 2^i) = image + k 3^(odd letters so far)
    for i, letter in enumerate(word):
        if image % 2 != letter:
            value += 1 << i
            image += power
        if letter:
            image, power = (3 * image + 1) // 2, 3 * power
        else:
            image //= 2
    return value + (lift << len(word))


def odd_terms(x: int, count: int) -> tuple[list[int], list[int]]:
    """Return the first count odd terms from the odd x and their exponents."""
    terms, exponents = [], []
    for _ in range(count):
        terms.append(x)
        x, e = step(x)
        exponents.append(e)
    return terms, exponents


def no_repeat(x: int, count: int) -> bool:
    """Decide whether the shortcut states through the odd term number count differ."""
    seen, odd = set(), 0
    while True:
        if x in seen:
            return False
        seen.add(x)
        if x % 2:
            odd += 1
            if odd == count:
                return True
            x = (3 * x + 1) // 2
        else:
            x //= 2


def suffix_scores(exponents: list[int]) -> list[int]:
    """Return 4 (terms) - 9 (gaps) for every suffix of a list of odd terms."""
    # the last term closes the list, so its own exponent is not a gap
    scores, score = [4], 4
    for e in reversed(exponents[:-1]):
        score += 4 - 9 * (e > 1)
        scores.append(score)
    return scores[::-1]


def passes(exponents: list[int], slope: F) -> bool:
    """Decide whether a list of odd terms passes at a slope on every suffix."""
    terms, gaps = 1, 0
    for e in reversed(exponents[:-1]):
        # the suffix that starts one term later must pass as well
        if terms <= slope * gaps:
            return False
        terms, gaps = terms + 1, gaps + (e > 1)
    return terms > slope * gaps


def sampled_path(
    rng: random.Random, v: int, bound: int, length: int, low: int
) -> list[int]:
    """Return a random path of odd terms, prime to 3 and below bound, down to v.

    The exponents are at least low, so for low = 2 every arc is a gap.
    """
    path = [v]
    for _ in range(length):
        found = []
        for e in range(low, 12):
            p = parent(path[-1], e)
            if p is not None and p % 3 and p < bound:
                found.append(p)
        if not found:
            break
        path.append(found[min(int(rng.expovariate(0.9)), len(found) - 1)])
    return path[::-1]


def tall_parent(y: int, bound: int) -> int:
    """Return the largest parent of y prime to 3 and below bound."""
    e = (3 * bound // y).bit_length()
    while (p := parent(y, e)) is None or p % 3 == 0 or p >= bound:
        e -= 1
    return p


def planted_list(
    rng: random.Random, runs: tuple[int, ...], core: int, rise: int
) -> list[int]:
    """Return the odd terms of a real orbit: an entry, then a list of core terms.

    The list repeats the runs, with one even letter after each run. The entry
    is a run of rise terms, or one parent of the list prime to 3 for rise = 0.
    """
    block = [letter for run in runs for letter in [1] * run + [0]]
    word = block * (core // sum(runs))
    if rise:
        word = [1] * rise + [0] * (1 + rng.randrange(3)) + word
    low = start_of_word(word, 1 + rng.randrange(8))
    if low % 3 == 0:
        low += 1 << len(word)
    if not rise:
        low = rng.choice(unit_parents(low))
    return odd_terms(low, max(rise, 1) + core)[0]


def check_construction(checker: Checker, cases: int, paths: int) -> None:
    """Run section 4 of the proof on planted lists whose surplus is just enough."""
    rng = random.Random(99001)
    tau, eta = F(3, 5), F(97, 100)
    # each plan is a slope, the runs of the list, its length and the entry
    plans = (
        (F(3), (3,), 1080, 120),
        (F(3), (3,), 1080, 0),
        (F(5, 2), (3, 2), 1500, 0),
        (F(7, 3), (3, 2, 2), 2100, 0),
    )
    moved, heads, tight, tall = 0, 0, 0, 0
    lists, roots, repeat, scores, gaps, floors = True, True, True, True, True, True
    short, over_gaps, over_scores = True, True, True
    for case in range(cases):
        slope, runs, core, rise = plans[case % len(plans)]
        mu = 4 - 9 / slope - F(1, 16)
        # (10) of the proof: at most this many arcs before the list
        most = int(mu * core / (5 + F(1, 16)))
        terms = planted_list(rng, runs, core, rise)
        entry = max(rise, 1)
        # the list starts at y and the first root is the term before it
        v, end, y = terms[entry - 1], terms[-1], terms[entry]
        planted = odd_terms(y, core)[1]
        lists &= passes(planted, slope) and not passes(planted, slope + F(1, 20))
        steps_to_y = 1
        family = [terms[:rise]] if rise else []
        while True:
            # v is a root: every odd term from v to the end has many bits
            stretch, _ = odd_terms(v, steps_to_y + core)
            limit = eta * v.bit_length()
            roots &= stretch[steps_to_y] == y and stretch[-1] == end and v % 3 != 0
            roots &= all(z.bit_length() > limit for z in stretch)
            h = int(eta * v.bit_length() / tau)
            room = most - steps_to_y
            for k in range(paths):
                bound = 2 ** (h - 1)
                if k % 2:
                    # a gap at each arc, the full length and the full size
                    path = sampled_path(rng, v, bound, room - 1, 2)
                    path = [tall_parent(path[0], bound), *path]
                else:
                    path = sampled_path(rng, v, bound, rng.randrange(1, room + 1), 1)
                family.append(path)
            lowest = min((min(path), k) for k, path in enumerate(family))
            if lowest[0].bit_length() > limit:
                break
            # move the root down to the least term of a path that falls too low
            path = family[lowest[1]]
            steps_to_y += len(path) - 1 - path.index(lowest[0])
            v, family, moved = lowest[0], [], moved + 1
        for path in family:
            heads += 1
            x, p = path[0], len(path) - 1 + steps_to_y
            count = core + p
            found, exponents = odd_terms(x, count)
            roots &= found[p] == y and all(
                a == b for a, b in zip(found, path, strict=False)
            )
            short &= p <= most
            repeat &= no_repeat(x, count)
            scores &= min(suffix_scores(exponents)) > 0
            total = sum(e > 1 for e in exponents[:-1])
            gaps &= 16 * total <= 7 * count
            # a head whose gap count would fail with 3 further gaps
            tight += 16 * (total + 3) > 7 * (count + 3)
            tall += x.bit_length() > h - 6
            floors &= x.bit_length() <= h
            floors &= all(z.bit_length() > tau * x.bit_length() for z in found)
        if not rise:
            # controls: too many arcs with a gap break the two score tests
            for size, by_gaps in ((most + 3, True), (4 * core // 5, False)):
                path = sampled_path(rng, v, 2 ** (4 * h), size - 1, 2)
                _, exponents = odd_terms(path[0], size + core)
                total = sum(e > 1 for e in exponents[:-1])
                if by_gaps:
                    over_gaps &= 16 * total > 7 * (size + core)
                else:
                    over_scores &= min(suffix_scores(exponents)) <= 0
    rises = sum(plans[case % len(plans)][3] > 0 for case in range(cases))
    checker.check('each planted list passes at its slope and not 1/20 above', lists)
    checker.check('every planted rise moves the first root down', moved >= rises > 0)
    checker.check('each root keeps its stretch above eta b(v) bits', roots)
    checker.check('no head has more arcs before the list than (10) allows', short)
    checker.check('no head has a repeat before the end of the list', repeat)
    checker.check('every suffix of every head has a positive score', scores)
    checker.check('every head has 16 G <= 7 j', gaps)
    checker.check('some heads would fail 16 G <= 7 j with 3 more gaps', tight > 0)
    checker.check('every term has more than tau b(x) bits', floors)
    checker.check('some heads have at least H - 5 bits', tall > 0)
    checker.check('heads were built in every case', heads == cases * paths)
    checker.check('control: 3 arcs beyond the bound break 16 G <= 7 j', over_gaps)
    checker.check('control: many more arcs break the suffix scores', over_scores)
    # control: 1 is a periodic parent of 1, and the states then repeat
    checker.check(
        'control: a periodic parent is caught as a repeat',
        not no_repeat(5, 3) and no_repeat(5, 2),
    )


def check_targets(checker: Checker, top: int) -> None:
    """Check the number of targets in the double count of clause (c)."""
    good, count = True, 0
    for n in range(1, top):
        count += n % 6 in (1, 5)
        # every real V with n <= V < n + 1 has the same count
        good &= 3 * count >= n + 1 - 3 and (n < 6 or 6 * count >= n + 1)
    checker.check(
        f'max(V/3 - 1, V/6) odd v <= V are prime to 3 for real 6 <= V < {top}', good
    )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    check_constants(checker)
    check_exponent(checker)
    bounds = (1, 6, 31) if args.quick else (1, 6, 31, 100)
    check_branch(checker, 200 if args.quick else 2000, bounds)
    check_shortening(checker, 13 if args.quick else 19)
    check_construction(checker, 4 if args.quick else 12, 10 if args.quick else 40)
    check_targets(checker, 1000 if args.quick else 100000)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())

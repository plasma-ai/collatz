"""Exact finite tests of canonical record transport at one original bank.

Reconstructs the depth-512 positive-integer control, checks global present
domination from its terminating orbit, and pulls every profitable run in
the stated matched exponent domains to the original bank. Bit lengths give
rigorous score enclosures. No infinite low-price cutoff is asserted.
"""

from fractions import Fraction as F
import re

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def v2(n: int) -> int:
    require(n > 0, 'positive valuation argument')
    return (n & -n).bit_length() - 1


def exact_offset(n: int, level: int) -> int:
    c = ((1 << level) - n) % (1 << (level + 1))
    require(c > 0 and c % 2 == 1 and v2(n + c) == level, 'exact least positive offset')
    return c


def control() -> tuple[list[int], list[int], list[int]]:
    depths = [512 + i // 6 for i in range(20)]
    word: list[int] = []
    anchors: list[int] = []
    for d in depths:
        anchors.append(len(word))
        word.extend([1] * d + [0])
    word.extend([1] * 518 + [0])
    carry = odds = 0
    for time, parity in enumerate(word):
        if parity:
            carry = 3 * carry + (1 << time)
            odds += 1
    modulus = 1 << len(word)
    seed = (-carry * pow(3**odds, -1, modulus)) % modulus
    require(seed > 0, 'positive least parity realizer')
    orbit = [seed]
    while orbit[-1] != 1 and len(orbit) < 300000:
        x = orbit[-1]
        orbit.append((3 * x + 1) // 2 if x % 2 else x // 2)
    require(orbit[-1] == 1, 'termination certificate within the stated limit')
    orbit.extend([2, 1, 2, 1])
    require([x % 2 for x in orbit[:len(word)]] == word, 'every prescribed parity')
    best = -10**20
    pd = set()
    for time in range(len(orbit) - 1, -1, -1):
        score = 3 * v2(orbit[time] + 1) - 2 * time
        if score >= best:
            pd.add(time)
        best = max(best, score)
    require(set(anchors) <= pd, 'all twenty anchors are globally pd')
    return orbit, anchors, depths


def profitable_runs(bank: int, cap: int):
    n = bank
    for a in range(cap + 1):
        size = 13 + a // 100
        mask, width = n - 1, 1
        while 2 * width <= size:
            mask &= mask >> width
            width *= 2
        if width < size:
            mask &= mask >> (size - width)
        if mask:
            bits = bin(n - 1)[2:]
            for run in re.finditer('1+', bits):
                length = run.end() - run.start()
                value = 100 * (length - 12) - a
                if value <= 0:
                    continue
                bottom = len(bits) - run.end()
                level = bottom + length
                c = (1 << bottom) - n % (1 << bottom)
                require(c == exact_offset(n, level), 'canonical offset of a maximal run')
                yield a, level, c, value
        n *= 3


def main() -> int:
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    n, level = 3**5 * 63, 8
    cge = (-n) % (1 << level)
    checker.check('at-least and exact valuation need different offsets',
                  n == 15309 and cge == 51 and v2(n + cge) == 10
                  and exact_offset(n, level) == 307)

    orbit, anchors, depths = control()
    checker.check('actual positive control and global pd certificate', len(anchors) == 20)
    exits = [c + d for c, d in zip(anchors, depths, strict=True)]
    source = orbit[exits[0]] + 1
    at, exponent = exits[0], 0
    bounds: list[tuple[F, F]] = []
    discrepancies = 0
    for ctime, d in zip(anchors[1:], depths[1:], strict=True):
        exponent += sum(x % 2 for x in orbit[at:ctime])
        at = ctime
        time = ctime - exits[0]
        level = time + d
        n = 3**exponent * source
        toll = ((orbit[ctime] + 1) << time) - n
        c = exact_offset(n, level)
        require(toll > 0 and v2(n + toll) == level and c <= toll, 'positive orbit offset')
        cge = (-n) % (1 << level)
        discrepancies += c != cge
        low = F(level - c.bit_length() - 1) - F(exponent, 100)
        bounds.append((low, low + 1))
    checker.check('only the first two displayed anchor scores can be positive',
                  len(bounds) == 19 and all(lo > 0 for lo, _ in bounds[:2])
                  and all(hi < 0 for _, hi in bounds[2:]))
    checker.check('deep actual pd anchors expose the valuation mismatch', discrepancies == 8)
    checker.check('the second and third exact score enclosures',
                  bounds[1] == (F(5197, 25), F(5222, 25))
                  and bounds[2] == (F(-231, 25), F(-206, 25)))

    seen: dict[tuple[int, int], int] = {}
    repeats = 0
    rows: list[tuple[int, int, int, int]] = []
    head_counts: list[int] = []
    head_overlaps: list[int] = []
    previous_heads: set[tuple[int, int]] = set()
    for i, exit_time in enumerate(exits):
        time = exit_time - exits[0]
        pref = sum(x % 2 for x in orbit[exits[0]:exit_time])
        bank = orbit[exit_time] + 1
        toll = (bank << time) - 3**pref * source
        cap = sum(depths[i + 1:])
        count = mass = survived = lost_mass = 0
        heads: set[tuple[int, int]] = set()
        for a, level, c, value in profitable_runs(bank, cap):
            old_a, old_level = a + pref, level + time
            n = 3**old_a * source
            transported = 3**a * toll + (c << time)
            c0 = exact_offset(n, old_level)
            require(v2(n + transported) == old_level and c0 <= transported,
                    'complete original-bank transport')
            low = 100 * (old_level - c0.bit_length() - 12) - old_a
            count += 1
            mass += value
            survived += low > 0
            if low + 100 <= 0:
                lost_mass += value
            key = old_a, old_level
            if key in seen and seen[key] < i:
                repeats += 1
            seen.setdefault(key, i)
            if value > pref:
                root_phase, root_offset = a, c
                while root_phase > 0 and root_offset % 3 == 0:
                    root_phase -= 1
                    root_offset //= 3
                heads.add((pref + root_phase, old_level))
        rows.append((count, mass, survived, lost_mass))
        head_counts.append(len(heads))
        head_overlaps.append(len(heads & previous_heads))
        previous_heads = heads
    checker.check('matched source mass retains the complete finite domain',
                  rows[0] == (576, 9123582, 576, 0))
    checker.check('all target runs from exit two onward lose positive source score',
                  all(survived == 0 and mass == lost for _, mass, survived, lost in rows[2:]))
    checker.check('the complete record ancestry map repeats original pairs',
                  len(seen) == 8912 and repeats == 2312)
    checker.check('the terminal run is among the invisible transported records',
                  rows[-1] == (1, 50600, 0, 50600))
    checker.check('ternary rays compress the original-price record pool',
                  head_counts == [95, 5] + [2] * 17 + [1])
    checker.check('compressed heads still renew along the actual pd chain',
                  head_overlaps == [0, 4] + [1] * 18)

    phase_runs_correct = True
    for n in range(1, 1024, 2):
        lengths = [max(0, level - exact_offset(n, level).bit_length())
                   for level in range(1, n.bit_length() + 1)]
        actual = [len(run) for run in bin(n - 1)[2:].split('0') if run]
        phase_runs_correct &= sorted(x for x in lengths if x) == sorted(actual)
    checker.check('exact phase records enumerate each maximal run once', phase_runs_correct)

    h, level0 = 1024, 1539
    cycles: list[int] = []
    phase_scores: list[int] = []
    last_scaled = -1
    for exit_time in exits[:3]:
        time = exit_time - exits[0]
        pref = sum(x % 2 for x in orbit[exits[0]:exit_time])
        bank = orbit[exit_time] + 1
        a, level = h - pref, level0 - time
        n = 3**a * bank
        scaled = n << time
        cycle = (scaled + (1 << level0)) >> (level0 + 1)
        c = exact_offset(n, level)
        require((c << time) == ((2 * cycle + 1) << level0) - scaled,
                'one common normalized carry clock')
        require(scaled > last_scaled, 'positive clock increments across exit intervals')
        last_scaled = scaled
        cycles.append(cycle)
        phase_scores.append(100 * (level - c.bit_length() - 12) - a)
    checker.check('a profitable phase is born after a large unobserved rotation',
                  phase_scores == [-2024, 19688, 50000]
                  and cycles[1] - cycles[0] == 9682143395877005334702409
                  and cycles[2] == cycles[1])
    checker.check('the ordinary carry increment is tiny for the same interval',
                  source.bit_length() == 11100
                  and ((orbit[exits[1]] + 1) << 513) == 3**512 * (source + 1)
                  and source > 1 << 11099)

    constant = 496643313521830940365805488549844284417
    c0 = (constant << 129) + 3**384
    pole_bounds = []
    for a, time, d in ((0, 1, 128), (128, 130, 128)):
        level = time + d
        modulus = 1 << (level + 1)
        residue = (-c0 * pow(3**(384 - a), -1, modulus)) % modulus
        c = exact_offset(residue, level)
        pole_bounds.append(F(level - c.bit_length() - 1) - F(a, 100))
    checker.check('both designated records in the L3601 family remain visible',
                  pole_bounds == [F(127), F(1318, 25)])

    j = 1000
    depths2 = [16 + i for i in range(j + 1)]
    total = sum((j - i) * depths2[i] for i in range(1, j))
    mass = sum(depths2[1:])
    checker.check('cumulative exponent prices defeat the proposed geometric deduction',
                  total == 174658500 and mass == 516500
                  and mass - F(total, 100) == -1230085)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

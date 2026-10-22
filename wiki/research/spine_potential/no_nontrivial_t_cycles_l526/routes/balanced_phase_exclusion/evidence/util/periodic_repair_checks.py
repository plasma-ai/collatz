"""Exact finite controls for the periodic-repair boundary, with no cycle census.

The infinite fiber, catalog and repetition restrictions have written proofs.
Only stdlib is used; all exact inputs are constructed below.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product


def carry(word: tuple[int, ...]) -> int:
    """Compose the affine numerators directly from the branch labels."""
    result = 0
    for i, bit in enumerate(word):
        result = 3**bit * result + bit * 2**i
    return result


def step(n: int) -> int:
    """Execute the literal shortcut map, also on the signed control."""
    return (3*n + 1)//2 if n % 2 else n//2


def literal(n: int, length: int) -> tuple[list[int], tuple[int, ...]]:
    """Return actual values and their pre-step parities."""
    values, bits = [n], []
    for _ in range(length):
        bits.append(values[-1] % 2)
        values.append(step(values[-1]))
    return values, tuple(bits)


def guarded(x: Fraction, word: tuple[int, ...]) -> list[Fraction]:
    """Follow a word only when each odd-denominator rational parity agrees."""
    values = [x]
    for bit in word:
        current = values[-1]
        if current.denominator % 2 == 0 or current.numerator % 2 != bit:
            raise ValueError('word has a false literal rational branch guard')
        values.append((3*current + 1)/2 if bit else current/2)
    return values


def inverse(x: Fraction, word: tuple[int, ...]) -> Fraction:
    """Invert the individual affine branches, retaining every denominator."""
    for bit in reversed(word):
        x = (2*x - 1)/3 if bit else 2*x
    return x


def fixed(word: tuple[int, ...]) -> Fraction:
    """Solve the full periodic boundary instead of reusing a finite origin."""
    return Fraction(carry(word), 2**len(word) - 3**sum(word))


def periodic_repair_checks() -> dict[str, bool]:
    """Reconstruct all named witnesses and the specified finite identities."""
    result = {}
    recurrence = True
    missing_offset_detected = False
    signed_difference = False
    for n, m in ((369, 368), (63, 62), (13, 12), (27, 26), (3, 1), (1, 2)):
        xs, bs = literal(n, 12)
        ys, cs = literal(m, 12)
        for i, (b, c) in enumerate(zip(bs, cs, strict=True)):
            delta, next_delta = xs[i]-ys[i], xs[i+1]-ys[i+1]
            recurrence &= 2*next_delta == 3**c*delta + (b-c)*(2*xs[i]+1)
            recurrence &= delta % 2 == (b-c) % 2
            signed_difference |= delta < 0
            missing_offset_detected |= 2*next_delta != 3**c*delta + (b-c)*2*xs[i]
    result['periodic repair literal signed transition and offset mutation'] = (
        recurrence and signed_difference and missing_offset_detected)

    fibers = guards = True
    odd_unit_tests = 0
    for a in range(1, 41):
        for length in range(1, 9):
            xs, word = literal(a, length)
            n, p, q = xs[-1], 2**length, 3**sum(word)
            for delta in (0, 1, -1, q, -q, 2*q):
                z = inverse(Fraction(n-delta), word)
                fibers &= z == a-Fraction(p*delta, q)
                fibers &= (z.denominator == 1) == (delta % q == 0)
                if z.denominator == 1 and z > 0:
                    zs, bits = literal(int(z), length)
                    guards &= bits == word and zs[-1] == n-delta
            guards &= literal(a+p, length)[1] == word
            guards &= literal(a+1, length)[1] != word
            if sum(word):
                odd_unit_tests += 1
                fibers &= inverse(Fraction(n-1), word).denominator > 1
    result['inverse fibers at integer origins 1..40 through eight steps'] = fibers
    result['fiber integrality realizes every guard and rejects unit transport'] = (
        guards and odd_unit_tests > 0)

    w, v = (1, 1, 1, 0, 0), (0, 1, 1, 0, 1)
    n = fixed(w)
    result['fixed repair has a different periodic rational boundary'] = (
        n == Fraction(19, 5) and fixed(v) == Fraction(46, 5)
        and guarded(n-1, v) == [Fraction(t, 5) for t in (14, 7, 13, 22, 11, 19)]
        and guarded(fixed(v), v)[-1] == fixed(v))
    current, starts = n, []
    for _ in range(4):
        current = inverse(current, v)
        starts.append(current)
    result['two and three inverse repeats retain the lost lattice and fourth sign'] = (
        starts == [Fraction(14, 5), Fraction(218, 135),
                   Fraction(766, 3645), Fraction(-143158, 98415)])
    two_w, one_edit = w+w, v+w
    xs = guarded(fixed(two_w), two_w)
    ys = guarded(fixed(one_edit), one_edit)
    result['marked increase does not imply increase of the whole rational minimum'] = (
        fixed(one_edit) == Fraction(370, 59)
        and min(ys) == Fraction(185, 59) < min(xs) == Fraction(19, 5)
        and fixed(one_edit) > fixed(two_w))

    # The reference phase 2 is on the actual trivial cycle. Both catalog
    # words are literal: 1 -> 2 and 2 -> 1 -> 2, with different clocks.
    base, endpoint, bound = (0, 1), 2, 1
    catalog = ((1, (1,)), (0, base))
    q_max = max(Fraction(3**sum(word), 2**len(word)) for _, word in catalog)
    padding_fraction = 2*3*q_max
    padding = max(bound+1, -(-padding_fraction.numerator//padding_fraction.denominator))
    padded = [(debt, word+base*padding) for debt, word in catalog]
    catalog_ok = padding == 9
    for debt, word in padded:
        catalog_ok &= literal(endpoint-debt, len(word))[1] == word
        catalog_ok &= literal(endpoint-debt, len(word))[0][-1] == endpoint
        catalog_ok &= Fraction(3**sum(word), 2**len(word)) < Fraction(1, 2)
        catalog_ok &= 3**sum(word) > bound
    for repeats in range(1, 4):
        for choices in product(range(2), repeat=repeats):
            if not any(padded[i][0] for i in choices):
                continue
            whole = sum((padded[i][1] for i in choices), ())
            z = fixed(whole)
            start = z
            for i in choices:
                debt, word = padded[i]
                h = z-endpoint
                catalog_ok &= 0 < h <= bound and h.denominator > 1
                catalog_ok &= 0 < h+debt < 2**len(word)
                end = guarded(z, word)[-1]
                catalog_ok &= end-endpoint == Fraction(3**sum(word), 2**len(word))*(h+debt)
                z = end
            catalog_ok &= z == start
    result['varying-clock padded catalog loses integer boundaries through three repeats'] = catalog_ok

    surgery = True
    words = 0
    for length in range(3, 10):
        for word in product((0, 1), repeat=length):
            if word[0] != 1 or 0 not in word:
                continue
            depth = word.index(0)
            if word[depth:depth+2] != (0, 0):
                continue
            p, q = 2**length, 3**sum(word)
            if p-q <= 1:
                continue
            alt = (0,)+(1,)*(depth-1)+(0, 1)+word[depth+2:]
            surgery &= carry(alt)-carry(word) == q
            words += 1
            for repeats in range(1, 4):
                for choices in product((0, 1), repeat=repeats):
                    if not any(choices):
                        continue
                    changed = sum((alt if bit else word for bit in choices), ())
                    difference = carry(changed)-carry(word*repeats)
                    expected = sum(p**i*q**(repeats-i) for i, bit in enumerate(choices) if bit)
                    shift = Fraction(difference, p**repeats-q**repeats)
                    surgery &= difference == expected and difference % q == 0
                    surgery &= 0 < shift <= Fraction(q, p-q) < q
                    surgery &= shift.denominator > 1
    result['same-phase unit surgeries retain conductor obstruction through length nine'] = (
        surgery and words > 0)

    family = True
    for depth in (1, 3, 43, 45, 61):
        n = 7*2**depth-1
        m = n-1
        word, alt = (1,)*depth+(0, 0), (0,)+(1,)*(depth-1)+(0, 1)
        xs, bits = literal(n, depth+2)
        ys, other_bits = literal(m, depth+2)
        family &= bits == word and other_bits == alt and xs[-1] == ys[-1]
        family &= (7*3**depth-1) % 8 == 4 and m % 3 == 0
        for r in range(9):
            y = 2**r*m
            family &= (2*y-1) % 3 != 0 and step(2*y) == y
    result['unbounded actual local family has only a doubling past'] = family

    current, copied = 1, [1]
    reference = (2, 1)
    for i in range(12):
        previous = reference[(-i-1) % 2]
        odd, rem = divmod(2*current-1, 3)
        current = odd if previous % 2 and not rem and odd > 0 else 2*current
        copied.append(current)
    result['phase copying can miss a bounded history of an actual periodic integer'] = (
        copied == [2**i for i in range(13)] and literal(1, 2)[0] == [1, 2, 1])

    reference = (19, 31, 49, 76, 38)
    current, closest = 14, [14]
    for i in range(10):
        previous = reference[(-i-1) % len(reference)]
        options = [2*current]
        odd, rem = divmod(2*current-5, 3)
        if not rem and odd > 0:
            options.append(odd)
        current = min(options, key=lambda z: (abs(z-previous), z))
        closest.append(current)
    result['closest-phase inverse leaves input height then enters a doubling trap'] = (
        closest == [14, 28, 56, 112, 73, 47, 94, 61, 39, 78, 156]
        and closest[3] > max(reference) and closest[8] % 3 == 0)

    level, rows = {14}, [[14]]
    for _ in range(6):
        following = set()
        for y in level:
            if 2*y <= 76:
                following.add(2*y)
            q, rem = divmod(2*y-5, 3)
            if rem == 0 and 0 < q <= 76:
                following.add(q)
        level = following
        rows.append(sorted(level))
    result['all bounded ancestors in the rational input-height control exhaust'] = (
        rows == [[14], [28], [17, 56], [34], [21, 68], [42], []])

    original, a_bits = literal(369, 9)
    repaired, b_bits = literal(368, 9)
    a = tuple(i for i, bit in enumerate(a_bits) if bit)
    b = tuple(i for i, bit in enumerate(b_bits) if bit)
    debt, debts = Fraction(0), [Fraction(0)]
    for ai, bi in zip(reversed(a), reversed(b), strict=True):
        debt = (debt+2**bi-2**ai)/3
        debts.append(debt)
    result['source signed repair control retains its negative intermediate carries'] = (
        a == (0, 2, 8) and b == (4, 5, 6)
        and original[-1] == repaired[-1] == 20
        and debts == [0, -64, -12, 1])

    xs, word = literal(63, 8)
    matches = [m for m in range(1, 63)
               if literal(m, 8)[0][-1] == xs[-1]
               and sum(literal(m, 8)[1]) == sum(word)]
    ys, _ = literal(62, 8)
    result['strict and enlarged cuts in the 63 control are different physical states'] = (
        matches == [62] and xs[-1] == ys[-1] == 182
        and [i for i in range(6) if xs[i]-ys[i] == 1] == [0]
        and xs[1] == 95 and ys[1] == 31)

    clocks = {}
    for n in range(1, 28):
        value, time, count = n, 0, 0
        while value != 1:
            if time >= 1000:
                raise RuntimeError('finite clock control did not reach 1')
            count += value % 2
            value = step(value)
            time += 1
        clocks[n] = (time, count)
    phases = {n: 2*k-t for n, (t, k) in clocks.items()}
    result['27 retains the equal-time equal-count obstruction control'] = (
        clocks[27] == (70, 41) and phases[27] == 12
        and min(phases[n] for n in range(1, 27)) == -4
        and max(phases[n] for n in range(1, 27)) == 0)

    negative, negword = literal(-17, 11)
    result['periodic and transient controls retain physical clocks and conductor sign'] = (
        literal(1, 2) == ([1, 2, 1], (1, 0))
        and literal(3, 5)[0] == [3, 5, 8, 4, 2, 1]
        and negative[-1] == -17 and sum(negword) == 7
        and 2**11-3**7 == -139 and carry(negword) == 2363)
    return result

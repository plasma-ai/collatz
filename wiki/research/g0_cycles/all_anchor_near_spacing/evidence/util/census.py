"""Recount the stated finite near cells, omitting zero differences correctly."""

from math import comb, gcd

from .replay import orbit, original, transform, transformed, require


def necklaces(length, weight):
    """Fixed-weight binary necklaces by the lexicographic prefix recursion.

    A prefix repeats its lexicographically least period until a larger symbol
    resets that period to the prefix length. At a terminal prefix, dividing
    length by that period is exactly the necklace condition. Period equal to
    length selects primitive necklaces. The branch-count pruning only removes
    prefixes whose remaining positions cannot attain the prescribed weight.
    """
    digits = [0] * (length + 1)

    def visit(t, period, ones):
        if ones > weight or ones + length - t + 1 < weight:
            return
        if t > length:
            if period == length and ones == weight:
                yield digits[1:].copy()
            return
        digits[t] = digits[t - period]
        yield from visit(t + 1, period, ones + digits[t])
        if digits[t - period] == 0:
            digits[t] = 1
            yield from visit(t + 1, t, ones + 1)

    yield from visit(1, 1, 0)


def mobius(n):
    sign = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
        p += 1
    return -sign if n > 1 else sign


def run(a, k):
    total = original_pass = with_zero = 0
    survivors = []
    seen = set()
    mask_limit = (1 << a) - 1
    for word in necklaces(a, k):
        mask = 0
        for bit in word:
            mask = (mask << 1) | bit
        require(mask not in seen, "no duplicate necklace outputs")
        seen.add(mask)
        rotation = mask
        for _ in range(1, a):
            rotation = ((rotation << 1) & mask_limit) | (rotation >> (a - 1))
            require(mask < rotation, "strictly least rotation of a primitive word")
        total += 1
        _, d, nums = orbit(word)
        o = original(word, nums, d, stop=True)
        if o['best'][0] < 1:
            continue
        original_pass += 1
        zero = 0
        passes = True
        for anchor, bit in enumerate(word):
            if not bit:
                continue
            tr = transform(word, nums, d, anchor)
            t = transformed(tr, d, stop=True)
            zero += t['zeros']
            if t['best'] is not None and t['best'][0] < 1:
                passes = False
                break
        with_zero += bool(zero)
        if passes:
            w = ''.join(map(str, word))
            survivors.append(dict(word=max(w[i:] + w[:i] for i in range(a)), zero_pairs=zero))
    g = gcd(a, k)
    expected = sum(mobius(e) * comb(a // e, k // e) for e in range(1, g + 1) if g % e == 0) // a
    require(total == expected, "primitive-necklace Mobius count")
    return dict(A=a, K=k, total=total, original_pass=original_pass,
                tested_with_zero=with_zero, survivors=survivors)

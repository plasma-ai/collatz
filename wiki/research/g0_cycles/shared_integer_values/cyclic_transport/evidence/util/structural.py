"""Exact first failures of relation-module, label and local-context repairs."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from functools import reduce
from itertools import combinations
from math import ceil, floor, gcd

from .exact import (
    SMALL_WORDS,
    core_numerator,
    cycle,
    long_word,
    mechanical_word,
    relation,
    require,
    valuation,
)


def adaptive_zero(nums, q):
    """A shortest-support collision against the first representative of each sum."""
    sums = [0]
    for n in nums:
        sums += [s + n for s in sums]
    first, best = {}, None
    for mask, total in enumerate(sums):
        if total not in first:
            first[total] = mask
            continue
        other = first[total]
        cs = [(mask >> j & 1) - (other >> j & 1) for j in range(len(nums))]
        size = sum(abs(c) for c in cs)
        if best is None or size < best[0]:
            best = size, cs
    require(sum(nums) < 2 ** (len(nums) - 1) * q, 'adaptive density input')
    require(best is not None, 'retained fixture has a subset zero')
    return best[1]


def first_adaptive_length(nums, q, start, cyclic):
    total, k = 0, len(nums)
    for length in range(1, k + 1 if cyclic else k - start + 1):
        total += nums[(start + length - 1) % k]
        if total < 2 ** (length - 1) * q:
            return length
    return None


def zero_terms(word, start, cs):
    counts, k = Counter(), len(word)
    for j, c in enumerate(cs):
        total = 0
        if not c:
            continue
        for h in range(k):
            counts[(total, k - 1 - h)] += c
            total += word[(start + j + h) % k]
    terms = []
    for (a, b), c in counts.items():
        terms.extend([(1 if c > 0 else -1) * 2**a * 3**b] * abs(c))
    require(sum(terms) == 0, 'full cyclic numerator expansion vanishes')
    return terms


def proper_small_zero(terms):
    pairs = {}
    for i, j in combinations(range(len(terms)), 2):
        pairs.setdefault(terms[i] + terms[j], []).append((i, j))
    for k, t in enumerate(terms):
        for i, j in pairs.get(-t, []):
            if k not in (i, j):
                return (i, j, k)
    for total, lefts in pairs.items():
        for left in lefts:
            for right in pairs.get(-total, []):
                if len(set(left + right)) == 4:
                    return left + right
    return None


def module_and_zeros():
    for name in ('ten499', 'seventeen5'):
        word = SMALL_WORDS[name]
        nums, q = cycle(word)
        for start in range(len(word)):
            length = first_adaptive_length(nums, q, start, True)
            require(
                length == (10 if name == 'ten499' else 13), 'adaptive rotated prefix'
            )
            window = [nums[(start + j) % len(word)] for j in range(length)]
            cs = adaptive_zero(window, q)
            u, v, _ = relation(word, cs, start)
            require(
                u != 0 and u % q == 0 and u * nums[start] + q * v == 0,
                'nonzero ternary slope and exact zero forcing',
            )
            folded = [0] * len(word)
            for j, c in enumerate(cs):
                folded[(start + j) % len(word)] += c
            transported = [
                2 ** word[(j - 1) % len(word)] * folded[(j - 1) % len(word)]
                for j in range(len(word))
            ]
            require(
                sum(c * n for c, n in zip(transported, nums)) == q * sum(cs),
                'matching transport remains integer-valued',
            )
            terms = zero_terms(word, start, cs)
            small = proper_small_zero(terms)
            require(
                small is not None and len(small) < len(terms),
                'expanded zero is degenerate',
            )
            require(sum(terms[j] for j in small) == 0, 'proper zero subsum')
    nums, word, current = [], [], 27
    for _ in range(42):
        nums.append(current)
        exponent = valuation(3 * current + 1, 2)
        word.append(exponent)
        current = (3 * current + 1) // 2**exponent
    checked = 0
    for start in range(len(nums)):
        length = first_adaptive_length(nums, 1, start, False)
        if length is None:
            continue
        cs = adaptive_zero(nums[start : start + length], 1)
        u, v, _ = relation(word, cs, start)
        require(u * nums[start] + v == 0 and u != 0, 'ordinary transient adaptive zero')
        checked += 1
    require(checked == 28, 'complete full-window portion of the 42-state transient')


def literal_cases():
    cases = [
        (3, -1, [5, 7]),
        (3, -1, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, [13, 33, 83]),
        (5, 1, [17, 43, 27]),
        (3, 59, [217, 355, 281, 451, 353, 559]),
    ]
    for m, c, nums in cases:
        yield m, c, nums, [valuation(m * n + c, 2) for n in nums], 1
    for word in SMALL_WORDS.values():
        nums, q = cycle(word)
        yield 3, 1, nums, word, q
        yield 3, q, nums, word, 1


def same_label_graphs():
    counts = []
    for multiplier, force, nums, word, q in literal_cases():
        cosets = {}
        for e in set(word):
            members = [n for n, label in zip(nums, word) if label == e]
            cosets[e] = members[0], reduce(gcd, (n - members[0] for n in members), 0)
        graph = {}
        for n in range(min(nums), max(nums) + 1, 2):
            for e, (base, step) in cosets.items():
                allowed = (n == base) if step == 0 else (n - base) % step == 0
                if allowed:
                    nxt, rem = divmod(multiplier * n + force * q, 2**e)
                    if rem == 0 and nxt % 2:
                        require(
                            n not in graph or graph[n] == nxt,
                            'unique actual odd successor',
                        )
                        graph[n] = nxt
        done, cycles = set(), []
        for initial in graph:
            path, seen, current = [], {}, initial
            while current in graph and current not in done and current not in seen:
                seen[current] = len(path)
                path.append(current)
                current = graph[current]
            if current in seen:
                cycles.append(set(path[seen[current] :]))
            done.update(path)
        require(
            cycles == [set(nums)],
            'only source recurrent component in the source interval',
        )
        counts.append(len(graph))
    require(
        counts == [2, 21, 5, 3, 48, 11, 11, 875, 875, 757, 757], 'bounded graph sizes'
    )


def pullbacks(nums, q, word, multiplier, force, width, horizon):
    modulus = 12
    domains = []
    for n in nums:
        y, residue = F(n, q), n * pow(q, -1, modulus) % modulus
        domains.append(
            {
                u
                for u in range(ceil(y), floor(y + width) + 1)
                if u % 2 and u % modulus == residue
            }
        )
    histogram = Counter()
    for start in range(len(word)):
        common = {F(u) for u in domains[start]}
        b = s = 0
        first = None
        for h in range(1, horizon + 1):
            b = multiplier * b + 2**s
            s += word[(start + h - 1) % len(word)]
            common.intersection_update(
                F(2**s * u - force * b, multiplier**h)
                for u in domains[(start + h) % len(word)]
            )
            if not common:
                first = h
                break
        if q == 1:
            require(
                F(nums[start]) in common,
                'integer source survives exact same-value coupling',
            )
        histogram[first] += 1
    return histogram, domains


def domain_coupling():
    word = mechanical_word()
    nums, q = cycle(word)
    histogram, domains = pullbacks(nums, q, word, 3, 1, 96, 12)
    require(
        all(len(d) == 8 for d in domains), 'eight candidates in every mechanical domain'
    )
    require(
        histogram == {2: 76, 3: 146, 4: 52, 5: 19, 6: 8, 7: 3, 8: 2},
        'first constant pullback-gcd horizon',
    )
    for m, c, nums, word, q in literal_cases():
        if q == 1:
            width = 12 * max(2 * m, 2 ** (max(word) + 1))
            pullbacks(nums, q, word, m, c, width, 2 * len(word) + 2)


def template_rotations():
    word = long_word()
    nums, q = cycle(word)
    templates = [
        [(6, 0, 1), (8, 9, 1), (17, 24, -1)],
        [(7, 18, 1), (5, 12, -1), (11, 16, -1)],
    ]
    for pairs, count, expected in zip(
        templates, [7276, 7515], [[15600], [0, 1, 15600]]
    ):
        staggered, hits = 0, []
        for start in range(len(word)):
            ds = [
                sign * (nums[(start + i) % len(word)] - nums[(start + j) % len(word)])
                for i, j, sign in pairs
            ]
            vs = [valuation(d, 2) for d in ds]
            if vs.count(min(vs)) != 1:
                continue
            staggered += 1
            total = sum(ds)
            if 0 < core_numerator(total) < q:
                hits.append(start)
        require(
            staggered == count and hits == expected,
            'complete fixed-template rotation coverage',
        )

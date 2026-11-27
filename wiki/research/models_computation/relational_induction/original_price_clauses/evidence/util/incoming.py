"""Exhaustive incoming windows, with an explicit distinction from surrogates."""

from __future__ import annotations

import heapq
from fractions import Fraction as Q

from .common import PBAD, B, V, affine, crt_native, follow, head_orbit, require, step
from .escape import CORE, terminal_family


def incoming(target, price, factor, cap):
    pending = [(target, 0, target)]
    parents = {target: None}
    expanded, found = 0, None
    while pending and expanded < cap:
        peak, clock, y = heapq.heappop(pending)
        if y < price:
            found = y
            break
        if y % 3 == 0:
            # Every ancestor is a doubling, hence cannot lower the price.
            continue
        expanded += 1
        candidates = [(2 * y, 'E')]
        if y % 3 == 2:
            candidates.append(((2 * y - 1) // 3, 'O'))
        for z, bit in candidates:
            if 0 < z <= factor * target and z not in parents:
                parents[z] = (y, bit)
                heapq.heappush(pending, (max(peak, z), clock + 1, z))

    def recover(y):
        letters = []
        while parents[y] is not None:
            y, bit = parents[y]
            letters.append(bit)
        return ''.join(letters)

    smallest = min(parents)
    word = recover(smallest)
    require(follow(smallest, word) == target, 'literal minimum-window witness')
    return dict(
        found=found,
        expanded=expanded,
        generated=len(parents),
        exhausted=not pending,
        smallest=smallest,
        word=word,
        price_ratio=str(Q(smallest, price)),
    )


def incoming_checks():
    W = 'OOE' + V * 53 + B * 7 + PBAD
    n = crt_native(W + 'OOEO' + 'OEO' * 20)
    k = follow(n, W)
    row = incoming(2 * k + 1, n, 1024, 500000)
    require(
        row['found'] is None and row['exhausted'], 'complete original inverse window'
    )
    require(
        (row['expanded'], row['generated']) == (135939, 158516),
        'exact original window dimensions',
    )
    AH, CH, DH = affine('OOE' * 16 + CORE)
    require(
        AH * row['smallest'] == DH * (2 * k + 1) - CH and row['smallest'] > n,
        'window minimum is the overpriced fixed core',
    )
    b = n.bit_length() - 1
    h = n - 2**b
    x, y, odds = n, h, 0
    for _ in range(b):
        require((x & 1) == (y & 1), 'actual top-bit common prefix')
        odds += x & 1
        x, y = step(x), step(y)
        require(x >= n, 'hard original throughout the common prefix')
    certificate = head_orbit(h)
    require(
        b == 1067 and odds == 677 and x - y == 3**odds,
        'full original finite provenance',
    )
    require(
        len(certificate) - 1 == 6599 and certificate[-1] == 2,
        'actual finite head certificate',
    )

    family = terminal_family(r=53)
    e0 = int(family['e'])
    AN, BN, DN = (int(family[k]) for k in ('n_coeff', 'n_const', 'n_denom'))
    modulus = 3**678
    residue = pow(2, e0, modulus)
    X = residue + modulus * ((-residue * pow(modulus, -1, 2**1000)) % 2**1000)
    require(
        (AN * X + BN) % DN == 0 and (AN * X + BN) // DN > 0,
        'finite synthesis surrogate price is integral and positive',
    )
    price = (AN * X + BN) // DN
    targets = [
        ('minus_six', 1, -6, 1, 290908),
        ('minus_three', 1, -6, 2, 142059),
        ('minus_four', 3, -16, 4, 217936),
        ('minus_two', 3, -16, 8, 106500),
        ('mersenne_entry', 3, -16, 16, 52404),
    ]
    surrogate_rows = []
    for name, A, C, D, expected in targets:
        require((A * X + C) % D == 0, 'integral surrogate target')
        result = incoming((A * X + C) // D, price, 64, 1000000)
        require(
            result['found'] is None
            and result['exhausted']
            and result['expanded'] == expected
            and result['smallest'] == price,
            'exhausted surrogate window, no cheaper ancestor',
        )
        surrogate_rows.append(
            dict(
                target=name, expanded=result['expanded'], generated=result['generated']
            )
        )
    return dict(
        original=str(n),
        top_bit=b,
        head=str(h),
        head_clock=len(certificate) - 1,
        original_window=dict(
            expanded=row['expanded'],
            generated=row['generated'],
            factor=1024,
            minimum_word=row['word'],
            minimum_price_ratio=row['price_ratio'],
        ),
        surrogate_scope='finite CRT synthesis fixture, not the pure-power family',
        surrogate_windows=surrogate_rows,
    )

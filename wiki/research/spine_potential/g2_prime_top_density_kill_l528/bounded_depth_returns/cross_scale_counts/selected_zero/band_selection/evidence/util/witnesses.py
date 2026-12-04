"""Replay retained ordinary histories, independently of their discovery search."""

from .counts import edge_count
from .cylinders import (
    backward_state,
    direct_future,
    direct_past,
    forward_state,
    require,
    targets,
    valuation,
)


def certificates(data, full):
    require(data['labels'] == [12, 18, 27, 40, 60, 91, 136], 'canonical witness labels')
    require(data['parent_ell'] == 6 and data['surviving_ell'] == 9, 'refinement scope')
    rows = data['witnesses']
    require([row['b'] for row in rows] == [60, 91, 136], 'three distinct native bands')
    for row in rows:
        b, a, p = row['b'], row['a'], row['p']
        future, past = targets(b)
        require(
            2**b <= a < 2 ** (b + 1) and 2**b <= p < 2 ** (b + 1), 'literal intervals'
        )
        require(a != p and (a - p) % (16 * 3**9) == 0, 'nonzero selected translation')
        require(
            row['translation'] == (a - p) // 4
            and row['quotient_at_ell9'] == (a - p) // (16 * 3**9),
            'retained literal translation and block quotient',
        )
        fw, pw = row['future'], row['past']
        length, odds, deposit = forward_state(fw['word'])
        require(
            (length, odds, deposit) == (fw['L'], fw['O'], fw['E']),
            'retained forward state',
        )
        require(
            sum(d + 1 for d in fw['word'][:-1]) < future <= length,
            'first future crossing',
        )
        z = a
        for d in fw['word']:
            require(valuation(z) == d, 'literal forward depth')
            z = (3**d * z + 2**d) // 2 ** (d + 1)
        require(
            z == fw['endpoint'] and valuation(z) == fw['terminal_depth'] in (2, 3),
            'complete terminal guard',
        )
        require(2**length * z == 3**odds * a + deposit, 'full forward affine equation')
        bits, cost, carry = backward_state(pw['word'])
        require(
            (bits, cost, carry) == (pw['J'], pw['O'], pw['C']),
            'retained backward state',
        )
        require(
            sum(pw['word'][:-1]) < past <= cost and valuation(p) in (2, 3),
            'first past crossing and current depth',
        )
        z = p
        for d in pw['word']:
            require((2 * z - 1) % 3**d == 0, 'past integrality')
            z = 2**d * ((2 * z - 1) // 3**d)
            require(z >= 4 and valuation(z) == d, 'positive literal past depth')
        require(
            z == pw['source'] and 3**cost * z == 2**bits * p - carry,
            'full backward affine equation',
        )
        left = (
            2 ** (length + bits) * fw['endpoint']
            - 3 ** (odds + cost) * z
            - 2**bits * deposit
            - 3**odds * carry
        )
        require(
            left == 16 * 3**9 * 3**odds * 2**bits * row['quotient_at_ell9'],
            'full selected four-history edge equation',
        )
        require(
            direct_future(a, future) and direct_past(p, past),
            'independent full predicates',
        )
    if full:
        require(
            all(edge_count(b, 6) == 0 for b in data['labels'][:4]),
            'no earlier active label',
        )
        require(
            [edge_count(60, e) for e in (6, 8, 9)] == [7296, 901, 321],
            'smallest active band survives both allowed blocks',
        )
    return rows

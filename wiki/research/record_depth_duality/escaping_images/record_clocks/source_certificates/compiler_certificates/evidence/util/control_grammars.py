"""Native interfaces and first compiler tests for the two additional duties."""

from itertools import combinations, product
from math import log2
from util.native import offset


def test(b, k, blocks, scale, anchor):
    p, q = 3**k, 2**b
    R = p - q
    native = {}
    for inds in combinations(range(b), k):
        word = tuple(int(i in inds) for i in range(b))
        pp, B, qq = offset(word)
        if not (pp == p and qq == q):
            raise ArithmeticError('Certificate obligation failed: pp == p and qq == q')
        native[B] = ''.join(map(str, word))
    shifts = sorted(
        (B1 - B0, -B0 // R, B0, B1)
        for B0 in native
        if B0 % R == 0
        for B1 in native
        if B1 > B0
    )
    u, c, B0, B1 = shifts[0]
    if not (
        [offset(tuple(map(int, w)))[1] for w in blocks]
        == [-anchor * R, -anchor * R + scale]
    ):
        raise ArithmeticError(
            'Certificate obligation failed: [offset(tuple(map(int, w)))[1] for w in blocks] == [-anchor * R, -anchor * R + scale]'
        )
    replays = 0
    for bits in product((0, 1), repeat=6):
        C = 0
        for i, ep in enumerate(bits):
            C = p * C + ep * q**i
        mod = q ** len(bits)
        g = (-C * pow(p ** len(bits), -1, mod)) % mod or mod
        original = scale * g + anchor
        image = u * g + c
        if not (original > 0 and image > 0):
            raise ArithmeticError(
                'Certificate obligation failed: original > 0 and image > 0'
            )
        for ep in bits:
            for bit in blocks[ep]:
                if not (original % 2 == int(bit)):
                    raise ArithmeticError(
                        'Certificate obligation failed: original % 2 == int(bit)'
                    )
                original = (3 * original + 1) // 2 if original % 2 else original // 2
            for bit in native[B0 if ep == 0 else B1]:
                if not (image % 2 == int(bit)):
                    raise ArithmeticError(
                        'Certificate obligation failed: image % 2 == int(bit)'
                    )
                image = (3 * image + 1) // 2 if image % 2 else image // 2
            if not ((p * g + ep) % q == 0):
                raise ArithmeticError(
                    'Certificate obligation failed: (p * g + ep) % q == 0'
                )
            g = (p * g + ep) // q
            if not (original == scale * g + anchor and image == u * g + c):
                raise ArithmeticError(
                    'Certificate obligation failed: original == scale * g + anchor and image == u * g + c'
                )
        replays += 1
    return dict(
        blocks=blocks,
        p=p,
        q=q,
        scale=scale,
        anchor=anchor,
        rate=log2(p / q) / b,
        clock_threshold=b / log2(p / q),
        native_output_words=len(native),
        minimal_integer_affine=dict(u=u, c=c, words=[native[B0], native[B1]]),
        source_coset_for_epsilon_one=(-pow(p, -1, q)) % q,
        replayed_sources=replays,
        blocks_per_source=6,
    )


def certify():
    rows = [
        test(3, 2, ('110', '101'), 2, -5),
        test(11, 7, ('11110111000', '11110110100'), 128, -17),
    ]
    return rows

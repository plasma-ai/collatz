"""Finite compound-defect and homogeneous-carry repair tests."""

from itertools import product

from .common import (
    CYCLE5,
    CYCLE17,
    S,
    V,
    affine,
    crt_w,
    follow,
    integer_anchor_images,
    require,
    word_from_residue,
)


def paying_cycle_images(P, r):
    """Price all phases of the three named cycles after their first layer."""
    cycles = {1: [1], **{p: CYCLE5 for p in CYCLE5}, **{p: CYCLE17 for p in CYCLE17}}
    hits = []
    for image in integer_anchor_images(P, list(cycles)):
        g = 7 * r + 1 + image['j']
        p = image['anchor']
        if g < 0:
            continue
        cycle = cycles[p]
        b = 0
        while True:
            if 3 * 2**b * 3**g < 2 ** (11 * r + 3):
                hits.append((image, b, g, p))
                break
            pred = cycle[(cycle.index(p) - 1) % len(cycle)]
            if pred % 2:
                if g == 0:
                    break
                require(3 * pred == 2 * p + 1, 'cycle predecessor odd edge')
                g -= 1
            else:
                require(pred == 2 * p, 'cycle predecessor even edge')
            p = pred
            b += 1
    return hits


def run():
    B = 'EO' + V * 5
    A, D, C = 3**36, 2**57, 70 * 3**35 - 17 * 2**57
    d0 = A - D
    for count in [1, 2, 5]:
        for j in range(57):
            P = B * count + B[:j] + ('O' if B[j] == 'E' else 'E')
            w = crt_w(P, 15)
            n = (2**168 * w - 47) // 3
            z = 3**106 * w - 17
            M = d0 * z + C
            require(
                M > 0 and (M & -M).bit_length() - 1 == 57 * count + j,
                'all declared first-defect valuation guards',
            )
            x = z
            descended = False
            for ch in P:
                x = follow(x, ch)
                descended |= x < n
            require(
                descended == (j == 1), 'only defect one descends in the declared test'
            )
            if j != 1:
                require(
                    not paying_cycle_images(P, 15),
                    'no immediate coefficient-priced known-cycle head at the other defects',
                )
            if j in [0, 2, 6, 10, 20, 56]:
                images = integer_anchor_images(P, range(1, 129))
                require(
                    len(images) == 8, 'eight bounded first-layer anchor images per test'
                )
                for image in images:
                    g = 106 + image['j']
                    if g >= 0:
                        h = 3**g * w - image['anchor']
                        require(
                            not 0 < h < n,
                            'bounded first-layer transient head is unpaid',
                        )
            for bits in product('EO', repeat=4):
                W = P + ''.join(bits)
                k, c, length = affine(W)
                N = 17 * 3**k - c
                require(
                    (-N * pow(2**length, -1, 729)) % 729 != 273,
                    'first local donor guard absent in the declared four-letter suffixes',
                )
                require(
                    (-N * pow(2**length, -1, 3**16)) % 3**16
                    != (3**7 * 10815 - 17) % 3**16,
                    'second local donor guard absent in the declared four-letter suffixes',
                )
        print(
            'all first-defect and bounded transient diagnostics complete for q =',
            count,
            flush=True,
        )

    for r in [1, 5, 15]:
        for count in [0, 1, 2, 5]:
            for suffix in ['', 'EOE']:
                W = 'OOE' + V * r + B * count + suffix
                k, c, length = affine(W)
                for q in range(length + 1):
                    R = (-c * pow(3, -q, 2**length)) % 2**length
                    Q = word_from_residue(R, length)
                    qq, cq, _ = affine(Q)
                    if qq == q and cq == c:
                        require(
                            q == k and Q == W,
                            'homogeneous-carry screen retains only the original word',
                        )
    print('declared homogeneous-carry screen holds')

"""Literal rooted benchmarks and exact coefficient-residue coverage."""

from .prefix import affine, greedy, require, threshold, v2


def run():
    rows = (
        (1292, 604, (2, 3, 2), (0, 2, 0, 0, 2)),
        (14756, 6140, (2, 2, 2, 3), (0, 3, 0, 0, 2)),
        (1109431400, 42705640, (3, 3, 3, 3, 3, 3, 2), (0, 2, 1, 1, 3)),
    )
    for z, root, word, cls in rows:
        rr, ww = greedy(z)
        require((rr, tuple(ww)) == (root, word), 'benchmark greedy history')
        d = word[-1]
        p = 2**d * (2 * z - 1) // 3**d
        actual = (
            sum(word) - threshold(z),
            d,
            threshold(z) - threshold(p),
            z.bit_length() - p.bit_length(),
            v2(z),
        )
        require(actual == cls, 'benchmark boundary class')
        y = (3 ** v2(z) * z + 2 ** v2(z)) // 2 ** (v2(z) + 1)
        require(v2(y) not in (2, 3), 'benchmark future zero')
        J, K, E = affine(word)
        require(2**J * z == 3**K * root + E, 'benchmark forward identity')
    for mod3 in (1, 2):
        residues = [
            h
            for h in range(1056)
            if h % 3 == mod3 and h % 32 in (20, 28) and h % 11 in (2, 6, 7, 8, 10)
        ]
        gaps = [b - a for a, b in zip(residues, residues[1:] + [residues[0] + 1056])]
        require(len(residues) == 10 and max(gaps) == 264, 'coefficient coverage')
    require(4 * (2 * 4 + 1) // 9 == 4, '3x-1 inverse fixed point')
    return dict(literal_benchmarks=len(rows), coefficient_classes=20)

"""Exact counterexamples to overstrong height and boundary-content readings."""

from guards import require
from bursts import bursts_from_z, window_vectors, v, product_direct, product_identity


def main():
    bb = bursts_from_z(2, 3, 1, 4)
    xx, gg, total, dd, aa = window_vectors(bb, 3, 1, [(0, 3)])
    require(
        (xx, gg, dd) == (81, [175], 8), 'corrections: (xx, gg, dd) == (81, [175], 8)'
    )
    require(max(xx, *gg) == 175 > xx, 'corrections: max(xx, *gg) == 175 > xx')
    print('height counterexample: X=81, G=175, H=175, four complete 1-cycle bursts')
    for h in range(7):
        e = 2 * 3**h
        z0 = 2 * (5 * 2**e + 1) // 3
        bb = bursts_from_z(z0, 3, 1, 1)
        require(
            bb[0][1:] == (1, (5 * 2**e + 1) // 3, e),
            'corrections: bb[0][1:] == (1, (5 * 2 ** e + 1) // 3, e)',
        )
        require(
            bb[1][0] == 6 and bb[1][1] == 1,
            'corrections: bb[1][0] == 6 and bb[1][1] == 1',
        )
        deposit = 2 * (2**e - 1)
        require(
            v(3, z0) == 0 and v(3, 6) == 1 and (v(3, deposit) == h + 1),
            'corrections: v(3, z0) == 0 and v(3, 6) == 1 and (v(3, deposit) == h + 1)',
        )
        require(
            product_direct(bb, 3, 1, [(0, 0)])[0]
            == product_identity(bb, 3, 1, [(0, 0)]),
            'corrections: product_direct(bb, 3, 1, [(0, 0)])[0] == product_identity(bb, 3, 1, [(0, 0)])',
        )
        print('equal 3-valuations resonance', h, 'even tail', e, 'deposit v3', h + 1)


if __name__ == '__main__':
    main()

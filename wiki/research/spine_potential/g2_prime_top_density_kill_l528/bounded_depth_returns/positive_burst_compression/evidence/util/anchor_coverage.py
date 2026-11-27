"""Check the exact coverage bridge for pd times inside runs.

The proof is on the complete-burst anchor page. This finite check includes every shallow
pd time through the first arrival at 1 on the specified actual trajectories.
It does not replace that proof or establish DIV/H2 for any divergent orbit.
"""

from guards import require
from bisect import bisect_right
from fractions import Fraction
from bursts import core, v, window_vectors
from anchors import orbit_bursts_to_one


def main():
    total = inside = even = 0
    for a in (6, 16, 46):
        z0 = (28 * 16**a - 8) // 11
        bb = orbit_bursts_to_one(z0 - 1)
        require(bb[-1][0] == 2, 'anchor_coverage: bb[-1][0] == 2')
        depths = []
        starts = []
        for z, k, vv, e in bb:
            starts.append(len(depths))
            depths += list(range(k, 0, -1)) + [0] * e
        cutoff = len(depths)
        depths += [1, 0] * 4
        scores = [3 * d - 2 * t for t, d in enumerate(depths)]
        maximum = -(10**9)
        pd = [False] * len(depths)
        for t in reversed(range(len(depths))):
            maximum = max(maximum, scores[t])
            pd[t] = scores[t] == maximum
        last_odd = None
        checks = 0
        for t in range(cutoff):
            if depths[t]:
                last_odd = t
            if not pd[t] or depths[t] > 3:
                continue
            u = t if depths[t] else last_odd
            require(
                u is not None and pd[u] and (1 <= depths[u] <= 3),
                'anchor_coverage: u is not None and pd[u] and (1 <= depths[u] <= 3)',
            )
            even += u != t
            r = bisect_right(starts, u) - 1
            j = u - starts[r]
            require(0 <= j < bb[r][1], 'anchor_coverage: 0 <= j < bb[r][1]')
            require(
                depths[u] == bb[r][1] - j, 'anchor_coverage: depths[u] == bb[r][1] - j'
            )
            inside += j > 0
            if r == 0:
                continue
            cuts = [(0, r - 1)]
            x, groups, value, d, aa = window_vectors(bb[: r + 1], 3, 1, cuts)
            xx = (x, *groups)
            scale = 3**j
            source = bb[r][0]
            require(
                3**j * source % (1 << j) == 0,
                'anchor_coverage: 3 ** j * source % (1 << j) == 0',
            )
            anchor_z = 3**j * source // (1 << j)
            require(
                v(2, anchor_z) == depths[u],
                'anchor_coverage: v(2, anchor_z) == depths[u]',
            )
            require(
                scale * value == (1 << d) * (anchor_z >> depths[u]),
                'anchor_coverage: scale * value == (1 << d) * (anchor_z >> depths[u])',
            )
            require(
                d == u + depths[u] - bb[0][1],
                'anchor_coverage: d == u + depths[u] - bb[0][1]',
            )
            p = Fraction(core(x, 3) * core(groups[0], 3), 1 << d)
            ps = Fraction(core(scale * x, 3) * core(scale * groups[0], 3), 1 << d)
            require(p == ps, 'anchor_coverage: p == ps')
            require(
                max((scale * q for q in xx)) == scale * max(xx),
                'anchor_coverage: max((scale * q for q in xx)) == scale * max(xx)',
            )
            checks += 1
        total += checks
        print('a', a, 'shallow pd coverage checks', checks, flush=True)
    print(
        'total',
        total,
        'even pd moved back',
        even,
        'mapped odd pd inside runs',
        inside,
        flush=True,
    )


if __name__ == '__main__':
    main()

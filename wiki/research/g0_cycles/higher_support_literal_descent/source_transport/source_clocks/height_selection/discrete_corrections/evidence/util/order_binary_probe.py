"""Test binary repair around source-only balanced order statistics.

This is a membership probe, not the supplier. It records the first base at
which a complete binary constructor can be tested without supplying a target.
"""

import json
from itertools import combinations

from lattice_envelope import actual_word, columns, heights, normalize

from output_paths import OUTPUT_DIR as OUT


def main():
    e = actual_word(347, 3, 5)
    v = actual_word(187, 3, 5)
    H = columns(e)
    target_heights = [heights(e, v[r:] + v[:r]) for r in range(17)]
    seen = set()
    found = None
    for size in range(1, 18):
        for inds in combinations(range(17), size):
            rows = [sorted(H[j][i] for j in inds) for i in range(17)]
            for rank in range(size):
                p = normalize(tuple(row[rank] for row in rows))
                if p in seen:
                    continue
                seen.add(p)
                for r, h in enumerate(target_heights):
                    d = [a - b for a, b in zip(p, h)]
                    if max(d) - min(d) <= 1:
                        found = {
                            'support': inds,
                            'order_statistic_rank_zero_based': rank,
                            'base_height': p,
                            'target_rotation': r,
                            'target_height': h,
                            'spread': max(d) - min(d),
                            'checked_distinct_bases': len(seen),
                        }
                        break
                if found:
                    break
            if found:
                break
        if found:
            break
    ans = {'found': found, 'checked_distinct_bases': len(seen)}
    (OUT / 'order_binary_probe.json').write_text(json.dumps(ans, indent=2) + '\n')
    print(json.dumps(ans, indent=2), flush=True)


if __name__ == '__main__':
    main()

"""Locate a source-generated minimum base for a binary admission repair."""

import json

from check_arithmetic import cycle, need
from lattice_envelope import actual_word, columns, heights, normalize

from output_paths import OUTPUT_DIR as OUT


def main():
    e = actual_word(347, 3, 5)
    v = actual_word(187, 3, 5)
    H = columns(e)
    k = len(e)
    mins = {}
    for mask in range(1, 1 << k):
        p = normalize(
            tuple(min(H[j][i] for j in range(k) if mask >> j & 1) for i in range(k))
        )
        mins.setdefault(p, mask)
    best = None
    witness = None
    for r in range(k):
        vr = v[r:] + v[:r]
        h = heights(e, vr)
        pmin = tuple(
            min(H[j][i] + max(h[t] - H[j][t] for t in range(k)) for j in range(k))
            for i in range(k)
        )
        for p, mask in mins.items():
            diff = [p[i] - h[i] for i in range(k)]
            spread = max(diff) - min(diff)
            if best is None or spread < best:
                best = spread
                # Common shift aligns p above h, with minimum difference 0.
                pp = tuple(p[i] - min(diff) for i in range(k))
                pv = tuple(e[i] + pp[(i + 1) % k] - pp[i] for i in range(k))
                py = cycle(pv, 3, 5)
                witness = {
                    'rotation': r,
                    'target': vr,
                    'height': h,
                    'base_height': pp,
                    'base_subset': [j for j in range(k) if mask >> j & 1],
                    'drop': [pp[i] - h[i] for i in range(k)],
                    'spread': spread,
                    'base_word': pv,
                    'base_max': str(max(py)),
                    'arbitrary_min_projection_gap': max(
                        pmin[i] - h[i] for i in range(k)
                    ),
                }
    need(best is not None, 'minimum bases nonempty')
    print(
        'balanced minimum bases', len(mins), 'best binary-layer width', best, flush=True
    )
    print(json.dumps(witness, indent=2), flush=True)
    (OUT / 'binary_repair_probe.json').write_text(json.dumps(witness, indent=2) + '\n')


if __name__ == '__main__':
    main()

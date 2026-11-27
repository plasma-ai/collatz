"""Repair isolated cheapest pairs by seeding an actual literal triangle.

These input tuples are unconditioned merger-star outputs' input pairs;
the complete alias universe and both norm certificates are rebuilt.
Greedy descent is a finite first test, not exhaustive path optimization.
"""

from literal import output_path

import json
import time
import pivot_paths as p


if __name__ == '__main__':
    cases = [
        (4194303, [(34, 33, 36, 28, 1), (34, 33, 46, 39, 1)], [40, 45, 48]),
        (
            129999294555010143092735,
            [(80, 79, 88, 81, 2), (80, 79, 95, 75, 2)],
            [77, 84, 96],
        ),
    ]
    for n, seeds, cuts in cases:
        start = time.monotonic()
        r = p.run(n, seeds, cuts)
        output_path(f'connected_seed_paths_{n}.json').write_text(
            json.dumps(r, default=str, indent=2) + '\n'
        )
        print(
            json.dumps(
                dict(
                    n=n,
                    seconds=time.monotonic() - start,
                    vertices=r['vertices'],
                    reports=[
                        dict(
                            T=z['T'],
                            initial_R=str(z['transported_R']),
                            R=str(z['final_R']),
                            R_float=float(z['final_R']),
                            transport=str(z['transport_factor']),
                            pair=[v['local'] for v in z['final_pair']],
                            stop=z['stop'],
                            scans=[
                                dict(
                                    **s['counts'],
                                    levels=s['seed_levels'],
                                    best_factor=str(s['best']['certified_factor'])
                                    if s['best']
                                    else None,
                                    best_cuts=s['best']['cuts'] if s['best'] else None,
                                    best_q=s['best']['q'] if s['best'] else None,
                                )
                                for s in z['pivots']
                            ],
                        )
                        for z in r['reports']
                    ],
                )
            ),
            flush=True,
        )

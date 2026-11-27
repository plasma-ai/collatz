"""Test the paid product selector with every post-entry endpoint allowed."""

from literal import output_path

from fractions import Fraction as F
import json
import time
import merger_budget as m


if __name__ == '__main__':
    small = [
        m.run(31, [6, 8, 11, 12], [12], epsilon=F(0), objective='cost', cost_prune=flag)
        for flag in (False, True)
    ]
    m.j.need(
        small[0]['reports'][0]['certified_potential']
        == small[1]['reports'][0]['certified_potential'],
        'exact cost pruning agrees with complete small search',
    )
    print(json.dumps({'small_pruning_check': True}), flush=True)
    for n, Ts in [(4194303, [40, 45, 48]), (129999294555010143092735, [77, 84, 96])]:
        hs, D = m.j.complete_history(n)
        end = next(z['t'] for z in hs if z['x'] < n)
        anchors = list(range(n.bit_length(), end))
        start = time.monotonic()
        r = m.run(
            n, anchors, Ts, epsilon=F(0), objective='cost', require_pd_endpoints=False
        )
        output_path(f'merger_potential_{n}.json').write_text(
            json.dumps(r, default=str, indent=2) + '\n'
        )
        print(
            json.dumps(
                {
                    'n': n,
                    'seconds': time.monotonic() - start,
                    'counts': r['counts'],
                    'pairs': [
                        {
                            'T': z['T'],
                            'certified_R': str(z['certified_potential']),
                            'R_float': float(z['certified_potential']),
                            'pair': [
                                {
                                    'local': v['rows'][2]['local'],
                                    'actual_N': str(
                                        F(v['rows'][2]['price']) / v['rows'][2]['Q']
                                    ),
                                    'certified_N': str(v['cost_bound']),
                                    'Q': str(v['rows'][2]['Q']),
                                    'cuts': v['cuts'],
                                    'offsets': v['offsets'],
                                    'q': v['q'],
                                }
                                for v in z['first_two']
                            ],
                        }
                        for z in r['reports']
                    ],
                }
            ),
            flush=True,
        )

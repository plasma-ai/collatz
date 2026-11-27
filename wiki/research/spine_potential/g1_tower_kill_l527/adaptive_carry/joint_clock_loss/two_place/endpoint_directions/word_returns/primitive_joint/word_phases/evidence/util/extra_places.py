"""Complete low-price test after adjoining fixed primes to S.

The imported cover still applies: its height and full-content bounds use
only that the excluded primes include 2 and 3. No minimum here gives an
asymptotic upper-price construction.
"""
from checks import require, OUT, BASE, ROOT
from pathlib import Path
import json
import sys

UTIL = ROOT / ('wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/'
               'joint_clock_loss/two_place/endpoint_directions/word_returns/'
               'primitive_joint/center_chains/evidence/util')
sys.path.insert(0, str(UTIL))
import chain_checks
import joint_cover

PRIMES = (2, 3, 7, 11, 107)


def outside(n):
    n = abs(n)
    require(n, 'n')
    for p in PRIMES:
        while n % p == 0:
            n //= p
    return n


def main():
    chain_checks.out = outside
    joint_cover.out = outside
    rows = []
    for cuts, threshold in (([0,1,2],17), ([0,1,3],129), ([0,2,3],145)):
        r = joint_cover.cover('content_27', cuts, threshold)
        r['excluded_primes'] = PRIMES
        rows.append(r)
        best = r['best_nondegenerate']
        require(best is not None and best['Wstar'] == str({17: 8, 129: 32, 145: 8}[threshold]), 'complete fixed-place minimum')
        print(json.dumps(dict(cuts=cuts,counts=r['counts'],
                  W=best['Wstar'] if best else None,
                  qs=best['centers'] if best else None,
                  Q=best['Q'] if best else None)),flush=True)
        (OUT / 'extra_places.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__ == '__main__':
    main()

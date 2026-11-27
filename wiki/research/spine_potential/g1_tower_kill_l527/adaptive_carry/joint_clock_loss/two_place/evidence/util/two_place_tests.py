"""Exact finite controls for the two-place and return-window proposals.

These tests make no infinite-realization or tail-domination assertion.
Output is disposable; the mathematical account states the exact scopes.
"""

from checks import require
from paths import OUT, ROOT, SHARED
import json
import math
from fractions import Fraction
from pathlib import Path

HERE = OUT
ASSET = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json'


def log2rat(q):
    return math.log2(q.numerator) - math.log2(q.denominator)


def v2(n):
    return (n & -n).bit_length() - 1


def replay(data):
    m = int(data['source'])
    ms, ns, ss, bs, us, ts, xs = [m], [0], [0], [0], [Fraction(m)], [], []
    for e in data['sequence']:
        d, k, c = int(e['D']), int(e['K']), int(e['C'])
        n, rem = divmod(3**d*m+c, 1 << k)
        require(rem == 0 and math.gcd(m*n*c, 6) == 1, 'two_place_tests: rem == 0 and math.gcd(m*n*c, 6) == 1')
        require(c**1000 <= 1 << (951*k), 'two_place_tests: c**1000 <= 1 << (951*k)')
        ts.append(Fraction((1 << ns[-1])*c, 3**(ss[-1]+d)))
        xs.append(Fraction(c, (1 << k)*n))
        bs.append(3**d*bs[-1]+(1 << ns[-1])*c)
        ns.append(ns[-1]+k)
        ss.append(ss[-1]+d)
        us.append(Fraction((1 << ns[-1])*n, 3**ss[-1]))
        require(us[-1] == us[-2]+ts[-1], 'two_place_tests: us[-1] == us[-2]+ts[-1]')
        require(us[-2] == us[-1]*(1-xs[-1]), 'two_place_tests: us[-2] == us[-1]*(1-xs[-1])')
        require(v2(us[-1].numerator) == ns[-1], 'two_place_tests: v2(us[-1].numerator) == ns[-1]')
        require(us[-1].denominator == 3**ss[-1], 'two_place_tests: us[-1].denominator == 3**ss[-1]')
        ms.append(n)
        m = n
    return ms, ns, ss, bs, us, ts, xs


def control():
    data = json.loads(ASSET.read_text())
    ms, ns, ss, bs, us, ts, xs = replay(data)
    jend = len(ts)
    ratios = []
    for j in range(jend-1):
        tail = us[-1]-us[j]
        ratio = tail/ts[j]
        phi = tail*Fraction(3**ss[j], 1 << ns[j])
        ratios.append((log2rat(ratio), j, ratio, phi))
    top = sorted(ratios, reverse=True)[:8]
    checks = []
    for j in [0, 1, 5, 31, 127, 247]:
        for r in [1, 2, 4, 8]:
            if j+r > jend:
                continue
            k = j+r
            tail = us[k]-us[j]
            # The primitive rational tail is an odd integer divided by 3^S_k,
            # after factoring the exact binary factor 2^N_j.
            require(tail.denominator == 3**ss[k], 'two_place_tests: tail.denominator == 3**ss[k]')
            require(v2(tail.numerator) == ns[j], 'two_place_tests: v2(tail.numerator) == ns[j]')
            local_c = (tail*Fraction(3**ss[k], 1 << ns[j])).numerator
            require(math.gcd(local_c, 6) == 1, 'two_place_tests: math.gcd(local_c, 6) == 1')
            require(3**(ss[k]-ss[j])*ms[j]+local_c == (1 << (ns[k]-ns[j]))*ms[k], 'two_place_tests: 3**(ss[k]-ss[j])*ms[j]+local_c == (1 << (ns[k]-ns[j]))*ms[k]')
            # Product of the real, 2-adic and 3-adic absolute values.
            product = tail*Fraction(3**ss[k], 1 << ns[j])
            require(product == local_c, 'two_place_tests: product == local_c')
            checks.append(dict(j=j, r=r, local_toll_bits=local_c.bit_length(),
                               real_tail_log2=log2rat(tail),
                               reduced_denominator_bits=tail.denominator.bit_length()))
    return dict(
        edges=jend, N=ns[-1], S=ss[-1],
        drift_log2=log2rat(us[-1]/us[0]),
        max_log2_tail_to_first=top[0][0],
        tail_examples=[dict(j=j, log2_ratio=a,
                            ratio_floor=q.numerator//q.denominator,
                            ratio_numerator_bits=q.numerator.bit_length(),
                            ratio_denominator_bits=q.denominator.bit_length(),
                            phi_exceeds_one=(phi>1)) for a,j,q,phi in top[:3]],
        fixed_window_checks=checks,
        note='Finite endpoint tails, not the unknown infinite tails.')


if __name__ == '__main__':
    out = control()
    (HERE/'two_place_results.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ['tail_examples', 'fixed_window_checks']}, indent=2))
    print('Largest finite tail ratios:', [(v['j'], v['log2_ratio'], v['phi_exceeds_one']) for v in out['tail_examples']])
    print('Exact finite product-formula checks:', len(out['fixed_window_checks']))

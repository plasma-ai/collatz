"""Exact forbidden-root stripping and growing-band actual-source controls."""
from math import comb
from pathlib import Path
from fractions import Fraction
import json
import triangular_image as t
from tools import evidence_parser
from flint import fmpz_poly


def strip_identity():
    for kind, seed in (('ramp', None), ('half', None), ('actual', 62)):
        _, gs = t.source(kind, 30, seed)
        for d, s, r in ((4, 0, 1), (6, 0, 2), (6, 2, 3)):
            N = 20
            powers = [t.p.pow_series(gs, j, N) for j in range(d+1)]
            for j in range(r, d+1):
                for i in range(s+j+1):
                    original = [0]*i + powers[j][:max(0, N-i)]
                    original = original[:N] + [0]*max(0, N-len(original))
                    smaller = [0]*i + powers[j-r][:max(0, N-i)]
                    smaller = smaller[:N] + [0]*max(0, N-len(smaller))
                    t.need(t.p.mul(powers[r], smaller, N) == original,
                           'complete row identity under stripping G^r')
                    left = t.image_row([1], [(j, i)], d, s)
                    right = t.image_row([1], [(j-r, i)], d-r, s+r)
                    factor = [(-1)**k*comb(r, k) for k in range(r+1)]
                    t.need(t.p.mul(factor, right, d+1) == left,
                           'full original image strips exactly (1-X)^r')


def cycle_controls():
    # Each displayed rational source is a complete actual cycle source.
    cycles = [([0, 1], [1, -2], 3, 2),
              ([0, 0, 1], [1, 0, -2], 3, -4),
              ([0, 0, 7], [1, 0, -8], 5, 4)]
    for b, a, multiplier, C in cycles:
        q = Fraction(2, multiplier)
        t.need(t.p.eval_poly(b, q) == -C*t.p.eval_poly(a, q),
               'exact source value with correct signed or quinary coordinate')
        t.need(-sum(a)-sum(b) == 0, 'complete universal point F(1)=-1')
        for D in (2, 4, 8, 16):
            # P=(A(z)Y-B(z))(Y+1)^(D-1) has contact at every order.
            polynomial = {}
            for j in range(D):
                for i, coefficient in enumerate(a):
                    polynomial[i, j+1] = polynomial.get((i, j+1), 0)+coefficient*comb(D-1, j)
                for i, coefficient in enumerate(b):
                    polynomial[i, j] = polynomial.get((i, j), 0)-coefficient*comb(D-1, j)
            t.p.point_jets(polynomial, D)
            image = t.p.image(polynomial, D, D, multiplier)
            t.need(any(image) and t.p.eval_poly(image, C) == 0,
                   'unbounded contact and growing degree preserve the actual root')
            t.need(fmpz_poly(image) % fmpz_poly([-C, 1]) == 0,
                   'actual source root is an exact integer polynomial factor')



def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains the complete finite domain.', flush=True)
    t.OUTPUT.mkdir(exist_ok=True)
    strip_identity()
    cycle_controls()
    results = []
    for seed in (1, 7, 8, 62):
        value = t.trial(6, 0, 1, 'actual', seed, extra=6)
        results.append(value)
        print(json.dumps({'seed': seed, 'D': value['D'], 's': value['s'], 'N': value['N'],
                          'rank': value['raw_image']['rank'],
                          'all_outputs_roots': all(o['actual_value']=='0' for o in value['raw_image']['outputs']),
                          'actual_gain': value['raw_image']['best_nonroot_actual_gain']}, sort_keys=True), flush=True)
    (t.OUTPUT / 'triangular_guards.json').write_text(json.dumps({'checks': t.CHECKS, 'cases': results}, indent=2)+'\n')
    print(json.dumps({'checks': t.CHECKS, 'cases': len(results)}), flush=True)
    return t.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())

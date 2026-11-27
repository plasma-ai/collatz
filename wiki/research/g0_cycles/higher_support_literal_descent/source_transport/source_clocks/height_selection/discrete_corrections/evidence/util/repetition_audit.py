"""Exact repetition-conditioned carry counts and the non-Poisson dependency."""

import json
from fractions import Fraction

from sympy import divisors, mobius

from check_arithmetic import carry, canonical, need, primitive, words

from output_paths import OUTPUT_DIR as OUT


def count(k, a, m, d):
    return sum(carry(w, m) % d == 0 for w in words(k, a))


def main():
    out = []
    for k, a, m in (
        (6, 10, 3),
        (6, 14, 5),
        (4, 6, 3),
        (9, 15, 3),
        (8, 12, 3),
        (7, 11, 3),
    ):
        D = 2**a - m**k
        allwords = list(words(k, a))
        for d in divisors(abs(D)):
            if d == 1:
                continue
            actual = sum(primitive(w) and carry(w, m) % d == 0 for w in allwords)
            decomposition = []
            derived = 0
            for j in divisors(__import__('math').gcd(k, a)):
                mu = int(mobius(j))
                if not mu:
                    continue
                delta = 2 ** (a // j) - m ** (k // j)
                E = D // delta
                dg = int(d) // __import__('math').gcd(int(d), abs(E))
                n = count(k // j, a // j, m, dg)
                derived += mu * n
                decomposition.append(
                    {
                        'repeat': int(j),
                        'mu': mu,
                        'repeat_factor': E,
                        'reduced_modulus': dg,
                        'block_words': n,
                    }
                )
            need(
                derived == actual and actual % k == 0, 'exact primitive count identity'
            )
            ncl = sum(primitive(w) for w in allwords) // k
            rec = {
                'm': m,
                'K': k,
                'A': a,
                'D': D,
                'd': int(d),
                'all_words': len(allwords),
                'divisible_words': sum(carry(w, m) % d == 0 for w in allwords),
                'primitive_classes': actual // k,
                'naive_mean': str(Fraction(ncl, int(d))),
                'decomposition': decomposition,
            }
            out.append(rec)
            if (k, a, m, int(d)) == (6, 10, 3, 59):
                print(json.dumps(rec, indent=2), flush=True)
    (OUT / 'repetition_audit.json').write_text(json.dumps(out, indent=2) + '\n')
    print('exact identities checked', len(out), flush=True)


if __name__ == '__main__':
    main()

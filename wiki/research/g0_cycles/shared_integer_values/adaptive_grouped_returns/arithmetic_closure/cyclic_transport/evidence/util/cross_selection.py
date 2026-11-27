"""Recompute the bounded matched sections on both complete compressed words.

The prior source-restriction proof supplies their global physical-domain
guards. This leg reconstructs every certified prime section and its source
residue directly by modular composition, without cached source output.
"""
from fractions import Fraction as F
import json

from borrowed_cuts import need
from core_tests import source_mod
from prime_image import image_section
from shared import OUT


def main():
    M = 6718442632655
    es, opposite_es, matches = [], [], []
    for i, a in enumerate((3, 5, 4, 0)):
        es += [1]*a + ([3, 1, 2, 1] if i % 2 == 0 else [1, 2, 1, 5])
        opposite_es += [1]*a + ([1, 2, 1, 5] if i % 2 == 0 else [3, 1, 2, 1])
        maps = [(F(2), F(1))]*(a+1) + [(F(8), F(1)), (F(4), F(-1)), (F(8), F(-3))]
        matches += maps if i % 2 == 0 else [(1/u, -v/u) for u, v in maps]
    matches.append((F(2), F(1)))
    paths, xs = [(1, 1, 0)], [M]
    for exponent in es:
        p, t, c = paths[-1]
        paths.append((3*p, t*2**exponent, 3*c+t))
        need((3*xs[-1]+1) % 2**exponent == 0, 'ordinary prefix division')
        xs.append((3*xs[-1]+1) >> exponent)
    opposite = [int(u*x+v) for (u, v), x in zip(matches, xs)]
    for i, exponent in enumerate(opposite_es):
        need(3*opposite[i]+1 == 2**exponent*opposite[i+1], 'same opposite prefix')
    primes = [p for p in range(5, 5000, 2)
              if all(p % d for d in range(3, int(p**0.5)+1, 2))]
    answer = {}
    for name, r, s in [('first', 1093595, 19163808), ('second', 2492178, 43672133)]:
        k, E = 28+4*r+7*s, 44+8*r+11*s
        rows = []
        for prime in primes:
            dm, cm = source_mod(prime, r, s, E)
            c_first = (cm+pow(2, E-1, prime)) % prime
            c_second = (2*cm-pow(3, k, prime)) % prime
            for j in range(1, 29):
                p, t, c = paths[j]
                S = t.bit_length()-1
                u, v = matches[j]
                tau = u.numerator.bit_length()-u.denominator.bit_length()
                other_S = S+1-tau
                other_c = 2*c+int(2**other_S*v)-p
                rest = pow(3, k-j, prime)
                cases = [(2, E-1-S, (c_first-rest*c)*pow(t, -1, prime), 2*M+1-xs[j]),
                         (4, E+1-other_S, (c_second-rest*other_c)*pow(2**other_S, -1, prime), M-opposite[j])]
                for edge, count, constant, difference in cases:
                    if (pow(2, count, prime)-rest) % prime or constant % prime or difference % prime == 0:
                        continue
                    contents = [1, 1, 1, 1]
                    contents[edge-1] = prime
                    incoming = (1, es[j-1] % 2, 1, opposite_es[j-1] % 2)
                    section = image_section(matches[j], incoming, tuple(contents), paths[j], M, xs[j])
                    if dm == 0:
                        need(cm != 0 and section['kind'].startswith('empty'), 'denominator prime empties the section')
                        residue = None
                    else:
                        residue = cm*pow(dm, -1, prime) % prime
                        need(section['kind'] == 'line'
                             and section['direction'][0] % prime == 0
                             and section['base'][0] % prime == residue,
                             'actual section is the pulled-back source residue')
                    xj = (p*cm+c*dm)*pow(t, -1, prime) % prime
                    oj = (u.numerator*xj*pow(u.denominator, -1, prime)
                          + v.numerator*dm*pow(v.denominator, -1, prime)) % prime
                    need(((2*cm+dm-xj) if edge == 2 else (cm-oj)) % prime == 0,
                         'native D-forcing clearing survives the section')
                    rows.append(dict(j=j, edge=edge, prime=prime, source_residue=residue, section=section))
        rows.sort(key=lambda x: (x['j'], x['prime'], x['edge']))
        answer[name] = rows
    need([(answer[n][0]['j'], answer[n][0]['edge'], answer[n][0]['prime'])
          for n in ('first', 'second')] == [(21, 2, 229), (13, 4, 13)],
         'first rejecting section at each complete source')
    empty = sum(r['source_residue'] is None for rows in answer.values() for r in rows)
    nonempty = sum(r['source_residue'] is not None for rows in answer.values() for r in rows)
    print('section partition', {n: (sum(r['source_residue'] is None for r in rows),
                                    sum(r['source_residue'] is not None for r in rows))
                                for n, rows in answer.items()}, flush=True)
    need((empty, nonempty) == (6, 16), 'exact bounded section partition')
    p, t, c = paths[-1]
    prefix_pass = []
    for j, exponent in enumerate((1, 1, 1), 29):
        p, t, c = 3*p, t*2**exponent, 3*c+t
        residue = (t-c)*pow(p, -1, 2*t) % (2*t)
        prefix_pass.append(M % (2*t) == residue)
    need(prefix_pass == [True, True, False], 'candidate first deviates at physical row31')
    (OUT/'cross_selection.json').write_text(json.dumps(dict(rows=answer, empty=empty,
                                                          nonempty=nonempty, prefix_pass=prefix_pass), indent=2))


if __name__ == '__main__':
    main()

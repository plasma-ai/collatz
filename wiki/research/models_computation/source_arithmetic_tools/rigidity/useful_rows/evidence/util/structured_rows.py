"""Exact first tests for the bounded-edit and rational-source repairs.

These are finite checks. No changing-source lift is a fixed infinite source.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parents[1] / "output"
from common import realized, require, full_pair


def phase_pair(word, d, k, R, flips):
    bad = {r for r in range(R+1)
           if any(r <= t < r+k for t in flips)}
    seen = {}
    for r in range(R+1):
        if r in bad:
            continue
        if r % d in seen:
            i = seen[r % d]
            require(word[i:i+k] == word[r:r+k], 'equal clean phase windows')
            return i, r, len(bad)
        seen[r % d] = r
    return None


def bounded_edits():
    checked = 0
    for d, k, h in product(range(1, 5), range(1, 5), range(3)):
        R = h*k+d
        L = R+k
        for base in product((0, 1), repeat=d):
            for flips in combinations(range(L), h):
                word = [base[i % d] for i in range(L)]
                for i in flips:
                    word[i] ^= 1
                pair = phase_pair(word, d, k, R, flips)
                require(pair is not None, 'bounded-edit phase-pair lemma')
                require(pair[2] <= h*k, 'edited-window union bound')
                checked += 1
    thresholds = []
    for p, q in [(9, 8), (243, 128), (2187, 2048), (3, 2)]:
        h = 0
        while p**(h+1) < q**(h+2):
            h += 1
        thresholds.append(dict(p=p, q=q, largest_h=h-1,
                               first_failing_h=h))
    return dict(exhaustive_finite_words=checked,
                scope='d,k=1..4; h=0..2; R=hk+d; every base and exact-h edit set',
                d_k_plus_1_thresholds=thresholds)



def one_more_window():
    prior = json.loads((HERE / 'perturbations.json').read_text())
    result = []
    for data in prior:
        if data['name'] != 'last_first_window':
            continue
        k, d = data['k'], data['period']
        word = list(map(int, data['word']))
        ys = [data['original_y0']]
        for e in word:
            n = 243*ys[-1]+115*e
            require(n % 128 == 0, 'same original all endpoints')
            ys.append(n//128)
        pair = phase_pair(word, d, k, 2*k+1, data['flips'])
        require(pair is not None, 'one-extra-start phase pair')
        i, j, bad = pair
        row = [0]*(j+1)
        row[i], row[j] = -1, 1
        cert = full_pair(ys, word, row, 243, 128, (115, 251, 36), k)
        require(cert['N'] == data['original_N'], 'unchanged native original')
        require(ys[j] > ys[i], 'positive useful difference')
        cert.update(pair=[i, j], edits=data['flips'], bad_starts=bad,
                    earlier_R=2*k,
                    earlier_lll_best_mass=data['records'][0]['selected']['mass'])
        result.append(cert)
    return result


def rational_boundary():
    p, q, c = 2187, 2048, 139
    word = list(map(int, '000001010000111000111111001'))
    row = [-1, -1, 0, 0, -1, 0, 1, 0, 0, 1]
    R, k = 9, 18
    y = F(141342017679791077014095527936, 50429095204865091494101063253)
    ys = [y]
    for e in word:
        ys.append((p*ys[-1]+c*e)/q)
    require(y > 1, 'positive rational source above one')
    require(all(t > 0 and t.denominator % 2 for t in ys), 'odd-denominator positive path')
    require(all(sum(row[r]*word[j+r] for r in range(R+1)) == 0
                for j in range(k)), 'rational binary contact')
    require(all(sum(row[r]*ys[j+r] for r in range(R+1)) == 0
                for j in range(k+1)), 'rational zero source values')
    next_digit = F(-sum(row[r]*word[len(word)-R+r] for r in range(R)), row[-1])
    require(next_digit == 3, 'forced next recurrence digit is three')
    final = ys[-1]
    residue = final.numerator*pow(final.denominator, -1, q) % q
    require(residue == q-3, 'exact exit residue')
    require(all(((p*final+c*e)/q).denominator % 2 == 0 for e in [0, 1]),
            'no binary continuation with an odd denominator')
    possible = (p*final+3*c)/q
    require(possible.denominator % 2 == 1, 'nonbinary continuation still odd')
    # The ordinary realization changes the source, and is only a calibration.
    ordinary = realized(p, q, word, (139, 2363, 128))
    cert = full_pair(ordinary, word, row, p, q, (139, 2363, 128), k)
    alpha = sum(F(v)*F(p, q)**r for r, v in enumerate(row))
    require(cert['phi'] == alpha*(ordinary[0]-y), 'changed source destroys exact zero')
    require(not cert['raw_price_less_than_floor'], 'no counterfeit finite contradiction')
    return dict(word=''.join(map(str, word)), row=row, R=R, k=k,
                y0=str(y), rational_original=str((128*y-2363)/139),
                rational_original_positive=(128*y-2363)/139 > 0,
                endpoints=list(map(str, ys)), f_at_rho=str(alpha),
                forced_next_digit=int(next_digit), final_residue_mod_q=residue,
                ordinary_calibration=cert)


def main():
    answer = dict(bounded_edits=bounded_edits(),
                  one_extra_window=one_more_window(),
                  rational_counterexample=rational_boundary())
    (HERE / 'structured_rows.json').write_text(json.dumps(answer, indent=2)+'\n')
    print(json.dumps(dict(edit_checks=answer['bounded_edits'],
                          one_extra_window=[dict(k=x['k'], pair=x['pair'],
                                                 previous_mass=x['earlier_lll_best_mass'])
                                            for x in answer['one_extra_window']],
                          rational_exit=answer['rational_counterexample']['forced_next_digit'],
                          rational_original=answer['rational_counterexample']['rational_original']),
                     indent=2))


if __name__ == '__main__':
    main()

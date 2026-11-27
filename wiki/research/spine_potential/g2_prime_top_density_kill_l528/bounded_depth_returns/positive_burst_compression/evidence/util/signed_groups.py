"""Test the signed P5 repair u=(z+1)/3, with the same source core paid.

P5 gives 8u'=9u+1 at depth two, and 16u'=27u-1 at depth three.
The transformed source is an odd positive integer after the first P5 burst.
All selection and minimization comparisons below are exact.
"""

from guards import OUTPUT, require
from fractions import Fraction
from math import log2
import json
from positive_groups import minima, logfrac, costs, stats
from bursts import core, bursts_from_z


def local_deposits(kk):
    out = {}
    signed = {}
    for s in range(len(kk)):
        ee = ll = 0
        for t in range(s, len(kk)):
            k = kk[t]
            ee = 3**k * ee + (1 if k == 2 else -1) * (1 << ll)
            ll += k + 1
            require(ee and ee % 2 and ee % 3, 'signed_groups: ee and ee % 2 and ee % 3')
            out[s, t] = abs(ee)
            signed[s, t] = ee
    return (out, signed)


def mixed_stats(uu, kk, cuts, signed):
    nn = sum(kk)
    ll = sum((k + 1 for k in kk))
    xx = 3**nn * uu[0]
    groups = []
    numerator = core(uu[0], 3)
    for s, t in cuts:
        ee = signed[s, t]
        groups.append((1 << sum((k + 1 for k in kk[:s]))) * 3 ** sum(kk[t + 1 :]) * ee)
        numerator *= abs(ee)
    require(
        xx + sum(groups) == (1 << ll) * uu[-1],
        'signed_groups: xx + sum(groups) == (1 << ll) * uu[-1]',
    )
    hh = max(xx, *(abs(g) for g in groups))
    pp = Fraction(numerator, 1 << ll)
    return {
        'P': str(pp),
        'log2P': logfrac(pp),
        'log2H': log2(hh),
        'exponent': -logfrac(pp) / log2(hh),
        'cuts': cuts,
        'group_signs': [1 if g > 0 else -1 for g in groups],
        'source_core_bits': log2(core(uu[0], 3)),
    }


def actual_tests():
    rows = []
    for a in (6, 16, 36, 46, 56, 76, 86, 96):
        zz = (28 * 16**a - 8) // 11
        bb = bursts_from_z(zz, 3, 1, a + 1)[1:]
        require(
            all((b[3] == 1 and b[1] in (2, 3) for b in bb[:-1])),
            'signed_groups: all((b[3] == 1 and b[1] in (2, 3) for b in bb[:-1]))',
        )
        require(
            all(((b[0] + 1) % 3 == 0 for b in bb)),
            'signed_groups: all(((b[0] + 1) % 3 == 0 for b in bb))',
        )
        uu = [(b[0] + 1) // 3 for b in bb]
        kk = [b[1] for b in bb[:-1]]
        cc, signed = local_deposits(kk)
        ordinary = costs(bb)
        for m in (2, 3):
            cost, cuts = minima(cc, 0, len(kk), m)[len(kk)]
            row = mixed_stats(uu, kk, cuts, signed)
            oldcost, oldcuts = minima(ordinary, 0, len(kk), m)[len(kk)]
            old, _, _ = stats(bb, 0, len(kk), oldcuts)
            rows.append({'a': a, 'm': m, 'mixed': row, 'positive': old})
            print(
                'mixed Z',
                a,
                m,
                'log2P',
                round(row['log2P'], 3),
                'positive log2P',
                round(old['log2P'], 3),
                'signs',
                row['group_signs'],
                flush=True,
            )
    return rows


def all_word_test(max_length=18):
    best = {}
    counts = {}
    no33_checks = 0

    def walk(ee, ll, nn, word, no33=True):
        nonlocal no33_checks
        r = len(word)
        if r:
            if no33:
                require(
                    2048 * abs(ee) >= 61 * (1 << ll),
                    'signed_groups: 2048 * abs(ee) >= 61 * (1 << ll)',
                )
                no33_checks += 1
            counts[r] = counts.get(r, 0) + 1
            record = (ee, ll, nn, word)
            if r not in best or abs(ee) << best[r][1] < abs(best[r][0]) << ll:
                best[r] = record
        if r == max_length:
            return
        walk(9 * ee + (1 << ll), ll + 3, nn + 2, word + (2,), no33)
        walk(
            27 * ee - (1 << ll),
            ll + 4,
            nn + 3,
            word + (3,),
            no33 and (not word or word[-1] != 3),
        )

    walk(0, 0, 0, ())
    rows = []
    for r, (ee, ll, nn, word) in best.items():
        require(counts[r] == 2**r, 'signed_groups: counts[r] == 2 ** r')
        modulus = 1 << ll + 1
        u0 = ((1 << ll) - ee) * pow(3**nn, -1, modulus) % modulus
        require(u0 > 0 and u0 % 2, 'signed_groups: u0 > 0 and u0 % 2')
        bb = bursts_from_z(3 * u0 - 1, 3, 1, r)
        require(
            [(b[1], b[3]) for b in bb[:-1]] == [(k, 1) for k in word],
            'signed_groups: [(b[1], b[3]) for b in bb[:-1]] == [(k, 1) for k in word]',
        )
        require(
            all(((b[0] + 1) % 3 == 0 for b in bb)),
            'signed_groups: all(((b[0] + 1) % 3 == 0 for b in bb))',
        )
        rho = Fraction(abs(ee), 1 << ll)
        pp = core(u0, 3) * rho
        xx = 3**nn * u0
        hh = max(xx, abs(ee))
        result = {
            'length': r,
            'words_checked': counts[r],
            'word': word,
            'E': str(ee),
            'L': ll,
            'N': nn,
            'rho': str(rho),
            'log2rho': logfrac(rho),
            'u0': str(u0),
            'source_core': str(core(u0, 3)),
            'P': str(pp),
            'log2P': logfrac(pp),
            'log2H': log2(hh),
        }
        rows.append(result)
        print(
            'best mixed real deposit',
            r,
            'log2rho',
            round(result['log2rho'], 3),
            'paid log2P',
            round(result['log2P'], 3),
            flush=True,
        )
    print('no-33 real-deposit lower-bound checks', no33_checks, flush=True)
    return {
        'best_words': rows,
        'no_33_checks': no33_checks,
        'exact_lower_bound': '61/2048',
    }


def bounded_gap_merge_test():
    rows = []
    for length in (16, 32, 64, 128):
        ee = ll = nn = 0
        word = []
        for _ in range(length):
            k = 2 if 3 * ee <= -(1 << ll) else 3
            ee = 3**k * ee + (1 if k == 2 else -1) * (1 << ll)
            ll += k + 1
            nn += k
            word.append(k)
            require(
                -(1 << ll) <= ee and 11 * ee <= 1 << ll,
                'signed_groups: -(1 << ll) <= ee and 11 * ee <= 1 << ll',
            )
        whole = (2, *word)
        merged = 3**nn + 8 * ee
        total_l = ll + 3
        total_n = nn + 2
        modulus = 1 << total_l + 1
        u0 = ((1 << total_l) - merged) * pow(3**total_n, -1, modulus) % modulus
        bb = bursts_from_z(3 * u0 - 1, 3, 1, len(whole))
        require(
            [(b[1], b[3]) for b in bb[:-1]] == [(k, 1) for k in whole],
            'signed_groups: [(b[1], b[3]) for b in bb[:-1]] == [(k, 1) for k in whole]',
        )
        ratio = Fraction(abs(merged), abs(ee))
        require(
            ratio >= Fraction(9, 8) ** length - 8,
            'signed_groups: ratio >= Fraction(9, 8) ** length - 8',
        )
        rows.append(
            {
                'last_group_length': length,
                'first_gap': 3,
                'word': whole,
                'source_u': str(u0),
                'merge_cost_ratio': str(ratio),
                'log2_merge_cost': logfrac(ratio),
            }
        )
        print(
            'fixed-gap signed merge',
            length,
            'log2 cost',
            round(logfrac(ratio), 3),
            flush=True,
        )
    return rows


def main():
    result = {
        'actual': actual_tests(),
        'all_words': all_word_test(),
        'bounded_gap_merge': bounded_gap_merge_test(),
    }
    path = OUTPUT / 'signed_groups.json'
    path.write_text(json.dumps(result, indent=2) + '\n')
    print('saved', path.name, flush=True)


if __name__ == '__main__':
    main()

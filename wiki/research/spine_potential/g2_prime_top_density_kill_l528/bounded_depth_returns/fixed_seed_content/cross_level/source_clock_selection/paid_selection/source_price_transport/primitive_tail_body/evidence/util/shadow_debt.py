"""Adaptive period-ray repairs and a source-priced shadow exclusion lemma.

Retain exactly one original for each finite construction. A word's rational
periodic root is only a row, never substituted for the ordinary source.
"""
from fractions import Fraction as F
from math import gcd, log2
from pathlib import Path
import json

from body_arithmetic import need, orbit
from departure_debt import v2, native_content, source_for, finish, word_affine
from fixed_bank import bank, pay


def root_word(al, be, length):
    """Parity of the 2-adic rational -be/al, al odd."""
    den, num = al, -be
    out = []
    for _ in range(length):
        if num % 2 == 0:
            out.append('E')
            num = 3*num//2
        else:
            out.append('C')
            num = (num+den)//2
    return ''.join(out)


def pull_row(z, t, al, be, aa, ee, Y):
    g = gcd(al, be)
    al, be = al//g, be//g
    need(al > 0 and al*Y+be > 0, 'positive nonconstant nonzero local ray')
    A0, B0 = aa*al, ee*al+2**t*be
    G = gcd(A0, B0)
    A, B = A0//G, B0//G
    V = A*z+B
    Q = F(2**v2(V), A+abs(B))
    return {'local': [al, be], 'price': max(al, abs(be)), 'A': A, 'B': B,
            'Q': str(Q), 'nu': v2(V), 'odd_A': A % 2 == 1,
            'pullback_content': G}


def short_period_repair():
    out = []
    inputs = json.loads((Path(__file__).resolve().parent.parent/'output'/'departure_debt.json').read_text())
    for data in inputs:
        z, t = data['source_z'], data['departure']
        need(data['early_counts'][0]['t'] == t and data['early_counts'][0]['full_pd']
             and data['early_counts'][0]['depth'] == 1, 'adaptive repair occurs at the actual full-pd departure')
        ys, aa, ee, _ = orbit(z, 3, t)
        # At phase 2 of EEEC EEC the two old/new roots are -9 and -306/115.
        rows = [pull_row(z, t, al, be, aa[-1], ee[-1], ys[-1])
                for al, be in ((1, 9), (115, 306))]
        need(all(F(r['Q']) >= F(1, 2) and r['odd_A'] for r in rows), 'adaptive quality at departure')
        need(rows[0]['A']*rows[1]['B'] != rows[1]['A']*rows[0]['B'], 'independence')
        bk = bank(z)
        for r in rows:
            r['paid'] = pay(bk, r['A'], r['B'])
        out.append({'K': data['K'], 'J': data['J'], 't': t, 'z': z,
                    'adaptive_intrinsic_pair_price': 306, 'rows': rows,
                    'K_endpoint': str(bk['K_endpoint'])})
    return out


def hard_shadow(case):
    w, m, L, P = case['witness'], case['m'], case['shadow_length'], case['P']
    K, copies, q = 8*m, 4, 2
    word = 'EEC'*K+w*copies
    z = source_for(word)
    ys, cycle_entry, cycle = finish(z)
    N0, N, departure = 3*K, len(word), 3*K+2
    need(cycle in ([2, 3], [3, 2]), 'actual entire future known cycle')
    need(''.join('E' if y % 2 == 0 else 'C' for y in ys[:N]) == word,
         'whole word from the one positive ordinary source')
    need(min(ys[:N+1]) >= z, 'full observed source floor through prescribed word')
    first_floor_loss = next(t for t, Y in enumerate(ys) if Y < z)
    need(w.startswith('EEE') and w.endswith('C'), 'genuine old-root departure and cyclic run bound')
    need(max(map(len, (w+w).split('C'))) <= 3, 'bounded positive depths in repeated word')
    a, E, two = 1, 0, 1
    for letter in w:
        if letter == 'E':
            a, E = 3*a, 3*E
        else:
            E += two
        two *= 2
        need(a >= two, 'all word prefix density floors')
    need(a > two, 'strict expanding period')
    box = [(al, be) for al in range(1, P+1) for be in range(-P, P+1)
           if gcd(al, be) == 1]
    forbidden = {root_word(al, be, L) for al, be in box if al % 2}
    need(all((w+w)[s:s+L] not in forbidden for s in range(m)),
         'every cyclic position avoids every stated low-height rational')
    rho0 = F(8, 9)**K
    H = 0
    while q*rho0*2**(L+H)*(P+H+5) < 1:
        H += 1
    bound = rho0*2**(L+H-1)*(P+H+4)
    need(q*bound < 1 and H+L <= copies*m, 'uniform quality bound through H')
    need(P*(H+5) < 3**(2*K), 'native content cannot absorb old prefix')
    # Complete source prefixes only as far as the certified interval.
    yp, aa, ee, ks = orbit(z, 3, N0+H)
    suffix_max = -10**10
    pd = [False]*len(ys)
    for t in range(len(ys)-1, -1, -1):
        value = 3*v2(ys[t])-2*t
        suffix_max = max(suffix_max, value)
        pd[t] = value == suffix_max
    rel_a, rel_E, rel_two = 1, 0, 1
    checks, old_ray_cuts, good_pairs, useful_pd = 0, [], 0, []
    maximum_nonold_Q = F(0)
    for s in range(H+1):
        t, Y = N0+s, ys[N0+s]
        count = 0
        for al, be in box:
            S = al*Y+be
            j = v2(S)
            need(j < L, 'actual forward shadow has bounded precision')
            D = rel_two*be+al*(rel_E-4*rel_a)
            native, i = native_content(S, 3, ks[t])
            Q = F(2**(t+j)*native, aa[t]*al+abs(ee[t]*al+2**t*be))
            if D != 0:
                need(abs(D) < 3**(2*K)*rel_a, 'no undeclared native cancellation')
                dnative, di = native_content(D, 3, 2*K+rel_a.bit_length())
                need(native == dnative and i == di, 'native order from the whole old prefix')
                point_bound = rho0*2**(L+s-1)*(P+s+4)
                need(Q <= point_bound <= bound < F(1, q), 'complete original quality exclusion')
                maximum_nonold_Q = max(maximum_nonold_Q, Q)
            elif s >= 2:
                old_ray_cuts.append({'s': s, 'local': [al, be], 'Q': str(Q)})
            if Q >= F(1, q):
                count += 1
            checks += 1
        need(count <= 1, 'at most one useful ray in the complete box')
        if s >= 2 and pd[t] and 1 <= v2(Y) <= 3:
            useful_pd.append(t)
        good_pairs += int(count >= 2)
        if w[s % m] == 'E':
            rel_a, rel_E = 3*rel_a, 3*rel_E
        else:
            rel_E += rel_two
        rel_two *= 2
    # Try the adaptive repair using every actual future-prefix period root up
    # to two complete turns of the new word, retaining full original quality.
    t = departure
    old = pull_row(z, t, 1, 9, aa[t], ee[t], ys[t])
    need(F(old['Q']) >= F(1, q), 'old cheap ray survives at the actual departure')
    ap, ep, tp = 1, 0, 1
    eligible = []
    for length in range(1, 2*m+1):
        Ypast = ys[t+length-1]
        if Ypast % 2 == 0:
            ap, ep = 3*ap, 3*ep
        else:
            ep += tp
        tp *= 2
        Delta = ap-tp
        need(Delta != 0, 'no nonempty equality between powers of two and three')
        sign = 1 if Delta > 0 else -1
        # Also test contracting future-prefix roots after orienting the
        # primitive leading coefficient positively. Neither sign is omitted.
        al, be = sign*Delta, sign*ep
        if al*ys[t]+be <= 0:
            continue
        r = pull_row(z, t, al, be, aa[t], ee[t], ys[t])
        if r['odd_A'] and r['nu'] >= v2(z) and F(r['Q']) >= F(1, q):
            if r['local'] != old['local']:
                r['future_prefix_length'] = length
                eligible.append(r)
    need(eligible, 'larger period row gives an actual adaptive repair')
    best = min(eligible, key=lambda r: r['price'])
    bk = bank(z)
    old['paid'] = pay(bk, old['A'], old['B'])
    best['paid'] = pay(bk, best['A'], best['B'])
    return {'m': m, 'L': L, 'P': P, 'K': K, 'copies': copies, 'q': q,
            'witness_word': w, 'source_z': z, 'source_bits': z.bit_length(),
            'departure': departure, 'no_pair_through': N0+H,
            'certified_wait_without_box_pair': H-2,
            'full_pd_depth_1_to_3_cuts_without_pair': useful_pd,
            'first_floor_loss': first_floor_loss, 'cycle_entry': cycle_entry,
            'prescribed_floor_end': N, 'complete_local_pairs_checked': checks,
            'uniform_nonold_Q_upper': str(bound), 'maximum_nonold_Q': str(maximum_nonold_Q),
            'old_ray_cuts': old_ray_cuts, 'source_H_at_departure': str(F(aa[t]+ee[t], 2**t)),
            'adaptive_prefix_rows_tested': 2*m, 'adaptive_eligible_prefix_rows': len(eligible),
            'contracting_prefix_roots_included': True,
            'eligible_prefix_lengths': [r['future_prefix_length'] for r in eligible],
            'eligible_distinct_local_rays': len({tuple(r['local']) for r in eligible}),
            'cheapest_tested_adaptive_pair_price_bits': best['price'].bit_length(),
            'old_departure_row': old, 'cheapest_tested_adaptive_row': best,
            'K_endpoint': str(bk['K_endpoint'])}


if __name__ == '__main__':
    entropy = json.loads((Path(__file__).resolve().parent.parent/'output'/'arithmetic_shadows.json').read_text())['shadow_entropy']
    print(json.dumps({'short_period_repair': short_period_repair(),
                      'shadow_debt': [hard_shadow(case) for case in entropy]}, indent=2))

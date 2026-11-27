"""Exact first tests of signed-cycle affine banks and extra odd stems.

This is exploratory, not a full source-cover certificate. All retained banks
are actual negative-integer paths into -5; the bounded census is not a claim
about untraced negative sources. No floating point arithmetic is used.
"""
from fractions import Fraction
import json
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parents[1] / 'output'
OUTPUT_DIR.mkdir(exist_ok=True)


def need(b, reason):
    if not b:
        raise RuntimeError(reason)


def signed_path(m, bound=2000):
    x, seen, word = m, set(), ''
    for _ in range(bound):
        if x == 5:
            return word
        if x in seen:
            return None
        seen.add(x)
        odd = x & 1
        word += str(odd)
        x = (3*x-1)//2 if odd else x//2
    return None


def formal(x, word):
    x = Fraction(x)
    for b in word:
        x = (3*x+1)/2 if b == '1' else x/2
    return x


def prefix_reduce(rows):
    accepted = []
    for row in sorted(rows, key=lambda x: (x['h'], x['r'])):
        if any(row['r'] % 3**a['h'] == a['r'] for a in accepted):
            continue
        accepted.append(row)
    return accepted


def run():
    D = 9
    bound = int(1 + 4*Fraction(9, 4)**D)
    banks = []
    for m in range(5, bound+1):
        word = signed_path(m)
        if word is None or word.count('1') % 2:
            continue
        p = word.count('1')
        d = len(word)-3*(p//2)
        if d > D:
            continue
        need(d >= 0, 'negative excess length')
        need(formal(-m, word) == -5, 'false signed bank')
        b = 5*2**d-m
        banks.append({'M': m, 'd': d, 'b': b, 'P': p, 'word': word})
    rows = []
    for bank in banks:
        d, b = bank['d'], bank['b']
        for h in range(1, 19):
            if 3**h <= 2**(d+h):
                continue
            mod = 3**h
            r = (-(b+1)*pow(2**d, -1, mod)) % mod
            rows.append({'h': h, 'r': r, 'bank': bank,
                         'gain': str(Fraction(3**h, 2**(d+h)))})
    prefix = prefix_reduce(rows)
    mass = sum((Fraction(1, 3**r['h']) for r in prefix), Fraction())
    # Unit pruning refines one further ternary digit and keeps exactly the
    # two digits for which the integral all-odd source is nonzero mod three.
    unit_rows = []
    for row in rows:
        h, r, bank = row['h'], row['r'], row['bank']
        for trit in range(3):
            lift = r+trit*3**h
            m = 2**h*(2**bank['d']*lift+bank['b']+1)//3**h-1
            need(2**h*(2**bank['d']*lift+bank['b']+1) % 3**h == 0,
                 'guard')
            if m % 3:
                unit_rows.append({**row, 'h': h+1, 'r': lift,
                                  'stem_h': h})
    unit_prefix = prefix_reduce(unit_rows)
    unit_mass = sum((Fraction(1, 3**r['h']) for r in unit_prefix), Fraction())
    # Verify full joins on actual cylinders, with extra conductor guards.
    joins = []
    for row in prefix:
        h, r, bank = row['h'], row['r'], row['bank']
        j = max(15, bank['P']//2)
        w = '110'*j+'10'*6+'1'
        v = '1'*h+bank['word']+'110'*(j-bank['P']//2)+'10'*6+'1'
        t, o = len(w), w.count('1')
        c = formal(0, w)*2**t
        need(c.denominator == 1, 'word carry')
        n0 = (-int(c)*pow(3**o, -1, 2**t)) % 2**t
        q0 = ((r-n0)*pow(2**t, -1, 3**h)) % 3**h
        n = n0+2**t*q0
        m = Fraction(2**h*(2**bank['d']*n+bank['b']+1), 3**h)-1
        need(m.denominator == 1 and 0 < m < n, 'ordinary smaller source')
        need(formal(m, v) == formal(n, w), 'false join')
        need(Fraction(3**(v.count('1')-o), 2**(len(v)-t)) ==
             Fraction(row['gain']), 'unpaid clock')
        joins.append({'M': bank['M'], 'd': bank['d'], 'h': h,
                      'r': r, 'j': j, 'source_bits': n.bit_length(),
                      'n': str(n), 'm': str(m)})
    report = {'D': D, 'M_bound': bound, 'banks_count': len(banks),
              'negative_b': [b for b in banks if b['b'] < 0],
              'prefix_count': len(prefix), 'mass': str(mass),
              'unit_prefix_count': len(unit_prefix), 'unit_mass': str(unit_mass),
              'banks': banks, 'prefix': prefix, 'unit_prefix': unit_prefix,
              'joins': joins}
    # A genuine source in the all-length capped hard family. The new head
    # spends seven extra odd letters; no claim under the old cap is changed.
    j = 4096
    w = '110'*j+'10'*6+'1'
    v = '1'*7+'0010010'+'110'*(j-1)+'10'*6+'1'
    p, c = 0, 0
    for t, bit in enumerate(w):
        if bit == '1':
            p += 1
            c = 3*c+2**t
    modulus = 2**len(w)
    n0 = -c*pow(3**p, -1, modulus) % modulus
    lift = (2050-n0)*pow(modulus, -1, 3**8) % 3**8
    n = n0+modulus*lift
    m = (2048*n-1547)//2187
    need(2187*m == 2048*n-1547 and 0 < m < n and n % 3 and m % 3,
         'hard-family extra-conductor sources')
    ends = []
    for source, word in ((n, w), (m, v)):
        x = source
        for bit in word:
            need(x % 2 == int(bit), 'hard-family literal parity')
            x = (3*x+1)//2 if bit == '1' else x//2
        ends.append(x)
    need(ends[0] == ends[1], 'hard-family common endpoint')
    need(v.count('1')-w.count('1') == 7 and len(v)-len(w) == 11,
         'hard-family full price')
    report['hard_family'] = {'j': j, 'source_bits': n.bit_length(),
                             'odd_excess': 7, 'length_excess': 11,
                             'gain': '2187/2048', 'ternary_guard': '2050 mod 6561',
                             'source_formula': 'm=(2048*n-1547)/2187'}
    (OUTPUT_DIR / 'banks.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: v for k, v in report.items()
                      if k not in ('banks', 'prefix', 'unit_prefix', 'joins')}, indent=2))
    print('first prefixes', [(r['h'], r['r'], r['bank']['M'], r['bank']['d'])
                             for r in prefix[:30]])


if __name__ == '__main__':
    run()

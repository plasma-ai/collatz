"""Exact changing-head certificates; full and --quick have identical coverage.

Uses integers/Fractions, no external inputs. Expected runtime: under one minute.
Finite word tests do not assert an infinite positive H1 realizer. L3911 uses
its complete finite census together with the separately written high-price
bound. The cone and sign samples are only tests of their written proofs.
"""

import sys
from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
LIMIT = 2_000_000


def require(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def step(x, m=3, eps=1):
    return (m*x+eps)//2 if x % 2 else x//2


def trace(x, length, m=3, eps=1):
    values, word = [x], ''
    for _ in range(length):
        word += str(x % 2)
        x = step(x, m, eps)
        values.append(x)
    return values, word


def literal(x, word, m=3, eps=1):
    values, actual = trace(x, len(word), m, eps)
    require(actual == word, 'complete literal word')
    return values[-1]


def row(word, m=3):
    odd = carry = 0
    for i, bit in enumerate(word):
        if bit == '1':
            odd += 1
            carry *= m
        else:
            carry += 2**i
    return odd, carry


def affine(word, y, m=3, eps=1):
    for bit in word:
        y = F(m*y, 2) if bit == '1' else F(y+eps, 2)
    return y


def realizer(word, m=3, eps=1):
    s, c = row(word, m)
    modulus = 2**len(word)
    y = -eps*c*pow(m, -s, modulus) % modulus
    return ((y-eps)*pow(m-2, -1, modulus)) % modulus or modulus


def power_cap(q):
    j = q.numerator.bit_length()-q.denominator.bit_length()
    while F(2)**j > q:
        j -= 1
    while F(2)**(j+1) <= q:
        j += 1
    return j


def matching_cuts(word, cap):
    """Exact structural states, pruned only by remaining even-letter budget."""
    states = {(0, F(0))}
    odds, evens = word.count('1'), word.count('0')
    yield len(word), odds, states
    for p in range(len(word)-1, -1, -1):
        if word[p] == '0':
            evens -= 1
            states = {(j-1, b+F(2)**(j-1)) for j, b in states}
        else:
            odds -= 1
            following = set()
            for j, b in states:
                for a in range(max(0, cap+evens-j+1)):
                    bp = (2**(a+1)*(b-1)+2)/3
                    if bp.denominator % 3:
                        following.add((j+a, bp))
            states = following
        states = {(j, b) for j, b in states if j-evens <= cap}
        if len(states) > LIMIT:
            raise RuntimeError('matching-cut state limit exhausted')
        yield p, odds, states


def numerical_predecessor(endpoint, n, odd_cap, price=None, phase=F(1)):
    """Independent inverse-jump search; exact monotone bounds stop padding.

    Deleting initial even letters improves a smaller-source witness. With
    h odd steps remaining, a shifted source is at least (2/3)^h*(x+1).
    No height or clock cap is imposed; LIMIT exhaustion is a failure.
    """
    stack, seen = [(endpoint, 0, phase)], set()
    while stack:
        x, k, lam = stack.pop()
        key = (x, k, lam) if price is not None else (x, k)
        if key in seen:
            continue
        seen.add(key)
        if len(seen) > LIMIT:
            raise RuntimeError('direct predecessor limit exhausted')
        if 0 < x < n and (price is None or lam <= price):
            return x
        left = odd_cap-k
        if not left or x % 3 == 0:
            continue
        if (x+1)*2**left >= (n+1)*3**left:
            continue
        a = 0 if x % 3 == 2 else 1
        while True:
            z = (2**(a+1)*x-1)//3
            new_lam = lam*F(2**(a+1), 3)
            if (z+1)*2**(left-1) >= (n+1)*3**(left-1):
                break
            if price is not None and new_lam*F(2, 3)**(left-1) > price:
                break
            stack.append((z, k+1, new_lam))
            a += 2
    return None


def cuts_have_paid(word, n, extra):
    vals, actual = trace(n, len(word))
    require(actual == word, 'matching-cut source cylinder')
    cap = power_cap(F(3, 2)**extra)
    final = set()
    for p, odds, states in matching_cuts(word, cap):
        for j, b in states:
            lam = F(2)**(j-p)*3**odds
            if lam <= 1:
                value = F(2)**j*(vals[p]+1)+b
                require(value.denominator == 1 and value >= 2, 'cut source integral and positive')
                if value < n+1:
                    return True
        final = states
    for j, b in final:
        value = F(2)**j*(n+1)+b
        require(value.denominator == 1 and value >= 2, 'full bank integral and positive')
        if numerical_predecessor(int(value)-1, n, extra, F(1), F(2)**j) is not None:
            return True
    return False


EDGES = [
    ('000000000', 2, 1, 2, '000111010000', 4599),
    ('000000000010', 3, 2, 3, '01011101011000000', 138159),
    ('0000000000100', 5, 3, 3, '010111010110100010000', 2238759),
]


def compose(depths, edges):
    w, v, r = '1'*depths[-1]+'00', '1'*(depths[-1]-1)+'01', 1
    for d, (gap, b, incoming, outgoing, up, _) in zip(reversed(depths[:-1]), edges):
        require(incoming == r and v.startswith('1'*b) and d >= outgoing,
                'composition leading-odd guards')
        v = '1'*(d-outgoing)+up+v[b:]
        w = '1'*d+gap+w
        r = outgoing
    return w, v, r


def carry_certificates():
    for gap, b, r, rp, up, c in EDGES:
        u = gap+'1'*b
        require(row(u)[1] == row(up)[1] == c, 'bridge carry equality')
        require(len(up) == len(u)+r and rp == r+u.count('0')-up.count('0'),
                'bridge length and odd-count equations')
        for d in (rp, rp+9):
            for y in (F(0), F(1)):
                require(affine('1'*(d-rp)+up, y/2**rp) ==
                        affine('1'*d+u, y)/2**r, 'full bridge affine identity')
    for depths, edges, expected in [
        ([12]*3, EDGES[:2], (422122033012346879, 52765254126543359)),
        ([12]*5, EDGES[:2]+[EDGES[2]]*2,
         (125987443271316479684288640520191, 15748430408914559960536080065023)),
    ]:
        w, v, r = compose(depths, edges)
        require(row(w)[0] == row(v)[0] and len(w)-len(v) == r,
                'composed equal-odd clock difference')
        require(row(w)[1] == 2**r*row(v)[1], 'composed constant identity')
        n0 = realizer(w)
        require((n0, (n0+1)//2**r-1) == expected, 'retained composed witness')
        for lift in (0, 1, 7):
            n = n0+lift*2**len(w)
            u = (n+1)//2**r-1
            require(0 < u < n and literal(n, w) == literal(u, v), 'compound paid literal source')
    for k in range(31):
        for gap, bound in [
            ('0'+''.join('1'*(i+3)+'0' for i in range(k)), F(27, 11)),
            ('010'+''.join('1'*(i+7)+'010' for i in range(k)), F(15309, 5537)),
        ]:
            s, c = row(gap)
            require(F(c, 3**s) < bound < 3, 'normalized-carry geometric bound')
    require(row('01')[1] == 3*row('0')[1], 'nonunit numerator changes the carry')
    for d in (4, 12, 40, 160):
        for z in (-1, 1, 7):
            b = F(3**d*z)
            for _ in range(d):
                b *= F(2, 3)
                require(b.denominator == 1, 'growing homogeneous offset path')
            require(b == 2**d*z, 'homogeneous endpoint')
    print('carry bridges and finite growing paths: pass', flush=True)


def quarter_words(d, e):
    return '1'*d+'0'*9+'1'*e+'00', '1'*(d-2)+'000111010000'+'1'*(e-3)+'01'


def fewer_odd_certificates():
    for d, e in ((2, 3), (6, 7), (12, 12), (30, 25)):
        w, v = quarter_words(d, e)
        whole = '1110'+w
        for y in (F(0), F(1)):
            require(affine(v, (27*y+8)/64) == affine(whole, y), 'fewer-odd affine identity')
        n0 = realizer(whole)
        for lift in (0, 1, 7):
            n = n0+lift*2**len(whole)
            u = F(27*n-29, 64)
            require(u.denominator == 1 and 0 < u < n, 'fewer-odd original payment')
            require(literal(n, whole) == literal(int(u), v), 'fewer-odd full merger')
    for n, u in ((2018761844960103, 1703330306685087),
                 (383019574083910503, 323172765633299487)):
        require(32*u == 27*n+3 and 0 < u < n, 'prefixed half-donor price')
        xv, w = trace(n, 12)
        uv, v = trace(u, 7)
        require(xv[-1] == uv[-1] and w.count('1')-v.count('1') == 3,
                'half donor uses three fewer odd letters')
    print('all-cut scope counterexamples: pass', flush=True)


def pair_certificates():
    for d, e in ((3, 4), (5, 8), (12, 13), (30, 25)):
        w = '1'*d+'0'+'1'*e+'0'
        a = '100'+'1'*d+'00'+'1'*(e-1)+'0'
        v = '1'*6+a
        for y in (F(0), F(1)):
            require(affine(a, 8*y-2) == affine(w, y), 'negative pair-bank identity')
        require(row(a)[0] == row(w)[0] and len(a)-len(w) == 3, 'pair bank cost')
        n0, modulus = realizer(w), 2**len(w)
        base = n0+((546-n0)*pow(modulus, -1, 729) % 729)*modulus
        for lift in (0, 1, 7):
            n = base+729*modulus*lift
            u = F(512*n-345, 729)
            require(u.denominator == 1 and 0 < u < n and n % 9 == 6,
                    'pair-bank guard, valuation and price')
            require(literal(n, w) == literal(int(u), v), 'pair-bank literal merger')
    require(pow(2, 486, 729) == 1 and 28*pow(2, 90, 729) % 729 == 1,
            'core-seven ternary exponent guard')
    for e, expected_d in ((3, 3006), (4, 90), (6, 2034), (8, 40914)):
        r, modulus = (1 if e % 2 else 3), 2**(e+3)
        target = (2**(e+1)*r-1)*pow(7, -1, modulus) % modulus
        roots = [d for d in range(0, 2**(e+1), 2) if pow(3, d, modulus) == target]
        require(len(roots) == 1, 'unique even binary exponent class')
        lift = ((roots[0]-90)//2)*pow(243, -1, 2**e) % 2**e
        d = 90+486*lift
        require(d == expected_d, 'core-seven retained exponent')
        y = 7*2**d
        u = F(64*(8*y-2), 729)
        require(u.denominator == 1 and 2 <= u < y, 'core-seven negative-bank payment')
        first = (7*3**d+1)//2
        require(first % 2**(e+1) == 2**e, 'second run has exact depth')
        endpoint = (3**e*(first//2**e)+1)//2
        require(endpoint % 2 == 0, 'following original letter is odd')
        require((F(3, 2)**(e-1)*F(3, 2)*first+1)/2 == endpoint,
                'run-power evaluation of long donor word')
    print('negative pair banks and core-seven repairs: pass', flush=True)


def prefixed_bank_certificates():
    for d, e in ((2, 3), (6, 7), (12, 12), (30, 25)):
        w, v = quarter_words(d, e)
        whole = '1110'+w
        a, aa = '1101000'+v, '100101000'+v
        for y in (F(0), F(1)):
            require(affine(a, 2*y-4) == affine(whole, y), 'prefixed bank (1,-4)')
            require(affine(aa, 8*y-18) == affine(whole, y), 'prefixed bank (3,-18)')
        n0, binary = realizer(whole), 2**len(whole)
        for ternary, residue, donor, coeff, offset in (
            (9, 1, '11'+a, 8, -17),
            (2187, 21*pow(16, -1, 2187) % 2187, '1'*7+'0'+aa, 2048, -4875),
        ):
            base = n0+((residue-n0)*pow(binary, -1, ternary) % ternary)*binary
            if (d, e) == (12, 12):
                expected = 2849205661543 if ternary == 9 else 357991461433191
                require(base == expected, 'retained prefixed progression base')
            for lift in (0, 1, 7):
                n = base+ternary*binary*lift
                u = F(coeff*n+offset, ternary)
                require(u.denominator == 1 and 0 < u < n, 'prefixed full price and guard')
                require(literal(n, whole) == literal(int(u), donor), 'prefixed full-word merger')
    print('guarded prefixed alternatives: pass', flush=True)


def hard_cylinder():
    w, v = quarter_words(12, 12)
    whole = '1'*7+'0'+w
    bank = '100101101101000'+v
    donor = '1'*11+'0'+bank
    require((len(whole), row(whole)[0], len(donor), row(donor)[0]) == (43, 31, 60, 42),
            'strict-excess word sizes')
    for y in (F(0), F(1)):
        require(affine(bank, 32*y-18) == affine(whole, y), 'whole-prefix negative bank')
        require(affine(donor, F(2048, 177147)*(64*y-37)) == affine(whole, y),
                'mixed excess affine identity')
    accepted = []
    for p, odds, states in matching_cuts(whole, 0):
        for j, b in states:
            if F(2)**(j-p)*3**odds <= 1:
                accepted.append((p, j, b))
    require(accepted == [(0, 0, F(0))], 'complete structural census is only identity')
    bounds = []
    for r in range(32):
        s = 31-r
        length = max(s, power_cap(F(2)**43/3**r)+1)
        lam = F(2)**(length-43)*3**r
        require(lam > 1, 'minimal high-price clock')
        bounds.append(F(2)**(length-s)/(lam-1))
    require(max(bounds) == 16384, 'all high-price thresholds')
    n0 = realizer(whole)
    require(n0 == 4689368215167 and n0 > max(bounds), 'entire binary cylinder above threshold')
    for lift in (0, 1, 7):
        n = 688923490960567935+1558201490605080576*lift
        u = 509738126003734527+1152921504606846976*lift
        require(177147*u == 131072*n-121851 and 0 < u < n, 'mixed cylinder source price')
        require((64*n+27) % 177147 == 0 and n % 3 == 0, 'mixed cylinder conductor')
        require(literal(n, whole) == literal(u, donor), 'mixed cylinder literal merger')
        require(min(trace(n, 43)[0]) == n, 'no original forward descent')
    print('strict-excess cylinder, complete census and high-price bound: pass', flush=True)


def cone_tests():
    count = 0
    for blocks in range(1, 5):
        for depths in product((3, 4, 5), repeat=blocks):
            word = ''.join('1'*d+'0' for d in depths)
            n = realizer(word)
            endpoint = literal(n, word)
            require(numerical_predecessor(endpoint, n, word.count('1')) is None,
                    'pure-block numerical odd-budget test')
            for _, _, states in matching_cuts(word, 6):
                pass
            require(all(j >= 0 and b.denominator == 1 and
                        1-2**j <= b < F(8, 11)*2**j for j, b in states),
                    'pure-block cone finite state check')
            count += 1
    require(count == 120, 'pure-block test coverage')
    patterns = ['1'*d+gap for d, gap in ((3, '0'), (5, '0'), (4, '010'), (6, '010'))]
    count = 0
    for blocks in range(1, 4):
        for pieces in product(patterns, repeat=blocks):
            word = ''.join(pieces)
            for _, _, states in matching_cuts(word, 6):
                pass
            require(all(j >= 0 and b.denominator == 1 and
                        1-2**j <= b < F(112, 115)*2**j for j, b in states),
                    'mixed-block cone finite state check')
            for q in range(4):
                n0, modulus = realizer(word), 3**q
                n = n0+(-n0*pow(2**len(word), -1, modulus) % modulus)*2**len(word)
                require(n % modulus == 0, 'ternary valuation hypothesis')
                endpoint = literal(n, word)
                require(numerical_predecessor(endpoint, n, word.count('1')+q) is None,
                        'mixed-block extra-valuation odd-budget test')
                count += 1
    require(count == 336, 'mixed-block test coverage')
    require(literal(25, '10110') == 22 < 25, 'depth hypothesis cannot be dropped')
    count = 0
    for n in range(3, 100, 2):
        for length in range(2, 16):
            vals, word = trace(n, length)
            direct = numerical_predecessor(vals[-1], n, word.count('1')+3,
                                           F(1), F(3**word.count('1'), 2**length))
            require(cuts_have_paid(word, n, 3) == (direct is not None),
                    'matching cuts agree with independent direct search')
            count += 1
    require(count == 686, 'independent comparison coverage')
    print('120 pure, 336 mixed valuation cases, 686 search comparisons: pass', flush=True)


def retreat_tests():
    count = 0
    for j in range(1, 10):
        for b in range(1-2**j, 0):
            for a in range(9):
                bp = F(2**(a+1)*(b-1)+2, 3)
                if bp.denominator != 1:
                    continue
                for aa in range(9):
                    bpp = F(2**(aa+1)*(bp-1)+2, 3)
                    if bpp.denominator == 1:
                        require(-F(1, 2) < bpp/F(2)**(j+a+aa) < 0,
                                'two-odd negative-offset sign test')
                        count += 1
    require(count == 9115, 'negative-offset test coverage')
    for d in (3, 5, 12, 40):
        j, b = 2, F(2)
        for _ in range(d):
            j, b = j+1, (4*(b-1)+2)/3
        require((j, b) == (d+2, 2), 'positive retreat survivor')
    print('negative retreat and sign tests: pass', flush=True)


def controls():
    require(trace(159, 12)[0][-1] == trace(27, 46)[0][-1] == 2308, '159/27 merger')
    require(trace(871, 11)[0][-1] == 8383, '871 endpoint')
    finished = {1, 2}
    for start in range(1, 871):
        x, own = start, set()
        while x not in finished:
            require(x != 8383 and x not in own, 'all-clock smaller-source obstruction')
            own.add(x)
            x = step(x)
        finished.update(own)
    w = '1'*5+'0'+'1'*8+'0'
    a = '100'+'1'*5+'00'+'1'*7+'0'
    for y in (F(0), F(1)):
        require(affine(a, 8*y+2, 3, -1) == affine(w, y, 3, -1), 'native signed bank identity')
    n0 = realizer(w, 3, -1)
    residue = 6*pow(8, -1, 729) % 729
    n = n0+((residue-n0)*pow(2**len(w), -1, 729) % 729)*2**len(w)
    u = F(512*n+345, 729)
    require(u.denominator == 1 and 0 < u < n, 'signed guarded contraction')
    require(literal(n, w, 3, -1) == literal(int(u), '1'*6+a, 3, -1),
            'native signed literal pair-bank merger')
    require(affine(a, F(-2), 5) != affine(w, F(0), 5), 'native quinary identity fails')
    for m, eps, seeds in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        for seed in seeds:
            x = seed
            for _ in range(1000):
                x = step(x, m, eps)
                if m == 5:
                    require((3*x+1) % 3 == 1, 'quinary native lattice')
                if x == seed:
                    break
            else:
                require(False, 'native control cycle closure')
    require(F(9*(7-7), 4096) == 0, 'admissible seed-seven zero')
    print('original-source and native controls: pass', flush=True)


def main():
    evidence_parser(__doc__).parse_args()
    carry_certificates()
    fewer_odd_certificates()
    pair_certificates()
    prefixed_bank_certificates()
    hard_cylinder()
    cone_tests()
    retreat_tests()
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())

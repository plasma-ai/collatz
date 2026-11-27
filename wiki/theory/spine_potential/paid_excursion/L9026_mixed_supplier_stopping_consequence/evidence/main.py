"""Exact finite evidence for the mixed-supplier stopping consequence.

Run with python -O from the repository root.  Full and --quick have
identical coverage.  All supplied ancestry counts are finite, exact,
and deduplicated.  No full census at a large endpoint is performed.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser

PAID = Path(__file__).resolve().parents[5] / 'research/spine_potential/paid_excursion'
sys.path.insert(0, str(PAID / 'paid_ancestry/evidence/util'))
import repetition_audit as payments


def live_words(bound):
    stack = [(1, 1, 0, 0)]
    while stack:
        p, q, b, h = stack.pop()
        for bit in (0, 1):
            count = h+bit
            if count > bound:
                continue
            pp, qq, bb = (3*p, 2*q, 3*b+q) if bit else (p, 2*q, b)
            if pp > qq:
                row = pp, qq, bb, count
                yield row
                stack.append(row)


def polynomial(k):
    return F(1)+F(k*(k+1)*(2*k+1), 18)+F(k*(k+1), 2)


def cube_root(n):
    lo, hi = 0, 1 << ((n.bit_length()+2)//3)
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return lo


def required_block_controls():
    specifications = [
        (('110', '101'), 9, 8, 2, 5, (5, 7), (3, 1)),
        (('11110111000', '11110110100'), 2187, 2048, 128, 17,
         (2363, 2491), (2031, 1647)),
    ]
    exact = True
    for blocks, p, q, scale, shift, carries, residues in specifications:
        for bit in (0, 1):
            pp, qq, bb = payments.affine(blocks[bit])
            exact &= (pp, qq, bb) == (p, q, carries[bit])
            exact &= -bb*pow(pp, -1, qq) % qq == residues[bit]
            exact &= bb == (p-q)*shift+scale*bit
        # The extra block pays the terminal's next-block admission.
        for length in range(2, 8):
            for code in product((0, 1), repeat=length):
                bits = ''.join(blocks[bit] for bit in code)
                pp, qq, bb = payments.affine(bits)
                original = -bb*pow(pp, -1, qq) % qq or qq
                x = original
                exact &= (original+shift) % scale == 0
                for bit in code[:-1]:
                    v = (x+shift)//scale
                    for parity in blocks[bit]:
                        exact &= x & 1 == int(parity)
                        x = (3*x+1)//2 if x & 1 else x//2
                    exact &= (x+shift) % scale == 0
                    vv = (x+shift)//scale
                    exact &= v > 0 and vv > v and q*vv == p*v+bit
                    exact &= vv == (p*v+q-1)//q
        # Converse admission from the exact restricted ceiling residue.
        for bit in (0, 1):
            residue = -bit*pow(p, -1, q) % q
            for lift in (1, 2):
                v = residue+q*lift
                vv = (p*v+bit)//q
                x = scale*v-shift
                for parity in blocks[bit]:
                    exact &= x & 1 == int(parity)
                    x = (3*x+1)//2 if x & 1 else x//2
                exact &= x == scale*vv-shift and x > 0
        # Native negative cycle: the zero-carry normalized point is zero.
        x = -shift
        for parity in blocks[0]:
            exact &= x & 1 == int(parity)
            x = (3*x+1)//2 if x & 1 else x//2
        exact &= x == -shift
    exact &= (2+5) % 2 != 0 and (2170+17) % 128 != 0
    return exact


def finite_z_bridge():
    exact = True
    for p, q in ((9, 8), (2187, 2048)):
        length = 8
        codes = [[0]*length]
        for position in range(length):
            code = [0]*length
            code[position] = 1
            codes.append(code)
        for code in codes:
            pp = qq = 1
            carry = 0
            for bit in code:
                carry = p*carry+qq*bit
                pp *= p
                qq *= q
            v = -carry*pow(pp, -1, qq) % qq or qq
            fractions = [F(0)]*(length+1)
            for j in range(length-1, -1, -1):
                fractions[j] = (q*fractions[j+1]+code[j])/p
            theta = v+fractions[0]
            for j, bit in enumerate(code):
                value = theta*F(p, q)**j
                next_value = value*F(p, q)
                g = value.numerator//value.denominator
                gg = next_value.numerator//next_value.denominator
                f, ff = value-g, next_value-gg
                e = q*gg-p*g
                exact &= g > 0 and 0 <= f < F(1, q) and 0 <= ff < F(1, q)
                exact &= e == p*f-q*ff == bit and -1 < e < F(p, q) < 2
    return exact


def full_parity_repeat_payment(word):
    """All bit offsets and periods, with the actual complete suffix."""
    qs, carries, odds = [1], [0], [0]
    for bit in word:
        carries.append(3*carries[-1]+qs[-1] if bit == '1' else carries[-1])
        qs.append(2*qs[-1])
        odds.append(odds[-1]+int(bit))
    length = len(word)
    best = F(1)
    count = 0
    for i in range(length):
        for j in range(i+1, length):
            period = j-i
            match = 0
            while j+match < length and word[i+match] == word[j+match]:
                match += 1
            if match < period:
                continue
            p, q = 3**(odds[j]-odds[i]), 2**period
            carry = (carries[j]-p*carries[i])//qs[i]
            if p <= q:
                raise RuntimeError('A retained paired-code repeat is not expanding')
            for copies in range(2, match//period+2):
                end = i+copies*period
                lower = max(1, (p**copies-carry+p-q-1)//(p-q))
                sp, sq = 3**(odds[-1]-odds[end]), 2**(length-end)
                sb = (carries[-1]-sp*carries[end])//qs[end]
                best = max(best, F(sp*lower+sb, sq)+1)
                count += 1
    return best, count


def small_blocks():
    specs = [('1', 3), ('110', 3), ('1101', 2), ('1110', 2),
             ('1101110', 2), ('1110110', 2), ('111111', 2)]
    words = list(live_words(8))
    rows = []
    complete_average = True
    stopping = {}
    for word, precision in specs:
        p, q, b = payments.affine(word)
        odd = word.count('1')
        first = b*pow(q, -1, p) % p
        selected = {first+p*j for j in range(3**precision)}
        limit = max(selected)+1
        total_words = len(selected)
        conditional = F(1)
        for pp, qq, bb, h in words:
            if h > odd+precision:
                continue
            residue = bb*pow(qq, -1, pp) % pp
            mass = F(int((first-residue) % min(p, pp) == 0),
                     3**max(0, h-odd))
            count = sum((z-residue) % pp == 0 for z in selected)
            complete_average &= count == len(selected)*mass
            total_words += count
            conditional += mass
        complete_average &= F(total_words, len(selected)) == conditional
        shallow = deep = maximum_h = 0
        for original in range(1, limit):
            x, pp, qq, h = original, 1, 1, 0
            hits = {}
            for time in range(1, 10001):
                bit = x & 1
                pp *= 3 if bit else 1
                qq *= 2
                h += bit
                if pp < qq:
                    stopping[original] = time
                    break
                x = (3*x+1)//2 if bit else x//2
                if x in selected:
                    hits[x] = min(hits.get(x, h), h)
                    maximum_h = max(maximum_h, h)
            else:
                raise RuntimeError('An exact finite control exceeded its declared limit')
            shallow += sum(hh <= odd+precision for hh in hits.values())
            deep += sum(hh > odd+precision for hh in hits.values())
        rows.append((F(shallow+len(selected), len(selected)),
                     F(deep, len(selected)), maximum_h))
    expected = [(F(73, 27), F(0), 4), (F(8, 3), F(11, 27), 13),
                (F(4), F(8, 9), 11), (F(32, 9), F(2, 3), 13),
                (F(5), F(8, 9), 14), (F(46, 9), F(19, 9), 23),
                (F(68, 9), F(14, 9), 29)]
    interval_tails = True
    a = F(483, 500)
    for bound in (27, 81, 243, 729, 2187, 6561):
        for time in range(bound.bit_length()):
            live = sum(stopping[n] > time for n in range(1, bound))
            interval_tails &= F(live, bound) <= (1+F(2**time, bound))*a**time
            interval_tails &= F(live, bound) <= 2*a**time
    return complete_average, rows == expected, interval_tails


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker()
    complete, distinct, interval_tails = small_blocks()
    check.check('seven complete blocks have exact conditional shallow word averages', complete)
    check.check('actual positive ancestors are deduplicated and retain their deep contributions', distinct)
    check.check('six ordinary intervals obey the tail bound through their binary precision',
                interval_tails and 2*483**21 < 500**21)

    asset = json.loads((PAID / 'evidence/assets/repetition_avoider.json').read_text())
    original = int(asset['moving_source'])
    stress = True
    all_intervals = True
    tail_floor = True
    for length, constant in [(256, 100), (512, 10**13)]:
        row = payments.certify(original, length)
        word = ''.join(row['words'])
        odd = word.count('1')
        price = F(8, 5)**row['N']
        repeat, interval_count = full_parity_repeat_payment(word)
        all_intervals &= repeat == F(row['best']['bound'])
        all_intervals &= interval_count == (646 if length == 256 else 1277)
        overlap = F(row['overlap']['bound'])
        mean_bound = polynomial(32*odd)+F(483, 17)
        stress &= price > constant*max(repeat, overlap)
        stress &= price >= 2*constant*mean_bound
        p, q, b = payments.affine(word)
        endpoint = b*pow(q, -1, p) % p
        source = (q*endpoint-b)//p
        stress &= 0 < source < endpoint < p
        scale = price/(16*constant)
        cutoff = cube_root(scale.numerator//scale.denominator)
        tail_floor &= cutoff >= 1 and cutoff**3 <= scale < (cutoff+1)**3
        tail_floor &= polynomial(cutoff) <= (cutoff+1)**3 <= price/(2*constant)
        tail_floor &= 8*cutoff**3 >= scale
    check.check('both supplier hypotheses retain the same original and full payments', stress)
    check.check('all parity offsets and period lengths preserve the stress repeat maxima', all_intervals)
    check.check('pointwise cubic cutoff forces the claimed conditional exceptional population', tail_floor)
    check.check('eighth-moment growth and live-word exponential constants have strict signs',
                8**22 > 3**9*5**22 and 108289**2 > 3*62500**2
                and F(500, 483) > 1)

    xs, cs, _, _ = payments.path(11, 4)
    check.check('first selected endpoint cannot replace the unchanged original',
                xs == [11, 17, 26, 13, 20]
                and all(c > 1 for c in cs[1:])
                and min(cs[2:])/cs[1] == F(3, 4)
                and xs[1] % 3 == xs[4] % 3 == 2)

    controls = json.loads((PAID / 'evidence/assets/inputs.json').read_text())['finite_optima']
    envelope = F(16, 15)**7 > F(3, 2)
    for row in controls:
        m, length = row['m'], row['peak_u']
        xs, cs, _, _ = payments.path(m, length)
        counts = [sum(cs[i] < min(cs[i+1:j+1]) for i in range(j))
                  for j in range(length+1)]
        constant = max([F(1)]+[F(8, 5)**n/F(x+1) for n, x in zip(counts, xs)])
        gamma = [F(x)/coefficient for x, coefficient in zip(xs, cs)]
        envelope &= all(coefficient <= (constant*(g+1))**7
                        for coefficient, g in zip(cs, gamma))
        odd_count = sum(x & 1 for x in xs[:-1])
        envelope &= max(xs) <= constant**7*gamma[-1]*(gamma[-1]+1)**7
        envelope &= odd_count <= F(3, 8)*constant**7*((gamma[-1]+1)**8-F(m+1)**8)
    check.check('conditional height and length envelopes keep every prefix and all eleven originals',
                envelope and len(controls) == 11)
    check.check('native minus loses positive carry monotonicity and native five loses the counting gain',
                F(1)/F(3, 2) < 1 and F(5)/(F(5, 2)*2) == 1)
    check.check('both additional block languages retain original normalization and next-block costs',
                required_block_controls())
    check.check('finite generalized Z-number conditions give exactly the restricted carries',
                finite_z_bridge())
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())

"""Exact original-source prefix/repetition tests and repetition limitations.

This is a finite replay of the linked arithmetic proofs, not a
universal excursion upper estimate. No source is replaced by its residue
when pricing an actual orbit. Moving realizers are explicitly labeled.
"""

from fractions import Fraction as F
from pathlib import Path
import json


from . import survivor_checks

HERE = Path(__file__).resolve().parents[1]
CASES = [(27, 22), (27, 55), (27, 100), (31, 22), (31, 55),
         (31, 100), (63728127, 100), (63728127, 375),
         (63728127, 800), (2**22-1, 21), (2**55-1, 54)]
A, B = (1, 1, 0, 1), (1, 1, 1, 0)


def need(ok, label):
    if not ok:
        raise AssertionError(label)


def affine(word, multiplier=3, constant=1):
    p, b, q = 1, 0, 1
    for e in word:
        if e:
            p, b = multiplier*p, multiplier*b + constant*q
        q *= 2
    return p, b, q


def valuation(n):
    need(n != 0, 'valuation requires nonzero integer')
    n = abs(n)
    return (n & -n).bit_length()-1


def realize(word, multiplier=3, constant=1):
    p, b, q = affine(word, multiplier, constant)
    m = (-b*pow(p, -1, q)) % q
    m = m or q
    x, pp, qq = m, 1, 1
    for e in word:
        need((x & 1) == e, 'the moving positive source realizes every letter')
        x = (multiplier*x+constant)//2 if e else x//2
        pp *= multiplier if e else 1
        qq *= 2
        need(pp >= qq, 'all prefixes are coefficient live')
    need(q*x == p*m+b, 'full original affine endpoint')
    return m, x


def prefix_repeat(m, prefix, period, repeats, multiplier=3, constant=1):
    p, b, q = affine(prefix, multiplier, constant)
    v, c, t = affine(period, multiplier, constant)
    d = v-t
    need(d > 0, 'repeated period is expanding')
    numerator = d*(p*m+b)+q*c
    length = len(prefix)+repeats*len(period)
    need(numerator > 0, 'positive original and positive additive term')
    need(numerator % (1 << length) == 0,
         'prefix and every repeated letter paid at original source')
    pn, bn, qn = affine(prefix+period, multiplier, constant)
    need(pn == p*v and bn == v*b+q*c, 'composition convention')
    need(numerator == pn*m+bn-t*(p*m+b), 'exact omitted terminal is positive')
    need(numerator < pn*m+bn, 'source upper envelope includes full prefix carry')
    need((1 << length) < pn*m+bn, 'strict source-paid repetition bound')
    if multiplier == 3 and constant == 1:
        need(3*bn <= len(prefix+period)*pn, 'live prefix carry is at most N/3')
    return dict(prefix=len(prefix), period=len(period), repeats=repeats,
                N=len(prefix+period), L=length, odd=sum(prefix+period),
                v2_numerator=valuation(numerator),
                original_lower_bound=str(F((1 << length)-bn, pn)))


def live_trace(m, H):
    x, p, q, word = m, 1, 1, []
    for _ in range(H):
        e = x & 1
        p *= 3 if e else 1
        q *= 2
        if p < q:
            break
        word.append(e)
        x = (3*x+1)//2 if e else x//2
    return tuple(word)


def aligned_repeats(word):
    """Every aligned prefix/period with at least two complete copies."""
    blocks = [word[4*j:4*j+4] for j in range(len(word)//4)]
    n = len(blocks)
    lcp = [[0]*(n+1) for _ in range(n+1)]
    for i in range(n-1, -1, -1):
        for j in range(n-1, i, -1):
            if blocks[i] == blocks[j]:
                lcp[i][j] = 1+lcp[i+1][j+1]
    for a in range(n):
        for p in range(1, (n-a)//2+1):
            r = 1+lcp[a][a+p]//p
            if r >= 2:
                yield 4*a, 4*p, r


def all_repeats(word):
    """All bit offsets and period lengths, using constant auxiliary space."""
    n = len(word)
    for p in range(1, n//2+1):
        equal_run = 0
        for a in range(n-p-1, -1, -1):
            equal_run = equal_run+1 if word[a] == word[a+p] else 0
            if equal_run >= p:
                yield a, p, 1+equal_run//p


def finite_rows():
    rows = []
    for m, H in CASES:
        word = live_trace(m, H)
        checks = []
        for a, p, r in aligned_repeats(word):
            period = word[a:a+p]
            if 3**sum(period) > 2**p:
                checks.append(prefix_repeat(m, word[:a], period, r))
        best = max(checks, key=lambda z: F(z['original_lower_bound']), default=None)
        rows.append(dict(m=str(m), H=H, live_length=len(word),
                         expanding_repetitions_checked=len(checks),
                         largest_source_lower_bound=best))
    return rows


def uncharged_record():
    word = live_trace(27, 55)
    repetitions = []
    for a, p, r in aligned_repeats(word):
        if 3**sum(word[a:a+p]) > 2**p:
            repetitions.append((a,p,r,a+r*p))
    need(repetitions == [(12,4,2,20)],
         'the only aligned expanding repeated record of this fixed original')
    first, last = 20, 44
    p0, _, q0 = affine(word[:first])
    p1, _, q1 = affine(word[:last])
    need((sum(word[:first]),sum(word[:last])) == (15,32), 'exact odd counts')
    rise = F(p1*q0*(first+1), q1*p0*(last+1))
    need(rise > 1, 'a new paid record rises after the last repeated record ends')
    return dict(m=27, first=first, last=last, odd_first=15, odd_last=32,
                all_expanding_aligned_repetitions=repetitions,
                coefficient_ratio=str(F(p1*q0,q1*p0)),
                clock_paid_ratio=str(rise),
                inference_refuted='every positive record rise is covered by an aligned expanding repetition')


def tm_rows():
    rows = []
    for multiplier in (3, 5):
        # Each binary symbol is one literal four-step record.
        record_p, ba, record_q = affine(A, multiplier)
        _, bb, _ = affine(B, multiplier)
        carry_bound = F(max(ba, bb), record_p-record_q)
        for k in range(9):
            L = 1 << k
            bits = tuple(j.bit_count() & 1 for j in range(3*L))
            need(bits[L:2*L] == bits[2*L:3*L], 'substitution prefix U V V')
            word = tuple(e for bit in bits for e in (B if bit else A))
            m, x = realize(word, multiplier)
            result = prefix_repeat(m, word[:4*L], word[4*L:8*L], 2, multiplier)
            need(F(affine(word[:8*L], multiplier)[1], record_p**(2*L))
                 < carry_bound, 'full prefix carry is uniformly bounded')
            toll = F(16**3, record_p**2)**L
            need(m+carry_bound > toll, 'same original paid exponential lower bound')
            rows.append(dict(multiplier=multiplier, k=k, record_length=L,
                             horizon=len(word), moving_source=str(m),
                             source_bits=m.bit_length(),
                             coefficient=str(F(record_p,16)**(3*L)),
                             source_toll_base=str(F(16**3,record_p**2)),
                             carry_bound=str(carry_bound),
                             strict_bound_checked=True, repetition=result))
    return rows


def controls():
    # Zero numerators at a negative native-three cycle and its native
    # positive 3x-1 reflection. Positivity cannot be dropped from the proof.
    cycle = (1, 1, 0)
    p, b, q = affine(cycle, 3, 1)
    need((p-q)*(-5)+b == 0, 'negative native-three periodic centre')
    p, b, q = affine(cycle, 3, -1)
    need((p-q)*5+b == 0, 'positive native-minus reflected centre')
    need(F(4096,729) > 1 and F(4096,15625) < 1,
         'three and five repetition thresholds differ')
    return dict(negative_three_numerator=0, positive_minus_numerator=0,
                three_toll_base='4096/729', five_toll_base='4096/15625')


def avoid_strong_repetitions():
    """Finite test of the combinatorial limitation, not a fixed-source orbit.

    N=a+p counts bits. We avoid a+r*p >= (7/6)*N at all offsets,
    including nonmultiples of four. This is a condition
    weaker than one that could make the original-source toll grow.
The infinite existence argument uses the explicit union bound in L8998.
This retained finite witness is reconstructed and then
checked exhaustively, without any assumption of independence in its orbit.
"""
    witness = json.loads((HERE/'assets/repetition_avoider.json').read_text())
    cutoff, length = 768, 1024
    choices = tuple(map(int, witness['choices']))
    need(len(choices) == length and set(choices) <= {0,1}, 'complete retained binary choices')
    word = tuple(e for bit in choices for e in (B if bit else A))
    odd = [0]
    for e in word:
        odd.append(odd[-1]+e)
    forbidden, checked, smallest_multiplier = [], 0, None
    for a, p, r in all_repeats(word):
        pv, qv = 3**(odd[a+p]-odd[a]), 2**p
        need(8*pv >= 9*qv,
             'every repeated period expands and its exact denominator factor is at most nine')
        smallest_multiplier = min(F(pv,qv), smallest_multiplier or F(pv,qv))
        checked += 1
        if a+p >= cutoff and 6*(r-1)*p >= a+p:
            forbidden.append((a,p,r))
    need(not forbidden, 'all bit offsets and period lengths avoid the forbidden events')
    m, endpoint = realize(word)
    need(str(m) == witness['moving_source'], 'retained least positive finite source')
    h0 = ((cutoff+5)//6)//4
    upper = F(768*(2*h0*h0+8*h0+12), 2**h0)
    need(upper == F(1737,4194304) and upper < F(1,4),
         'exact summable union bound over all infinite strong-repeat events')
    need(16**6 > 27**5, 'six-fifths repetitions pay an increasing source toll')
    need(2**14 < 3**9, 'avoiding seven-sixths also avoids every growing repetition toll')
    return dict(cutoff_bits=cutoff, records=length, horizon=len(word),
                choices=''.join(map(str,choices)), moving_source=str(m),
                source_bits=m.bit_length(), endpoint_bits=endpoint.bit_length(),
                odd=sum(word), strong_repetitions=0,
                all_repeated_periods_checked=checked,
                smallest_period_multiplier=str(smallest_multiplier),
                infinite_union_bound=str(upper),
                native_source_for_infinite_word='not asserted to be ordinary positive')


def run():
    # Replay selected masses and repeated cores with their existing exact
    # original-source checks, rather than silently enlarging the selections.
    retained = survivor_checks.finite_controls()
    return dict(original_finite_repetitions=finite_rows(),
                uncovered_fixed_source_record=uncharged_record(),
                thue_morse=tm_rows(), controls=controls(),
                combinatorial_limitation=avoid_strong_repetitions(),
                retained_finite_controls=retained)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))

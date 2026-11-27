"""Exact tests for inverse-centre transport and label renewal.

All calculations use ordinary integers and exact rational numbers. No bounded
search is used as a termination or all-input ranking certificate.
"""

from fractions import Fraction
from pathlib import Path
import json

from .checks import affine, path, require, step, v2
from .transport import U, carry


HERE = Path(__file__).resolve().parent


def compressed_transport(x, word, multiplier=3, offset=1):
    """Transport a preimage-of-zero label through a complete native word."""
    word = tuple(word)
    a, d, c = affine(word, multiplier, offset)
    actual = path(x, word, multiplier, offset)
    k, p = sum(word), c
    budget = v2(a*x+c)
    odd_part = (a*x+c) >> budget
    require(budget == len(word)+v2(actual[-1]), 'initial exact budget')
    rows = []
    for j, bit in enumerate(word):
        q = multiplier**k
        require(q*actual[j]+p == (1 << budget)*odd_part,
                'one source and one odd part throughout')
        require(budget > 0 and p % 2 == bit, 'integral label step')
        if offset == 1:
            require(p >= 0, 'nonnegative preimage carry')
        rows.append(dict(n=actual[j], k=k, p=p, budget=budget))
        if bit:
            require(k > 0, 'odd denominator factor available')
            p = (p-offset*multiplier**(k-1))//2
            k -= 1
        else:
            p //= 2
        budget -= 1
    require(k == p == 0 and budget == v2(actual[-1]), 'terminal label')
    require(actual[-1] == (1 << budget)*odd_part, 'terminal same integer')
    rows.append(dict(n=actual[-1], k=k, p=p, budget=budget))
    return dict(source=x, target=actual[-1], word=''.join(map(str, word)),
                multiplier=multiplier, offset=offset, odd_part=odd_part,
                path=actual, labels=rows)


def repeated_renewal(r, s):
    """A maximal U,E phase of lengths 1,1 renews to lengths r,s."""
    require(r >= 1 and s >= 1, 'positive phase lengths')
    # C follows U^r and then exactly s halvings; the additional congruence
    # makes A=(128*C-65)/81 the preceding U,E source.
    precision = 6*r+s+1
    modulus = 1 << precision
    Cr = carry(r)
    residue = ((1 << (6*r+s))-Cr)*pow(81**r, -1, modulus) % modulus
    ternary_residue = 65*pow(128, -1, 81) % 81
    t = (ternary_residue-residue)*pow(modulus, -1, 81) % 81
    C = residue+modulus*t
    if 128*C <= 65:
        C += 81*modulus
    require(C > 0 and C % 2 == 1, 'positive odd renewal source')
    require((128*C-65) % 81 == 0, 'preceding block divisibility')
    A = (128*C-65)//81
    require(A > 0 and A % 2 == 1, 'positive ordinary initial source')
    word = U+(0,)+U*r+(0,)*s
    result = compressed_transport(4*A, word)
    require(result['path'][6] == 8*C and result['path'][7] == 4*C,
            'two literal boundary values')
    require(v2(17*A+65) == 6 and v2(A) == 0, 'old U budget')
    require(v2(2*C) == 1, 'old maximal halving phase')
    require(v2(17*C+65) == 6*r, 'new maximal U budget')
    after_new_u = result['path'][7+6*r]//4
    require(v2(after_new_u) == s, 'new maximal halving phase')
    require(result['target'] % 8 == 4 and result['target'] > 1,
            'renewed countdown still has an unabsorbed terminal source')
    # This reset is also numerically paid. Do not misreport it as an
    # obstruction to a source-sensitive or lexicographic construction.
    require(C < A and 81*A+65 == 128*C, 'strict numerical reset payment')
    result.update(r=r, s=s, A=A, C=C,
                  old_phase_lengths=[1,1], new_phase_lengths=[r,s])
    return result


def interval_budget(n, k):
    """Maximum valuation in [3^k*n,3^k*(n+1)], with a witness."""
    q = 3**k
    low, high = q*n, q*(n+1)
    b = ((low-1)^high).bit_length()-1
    multiple = ((low+(1 << b)-1) >> b) << b
    require(low <= multiple <= high and v2(multiple) == b,
            'maximum interval valuation witness')
    require(high//(1 << (b+1)) == (low-1)//(1 << (b+1)),
            'no larger interval valuation')
    return dict(n=n, k=k, q=q, b=b, p=multiple-q*n,
                odd_part=multiple >> b)


def primitive_interval_budget(n,k):
    row = interval_budget(n,k)
    if k == 0:
        return row
    q = 3**k
    for b in range(row['b'],-1,-1):
        low = (q*n+(1 << b)-1) >> b
        high = q*(n+1) >> b
        odd_unit = low+min((1-low) % 6,(5-low) % 6)
        if odd_unit <= high:
            p = (odd_unit << b)-q*n
            require(0 <= p <= q and p % 3 != 0,
                    'primitive denominator witness')
            return dict(n=n,k=k,q=q,p=p,b=b,odd_part=odd_unit)
    raise AssertionError('primitive interval has no candidate')


def height_charge_tests():
    # These finite witnesses, together with the all-k estimates in the height-charge proof,
    # exclude every linear charge alpha. No float locates alpha or a cutoff.
    low = interval_budget(11, 6)
    require(low['q'] == 729 and low['p'] == 173 and low['b'] == 13,
            '7->11 low-charge witness')
    short = [interval_budget(30, k) for k in range(12)]
    require(all(3*x['b']-5*x['k'] <= 3 for x in short),
            '30 short-index bound at charge 5/3')
    require(31*3**12 < 2**24 and 3**3 < 2**5,
            'strict all-index tail bound')
    require(path(7, (1,)) == [7,11] and path(30, (0,)) == [30,15],
            'the two native counterexample edges')
    unit_short = [interval_budget(62,k) for k in range(12)]
    require(all(3*x['b']-5*x['k'] <= 7 for x in unit_short) and
            63*3**12 < 2**25, 'unit-domain all-index tail bound')
    require(path(62,(0,)) == [62,31] and all(n % 3 for n in (7,11,62,31)),
            'both linear-charge obstructions can stay in the unit domain')
    primitive_lower = [primitive_interval_budget(2,k) for k in range(129)]
    require(all(row['b'] >= (row['q'].bit_length()-1)-2
                for row in primitive_lower), 'canonical denominator lower bound')
    require(low['p'] % 3 != 0, 'low-charge witness is already primitive')
    # Unit integer charges h(k)=ceil(alpha*k) are examples for the stronger
    # arbitrary-charge argument. Compute finite maxima with a proved tail.
    examples = []
    for alpha in (Fraction(5,3), Fraction(7,4), Fraction(2)):
        def charge(k):
            return (alpha.numerator*k+alpha.denominator-1)//alpha.denominator
        def maximum(n):
            best = None
            k = 0
            # alpha >=5/3, so 3^k/2^ceil(alpha*k) is at most
            # 2*(27/32)^(floor(k/3)); exact comparisons below certify the tail.
            while True:
                row = interval_budget(n, k)
                score = row['b']-charge(k)
                if best is None or score > best['score']:
                    best = dict(score=score, **row)
                k += 1
                # For all later j, (n+1)^3*27^j / 32^j decreases. If its
                # value is below 2^(3*best), b_j-(5/3)j < best thereafter.
                if (n+1)**3*27**k < 2**(3*best['score'])*32**k:
                    return dict(best=best, checked_indices=k)
        c = maximum(2)['best']['score']
        s = max(2,c+1)
        r = 1 << s
        n = (1 << r)-1
        native = path(n, (1,)*r+(0,)*(s+2))
        result = maximum(n)
        require(v2(3**r-1) == s+2, 'exact Mersenne halving tail')
        require(result['best']['score'] <= r+c, 'arbitrary-charge source bound')
        require(len(native)-1 > r+c, 'clock exceeds the available unit rank')
        scores = [maximum(x)['best']['score'] for x in native]
        failures = [i for i in range(len(native)-1) if scores[i] <= scores[i+1]]
        require(failures, 'explicit failed edge in the known native path')
        unit_native = native[1:]
        require(all(x % 3 for x in unit_native), 'whole suffix stays in the unit domain')
        require(maximum(unit_native[0])['best']['score'] <= r+1+c and
                len(unit_native)-1 > r+1+c, 'unit-only clock obstruction')
        require(any(i >= 1 for i in failures), 'failed edge in the unit suffix')
        examples.append(dict(alpha=str(alpha), rank_at_two=c, r=r, s=s,
                             path=native, ranks=scores, failures=failures))
    return dict(low_charge_witness=low, high_charge_short_indices=short,
                unit_high_charge_short_indices=unit_short,
                primitive_interval_lower_bound_checks=primitive_lower,
                integer_charge_examples=examples)


def verify():
    families = [repeated_renewal(r,s) for r in (1,2,3,8,16,64)
                                      for s in (1,2,7,32)]
    controls = [compressed_transport(5, (1,1,0), 3,-1),
                compressed_transport(13, (1,1,1,0,0,0,0),5,1)]
    require(all(x['source'] == x['target'] and x['labels'][-1]['budget'] == 0
                for x in controls), 'literal control label-renewal cycles')
    x = 171
    native_word = []
    for _ in range(27):
        native_word.append(x % 2)
        x = step(x)
    require(x == 175, 'contracting up-return endpoint')
    general = [compressed_transport(171,native_word),
               compressed_transport(60,(0,0,1,1,1,1)),
               compressed_transport(743,(1,1,1,0))]
    literal_controls = []
    for multiplier,offset,A,expected_a,expected_c in (
            (3,1,15,81,65),(3,-1,113,81,-65),(5,1,5,625,203)):
        a,d,c = affine(U,multiplier,offset)
        require((a,d,c) == (expected_a,64,4*expected_c),
                'rebuilt literal U control affine map')
        native = path(4*A,U+(0,),multiplier,offset)
        require(native[-1] % 4 == 0, 'control same-low-context endpoint')
        literal_controls.append(dict(multiplier=multiplier,offset=offset,
                                     A=A,B=native[-1]//4,path=native,
                                     a=a,d=d,c_top=expected_c))
    require(literal_controls[0]['B'] < literal_controls[0]['A'] and
            literal_controls[2]['B'] > literal_controls[2]['A'],
            'ternary numerical payment is absent in the quinary block')
    report = dict(renewal_families=families, general_transport=general,
                  control_cycles=controls,literal_U_controls=literal_controls,
                  height_charges=height_charge_tests(),
                  standing='Exact author tests; no all-source termination result')
    return report

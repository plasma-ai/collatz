"""Finite interfaces, controls, and replay of the periodic-height witness."""
from array import array
from fractions import Fraction as F
import json

from .checks import require
from .windows import H, analyse, cycle_from_word, step
from .periods import anchored_sieve, center, root_floor, sieve


def constants():
    require(50**16 < 33**16 * 2**10, 'eleven-bit horizon extension')
    require(1 + H(59, 16) - H(39, 16) == 11, 'ten-bit budget bound is false')
    require((10 * (16*256 + 27))**77 < 2**(5*256), 'unit carry at k=256')
    require(F(16, 16*256+27) < F(5, 77)*F(2, 3), 'decreasing unit bound')
    require(3**200 < 2**317, 'rational upper bound for log2(3)')
    require(F(72, 25)*F(65, 19)*F(87, 608) == F(10179, 7220),
            'coarse information coefficient')
    require(F(72, 25)*F(198, 19)*F(87, 608) == F(77517, 18050),
            'coarse information constant')
    a, rho, h, e = F(317, 200), F(19, 10), F(99, 10), F(1, 10)
    d = 2*rho-a
    q = 2*(28*rho-30*a)/(rho*a)
    z = 2*(a+d/16)/(rho*a)-1
    r = 2*h/rho+4*e/a
    require((q, z, r) == (F(22600, 6023), F(3483, 24092), F(64286, 6023)),
            'refined linear coefficients')
    require(15*d/16 > a, 'valid lower substitution for A')
    gamma, eta = F(72, 25)*q*z, F(72, 25)*r*z
    require((gamma, eta) == (F(56675376, 36276529), F(4030346484, 906913225)),
            'refined information constants')
    require(gamma > F(39, 25) and eta < F(89, 20), 'simpler strict cost bound')
    return dict(unit_threshold=256, refined_coefficient=str(gamma),
                refined_constant=str(eta), budget_extension=11)


def finite_core(quick=False):
    ranks = [(n**10 << analyse(n, 16)['lambda0'], n) for n in range(1, 33, 2)]
    rank, arg = max(ranks)
    require((rank, arg) == (27**10 << 168, 27), 'maximum core rank')
    require(3080829**10 <= rank < 3080830**10, 'exact integer rank cutoff')
    cutoff = 2048 if quick else 3080830
    totals = array('I', [0])*((cutoff+1)//2)
    candidates = 0
    maximum = (0, 1)
    largest_state = 1
    for n in range(3, cutoff, 2):
        x, A, length = n, 0, 0
        while x >= n:
            x, a = step(x)
            A += a
            length += 1
            largest_state = max(largest_state, x)
            require(length < 100000, 'finite core descent cap not exhausted')
        A += totals[x//2]
        require(A < 2**32, 'valuation array does not overflow')
        totals[n//2] = A
        maximum = max(maximum, (A, n))
        if n % 4 == 3 and A > H(n, 16):
            candidates += 1
            row = analyse(n, 16)
            require(row['X_scaled'] == 0 and row['first_rank_drop'] == 1,
                    'full horizons of shortcut exceptions')
    if not quick:
        require(candidates == 11 and maximum == (353, 3064033), 'full finite coverage')
        require(largest_state == 207572633873, 'finite computation maximum state')
    return dict(odd_nonterminal_starts=(cutoff-1)//2, cutoff=cutoff,
                full_horizon_exceptions=candidates, maximum_total_valuation=maximum,
                maximum_transient_state=largest_state, reduced=quick)


def named_starts():
    starts = [41, 27, 7, 11, 16408062403, 10383226991, 36211143151,
              29298405119, 1136939359903, 35140604398799008052524135,
              52832768957887423]
    starts += [((1 << (6*k+2))-13)//9 for k in (1, 2, 3, 5, 8, 16)]
    starts += [5*(1 << n)-1 for n in (21, 53, 117, 245, 757)]
    starts += [10*(1 << d)-1 for d in (1, 5, 10, 25, 60, 120)]
    return starts


def word_of(row, closure=False, cap=None):
    length = max(row['windows']) + int(closure)
    if cap is not None:
        length = min(length, cap)
    return [row['As'][i+1]-row['As'][i] for i in range(length)]


def integer_tests(quick=False):
    small = list(range(3, 128 if quick else 2048, 2))
    named = named_starts()
    forms = 0
    for i, n in enumerate(small + named):
        row = analyse(n, 16, detail=True)
        require(row['first_rank_drop'] is not None and row['Q'], 'finite P16 and Q16 test')
        t = row['first_rank_drop']-1
        ell = root_floor(F(n), 5, 77)
        require(all(F(x) >= ell for x in row['ns'][:t+1]), 'floor before first rank drop')
        require(F(int(row['carries'][t]), 3**t*n) <= F(3*ell+1, 3*ell)**t-1,
                'absolute unit product bound')
        word = word_of(row, cap=512 if i >= len(small) else None)
        result = anchored_sieve(word, n.bit_length()-1)
        require(result['exclusion_count'] == 0, 'actual integer is never height-excluded')
        if i < len(small):
            forms += result['tested_forms']
    if not quick:
        require(forms == 5297903, 'full small integer form coverage')
    controls = []
    for mult, add, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        states, word, x = [], [], start
        while x not in states:
            states.append(x)
            x, a = step(x, mult, add)
            word.append(a)
        require(x == start, 'specified control is periodic')
        b, d, _ = center(word, mult, add)
        require(d == 1 and b == start, 'integer periodic-center exception')
        rows = [analyse(n, 16, mult, add) for n in states]
        require(any(r['first_rank_drop'] is None for r in rows), 'control fails strict rank supplier')
        row = analyse(start, 16, mult, add, detail=True)
        result = anchored_sieve(word_of(row), start.bit_length()-1, mult, add)
        require(result['exclusion_count'] == 0, 'full control word is not excluded')
        controls.append(dict(mult=mult, add=add, cycle=states,
                             zero_center=start, rank_failure_sources=[r['m'] for r in rows
                                                                       if r['first_rank_drop'] is None]))
    return dict(small_starts=len(small), small_forms=forms, named_starts=len(named),
                named_period_cap=512, controls=controls, reduced=quick)


def compact_witness(assets):
    data = json.loads((assets/'period_height_witness.json').read_text())
    q = F(int(data['source_numerator']), int(data['source_denominator']))
    require(q.numerator % 2 == q.denominator % 2 == 1, 'odd rational source')
    require((q.numerator.bit_length(), q.denominator.bit_length()) == (1426, 1388),
            'compact witness size')
    row = analyse(q, 16, detail=True)
    require(row['first_rank_drop'] is None and not row['Q'], 'rational P16 failure')
    values = tuple(row[key] for key in ('T', 'A_T', 'endpoint_arg', 'endpoint_arg_A',
                                       'lambda0', 'lambdaT', 'mu_gain', 'X_scaled'))
    require(values == (387, 611, 401, 635, 1224, 1269, 1288, 21), 'full window certificate')
    word = word_of(row, closure=True)
    require(''.join(map(str, word)) == data['closure_word'], 'entire closure word including exits')
    require((len(word), sum(word)) == (797, 1260), 'closure extent')
    require(all(F(n) > 33 for n in row['ns']), 'all retained states avoid core')
    T = row['T']
    growth = 1 + F(int(row['carries'][T]), 3**T)/q
    require(growth.numerator**10 < 2*growth.denominator**10, 'unit carry E_T below one tenth')
    k = data['annulus_k']
    require(k == 37 and 2**k < q < 2**(k+1), 'source annulus')
    result = anchored_sieve(word, k, point=q)
    require(result['tested_forms'] == 318003 and result['exclusion_count'] == 0,
            'all primitive local period forms fail to cover')
    require(result['point_best']['surplus_bits_floor'] == 6, 'every point height at least 64 thresholds')
    best = result['best']
    require((best['start'], best['period'], best['end'], best['required_divisibility_bits'],
             best['max_displacement_bits']) == (38, 665, 715, 1131, 1138), 'extremal period form')
    neighbors = []
    for x in (207450897437, 207450897439):
        for t in range(T+1):
            nt = F(3**t*x+int(row['carries'][t]), 1 << row['As'][t])
            j = row['windows'][t]
            low = row['As'][j]-row['As'][t]
            high = row['As'][j+1]-row['As'][t]
            require(nt.numerator**16 >= (nt.denominator**16) << low,
                    'neighbor retains included horizon endpoint')
            require(nt.numerator**16 < (nt.denominator**16) << high,
                    'neighbor retains excluded horizon exit')
            lam = row['mus'][t]-row['ws'][t]
            require(nt**10 * (1 << lam) >= x**10 * (1 << row['lambda0']),
                    'neighbor satisfies every relaxed rank inequality')
        result_x = anchored_sieve(word, k, point=F(x))
        require(result_x['point_best']['surplus_bits_floor'] >= 6,
                'neighbor point heights also fail')
        y, mismatch = x, None
        for t, a in enumerate(word):
            y, actual = step(y)
            if actual != a:
                mismatch = t
                break
        actual = analyse(x, 16)
        require(actual['first_rank_drop'] == 1 and actual['X_scaled'] == 0,
                'actual neighboring integer has immediate descent')
        neighbors.append(dict(source=x, valuation_mismatch=mismatch))
    require([r['valuation_mismatch'] for r in neighbors] == [0, 4], 'real relaxation loses exact valuations')
    require(neighbors[0]['source'] < q < neighbors[1]['source'], 'neighbors bracket witness')
    A = C = 0
    for a in word:
        C = 3*C + (1 << A)
        A += a
    modulus = 1 << (A+1)
    residue = ((1 << A)-C)*pow(3**len(word), -1, modulus) % modulus
    require(residue == q.numerator*pow(q.denominator, -1, modulus) % modulus,
            'two exact residue calculations agree')
    require(residue.bit_length() == 1261 and residue >= 2**(k+1), 'cylinder has no integer in source annulus')
    return dict(source_interval=[207450897437, 207450897439], window_data=values,
                closure_length=len(word), closure_valuation=A, period_forms=result,
                neighbors=neighbors, residue_bits=residue.bit_length())


def repair_examples(assets):
    examples = json.loads((assets/'period_repair_examples.json').read_text())
    results = []
    for saved in examples:
        q = F(saved['source'])
        row = analyse(q, 16, detail=True)
        require(row['first_rank_drop'] is None, 'coherent rational failing window')
        # The finite rational source suffices; verify its claimed cycle too.
        x = q
        for _ in range(saved['period']):
            x, _ = step(x)
        require(x == q, 'positive rational control cycle')
        word = word_of(row)
        k = H(q, 1)
        old = sieve(word, k)
        repaired = anchored_sieve(word, k)
        require(repaired['exclusion_count'] > 0, 'anchored policy repairs this example')
        if saved['period'] == 1000:
            require(not any(r['excludes_annulus'] for r in old), 'whole-word period policy fails')
            require((repaired['tested_forms'], repaired['exclusion_count']) == (34191, 1290),
                    'complete anchored repair of the first failed policy')
        results.append(dict(period=saved['period'], forms=repaired['tested_forms'],
                            exclusions=repaired['exclusion_count']))
    return results


def transfer_controls():
    cylinders = []
    for m in (16408062403, 10383226991, 36211143151):
        row = analyse(m, 8, detail=True)
        j = max(row['windows'])
        A, C = row['As'][j], int(row['carries'][j])
        modulus = 1 << (A+1)
        residue = ((1 << A)-C)*pow(3**j, -1, modulus) % modulus
        require(residue == m, 'occupied cylinder has original integer as least residue')
        k = m.bit_length()-1
        cylinders.append(dict(m=m, prefix=j, valuation=A, annulus=k,
                              occupancy=1, inverse_haar_prediction_bits=A-k+1))
    require([(r['prefix'], r['valuation'], r['inverse_haar_prediction_bits']) for r in cylinders]
            == [(320, 510, 478), (318, 511, 479), (383, 616, 582)], 'cylinderwise discrepancy witnesses')
    cycle = cycle_from_word([1]*40+[25])
    d = cycle[0].denominator
    require(d == 420491770248316829 and all(x.denominator == d for x in cycle),
            'common odd denominator of rational control')
    b = d*((1 << 100)+1)
    states = [int(x*b) for x in cycle]
    require(all(F(x)*b == n for x, n in zip(cycle, states)), 'integral scaled states')
    require(all(step(n, 3, b)[0] == states[(i+1) % 41] for i, n in enumerate(states)),
            'actual positive integer cycle for 3x+b')
    require(all(n > 33*b for n in states), 'small relative carry on scaled cycle')
    m = 354611840058177618143425469239471477128671988267107
    require(m in states, 'retained source is on scaled cycle')
    row = analyse(m, 16, 3, b)
    require(row['first_rank_drop'] is None and row['X_scaled'] > 0, 'scaled integer P16 failure')
    require(tuple(row[key] for key in ('T', 'A_T', 'endpoint_arg', 'endpoint_arg_A', 'mu_gain'))
            == (1713, 2697, 1882, 2986, 5997), 'scaled window data')
    k = m.bit_length()-1
    types = 27*(16*k+27)*(((848*k+1376)+4)//5)**2
    require(types**10 < (1 << (4*k-33)), 'word weight times annulus count below one')
    ell = root_floor(F(m), 5, 77)
    require(ell == 1916 and b*ell > m, 'absolute unit bound excludes scaled control')
    return dict(cylinders=cylinders, scaled_control=dict(source=m, additive=b, annulus=k,
                                                       word_types=types, rank_floor=ell))

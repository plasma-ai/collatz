"""Exact finite evidence for clocks, height obstruction and root selection."""
import itertools
import math
from fractions import Fraction as F

from . import constructions as c

require = c.require


def repeat_paths():
    cases = c.data('repeat_paths.json')
    require(len(cases) == 18, 'fifteen repeat bodies and three balance witnesses')
    repeats = 0
    for case in cases:
        P, Q = case['P'], case['Q']
        w = c.ck.digits(case['word'])
        y = c.ck.source(w, P, Q)
        values = [y]
        for e in w:
            z = P*values[-1]+(P-Q)*e
            require(z % Q == 0, 'one integral source throughout the word')
            values.append(z//Q)
            require(values[-1] == (P*values[-2]+Q-1)//Q, 'native ceiling map')
        L = len(w)
        if case['balance_witness']:
            h = 13
            zero, one = set(), set()
            for i in range(L-h-1):
                if w[i] == w[i+h+1]:
                    (one if w[i] else zero).add(tuple(w[i+1:i+h+1]))
            require(bool(zero & one), 'both 0u0 and 1u1 with inner length13 on one native source')
            continue
        pp = [P**i for i in range(L+1)]
        qq = [Q**i for i in range(2*L+1)]
        for h in range(1, L):
            seen = {}
            for s in range(L-h+1):
                key = tuple(w[s:s+h])
                if key not in seen:
                    seen[key] = s
                    continue
                s0 = seen[key]
                left = values[s]-values[s0]
                right = values[s+h]-values[s0+h]
                require(left > 0 and left % qq[h] == 0, 'positive repeated-factor difference')
                require(right % pp[h] == 0 and qq[h]*right == pp[h]*left,
                        'two repeated occurrences of the same recurrence')
                require(qq[h+s] < (y+1)*pp[s], 'coefficient-cleared repeat-delay inequality')
                repeats += 1
    require(repeats == 146008, 'coverage of first-versus-later repeated factors')


def clocks_and_banks():
    counts = []
    for P, Q in ((9, 8), (243, 128), (2187, 2048)):
        count = 0
        for L in range(3, 9):
            for w in itertools.product((0, 1), repeat=L):
                count += c.clock(w, P, Q, c.ck.source(w, P, Q))
        counts.append(count)
    require(counts == [304, 304, 304], 'all912 applicable small finite clocks')
    retained = c.data('stopped_originals.json')
    require([row['L'] for row in retained] == [8, 24, 80, 160], 'stopped body coverage')
    rows = []
    for old in retained:
        new = c.stopped(c.fibonacci(old['L']))
        require(new == old, 'retained original, word, cap, bank, exit and exchanges')
        rows.append(new)
    require(sum(row['end_t'] for row in rows) == 1376, '1376 actual odd edges')
    require(sum(row['exchanges'] for row in rows) == 850, '850 matched center exchanges')
    controls = c.bk.controls()
    require([row['exhausted_t'] for row in controls] == [98, 111, 80, 88],
            'native minus and five cycle banks exhaust')


def height_obstruction():
    asset = c.data('height_word.json')
    require((asset['N'], asset['d']) == (384, 288), 'height counterexample dimensions')
    w = c.ck.digits(asset['word'])
    require(len(w) == 384, 'exact counterexample word length')
    columns = [[w[k-j] for k in range(289, 384)] for j in range(289)]
    weights = list(map(sum, columns))
    require(min(weights) == 47 and max(weights) == 48, 'column weights47 or48')
    require(all(p*47 > q*48 for p in range(8) for q in range(p) if p+q <= 7),
            'an l1-at-most-seven relation must have equal sign counts')
    encodings = [sum(v << (2*i) for i, v in enumerate(col)) for col in columns]
    counts = []
    for size in (1, 2, 3):
        seen = set()
        for indices in itertools.combinations_with_replacement(range(289), size):
            value = sum(encodings[i] for i in indices)
            if value in seen:
                raise AssertionError(('duplicate base4 column multiset', size, indices))
            seen.add(value)
        counts.append(len(seen))
        require(len(seen) == math.comb(288+size, size), 'every unordered multiset checked')
    require(counts == [289, 41905, 4064785], 'exact injectivity coverage through triples')
    repair = c.data('height_repair.json')
    full = c.ck.digits(repair['word'])
    require(len(full) == 448 and full[:384] == w, 'same obstruction plus64-digit continuation')
    c.ck.replay(repair['original'], full, 9, 8)
    U, V, T = c.ck.evaluate(w, repair['b'], repair['d'], 9, 8, repair['original'])
    require((U, V, T) == tuple(repair[k] for k in ('U', 'V', 'T')), 'retained repair evaluations')
    require(repair['d'] == 198 and sum(map(abs, repair['b'])) == 480955503,
            'variable-height repair size')
    require(U*(9*U+V) > 0, 'real source-floor sign guard for repair')
    require(8**384 > 2**496*T, 'same-word repair source price exceeds2^496')
    require(2*repair['original']-5 > 0, 'positive native odd Collatz original')


def retained_prices():
    words = c.data('comparison_words.json')
    require([(r['P'], r['Q']) for r in words] == [(9, 8), (243, 128), (2187, 2048)],
            'three comparison ratios')
    for item in words:
        P, Q = item['P'], item['Q']
        w = c.ck.digits(item['word'])
        require(len(w) == 160, 'fixed comparison word length')
        source = c.ck.source(w, P, Q)
        best = {}
        for case in item['certificates']:
            N, d, witness = case['N'], case['d'], case['witness']
            require(N in (48, 80, 120, 160), 'retained price window')
            if witness['kind'] == 'row':
                U, V, T = c.ck.evaluate(w[:N], witness['b'], d, P, Q, source)
                require((U, V, T) == tuple(witness[k] for k in ('U', 'V', 'T')),
                        'retained guarded row arithmetic')
                row = dict(N=N, d=d, b=witness['b'], U=U, V=V, H=sum(map(abs,witness['b'])))
                require(c.real_guards(row, P, Q), 'retained real guard recomputed')
            else:
                require(witness['kind'] == 'pair' and len(witness['rows']) == 2, 'pair witness')
                values = []
                for row in witness['rows']:
                    values.append(c.ck.evaluate(w[:N], row['b'], d, P, Q, source))
                (U, V, T1), (U0, V0, T2) = values
                require(U*V0-U0*V != 0, 'retained evaluated pair independence')
                T = max(T1, T2)
            price = F(Q**N, T)
            require(source+1 > price, 'one original bounds every retained certificate')
            best[N] = max(best.get(N, F(0)), price)
        require(set(best) == {48, 80, 120, 160}, 'all four retained scales checked')
        print('retained price', P, 'N160 bits', round(c.logq(best[160]), 3), flush=True)


def adjacent_rows():
    for item in c.data('comparison_words.json'):
        P, Q = item['P'], item['Q']
        w = c.ck.digits(item['word'])
        result = c.run(w, P, Q, 'target', F(2, 3))
        require(len(result['profile']) == 149, 'every length12 through160')
        require(all(r['certificate_kind'] == 'root_guard' for r in result['profile']),
                'arithmetic guards on the chosen target words')
        require(Q**4 > P**3, 'positive common-degree price exponent')
        source = result['source']
        for N in (24, 48, 80, 120, 160):
            old, _ = c.select(w[:N-1], P, Q, F(2, 3))
            row, _ = c.select(w[:N], P, Q, F(2, 3))
            d, n = 3*N//4, 2*N//3+1
            U, V, T = c.ck.evaluate(w[:N], row['b'], d, P, Q, source)
            U0, V0, T0 = c.ck.evaluate(w[:N], [0]+old['b'], d, P, Q, source)
            require(max(T, T0) <= n*n*P**(d+1), 'both prices at the common degree')
            require((U, V, T) == tuple(P**(d-row['d'])*x for x in (row['U'],row['V'],row['T'])),
                    'exact cost of current-row padding')
            require((U0, V0, T0) == tuple(P**(d-old['d']-1)*Q*x for x in (old['U'],old['V'],old['T'])),
                    'old shift has no income and padding is charged')
            guard = not c.admissible(row['root'], P, Q)
            independent = U*V0-U0*V != 0
            require(guard or independent, 'one valid common-degree certificate')
            price = max(F(Q**N,T) if guard else F(0),
                        F(Q**N,max(T,T0)) if independent else F(0))
            require(source+1 > price >= F(Q**N,n*n*P**(d+1)), 'common-degree source bound')
    # Explicit positive alignment defeats applying the arithmetic guard to every row.
    U, V, T = c.ck.evaluate([1,1,0], [7,1,-10], 2, 9, 8, 63)
    require((U,V,T) == (-1,567,11511) and 9*63*U+V == 0,
            'actual positive source63 alignment')


def root_controls():
    positive = c.run(c.positive_control(320), 3, 2, 'integer control', F(9,16), 1)
    require(positive['final_constant_root_1_length'] == 293 and positive['aligned_rows'] == 299,
            'eligible cheap rows stabilize at the actual positive integer1')
    rational = c.word_test(c.rational_control(6,5,320), 'rational control', F(6,5))
    require(rational['final_rational_root_length'] == 255, 'fixed rational6/5 alignment')
    final = rational['profile'][-1]
    require(final['root'] == F(6,5) and 2**320 > 2**26*final['T'],
            'integer-root guard pays a noninteger positive root')
    peak, _ = c.select(c.rational_control(6,5,318), 3, 2, F(9,16))
    require(peak['root'] == F(6,5) and 2**318 > 2**28*peak['T'],
            'retained larger arithmetic price at length318')
    word = c.positive_control(320)
    word[160] ^= 1
    defect = c.word_test(word, 'one-digit defect')
    events = [event for event in defect['adjacent_events'] if event['N'] > 160]
    require([event['N'] for event in events] == [173,176], 'adjacent new directions after stable integer roots')
    require(events[0]['price'] > 9608 and events[1]['price'] > 7392,
            'exact positive pair prices at both root changes')
    structural = c.structural_tests()
    require(structural['box_checks'] == 1002 and structural['contraction_checks'] == 68
            and len(structural['divisions']) == 4, 'box, contraction and common-root checks')

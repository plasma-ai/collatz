"""Named evidence legs for the numerical-completion claims and research."""
import json
from fractions import Fraction
from pathlib import Path

from . import core, finite_weight, languages, mass as mass_dp, separation as logarithms
from .core import C0, D, N0, P, JSTAR, SOURCE, affine, check, replay

ROOT = Path(__file__).resolve().parents[8]
THEORY = ROOT / 'wiki/theory/models_computation/source_elimination'


def asset(slug, filename):
    return json.loads((THEORY / slug / 'evidence/assets' / filename).read_text())


def run_leg(checker, label, function):
    function()
    checker.check(label, True)


def controls(checker):
    cycles = core.control_cycles()
    values = []
    for row in cycles:
        m, c, x = row['m'], row['c'], row['seed']
        H = (m-2)*x+c
        word = row['word'][::-1]
        length, b, B = languages.inverse_data(word, multiplier=m, even_sign=-c)
        check((2**length-m**b)*H-B == 0, 'zero control admission numerator')
        h = H
        for _ in range(3):
            for letter in word:
                if letter == 'O':
                    check(h % m == 0, 'control inverse divisibility')
                    h = 2*h//m
                else:
                    h = 2*h-c
            check(h == H, 'complete repeated control cycle')
        values.append((H, B))
    check(values == [(4,-4),(16,-2224),(40,120),(52,156)],
          'all four complete control blocks')
    checker.check('complete 3x-1 and 5x+1 cycles remain admitted', True)


def payer(checker):
    run_leg(checker, 'full packet divisor, canonical source and literal prefix', core.source_checks)
    data = asset('L12436_nonpower_packet_payer', 'payer.json')
    V, K, j0 = data['word'], data['numerator_constant'], data['j_residue']
    b, delta = affine(V)
    check((len(V), b, delta) == (39,25,2044221078883), 'literal donor affine data')
    check(data['j_modulus'] == D and j0 == 63656811858, 'whole payer guard')
    check(pow(2,N0+P*j0+74,3**47) == K % 3**47, 'guard base full divisor')
    check(pow(2,P,3**25) % 3**24 == 1 and pow(2,P,3**25) != 1,
          'valuation 24 gives exact guard modulus')
    check(K % 128 == 64, 'raw rank has exactly six binary factors')
    q_mod = (-K*pow(3**47,-1,1 << 39)) % (1 << 39)
    replay((q_mod-1) % (1 << 39), V)
    check(2**39*(-3*C0+D)*3**24 ==
          -2*3**25*K+2*D*3**24*(delta-3**25), 'full two-clock identity')
    check(2*delta-2**39 == 3538686343878, 'nonzero homogeneous defect')
    check(3**24-2**38 == 7551629537 and
          3**24*(D-C0)+K == 52107036005754585189652,
          'positive full original-price coefficients')
    check(K.bit_length() < N0+74, 'raw donor positivity')
    check((K+64*3**47).bit_length() < N0+74,
          'raw donor exceeds 64, so the v3=0 fixture is nonpower')
    j1 = JSTAR+2**1160
    check(j1 % D == j0 and (JSTAR+2**256) % D != j0,
          'positive fixture and guard limitation')
    valuations = []
    for t in range(6):
        N = N0+P*(j1+t*D)
        modulus = 3**59
        numerator = (pow(2,N+74,modulus)-K) % modulus
        check(numerator % 3**47 == 0, 'full raw divisor')
        residual, v = numerator//3**47, 0
        check(residual != 0, 'insufficient normalization precision')
        while residual % 3 == 0:
            residual //= 3
            v += 1
        valuations.append(v)
    check(valuations == [0,1,0,0,3,0], 'normalization changes actual donor clock')
    checker.check('native nonpower payer and canonical clock 39+v3(Q0)', True)
    controls(checker)


def weight(checker):
    run_leg(checker, 'all ternary cylinders through eight odd divisions', finite_weight.run)
    controls(checker)


def mass(checker):
    run_leg(checker, 'actual packet conditioning and full source divisor', core.source_checks)
    expected = [
        (0,24,50,'34339959/134217728',
         '513863131552140610994774192658288469/2008387814976000000000000000000000000'),
        (1,26,52,None,
         '115621701807793323210885285300374821741/451887258369600000000000000000000000000'),
    ]
    for cut, depth, limit, accumulated, upper in expected:
        result = mass_dp.run(depth, limit, cut)
        check(result['upper'] == upper, 'exact conditioned remainder and frontier sum')
        if accumulated is not None:
            check(result['frontier_mass'] == accumulated, 'exact accumulated frontier mass')
        check(Fraction(result['upper']) < Fraction(32,125), 'mass below 0.256')
        # Length limit also excludes every later pre-frontier nonexpanding word.
        check(2**(limit+1)*D*9**cut > 2**(34+3*cut)*3**depth,
              'all later pre-frontier slopes expand')
        checker.check(f'cut {cut}: complete nonexpanding list and bounded infinite E tails', True)


def separation(checker):
    run_leg(checker, 'packet price lower bound', core.source_checks)
    data = asset('L12439_first_crossing_separation', 'log_separation.json')
    run_leg(checker, 'fresh 8256-bit rational log enclosure and uniform exponent separation',
            lambda: logarithms.verify(data))
    # Directly replay a merger where a later expanding word has an earlier
    # homogeneously cheaper first crossing. The proof, not this fixture,
    # supplies the all-word quantifiers.
    R, Q, source, donor = 22, 20, 'OEE', 'OOEEOOEOEEO'
    endpoint = replay(R-1,source)
    check(endpoint == replay(Q-1,donor), 'expanding-slope numerical fixture')
    H, h, u, S, e = endpoint+1, endpoint+1, Fraction(1), Fraction(0), 0
    a, beta = affine(source)
    gamma = Fraction(beta+2**len(source)-3**a,2**len(source))
    check(gamma >= 0 and H == Fraction(3**a,2**len(source))*R+gamma,
          'actual source shifted affine relation')
    # This example's cut is already below R; it tests the identity only.
    for letter in donor[::-1]:
        if letter == 'E':
            u *= 2
            h = 2*h-1
            S += 1/u
            e += 1
        else:
            check(h % 3 == 0, 'literal inverse O')
            u *= Fraction(2,3)
            h = 2*h//3
        check(h == u*(H-S), 'exact inverse subtraction identity')
    check(h == Q, 'fixture entrance recovered')
    checker.check('two-clock inverse subtraction identity on a numerical merger', True)


def normalized_witness(word, j):
    N = N0+P*j
    state = (1,-4,0)
    for letter in word:
        if letter == 'O':
            check(languages.symbolic_v3(*state,N+2) > 0, 'positive witness native O')
        state = languages.apply_inverse(state,letter)
    check(languages.original_price(state,N+2) < 0, 'positive witness full original price')
    v = languages.symbolic_v3(*state,N+2)
    word += 'O'*v
    state = languages.apply_inverse(state,'O'*v)
    check(languages.symbolic_v3(*state,N+2) == 0 and state[1] % 2 == 0,
          'positive canonical normalization')
    length,b,B = languages.inverse_data(word)
    a,delta = affine(word[::-1])
    check(a == b and delta == B+3**b-2**length, 'full physical defect identity')
    return word


def language(checker):
    run_leg(checker, 'fixed ordinary sources and actual low cut', core.source_checks)
    for j, boundaries, prefixes, longest, max_lift in (
        (JSTAR,148,532,54,195), (JSTAR+2**256,358,1323,124,192)
    ):
        result = languages.extended_cycle_grammar(j)
        closure = result['closure']
        check(closure['complete'] and closure['pending'] == 0,
              'block queue exhausted without a cap')
        check((closure['states'],result['prefixes'],closure['max_native_prefix']) ==
              (boundaries,prefixes,longest), 'full closure counts')
        check(not closure['payers'] and not result['payers'], 'no complete-language payer')
        check(all(r['result']['complete'] for r in result['rows']), 'every final wait exhausted')
        check(max(r['result']['tested_levels'] for r in result['rows']) == max_lift,
              'exact maximum exponent-lift depth')
        checker.check(f'{prefixes} native prefixes: every final waiting time excluded', True)
    positive = languages.extended_cycle_grammar(JSTAR+2**1160)
    witnesses = positive['payers']
    check(len(witnesses) == 12, 'positive language witness decompositions')
    normalized = {normalized_witness(w['word'],JSTAR+2**1160) for w in witnesses}
    retained = asset('L12440_cycle_prefix_wait_exclusion','positive_words.json')
    check(normalized == set(retained['inverse_words']) and len(normalized) == 3,
          'three independently replayed normalized words')
    checker.check('positive fixture: full divisors, both clocks and canonical prices', True)
    controls(checker)


def diagnostics(checker):
    from . import diagnostics as panels
    # These are separate actual mergers, with their own clocks and defects.
    mergers = []
    for Q, s, t in ((112,2,10), (2,37,2)):
        words, endpoints = [], []
        for seed, length in ((319,s),(Q-1,t)):
            x, word = seed, ''
            for _ in range(length):
                word += 'O' if x & 1 else 'E'
                x = core.step(x)
            words.append(word)
            endpoints.append(x)
        check(endpoints[0] == endpoints[1], 'ordinary R320 independent-clock merger')
        a,beta = affine(words[0])
        b,delta = affine(words[1])
        homogeneous = 2**t*3**a*319-2**s*3**b*(Q-1)
        constant = 2**t*beta-2**s*delta
        check(homogeneous+constant == 0 and homogeneous != 0,
              'ordinary numerical merger cancels nonzero defect parts')
        mergers.append(endpoints[0])
    check(mergers == [719,1], 'distinct R320 merger cuts')
    checker.check('R320/Q112 at 2/10 and R320/Q2 at 37/2, with full defects', True)
    x, odds = 27, 0
    for _ in range(59):
        odds += x & 1
        x = core.step(x)
    check((x,odds) == (23,37) and core.step(15) == 23,
          'ordinary 27 has an unequal-clock 59/1 merger with Q16')
    for j,count,lift in ((JSTAR,1310,195),(JSTAR+2**256,3414,197)):
        result = languages.two_free_gap_first_test(j,first_delay_limit=12)
        check(result['distinct_middle_states'] == count and
              result['max_final_lifted_v'] == lift, 'bounded first-wait counts')
        check(not result['immediate'] and not result['payers'], 'bounded first-wait panel')
        check(result['complete_second_delay'] and not result['complete_first_delay'],
              'two-wait diagnostic scope')
        checker.check(f'two waits: first exponent 0..12, {count} middle states, second complete', True)
    run_leg(checker, 'conditional source trits and power-head counterexamples', panels.conditional)
    run_leg(checker, 'numerical small merger and native zero-shadow donor', panels.long_intercept)
    nearby = panels.nearby(200,1600)
    check(all(not row['hits'] and len(row['unique']) == 9 for row in nearby.values()),
          'nearby long prefixes and finite equal-tail panel')
    checker.check('133 nearby canonical donors per fixture: exact original-scale prefixes', True)
    scaled = panels.scaled_shadow_test()
    check(scaled['tested'] == 960 and not scaled['matches'] and
          not scaled['unresolved_shadows'], 'scaled native prefix panel')
    checker.check('960 scaled native prefixes and their complete shadow certificates', True)
    expanding = panels.intercept_before_descent()
    check(expanding['tested'] == 1334 and len(expanding['expanding_before_descent']) == 11,
          'finite expanding-merger panel')
    for row in expanding['expanding_before_descent']:
        H, R = row['x']+1, row['R']
        h, u, S, evens = H, Fraction(1), Fraction(0), 0
        for letter in row['donor'][::-1]:
            if letter == 'E':
                u *= 2
                h = 2*h-1
                S += 1/u
                evens += 1
            else:
                check(h % 3 == 0, 'expanding-example inverse admission')
                u *= Fraction(2,3)
                h = 2*h//3
            check(h == u*(H-S) and S <= Fraction(evens*H,2*R),
                  'actual first-crossing subtraction bound')
            if h < R:
                a,beta = affine(row['source'])
                scale = Fraction(3**a,2**row['s'])
                gamma = Fraction(beta+2**row['s']-3**a,2**row['s'])
                check(gamma >= 0 and H == scale*R+gamma and scale*u < 1,
                      'earlier homogeneous first crossing on every expanding example')
                break
        else:
            raise RuntimeError('expanding example had no first inverse crossing')
    first = panels.first_crossing_intercept_test()
    check((first['tested'],first['candidates']) == (66666,115112) and not first['witnesses'],
          'finite canonical first-crossing panel')
    checker.check('finite first-crossing diagnostics, with no all-source inference', True)
    controls(checker)

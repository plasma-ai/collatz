"""Exact finite certificates for relative languages and original-source returns.

Called by the owning evidence/main.py. All arithmetic is integral or rational;
the graph input is checked for closure, not trusted as a discovery transcript.
Finite witness panels do not establish coverage of every original source.
"""

import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def load(name):
    return json.loads((ASSETS / name).read_text())


def v2(n):
    if n <= 0:
        raise ValueError('valuation input must be positive')
    return (n & -n).bit_length() - 1


def rank(n):
    n >>= v2(n)
    r = n + 1
    while r % 3 == 0:
        r = r // 3 * 2
    return r


def step(n, multiplier=3, offset=1):
    return (multiplier*n+offset)//2 if n % 2 else n//2


def affine(word):
    d, b = F(1), F(0)
    for ch in word:
        if ch == 'O':
            d, b = 3*d/2, (3*b+1)/2
        elif ch == 'E':
            d, b = d/2, b/2
        else:
            raise ValueError('nonliteral alphabet')
    return d, b


def words(pairs):
    return tuple(''.join('O'+'E'*(x-1) for x in side)
                 for side in zip(*pairs))


def replay(n, word, check):
    values = [n]
    for ch in word:
        check(n > 0 and n % 2 == int(ch == 'O'), 'actual positive parity')
        n = step(n)
        values.append(n)
    return values


def trace(start, pairs, check, separated=False):
    h, c = start[:2]
    p = start[2] if separated else None
    result = [(h, c)]
    for g, a in pairs:
        if separated:
            check(g in ((1,) if p == 0 else (1, 2)), 'separated-even phase')
        check(g >= 1 and a >= 1, 'positive paired odd gaps')
        n = 3*c+1-(1 << h)
        check(n > 0, 'positive transition numerator')
        v, s = v2(n), h+g
        check(v != s and a == min(v, s), 'unequal valuations force actual gap')
        h, c = s-a, n >> a
        check(h >= 0 and c > 0, 'positive integer-affine successor')
        check(c % 2 == int(h > 0), 'successor parity')
        if separated:
            check(h > 0, 'separated-even ancestor stays at positive height')
            p = int(g == 1)
        result.append((h, c))
    return result


def check_witness(row, check, before_descent=True):
    n, m, w, u = (row[key] for key in ('n', 'm', 'w', 'u'))
    source = replay(n, row.get('guard', w), check)
    companion = replay(m, u, check)
    check(source[len(w)] == companion[-1] == row['meeting'], 'literal merger')
    check(0 < m < n and rank(m) < rank(n), 'original canonical-rank payment')
    if 'ranks' in row:
        check(row['ranks'] == [rank(n), rank(m)], 'recorded original ranks')
    drops = [t for t, x in enumerate(source[:len(w)+1]) if rank(x) < rank(n)]
    if before_descent:
        check(not drops, 'no forward rank decrease through merger')
    if 'first_forward_rank_drop' in row:
        check((drops[0] if drops else None) == row['first_forward_rank_drop'],
              'calibration distinguished from an early merger')
    return source


def graph_certificates(check):
    graphs = {}
    for data in load('relative_graphs.json'):
        H = data['height']
        check(data['capped'] == 0, 'closed graph has no undecided cap')
        rows = {tuple(row['state']): row for row in data['graph']}
        check(len(rows) == len(data['graph']), 'unique graph states')
        winners = {s for s, row in rows.items() if row['winning']}
        for s, row in rows.items():
            h, c, p = s
            check(h > 0 and c > 0 and c % 2 == 1 and p in (0, 1),
                  'graph state domain')
            n = 3*c+1-(1 << h)
            check(row['terminal'] == (n == 0), 'exact merger terminal')
            if n == 0:
                check(s in winners and not row['edges'], 'terminal stops graph')
                continue
            bound = (5 if p == 0 else 7)*(1 << h)
            if n < 0 or c >= bound or c == bound-1:
                check(s not in winners and not row['edges'], 'explicit rejected boundary')
                continue
            a = v2(n)
            expected = []
            for g in ((1,) if p == 0 else (1, 2)):
                hp = h+g-a
                if hp > 0:
                    child = (hp, n >> a, int(g == 1))
                    check(child in rows, 'all admissible edges retained')
                    expected.append((g, a, child))
                    if s not in winners:
                        check(child not in winners, 'losing set is forward closed')
            check(expected == [(g, a, tuple(t)) for g, a, t in row['edges']],
                  'complete exact adjacency')
        reached = {s for s, row in rows.items() if row['terminal']}
        while True:
            more = {s for s, row in rows.items()
                    if any(tuple(t) in reached for _, _, t in row['edges'])}
            if more <= reached:
                break
            reached |= more
        check(reached == winners, 'winning set is exactly terminal reachability')
        roots = {(h, c, 0) for h in range(1, H+1)
                 for c in range(1, 5*(1 << h), 2)}
        check(roots <= rows.keys(), 'all initial relative forms present')
        counts = (len(rows), len(roots & winners), max(s[0] for s in rows))
        check(counts == ({4: (158, 6, 6), 8: (5009, 273, 15)}[H]),
              'declared finite graph coverage')
        if H == 4:
            check(roots & winners == {(1,1,0), (2,1,0), (3,5,0),
                                      (4,5,0), (4,17,0), (4,23,0)},
                  'six bounded-excess relative roots')
        graphs[H] = (rows, roots & winners)
    check(set(graphs) == {4, 8}, 'two finite certificates')
    # Exhaust every contracting inverse tail with at most twelve odd steps.
    # Prefixes stop at their first contraction: any extension's existence
    # already implies a legal contracting prefix on the same residue.
    selected = []
    for h, c in [(0, 0)] + [(h, c) for h, c, _ in graphs[8][1]
                            if 2**(h+12) < 3**12]:
        stack = [(1 << h, c, 0)]
        compatible = False
        while stack:
            A, C, e = stack.pop()
            if A < 3**e:
                if (A*116251+C) % 3**e == 0:
                    compatible = True
                continue
            if 2*A*2**(12-e) < 3**12:
                stack.append((2*A, 2*C, e))
            if e < 12 and 2*A*2**(11-e) < 3**12:
                stack.append((2*A, 2*C-3**e, e+1))
        if compatible:
            selected.append((h, c))
    check(sorted(selected) == [(7, 219)], 'excess-twelve selector on one ternary class')


def families(check):
    for row in load('family_tests.json'):
        check_witness(row, check, before_descent=False)
    for row in load('paying_witnesses.json'):
        check_witness(row, check)
        x = row['n']
        for t in range(1, row['first_forward_rank_descent']+1):
            x = step(x)
            check((rank(x) < rank(row['n'])) ==
                  (t == row['first_forward_rank_descent']), 'exact first rank decrease')
    data = load('cycle_family.json')
    d, b = affine(data['reference_loop'])
    D, B = affine(data['companion_loop'])
    check(d == D and D*219+B == 128*b+219, 'unbounded relative loop identity')
    d, b = affine(data['reference_exit'])
    D, B = affine(data['companion_exit'])
    check(D*128 == d and D*219+B == b, 'relative terminal identity')
    check((-55*pow(32, -1, 3**12)) % 3**12 == 116251,
          'exact original ternary guard')
    for row in data['witnesses']:
        check(row['w'] == 'OOOE'*row['j']+'OOE'*3+'O', 'family source word')
        check(row['u'] == 'O'*12+'OOEO'*row['j']+'OOEOOOEOO'+'E'*8,
              'family companion word')
        check((524288*row['n']+369679) == 531441*row['m'], 'fixed family companion')
        check(row['n'] % 531441 == 116251, 'same original ternary class')
        check_witness(row, check)
    n = data['complement_test']['n']
    check(n == 19248127 and n % 531441 == 116251 and v2(n+1) == 10,
          'literal complement in the same ternary class')


def returns(check):
    data = load('critical_complement.json')
    P, Q, A, B, V = [data[k] for k in
                     ('reset_pairs', 'return_pairs', 'A_pairs', 'B_pairs', 'terminal_pairs')]
    check(B == Q+P, 'second return decomposition')
    for start, pairs, target in [((8,895,0),P,(7,219)), ((7,219,0),Q,(8,895)),
                                  ((7,219,0),A,(7,219)), ((7,219,0),B,(7,219)),
                                  ((7,219,0),V,(8,85))]:
        check(trace(start, pairs, check, separated=True)[-1] == target,
              'literal separated-even transition path')
    check(3*85+1 == 2**8, 'terminal equality numerator')
    ew, eu = data['entry_w'], data['entry_u']
    d, b = affine(ew)
    D, C = affine(eu)
    check(ew == 'OOE'*7+'OOEOE' and eu == 'O'*16, 'critical entry words')
    check(D*F(3,4) == 256*d and D*F(11,4)+C == 256*b+895,
          'compiler entry affine identity')
    centers = []
    for pairs in (A, B):
        w, u = words(pairs)
        d, b = affine(w)
        D, C = affine(u)
        check(d == D and D*219+C == 128*b+219, 'return preserves the same relative')
        centers.append(b/(d-1))
    check(centers[0] != centers[1], 'mixed returns have distinct centers')
    pw, pu = words(P)
    vw, vu = words(V)
    vw, vu = vw+'O', vu+'O'+'E'*8
    for row in data['witnesses']:
        loop_words = [words(A if ch == 'A' else B) for ch in row['labels']]
        check(row['w'] == ew+pw+''.join(w for w, _ in loop_words)+vw,
              'source belongs to the declared mixed-return grammar')
        check(row['u'] == eu+pu+''.join(u for _, u in loop_words)+vu,
              'companion belongs to the paired grammar')
        values = check_witness(row, check)
        check(row['n'] % 3 == 0 and 4*row['m'] == 3*row['n']+11,
              'unchanged compiler companion and original ternary guard')
        check(rank(row['m']) == (row['n']+5)//2, 'exact compiler rank')
        offset = len(ew)+len(pw)
        for ch, record in zip(row['labels'], row['returns']):
            before = values[offset]
            offset += len(words(A if ch == 'A' else B)[0])
            after = values[offset]
            check((before, after) == (record['source_before'], record['source_after']),
                  'return valuation uses one actual original')
            check((v2(11*before+19), v2(11*after+19)) ==
                  (record['valuation_before'], record['valuation_after']),
                  'exact return valuations')
    reset = next(r for r in data['witnesses'] if r['labels'] == 'B'+'A'*20)['returns'][0]
    check((reset['valuation_before'], reset['valuation_after']) == (3, 82),
          'common-center monotonicity counterexample')
    boundary = load('boundary_cycle.json')
    tr = trace((8, 895), boundary['cycle_pairs'], check)
    check(tr == [tuple(s) for s in boundary['cycle_trace']] and tr[-1] == (8,895),
          'return through translation states')
    check((0,8) in tr and (0,6) in tr and (1,9) in tr, 'critical translation reset')
    cw, cu = words(boundary['cycle_pairs'])
    check((cw, cu) == (boundary['source_cycle'], boundary['companion_cycle']),
          'retained boundary words')
    check((len(cw), len(cu), cw.count('O'), cu.count('O')) == (49,49,33,33),
          'boundary clocks and odd counts')
    for row in boundary['witnesses']:
        check(row['w'] == ew+cw*row['j']+pw+vw and
              row['u'] == eu+cu*row['j']+pu+vu, 'boundary family words')
        check_witness(row, check)
    exits = load('exit_reset.json')
    for hit in exits['hits']:
        tr = trace((8,2415), hit['pairs'], check)
        check(tr[-1] == tuple(hit['state'][:2]), 'outward reset endpoint')
        tr = trace(hit['state'], hit['suffix_pairs'], check, separated=True)
        h, c = tr[-1]
        check(3*c+1 == 2**h and h == hit['terminal_height'], 'outward reset terminal')
    for row in exits['witnesses']:
        check_witness(row, check, before_descent=False)
    for c in range(2, 130, 2):
        s, d = v2(c), c >> v2(c)
        for Z in range(1, 258, 2):
            X = Z+c
            g, a = v2(3*Z+1), v2(3*X+1)
            z, x = (3*Z+1) >> g, (3*X+1) >> a
            if g < s:
                cc = 3*c >> g
                check(a == g and x == z+cc and v2(cc) == s-g,
                      'translation valuation strictly decreases')
            elif g > s:
                check(a == s and x == 2**(g-s)*z+3*d, 'translation exits to positive height')
            else:
                b = v2(z+3*d)
                check(b >= 1 and a == g+b and x == (z+3*d) >> b,
                      'translation equality gives actual fractional exit')
    for row in load('head_pairfold.json'):
        J, Z = row['J'], row['Z']
        x = 2**J*(2*Z+7)-1
        check(J % 2 == 1 and row['x'] == x and row['y'] == 2*x+1,
              'paired-height source guard')
        check(replay(x, row['w'], check)[-1] ==
              replay(2*x+1, row['u'], check)[-1] == row['meeting'],
              'post-EOE paired-height literal merger')


def fractional_exit(check):
    row = load('fractional_shadow_exit.json')
    n, m = row['n'], row['m']
    check(n == 2098057969659 and m == 1573543477247 and 4*m == 3*n+11,
          'fixed original and compiler companion')
    check((rank(n), rank(m)) == (2098057969660, 1049028984832), 'counterexample ranks')
    check(n % 3 == 0, 'actual original ternary guard')
    replay(n, 'OOE'*7+'OOEOE'+'O', check)
    clocks = []
    for start, value_key, gap_key in [(n, 'original_values', 'source_gaps'),
                                       (m, 'companion_values', 'companion_gaps')]:
        values = row[value_key]
        check(values[0] == start and len(values) == len(row[gap_key])+1,
              'complete declared odd checkpoint panel')
        times = [0]
        for x, y, g in zip(values, values[1:], row[gap_key]):
            check(g == v2(3*x+1) and y == (3*x+1) >> g, 'actual odd-to-odd step')
            times.append(times[-1]+g)
        clocks.append(times)
    for state in row['failure_states']:
        qi, qj = state['q_source'], state['q_companion']
        z, x = row['original_values'][qi], row['companion_values'][qj]
        t, r = clocks[0][qi], clocks[1][qj]
        check((z, x, t, r) == (state['source'], state['companion'],
                               state['source_clock'], state['companion_clock']),
              'exact unequal-clock counterexample checkpoints')
        check(qi == qj+1 and state['h'] == t-r-2 and
              x == F(2)**state['h']*z+F(state['c']), 'actual affine offset')
    x, first_drop = n, None
    for t in range(1, 157):
        x = step(x)
        if first_drop is None and rank(x) < rank(n):
            first_drop = t
    check(first_drop == row['source_rank_drop_clock'] == 154,
          'ordinary canonical rank first drops at 154')
    check(clocks[0][-1] == row['source_first_drop_odd_checkpoint_clock'] == 156,
          'smaller-rank odd checkpoint is later than its first odd step')
    check(row['companion_values'][-1] == 1 and 1 not in row['companion_values'][:-1]
          and clocks[1][-1] == row['companion_absorption_clock'] == 180,
          'companion first reaches one at 180')
    q = len(row['companion_gaps'])
    check(q == 88 and clocks[0][q+1] == 139 and row['original_values'][q+1] == 8758702119869,
          'matched source has not paid when companion is one')


def controls(check):
    for row in load('control_cycles.json'):
        a, b, cycle = row['A'], row['B'], row['cycle']
        boundary = Counter()
        for x, y in zip(cycle, cycle[1:]+cycle[:1]):
            check(step(x, a, b) == y, 'complete native control cycle')
            boundary[x] += 1
            boundary[y] -= 1
        check(1 not in cycle and all(v == 0 for v in boundary.values()),
              'no signed terminal flux on native nonabsorbing cycle')
        check(sum(F(1, x*x) for x in cycle) == F(row['positive_mass']) > 0,
              'native cycle retains positive mass')
        check(row['inverse_odd_guard'] == b*pow(2, -1, a) % a,
              'native inverse odd residue')
        check((a*3+b)//2 % 2 == 0, 'native control fails plus-three OO entry guard')


def run(check):
    graph_certificates(check)
    families(check)
    returns(check)
    fractional_exit(check)
    controls(check)
    print('closed relative graphs; literal recursive families; fixed fractional exit; native controls')

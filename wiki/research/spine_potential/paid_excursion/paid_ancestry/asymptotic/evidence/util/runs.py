"""Exact finite tests for run prices; no uniform conclusion is inferred."""

from fractions import Fraction as F
import json

Q, THETA = F(8, 5), F(65, 64)


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def trace(m, limit, word=None, primitive=False, consumer=False):
    x, lam, runs, previous = m, F(1), 0, 0
    stack = [F(1)]
    states, coefficients, ranks, run_counts = [x], [lam], [0], [0]
    for j in range(limit):
        bit = x % 2
        if word is not None:
            need(bit == int(word[j]), 'literal source does not admit word')
        runs += int(bit and (j == 0 or not previous))
        previous = bit
        x = (3*x+1)//2 if bit else x//2
        lam *= F(3, 2) if bit else F(1, 2)
        if lam < 1:
            break
        while stack[-1] > lam:
            stack.pop()
        stack.append(lam)
        N = len(stack)-1
        need(Q**N * THETA**runs <= x+1, 'finite original RP fails')
        need(2**runs <= (x+1)**8, 'finite logarithmic run trial fails')
        need(x >= m, 'positive live carry fails')
        states.append(x)
        coefficients.append(lam)
        ranks.append(N)
        run_counts.append(runs)
    if consumer:
        # This observed finite B tests algebra, not the universal height input.
        B = max(F(x)/c for x, c in zip(states, coefficients))
        height = B*(B+1)**7
        ceiling = (height.numerator+height.denominator-1)//height.denominator
        L = ceiling.bit_length()
        for u, (x, R) in enumerate(zip(states, run_counts)):
            need(x <= height, 'finite height consequence fails')
            need(THETA**R <= height+1, 'finite run margin fails')
            need(u <= 2*R*L, 'finite literal run length bound fails')
    if word is not None:
        need(len(states) == len(word)+1, 'native word dipped early')
    if primitive:
        need(all(c > coefficients[-1] for c in coefficients[1:-1]),
             'word is not primitive')
    cuts, low = [], None
    for u in range(len(coefficients)-1, -1, -1):
        if low is None or coefficients[u] < low:
            cuts.append(u)
            low = coefficients[u]
    cuts.reverse()
    need(len(cuts)-1 == ranks[-1], 'primitive counts disagree')
    for s, t in zip(cuts, cuts[1:]):
        bits = [x % 2 for x in states[s:t]]
        Rv = sum(b and (j == 0 or not bits[j-1]) for j, b in enumerate(bits))
        need(2**Rv <= (states[t]+1)**8, 'finite primitive PR trial fails')
    return dict(m=m, endpoint=states[-1], N=ranks[-1], R=run_counts[-1],
                max_N=max(ranks), live_length=len(states)-1)


def stress_logrun(m):
    x, p, denominator, R, previous, last_R = m, 1, 1, 0, 0, 0
    for u in range(1, 100000):
        bit = x % 2
        R += int(bit and not previous)
        previous = bit
        x = (3*x+1)//2 if bit else x//2
        p *= 3 if bit else 1
        denominator *= 2
        if p < denominator:
            return dict(sigma=u, last_live_R=last_R)
        need(2**R <= (x+1)**8, 'long-source logarithmic run trial fails')
        last_R = R
    raise RuntimeError('long-source test cap reached')


def run(cases, repo_root):
    local = []
    for r in (1, 2, 4, 8, 16, 32):
        m = 8**r-5
        row = trace(m, 3*r, '110'*r)
        need(row['endpoint'] == 9**r-5 and row['N'] == row['R'] == r,
             'local-revenue counterfamily mismatch')
        need(F(row['endpoint']+1, m+1) < (Q*THETA)**r,
             'local-revenue counterexample fails')
        local.append(row)

    nested = []
    for J in range(2, 9):
        t = 2*3**(J-1)
        need((2**t-1) % 3**J == 0 and (2**t-1) % 3**(J+1) != 0,
             'two-run original has wrong ternary valuation')
        w = (2**t-1)//3**J
        m, K = 2**J*w-1, J+t-1
        word = '1'*J+'0'+'1'*(t-1)+'0'
        row = trace(m, len(word), word)
        need(row['R'] == 2 and row['endpoint'] == (3**(t-1)-1)//2,
             'two-run endpoints fail')
        need(F(2**K, m+1) > F(3**J, 2), 'unit-budget excess fails')
        need(Q**K*THETA**2 < m+1, 'whole-family price majorant fails')
        nested.append(row)

    primitive = []
    for e in (1, 2, 3, 4, 8, 16, 32, 64):
        r, P = 1, 9
        while P <= 2**(3*r+e):
            r += 1
            P *= 9
        A = 5*pow(P, -1, 2**e) % 2**e
        need(A % 2 == 1 and 1 <= A < 2**e, 'bad admitted residue')
        m, z = 8**r*A-5, (P*A-5)//2**e
        word = '110'*r+'0'*e
        row = trace(m, len(word), word, primitive=True)
        need(row['N'] == 1 and row['R'] == r and row['endpoint'] == z,
             'many-run primitive endpoints fail')
        need(row['max_N'] == r+1 and Q*(Q*THETA)**r <= m+1,
             'complete prefix source payment fails')
        primitive.append(row)

    finite = [trace(int(c['m']), c['H'], consumer=True) for c in cases]
    source_path = repo_root/('wiki/research/models_computation/'
                            'exact_invariants_and_burst_ranks/sparse_transport/'
                            'evidence/phases/assets/counterexamples.json')
    retained = json.loads(source_path.read_text())
    stress = [stress_logrun(int(retained['three_block']['source'])),
              stress_logrun(2**3988*407-1)]

    x, lam, coefficients, run_count, previous = 5, F(1), [F(1)], 0, 0
    for _ in range(12):
        bit = x % 2
        run_count += int(bit and not previous)
        previous = bit
        x = (3*x-1)//2 if bit else x//2
        lam *= F(3, 2) if bit else F(1, 2)
        coefficients.append(lam)
    low, cuts = None, 0
    for c in reversed(coefficients):
        if low is None or c < low:
            cuts += 1
            low = c
    need(x == 5 and cuts-1 == run_count == 4 and (Q*THETA)**4 > 6,
         'native-minus run-price control fails')
    need(Q**5 < 16 and F(16, 15)**7 > F(3, 2) and Q < F(5, 2),
         'consumer comparison has wrong sign or multiplier')
    return dict(local=local, nested=nested, primitive=primitive,
                finite=finite, stress=stress)

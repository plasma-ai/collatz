"""Exact finite evidence for original-source record ranks and fixed signatures.

The full run reconstructs first-record successors and minimum source labels
through 16384, independently replays every edge and all possible source labels
through 512, verifies twelve complete finite source cohorts from retained
ordinary trajectories, checks two proper residue-table certificates, and replays
four prescribed finite arithmetic shadows, and the complete original-budget
lift, head-class, block-fuel and inverse-center diagnostic domains. Arithmetic is exact integer or
rational arithmetic. Runtime is seconds; memory is below 2 GiB. No reduced mode.
The written proofs supply the universal equivalences and signature obstruction;
these finite checks imply neither Collatz nor an infinite positive shadow.
"""

import contextlib
import json
import runpy
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent


def need(condition, message):
    if not condition:
        raise ValueError(message)


def step(n, multiplier=3, constant=1):
    return (multiplier * n + constant) // 2 if n % 2 else n // 2


def valuation(n, p):
    need(n != 0, 'valuation at zero')
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def height(n):
    d = valuation(n + 1, 2)
    return 2**d * ((n + 1) // 2**d)**9


def pool(bound):
    result = []
    q = 1
    while q**9 <= bound:
        d = 0
        while 2**d * q**9 <= bound:
            n = 2**d * q - 1
            if n > 0:
                result.append(n)
            d += 1
        q += 2
    return sorted(result)


def closed_records(states):
    records = [states[0]]
    for n in states[1:]:
        if n > records[-1]:
            records.append(n)
    return dict(zip(records, records[1:] + [0]))


def direct_exit(n):
    x = n
    seen = set()
    while x <= n and x not in seen:
        seen.add(x)
        x = step(x)
    return x if x > n else 0


def recurrence():
    bound = 16384
    successor = [0] * (bound + 1)
    for n in range(1, bound + 1):
        if n % 2:
            successor[n] = step(n)
        else:
            x = n // 2
            while 0 < x < n:
                x = successor[x]
            successor[n] = x if x > n else 0
    rank = [0] + [height(n) for n in range(1, bound + 1)]
    for n in range(1, bound + 1):
        z = successor[n]
        if n < z <= bound:
            rank[z] = min(rank[z], rank[n])
    for n in range(1, 513):
        need(successor[n] == direct_exit(n), 'first-record successor')
    independent = [0] + [height(n) for n in range(1, 513)]
    for source in range(1, 513):
        x = source
        high = source
        seen = set()
        while x <= 512 and x not in seen:
            seen.add(x)
            if x >= high:
                high = x
                independent[x] = min(independent[x], height(source))
            x = step(x)
    need(rank[:513] == independent, 'complete endpoint source labels')
    expected = [31, 47, 71, 107, 161, 242, 350, 395, 593, 890,
                1079, 1619, 2429, 3644, 4616]
    x = 31
    for n in expected:
        need(x == n and rank[n] == 32, 'constant-label source-31 record path')
        x = successor[x]
    need(x == 0, 'source-31 cemetery')


def cohorts(data):
    expected = {2:(1,2), 4:(2,8), 8:(3,26), 16:(4,80), 32:(5,4616),
                64:(6,4616), 128:(7,4616), 256:(8,6560), 512:(9,19682),
                1024:(10,59048), 4096:(12,638468), 65536:(18,43046720)}
    held = data['complete_closures']
    need([row['B'] for row in held] == list(expected), 'complete cohort domains')
    verified = {}
    for row in held:
        bound = row['B']
        sources = pool(bound)
        need(sources == row['sources'], 'exhaustive source pool')
        need([r['source'] for r in row['trajectories']] == sources,
             'one retained trajectory per source')
        edges = {}
        for trace in row['trajectories']:
            states = trace['states']
            need(states and states[0] == trace['source'], 'source alignment')
            need(all(n > 0 for n in states) and len(set(states)) == len(states),
                 'positive distinct prefix')
            need(trace['repeat'] in states, 'actual cycle closure')
            for a, b in zip(states, states[1:] + [trace['repeat']]):
                need(step(a) == b, 'literal ordinary trajectory')
            for a, b in closed_records(states).items():
                need(a not in edges or edges[a] == b, 'deterministic records')
                edges[a] = b
        need(sorted(edges.items()) == [tuple(e) for e in row['edges']],
             'full retained record graph')
        need(sorted(edges) == row['record_vertices'], 'no omitted record vertex')
        peak = max(edges)
        need((len(sources), peak) == expected[bound], 'exact global sublevel maximum')
        need(peak == row['exact_largest_record'], 'retained peak')
        need(all(b == 0 or b in edges and a < b <= (3*a+1)//2
                 for a, b in edges.items()), 'closed native record graph')
        verified[bound] = edges
    certificates = data['source_cohort_certificates']
    need([r['B'] for r in certificates] == [32, 65536], 'two certificate domains')
    for row in certificates:
        bound = row['B']
        edges = verified[bound]
        need({int(k):v for k,v in row['edges'].items()} == edges,
             'certificate uses the complete cohort')
        peak = max(edges)
        modulus = 1 << peak.bit_length()
        need(row['N'] == row['constant'] == peak and row['modulus'] == modulus,
             'fixed source-dependent prices')
        need(row['pool'] == pool(bound), 'certificate pool')
        distance = {0:0}
        for n in sorted(edges, reverse=True):
            distance[n] = distance[edges[n]] + 1
        table = {int(k):v for k,v in row['rank_table'].items()}
        need(table == {n:distance[n]-n for n in edges}, 'sparse residue table')
        need(max(distance.values()) == row['max_distance'], 'distance coverage')
        need(all(v >= -peak for v in table.values()), 'global properness certificate')
        def weight(n):
            return 0 if n == 0 else n + peak + table.get(n % modulus, 0)
        for n,z in edges.items():
            need(weight(n) > weight(z) and weight(n) >= n,
                 'strict cohort descent')
            need(weight(n+modulus) == weight(n)+modulus,
                 'proper residue extension')
        need((len(edges), max(distance.values())) ==
             ((29,15) if bound == 32 else (168,17)), 'finite certificate dimensions')


def polynomial(coefficients, x):
    result = 0
    for c in reversed(coefficients):
        result = result*x + c
    return result


def signatures(data):
    primes = [2,3,5,7,11]
    polys = [[1,1],[5,1],[7,1],[10,1],[1,0,1],[-1,2],[17,-3,1]]
    need(data['primes'] == primes and data['polynomials'] == polys,
         'exact arithmetic feature set')
    word = 'A'*30 + 'B'
    need(data['word'] == word, 'prescribed literal word')
    center = Fraction(9*3**30 + 2**30, 3**32 - 2**33)
    need(str(center) == data['periodic_center'], 'primitive negative center')
    def signature(n):
        return [[valuation(polynomial(p,n),q) for p in polys] for q in primes]
    rows = data['frozen_signature_shadows']
    need([r['repetitions'] for r in rows] == [1,2,4,7], 'finite shadow domains')
    need([r['source_bits'] for r in rows] == [102,135,201,300], 'source witness sizes')
    residue_modulus = 128*9*5*7
    for row in rows:
        x = row['source']
        need(x > 0 and x.bit_length() == row['source_bits'], 'positive ordinary source')
        first = signature(x)
        need(first == row['signature'], 'retained exact signature')
        for p,k in row['prime_guards']:
            need((center.denominator*x + center.numerator) % p**k == 0,
                 'finite CRT source guard')
        for _ in range(row['repetitions']):
            for letter in word:
                start = x
                path = [x]
                for bit in ('1' if letter == 'A' else '011'):
                    need(x % 2 == int(bit), 'literal shortcut parity')
                    x = step(x)
                    path.append(x)
                need(x > start and max(path[:-1]) <= start, 'actual first-record edge')
            need(signature(x) == first and x % residue_modulus ==
                 row['source'] % residue_modulus, 'unchanged boundary signature')
        need(x == row['last'] and x > row['source'], 'strict real endpoint increase')
        need(row['record_count'] == 31*row['repetitions'], 'all record edges replayed')


def controls():
    x = 5
    values = [x]
    for _ in range(3):
        x = step(x, constant=-1)
        values.append(x)
    need(values == [5,7,10,5], 'positive minus-map cycle survives record closure')
    need(step(7,multiplier=5) == 18 > (3*7+1)//2, 'native exit envelope is specific')
    for multiplier,constant in [(3,-1),(5,1)]:
        for source in [6,14,62]:
            x = source
            literal = True
            for bit in '011':
                if x % 2 != int(bit):
                    literal = False
                    break
                x = step(x,multiplier,constant)
            need(not literal, 'native B domain must not transfer to control')


def diagnostics():
    expected = json.loads((BASE/'assets'/'diagnostics.json').read_text())
    output = BASE/'output'
    output.mkdir(exist_ok=True)
    for name in ['first_tests','record_minimum','finite_cuts','block_fuel','center_bank']:
        with (output/(name+'.log')).open('w') as log, contextlib.redirect_stdout(log):
            runpy.run_path(str(BASE/'util'/(name+'.py')),run_name='__main__')
        observed = json.loads((output/(name+'.json')).read_text())
        need(observed == expected[name], 'exact retained diagnostic witness: '+name)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    data = json.loads((BASE/'assets'/'certificates.json').read_text())
    for name, function in [('finite record recurrence',recurrence),
                           ('complete source cohorts and proper tables',lambda:cohorts(data)),
                           ('literal fixed-signature shadows',lambda:signatures(data)),
                           ('native controls',controls),
                           ('original-budget and switching diagnostics',diagnostics)]:
        try:
            function()
        except Exception as exc:
            check.check(name,False,str(exc))
        else:
            check.check(name,True)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())

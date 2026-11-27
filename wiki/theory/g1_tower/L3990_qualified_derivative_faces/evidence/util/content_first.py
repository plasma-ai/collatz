"""All relevant primes in a finite interval for the first derivative.
The whole modular polynomial is evaluated at e+1 points, degree <=e<p.
"""
from proof_checks import require, checker
import json, sys, math, time
from pathlib import Path
from flint import nmod_mat
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / 'wiki/theory/g1_tower/L3985_full_coefficient_content_test/evidence/util'))
import local_content as lc

def fasthead(K, p):
    C = 19
    t2 = 16
    out = [(C + t2) % p]
    for n in range(2 * K):
        d = 7 + 5 * n + n.bit_count() % 2
        g = 5 + n
        p3 = pow(3, d, p)
        p2 = pow(2, d, p)
        C = (p3 * C + t2 * (p3 - p2)) % p
        t2 = t2 * p2 * 2 % p
        A = pow(27, g, p)
        B = 23 * ((32 ** g - 27 ** g) // 5) % p
        C = (A * C + t2 * B) % p
        t2 = t2 * pow(32, g, p) % p
        if n % 2:
            k = (n + 1) // 2
            out.append((C + t2) * pow(pow(3, 16 * k * k + 37 * k, p), -1, p) % p)
    return out
for p in [5, 7, 11, 41, 113]:
    require(fasthead(12, p) == lc.heads(12, p), 'fasthead(12, p) == lc.heads(12, p)')
rows = []
Ns = [24, 32, 40]
bound = 200000
start = time.monotonic()
for p in lc.primes_up_to(bound):
    lam = pow(3, 32, p) * pow(pow(2, 40, p), -1, p) % p
    power = 1
    e = None
    for k in range(1, max(Ns)):
        power = power * lam % p
        if power == 1:
            e = k
            break
    if e is None:
        continue
    h = fasthead(2 * max(Ns), p)
    for N in Ns:
        if e >= N:
            continue
        G = [[pow(lam, i * j, p) for j in range(N)] for i in range(N)]
        vals = []
        for x in range(e + 1):
            val = int(nmod_mat(N, N, [G[i][j] * (27 * x + h[1 + i + j]) % p for i in range(N) for j in range(N)], p).det())
            vals.append(val)
            if val != vals[0]:
                break
        constant = len(set(vals)) == 1
        row = dict(N=N, p=p, e=e, first_values=vals, derivative_content=constant, full_content=constant and vals[0] == 0)
        rows.append(row)
        if constant:
            print(json.dumps(row), flush=True)
require(len(rows) == 294, 'all 294 finite prime/order pairs were tested')
candidates = [row for row in rows if row['derivative_content']]
require(
    [(row['N'], row['p'], row['first_values']) for row in candidates]
    == [(40, 5, [1, 1])],
    'the only derivative-content candidate is the nonzero constant at N=40, p=5',
)
require(not any(row['full_content'] for row in rows), 'no tested pencil has full content')
out = Path(__file__).resolve().parent.parent / 'output/content_first.json'
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(dict(bound=bound, rows=rows, seconds=time.monotonic() - start), indent=2) + '\n')
print('tested', len(rows), 'seconds', time.monotonic() - start, flush=True)
raise SystemExit(checker.finish())

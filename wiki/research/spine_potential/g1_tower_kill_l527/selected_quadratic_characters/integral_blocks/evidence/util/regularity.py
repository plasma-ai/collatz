"""Sparse fixed rational-source control and complete captured division price."""
from .common import need, ASSETS, OUTPUT
import json
import math
from pathlib import Path
from .lattice import Source, I_value, RHO, lg, lll, normal_basis, v2, wnorm

def controlled_source(C, n):
    c = [0] * n
    M = C
    B = 0
    j = 0
    cuts = []
    while B < n:
        gap = j + 1
        deposit = -M % 2 ** gap
        c[B] = deposit
        need(0 <= deposit < 2 ** gap, '0 <= deposit < 2 ** gap')
        M = 3 ** gap * ((M + deposit) // 2 ** gap)
        cuts.append((B, deposit, M))
        B += gap
        j += 1
    return (c, cuts, B)

def captured_quotient(A, C):
    n = max(map(len, A))
    U = [sum(((-C) ** j * A[j][a] for j in range(3) if a < len(A[j]))) for a in range(n)]
    R = []
    previous = 0
    for a in range(n - 1):
        need((U[a] + 3 * previous) % 2 == 0, '(U[a] + 3 * previous) % 2 == 0')
        current = (U[a] + 3 * previous) // 2
        R.append(current)
        previous = current
    need(U[-1] == -3 * previous, 'U[-1] == -3 * previous')
    u_norm = sum((abs(x) * RHO ** a for a, x in enumerate(U)))
    r_norm = sum((abs(x) * RHO ** a for a, x in enumerate(R)))
    need(4 * r_norm <= (n - 1) * u_norm, '4 * r_norm <= (n - 1) * u_norm')
    return R

def main():
    c, cuts, precision = controlled_source(3, 150)
    print('nonliteral sparse C3 first deposits', [(B, a) for B, a, _ in cuts[:7]], flush=True)
    need([c[k] for k in [0, 1, 3]] == [1, 2, 6], '[c[k] for k in [0, 1, 3]] == [1, 2, 6]')
    need(1 + sum(c[:4]) == 10, '1 + sum(c[:4]) == 10')
    src = Source(c, 3)
    results = []
    for m in [20, 32]:
        basis = lll(normal_basis(src, m), m)
        g = math.gcd(*(I_value(A, 3, m) for A in basis))
        need(g and v2(g) >= 2 * m - 2, 'g and v2(g) >= 2 * m - 2')
        row = dict(m=m, rank=len(basis), V=v2(g), max_LLL_log2=lg(max((wnorm(A) for A in basis))))
        row['room_lower'] = row['V'] - (m - 1) * math.log2(3) - row['max_LLL_log2']
        need(2 ** row['V'] <= 9 * 3 ** (m - 1) * max((wnorm(A) for A in basis)), "2 ** row['V'] <= 9 * 3 ** (m - 1) * max((wnorm(A) for A in basis))")
        results.append(row)
        print('fixed rational sparse source', json.dumps(row), flush=True)
    recs = json.loads((ASSETS / 'update_controls.json').read_text())
    count = 0
    for rec in recs:
        if rec['source'] == 'x27':
            for row in rec['cheap_input']:
                if row['captured']:
                    captured_quotient(row['form'], 28)
                    count += 1
    print('captured division weighted bound checked on', count, 'retained C28 forms')
    (OUTPUT / 'regularity.json').write_text(json.dumps(results, indent=2) + '\n')
if __name__ == '__main__':
    main()

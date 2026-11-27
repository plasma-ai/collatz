"""Short homogeneous relations with a free, paid constant coefficient.

This tests an alternative to bounding the covering radius of the entire
inhomogeneous kernel. No bounded-height existence assertion is assumed.
"""
from flint import fmpz_mat
from fractions import Fraction as F
from math import log2, gcd
from .sources import coefficients, shallow_coefficients
from .sources import logarithmic_coefficients, mod_evaluate
from .sources import sparse_bank
from .sources import v2
from .kernel import saturated_kernel
import json, sys, time
q = F(2, 3)

def source_for(kind):
    if kind == 'sparse_bank':
        return sparse_bank
    if kind == 'critical_log':
        return lambda n: logarithmic_coefficients(n, 0)
    if kind == 'subcritical_log':
        return lambda n: logarithmic_coefficients(n, 2)
    if kind == 'shallow':
        return shallow_coefficients
    return lambda n: coefficients(kind, n)

def short_relations(kind, L, J, N=None, block_size=None):
    N = 17 * L // 10 if N is None else N
    source = source_for(kind)
    cs = source(N)
    columns = list(range(L, J, -1)) + [0]
    n = len(columns)
    r = N - L
    started = time.monotonic()
    M = fmpz_mat([[cs[k - j] for k in range(L + 1, N + 1)] for j in columns])
    if block_size is None:
        H, T = M.hnf(transform=True)
        if not T * M == H:
            raise ValueError('Exact arithmetic obligation failed: T * M == H')
        rank = sum((any((H[i, j] for j in range(r))) for i in range(n)))
        ker = fmpz_mat([[int(T[i, j]) for j in range(n)] for i in range(rank, n)])
    else:
        ker = saturated_kernel(M, block_size)
        rank = n - ker.nrows()
    prebits = max((abs(int(z)).bit_length() for row in ker.tolist() for z in row))
    ker = ker.hnf()
    postbits = max((abs(int(z)).bit_length() for row in ker.tolist() for z in row))
    print(json.dumps(dict(stage='kernel', kind=kind, L=L, rank=rank, prebits=prebits, postbits=postbits, elapsed=time.monotonic() - started)), file=sys.stderr, flush=True)
    reduced = ker.lll()
    prec = 4 * N + 256
    eta = mod_evaluate(source(prec), prec)
    known_bank = -7 if kind in ('sparse_bank', 'digit_minus_seven') else -1 if kind == 'plus_cycle' else None
    if known_bank is not None:
        if not eta == known_bank % (1 << prec):
            raise ValueError('Exact arithmetic obligation failed: eta == known_bank % (1 << prec)')
    results = []
    control_roots = []
    zero_constant = 0
    for i in range(n - rank):
        row = [int(reduced[i, j]) for j in range(n)]
        if not row[-1]:
            zero_constant += 1
            if known_bank is None:
                continue
        if row[-1] < 0:
            row = [-a for a in row]
        A = [0] * (L + 1)
        for j, a in zip(columns, row):
            A[j] = a
        if not all((sum((A[j] * cs[k - j] for j in range(L + 1))) == 0 for k in range(L + 1, N + 1))):
            raise ValueError('Exact arithmetic obligation failed: all((sum((A[j] * cs[k - j] for j in range(L + 1))) == 0 for k in range(L + 1, N + 1)))')
        B = [sum((A[j] * cs[k - j] for j in range(k + 1))) for k in range(L + 1)]
        h = max((abs(a) for a in A))
        E = sum((abs(a) * q ** j for j, a in enumerate(A) if j)) / A[0] if A[0] else None
        a = int(3 ** L * sum((c * q ** j for j, c in enumerate(A))))
        b = int(3 ** L * sum((c * q ** j for j, c in enumerate(B))))
        g = gcd(a, b)
        W = int(3 ** L * sum(((abs(a) + abs(b)) * q ** j for j, (a, b) in enumerate(zip(A, B)))))
        residue = (a * eta - b) % (1 << prec)
        nu = v2(residue) if residue else None
        if E is not None and E < 1:
            if not a * b > 0:
                raise ValueError('Exact arithmetic obligation failed: a * b > 0')
        cost = log2(W)
        basic_contact = N + 1
        raw_margin = basic_contact - cost
        simple_guard = (L - J) * h * q ** (J + 1) < A[0]
        if simple_guard:
            if not (E is not None and E < 1):
                raise ValueError('Exact arithmetic obligation failed: E is not None and E < 1')
        result = dict(basis_index=i, A=A, B=B, constant=A[0], height=h, degree=L, variation_log2=log2(E) if E else None, near_constant=E is not None and E < 1, positive_pair=a * b > 0, simple_guard=simple_guard, exact_contact=nu, contact_at_least=prec if nu is None else nu, formal_contact=basic_contact, unprimitive_cost=cost, formal_raw_margin=raw_margin, exact_raw_margin=nu - cost if nu is not None else None, image=[a, b], image_content=g, bank_zero=known_bank is not None and known_bank * a - b == 0)
        if result['bank_zero']:
            control_roots.append(result)
        if A[0]:
            results.append(result)
    best = min(results, key=lambda row: row['unprimitive_cost']) if results else None
    guarded = [row for row in results if row['near_constant']]
    positive = [row for row in results if row['positive_pair']]
    return dict(kind=kind, L=L, J=J, N=N, rank=rank, dimension=n - rank, block_size=block_size, zero_constant_rows=zero_constant, nonzero_constant_rows=len(results), prebits=prebits, postbits=postbits, elapsed=time.monotonic() - started, best=best, bank_root_rows=control_roots, best_near_constant=min(guarded, key=lambda row: row['unprimitive_cost']) if guarded else None, best_positive=min(positive, key=lambda row: row['unprimitive_cost']) if positive else None)

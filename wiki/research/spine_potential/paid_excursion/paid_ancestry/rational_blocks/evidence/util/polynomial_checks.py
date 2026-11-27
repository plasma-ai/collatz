"""Exact finite native checks. All inputs are literal witnesses or formulas.
No finite test certifies an infinite survivor or a uniform asymptotic cost."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

def require(test, label):
    if not test:
        raise RuntimeError(label)

def solve(matrix, rhs, ncols):
    a = [[F(t) for t in row] + [F(b)] for row, b in zip(matrix, rhs)]
    pivots = []
    r = 0
    for j in range(ncols):
        k = next((k for k in range(r, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[r], a[k] = (a[k], a[r])
        div = a[r][j]
        a[r] = [t / div for t in a[r]]
        for k in range(len(a)):
            if k != r and a[k][j]:
                mul = a[k][j]
                a[k] = [t - mul * u for t, u in zip(a[k], a[r])]
        pivots.append(j)
        r += 1
        if r == len(a):
            break
    if any((not any(row[:ncols]) and row[-1] for row in a)):
        return None
    ans = [F(0)] * ncols
    for j, row in zip(pivots, a):
        ans[j] = row[-1]
    basis = []
    for f in range(ncols):
        if f in pivots:
            continue
        v = [F(0)] * ncols
        v[f] = F(1)
        for j, row in zip(pivots, a):
            v[j] = -row[f]
        basis.append(v)
    return (ans, basis)

def integerize(a):
    div = lcm(*(v.denominator for v in a))
    out = [int(div * v) for v in a]
    g = gcd(*out)
    return [v // g for v in out] if g else out

def poly_product_prefix(qs, word, N):
    return [sum((qs[j] * word[k - j] for j in range(min(k, len(qs) - 1) + 1))) for k in range(N)]

def evaluate(coeff, p, q, D):
    return sum((a * q ** j * p ** (D - j) for j, a in enumerate(coeff)))

def pade(word, D, s=1):
    N = len(word)
    cols = list(range(s, D + 1))
    matrix = [[word[k - j] if k >= j else 0 for j in cols] for k in range(D + 1, N)]
    rhs = [-word[k] for k in range(D + 1, N)]
    solved = solve(matrix, rhs, len(cols))
    if solved is None:
        return None
    ans, basis = solved
    qs = [F(1)] + [F(0)] * D
    for j, v in zip(cols, ans):
        qs[j] = v
    qs = integerize(qs)
    prod = poly_product_prefix(qs, word, N)
    require(all((v == 0 for v in prod[D + 1:])), 'formal order')
    return (qs, prod[:D + 1], len(basis))

def realize(word, p=9, q=8, r=0):
    modulus = q ** len(word)
    v = -sum(((r + e) * q ** j * pow(p, -j - 1, modulus) for j, e in enumerate(word))) % modulus
    return v or modulus

def replay(v, word, p=9, q=8, r=0):
    states = [v]
    for e in word:
        require((p * v + r + e) % q == 0, 'integer admission')
        v = (p * v + r + e) // q
        states.append(v)
    return states

def native(v, word, p, q, r):
    if p == 9:
        x, blocks, terminal = (2 * v - 5, ('110', '101'), lambda w: 2 * w - 5)
    elif p == 2187:
        x, blocks, terminal = (128 * v - 17, ('11110111000', '11110110100'), lambda w: 128 * w - 17)
    else:
        require((p, q, r) == (243, 128, 106), 'native parameters')
        x, blocks, terminal = (36 * (v + 1) - 5, ('1110110', '1101110'), lambda w: 36 * (w + 1) - 5)
    original = x
    require(x > 0, 'positive original')
    for e in word:
        for bit in map(int, blocks[e]):
            require(x % 2 == bit, 'literal native guard')
            x = (3 * x + 1) // 2 if bit else x // 2
    states = replay(v, word, p, q, r)
    require(x == terminal(states[-1]), 'literal terminal')
    if p == 243 and word:
        B_first = 251 if word[0] == 0 else 287
        require(F(243 * original + B_first + 640, 4608) == states[1] + 1, 'GE payment from literal original through actual first block')
    return (original, x)

def certificate(word, D, qs, ps, v, p=9, q=8, r=0):
    N = len(word)
    d = p - q
    z = d * v + r
    require(len(qs) <= D + 1 and len(ps) <= D + 1, 'paid degree')
    prod = poly_product_prefix(qs, word, N)
    require(all((prod[j] == (ps[j] if j < len(ps) else 0) for j in range(N))), 'complete formal certificate order')
    terminal_z = d * replay(v, word, p, q, r)[-1] + r
    F_beta = sum((F(e) * F(q, p) ** j for j, e in enumerate(word)))
    require(p * z + d * F_beta == F(q ** N * terminal_z, p ** (N - 1)), 'complete original and endpoint identity')
    Q, P = (evaluate(qs, p, q, D), evaluate(ps, p, q, D))
    A = p * z * Q + d * P
    H = max(map(abs, qs + ps))
    S = sum((q ** j * p ** (D - j) for j in range(D + 1)))
    require(A % q ** N == 0, 'source congruence')
    require(abs(A) <= H * (p * abs(z) + d) * S, 'paid height')
    if A:
        require(q ** N <= abs(A), 'integer lower bound')
    return dict(D=D, N=N, Q=Q, P=P, A=A, H=H, same_sign=Q * P >= 0 and Q != 0, common_zero=Q == P == 0, source_zero=A == 0, height_ratio=str(F(q ** N, H * (p * abs(z) + d) * S)), original_v=v, original_z=z, qs=qs, ps=ps)

def run():
    out = {}
    counts = []
    first_bad = None
    first_inconsistent = None
    first_live_bad = None
    for p, q, r in ((9, 8, 0), (2187, 2048, 0), (243, 128, 106)):
        count = inconsistent = opposite = zeros = 0
        for N in range(2, 8):
            D = N // 2
            for word in product((0, 1), repeat=N):
                v = realize(word, p, q, r)
                original, terminal = native(v, word, p, q, r)
                solution = pade(word, D)
                if solution is None:
                    inconsistent += 1
                    if first_inconsistent is None:
                        first_inconsistent = dict(word=list(word), D=D, original=original, terminal=terminal)
                    continue
                qs, ps, dimension = solution
                row = certificate(word, D, qs, ps, v, p, q, r)
                count += 1
                opposite += row['Q'] * row['P'] < 0
                zeros += row['source_zero']
                if row['Q'] * row['P'] < 0 and first_bad is None:
                    first_bad = row | dict(word=list(word), native_original=original, native_terminal=terminal)
                if p == 9 and row['Q'] * row['P'] < 0 and (first_live_bad is None):
                    lam, live = (F(1), True)
                    for e in word:
                        for bit in map(int, ('110', '101')[e]):
                            lam *= F(3 if bit else 1, 2)
                            live = live and lam >= 1
                    if live:
                        first_live_bad = row | dict(word=list(word), native_original=original, native_terminal=terminal)
        counts.append(dict(p=p, q=q, r=r, certificates=count, inconsistent=inconsistent, opposite_evaluations=opposite, source_zero=zeros))
    out['native_certificate_counts'] = counts
    out['first_opposite_sign'] = first_bad
    out['first_normalization_failure'] = first_inconsistent
    out['first_live_opposite_sign'] = first_live_bad
    word = (1, 0)
    out['common_zero'] = certificate(word, 1, [8, -9], [8, -9], 7)
    out['sharp_source_payment'] = certificate(word, 0, [1], [1], 7)
    out['positive_native_source_zero'] = certificate([0, 1], 1, [63, -71], [0, 63], 56)
    native(56, [0, 1], 9, 8, 0)
    v = 15872
    aa, bb = (9 * v * 729 + 512, 9 * v * 576)
    gg = gcd(aa, bb)
    qs = [bb // gg, 0, -aa // gg, 0]
    ps = [0, 0, 0, qs[0]]
    out['positive_live_source_zero'] = certificate([0, 0, 0, 1, 0], 3, qs, ps, v)
    prod = poly_product_prefix(qs, [0, 0, 0, 1, 0], 5)
    require(prod[:4] == ps and prod[4] == 0, 'live source-zero order')
    native(v, [0, 0, 0, 1, 0], 9, 8, 0)
    lam = F(1)
    for e in [0, 0, 0, 1, 0]:
        for bit in map(int, ('110', '101')[e]):
            lam *= F(3 if bit else 1, 2)
            require(lam >= 1, 'live source-zero coefficient')
    v0 = 3952696
    v = v0
    word = []
    while -9 * v % 8 in (0, 1):
        e = -9 * v % 8
        word.append(e)
        v = (9 * v + e) // 8
    replay(v0, word)
    native(v0, word, 9, 8, 0)
    rows = []
    for N in range(4, len(word) + 1):
        for D in range((N - 1) // 2, N - 1):
            for s in sorted({1, max(1, D // 2)}):
                solution = pade(word[:N], D, s)
                if solution is None:
                    rows.append(dict(N=N, D=D, s=s, consistent=False))
                else:
                    qs, ps, dim = solution
                    rows.append(certificate(word[:N], D, qs, ps, v0) | dict(s=s, consistent=True, kernel_dimension=dim))
    out['unchanged_source'] = dict(v=v0, m=2 * v0 - 5, word=word, terminal=v, failure_residue=v % 8, rows=rows)
    v = 1
    word = []
    for _ in range(81):
        e = -3 * v % 2
        word.append(e)
        v = (3 * v + e) // 2
    control = []
    for N in (9, 17, 33, 65, 81):
        D = (N - 1) // 2
        solution = pade(word[:N], D)
        if solution is None:
            control.append(dict(N=N, consistent=False))
        else:
            qs, ps, dim = solution
            control.append(certificate(word[:N], D, qs, ps, 1, 3, 2) | dict(consistent=True))
    out['positive_three_halves_control'] = control
    out['negative_cycle'] = certificate([1] * 16, 1, [1, -1], [1, 0], -1)
    delayed = []
    for N in range(5, 10):
        D, s = (N - 2, (N - 2) // 2)
        for word in product((0, 1), repeat=N):
            if pade(word, D, s) is None:
                v = realize(word)
                m, z = native(v, word, 9, 8, 0)
                delayed.append(dict(N=N, D=D, s=s, word=list(word), v=v, m=m, z=z))
                break
    out['delayed_failures'] = delayed

    def thue(n):
        return [j.bit_count() % 2 for j in range(n)]

    def lfsr(n):
        a = [1, 0, 0, 0, 0, 1]
        while len(a) < n:
            a.append(a[-6] ^ a[-1])
        return a[:n]
    constructed = []
    for tag, word in (('alternating64', [j % 2 for j in range(64)]), ('thue_morse64', thue(64)), ('lfsr64', lfsr(64)), ('single_late_one64', [0] * 63 + [1])):
        n = len(word) // 4
        solution = pade(word, 3 * n, n)
        record = dict(tag=tag, word=word, N=4 * n, D=3 * n, s=n, consistent=solution is not None)
        if solution is not None:
            qs, ps, dim = solution
            record['kernel_dimension'] = dim
            record['parameters'] = []
            for p, q, r in ((9, 8, 0), (2187, 2048, 0), (243, 128, 106)):
                v = realize(word, p, q, r)
                m, terminal = native(v, word, p, q, r)
                row = certificate(word, 3 * n, qs, ps, v, p, q, r)
                beta = F(q, p)
                C = qs[0]
                qerr = F(row['H']) * beta ** n / (1 - beta)
                tail = F((3 * n + 1) * row['H']) * beta ** (4 * n) / (1 - beta)
                first = next((j for j, e in enumerate(word) if e), None)
                sign_paid = C > 0 and qerr < F(C, 2) and (first is not None) and (tail < F(C, 2) * beta ** first)
                if sign_paid:
                    require(row['P'] > 0 and row['Q'] > 0, 'paid delayed signs')
                record['parameters'].append(row | dict(p=p, q=q, r=r, native_original=m, native_terminal=terminal, delayed_sign_sufficient=sign_paid, q_error_bound=str(qerr), tail_bound=str(tail)))
        constructed.append(record)
    out['delayed_fixed_ratio_first_tests'] = constructed
    from itertools import combinations

    def det(a):
        n = len(a)
        a = [list(row) for row in a]
        sign, old = (1, 1)
        for j in range(n - 1):
            k = next((k for k in range(j, n) if a[k][j]), None)
            if k is None:
                return 0
            if k != j:
                a[j], a[k] = (a[k], a[j])
                sign *= -1
            pivot = a[j][j]
            for r in range(j + 1, n):
                for c in range(j + 1, n):
                    v = a[r][c] * pivot - a[r][j] * a[j][c]
                    require(v % old == 0, 'Bareiss exact division')
                    a[r][c] = v // old
                a[r][j] = 0
            old = pivot
        return sign * a[-1][-1] if n else 1
    lattice = []
    tm = thue(40)
    for k in range(1, 6):
        g, count, saturated_at = (0, 0, None)
        columns = []
        for j in range(len(tm) - k + 1):
            columns.append(tm[j:j + k])
            for prev in combinations(range(j), k - 1):
                selected = [columns[t] for t in prev] + [columns[j]]
                matrix = [[col[i] for col in selected] for i in range(k)]
                g = gcd(g, abs(det(matrix)))
                count += 1
                if g == 1:
                    saturated_at = j + k
                    break
            if g == 1:
                break
        require(g == 1, 'finite TM lattice saturation')
        lattice.append(dict(k=k, prefix_length=saturated_at, gcd_of_minors=g, minors_checked=count))
    out['qualitative_lattice_first_tests'] = lattice
    return out

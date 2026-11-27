"""Canonical binary lifts, formal matching and positive-pole charge checks."""
import json
from .arithmetic import BASE, OUT, F, need
from .envelopes import step, v2
def data(w):
    c = a = 0
    for i, e in enumerate(w):
        if e == '1':
            a += 1
            c = 3 * c + 2 ** i
    return (len(w), a, c)

def parity_residue(w):
    t, a, c = data(w)
    return -c * pow(3 ** a, -1, 2 ** t) % 2 ** t

def formal_ratio():
    d = json.loads((BASE / 'dense_returns/evidence/assets/periodic_words.json').read_text())
    w, z = (d['input'], d['output'])
    L, A, C = data(w)
    ll, b, E = data(z)
    need(ll == L and b == A, 'structural_tests: ll == L and b == A')
    fixed_x = -F(C, 3 ** A - 2 ** L)
    fixed_y = -F(E, 3 ** A - 2 ** L)
    need(64 * fixed_y == 49 * fixed_x + 1, 'structural_tests: 64 * fixed_y == 49 * fixed_x + 1')
    n = 47
    m = 36
    need(64 * m == 49 * n + 1, 'structural_tests: 64 * m == 49 * n + 1')
    kx = n - fixed_x
    ky = m - fixed_y
    need(ky / kx == F(49, 64), 'structural_tests: ky / kx == F(49, 64)')
    need(fixed_x < 0 and fixed_y < 0, 'structural_tests: fixed_x < 0 and fixed_y < 0')
    need(m % 2 != int(z[0]), 'structural_tests: m % 2 != int(z[0])')
    return dict(length=L, weight=A, ratio=str(ky / kx), fixed_x_negative=True, fixed_y_negative=True, ordinary_placeholder=(n, m), literal_output_mismatch_at=0, scope='formal branch completions, not ordinary orbit completions')

def lift_J(tail, parity):
    """Find a full canonical J=113+5k with prescribed root bits after step 8.

    Each fixed parity of J supplies every binary tail. Bit lifting is done
    modulo powers of two; enormous values of 3**J are never materialized.
    """
    r = len(tail)
    modulus = 2 ** (r + 3)
    residue = parity_residue(tail)
    if parity:
        base = 113
        q = (136 * residue - 103) * pow(9, -1, modulus) % modulus
        prefix = '01000110'
    else:
        base = 118
        q = (136 * residue - 23) * pow(3, -1, modulus) % modulus
        prefix = '01000100'
    ell = 0
    for b in range(1, r + 1):
        mod = 2 ** (b + 3)
        if pow(3, 1 - (base + 10 * ell), mod) != q % mod:
            ell += 2 ** (b - 1)
        need(pow(3, 1 - (base + 10 * ell), mod) == q % mod, 'structural_tests: pow(3, 1 - (base + 10 * ell), mod) == q % mod')
    J = base + 10 * ell
    while J <= r + 8:
        J += 10 * 2 ** r
    k = (J - 113) // 5
    need(J == 113 + 5 * k and k >= 0 and (J % 2 == parity), 'structural_tests: J == 113 + 5 * k and k >= 0 and (J % 2 == parity)')
    word = prefix + tail
    mod = 2 ** len(word)
    value = (10 + 32 * pow(3, -J, mod)) * pow(17, -1, mod) % mod
    x = value
    got = ''
    for _ in word:
        got += str(x % 2)
        x = step(x)
    need(got == word, 'structural_tests: got == word')
    if r <= 5:
        beta = F(10 * 3 ** J + 32, 17 * 3 ** J)
        for e in word:
            need(beta.numerator % 2 == int(e), 'structural_tests: beta.numerator % 2 == int(e)')
            beta = (3 * beta + 1) / 2 if e == '1' else beta / 2
    L, A, _ = data(word)
    need(A < J, 'structural_tests: A < J')
    row = dict(J=J, k=k, tail=tail, prefix=prefix, weight=A, length=L, J_lowered_by=A, reset_not_yet_reached=True)
    if set(tail) == {'1'}:
        mod = 2 ** (r + 3)
        if parity:
            numerator = (239 * pow(3, J - 1, mod) + 9) % mod
        else:
            numerator = (159 * pow(3, J - 2, mod) + 1) % mod
        need(numerator == 0, 'structural_tests: numerator == 0')
        row['mixed_run_multiplier'] = str(F(3 ** r, 2 ** r))
    return row

def binomial_windows():
    rows = []
    for r in (1, 2, 3, 5, 8, 16, 32, 64, 128):
        for p in (0, 1):
            for word in ('1' * r, '0' * r, ('110' * ((r + 2) // 3))[:r], ('0100001' * ((r + 6) // 7))[:r]):
                rows.append(lift_J(word, p))
    return rows

def positive_poles():
    result = []
    for name in ('paid_expanding', 'nested_32', 'nested_64', 'nested_128', 'nested_256'):
        d = json.loads((OUT / (name + '.json')).read_text())
        count = 0
        longest = 0
        for row in d['runs']:
            c = F(row['pole0'])
            if c <= 0:
                continue
            L = row['L']
            cs = [c]
            odds = 0
            defect = F(1)
            for _ in range(L):
                e = c.numerator % 2
                if e:
                    defect *= 1 + 1 / (3 * c)
                    odds += 1
                c = (3 * c + 1) / 2 if e else c / 2
                cs.append(c)
            eps, M = (min(cs), max(cs))
            P = F(3 ** odds, 2 ** L)
            need(cs[-1] / cs[0] == P * defect, 'structural_tests: cs[-1] / cs[0] == P * defect')
            need(P <= M / eps * (3 * M / (3 * M + 1)) ** odds, 'structural_tests: P <= M / eps * (3 * M / (3 * M + 1)) ** odds')
            count += 1
            longest = max(longest, L)
        result.append(dict(name=name, positive_runs_checked=count, longest=longest))
    return result

def boundary_budget():
    rows = []
    for k in range(257):
        J = 113 + 5 * k
        Q = 3 ** J
        p = 10 * Q + 32
        A = N = 0
        excess = 1
        while not (Q == 1 and p + 17 <= 32 * excess):
            e = p % 2
            if Q > 1:
                if e:
                    Q //= 3
                    p = (p + 17 * Q) // 2
                    A += 1
                else:
                    p //= 2
            elif e:
                p = (3 * p + 17) // 2
                A += 1
                excess *= 3
            else:
                p //= 2
            N += 1
            need(N < 100000, 'structural_tests: N < 100000')
        need(32 * N - 7 * A > 0, 'structural_tests: 32 * N - 7 * A > 0')
        need(2 ** (32 * N - 7 * A) >= 3 ** (32 * A), 'structural_tests: 2 ** (32 * N - 7 * A) >= 3 ** (32 * A)')
        rows.append(dict(J=J, N=N, A=A, final_J=J - A))
    need(3 ** 384 < 2 ** 611, 'structural_tests: 3 ** 384 < 2 ** 611')
    need(3 ** 64 < 2 ** 103, 'structural_tests: 3 ** 64 < 2 ** 103')
    need(3 ** 56 < 2 ** 95, 'structural_tests: 3 ** 56 < 2 ** 95')
    need(3 ** 64 < 2 ** 259, 'structural_tests: 3 ** 64 < 2 ** 259')
    for r in (1, 2, 5, 12, 32):
        x, y = (206 * 2 ** r - 1, 2 ** r - 1)
        for _ in range(r):
            need(x % 2 == y % 2 == 1, 'structural_tests: x % 2 == y % 2 == 1')
            x, y = (step(x), step(y))
        need(x == 206 * 3 ** r - 1 and y == 3 ** r - 1, 'structural_tests: x == 206 * 3 ** r - 1 and y == 3 ** r - 1')
        need(206 * (y + 1) == x + 1, 'structural_tests: 206 * (y + 1) == x + 1')
        need(3 ** r > 2 ** r, 'structural_tests: 3 ** r > 2 ** r')
    return dict(alpha='7/32', canonical_resets=rows, named_macro_signs='strictly negative', common_odd_loop_sign='strictly positive at J=0', scope='finite reset grid and exact named loops; no global budget')

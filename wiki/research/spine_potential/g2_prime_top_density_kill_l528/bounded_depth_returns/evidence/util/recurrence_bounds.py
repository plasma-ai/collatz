"""Finite-state recurrence and first-defect determinant checks."""
import random
from fractions import Fraction as F
from .return_minors import Tape, words, det
from .checks import require

def solve(A, y):
    n = len(y)
    A = [[F(v) for v in row] + [F(y[i])] for i, row in enumerate(A)]
    for j in range(n):
        ix = next((i for i in range(j, n) if A[i][j]))
        A[j], A[ix] = (A[ix], A[j])
        p = A[j][j]
        A[j] = [v / p for v in A[j]]
        for i in range(n):
            if i != j:
                q = A[i][j]
                A[i] = [v - q * w for v, w in zip(A[i], A[j])]
    return [row[-1] for row in A]

def state_test(w, a, r, N, q):
    O = [0]
    for bit in w:
        O.append(O[-1] + bit)
    b = [F(1, 3 ** o) for o in O]
    require(all((b[j + r] == sum((q[i] * b[j + i] for i in range(r))) for j in range(a, a + N - r + 1))), 'all((b[j + r] == sum((q[i] * b[j + i] for i in range(r))) for j in range(a, a + N - r + 1)))')
    D = 1 << r - 1
    if N < r - 1 + D:
        return None
    seen = {}
    for j in range(a, a + D + 1):
        state = tuple((b[j + i] / b[j + r - 1] for i in range(r)))
        if state in seen:
            j0 = seen[state]
            p = j - j0
            require(j0 - a < D and p <= D, 'j0 - a < D and p <= D')
            require(all((w[t] == w[j0 + (t - j0) % p] for t in range(j0, a + N))), 'all((w[t] == w[j0 + (t - j0) % p] for t in range(j0, a + N)))')
            return dict(start=j0, period=p, length=a + N - j0)
        seen[state] = j
    raise AssertionError('finite-state repetition missing')

def finite_state_checks():
    rng = random.Random(1017)
    out = []
    for p in range(1, 7):
        for sample in range(12):
            u = [rng.randrange(2) for _ in range(p)]
            w = (u * 400)[:600]
            q = [F(1, 3 ** sum(u))] + [F(0)] * (p - 1)
            for a in (0, 3, 11):
                result = state_test(w, a, p, 150, q)
                require(result, 'result')
                out.append(result)
    return len(out)

def defect_checks():
    rows = []
    for name in ('fixed_p5', 'quadratic', 'excursions', 'integer_27', 'integer_101'):
        tape = Tape(words(800)[name])
        D, W = tape.integral_h(150)
        n = tape.residue(180)
        h = [F(D * (n + 1) + v, D) for v in W]
        O = tape.O
        b = [F(1, 3 ** o) for o in O]
        c = [(1 - tape.w[t]) * b[t] for t in range(len(tape.w))]
        for m in range(1, 13):
            A = [[h[i + j] for j in range(m)] for i in range(m)]
            H = det([[D * (n + 1) + W[i + j] for j in range(m)] for i in range(m)])
            if not H:
                continue
            q = solve(A, [h[i + m] for i in range(m)])
            e = [h[j + m] - sum((q[k] * h[j + k] for k in range(m))) for j in range(150 - m)]
            require(all((not v for v in e[:m])), 'all((not v for v in e[:m]))')
            first = next((j for j in range(m, len(e)) if e[j]), None)
            if first is None:
                continue
            J = first
            qq = [q[k] * F(2 ** k, 2 ** m) for k in range(m)]
            for j in range(J - 1):
                require(c[j + m] == sum((qq[k] * c[j + k] for k in range(m))), 'c[j + m] == sum((qq[k] * c[j + k] for k in range(m)))')
                require(3 * b[j + m + 1] - b[j + m] == sum((qq[k] * (3 * b[j + k + 1] - b[j + k]) for k in range(m))), '3 * b[j + m + 1] - b[j + m] == sum((qq[k] * (3 * b[j + k + 1] - b[j + k]) for k in range(m)))')
            qb = [F(0)] * (m + 1)
            qb[m] = F(1, 3)
            for k in range(m):
                qb[k + 1] += qq[k]
                qb[k] -= qq[k] / 3
            N = J + m - 1
            state = state_test(tape.w, 0, m + 1, N, qb)
            next_s = J + 1
            expected = (-1) ** ((J - m) * (J - m + 1) // 2) * F(H, D ** m) * e[J] ** (J - m + 1)
            got = F(det([[D * (n + 1) + W[i + j] for j in range(next_s)] for i in range(next_s)]), D ** next_s)
            require(got == expected and got, 'got == expected and got')
            rows.append(dict(source=name, m=m, first_residual=J, next_size=next_s, b_order=m + 1, b_window=N, repeated_state=state))
    return rows

"""Original-source forward/backward rows with explicit multiplier cancellation."""

from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import random
import sys

UTIL = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
sys.path.append(str(UTIL))
from energy_tests import literal_data


def need(b, message):
    if not b:
        raise RuntimeError(message)


def solve(A, b):
    n = len(A)
    M = [[F(x) for x in r] + [F(v)] for r, v in zip(A, b)]
    need(all(len(r) == n + 1 for r in M), 'square exact system')
    for j in range(n):
        pivot = next((i for i in range(j, n) if M[i][j]), None)
        if pivot is None:
            return None
        M[j], M[pivot] = M[pivot], M[j]
        z = M[j][j]
        M[j] = [x / z for x in M[j]]
        for i in range(n):
            if i != j and M[i][j]:
                z = M[i][j]
                M[i] = [x - z * y for x, y in zip(M[i], M[j])]
    return [r[-1] for r in M]


def identity_tests():
    rng = random.Random(0)
    count = 0
    for m in (27, 31, 63728127, -5, -17):
        X, O, lam, gamma, hs = literal_data(m, 3, 32)
        b = [(gamma[j + 1] - gamma[j]) * 3 ** O[j + 1] / 16**j for j in range(32)]
        need(all(v.denominator == 1 for v in b), 'integer literal carries')
        for _ in range(20):
            J = rng.randrange(0, 8)
            K = rng.randrange(1, 12)
            js = list(range(J, J + K + 1))
            c = [rng.randrange(-50, 51) for j in js]
            S = sum(v * X[j] for v, j in zip(c, js))
            P = sum(v * lam[j] for v, j in zip(c, js))
            Bs = [
                sum(
                    (
                        v * b[j - k] * 3 ** (O[j] - O[j - k + 1])
                        for v, j in zip(c, js)
                        if j >= k
                    ),
                    F(0),
                )
                for k in range(1, J + K + 1)
            ]
            need(
                S == m * P + sum((v / 16**k for k, v in enumerate(Bs, 1)), F(0)),
                'backward identity BI',
            )
            if S:
                beta = [F(v) * lam[j] / S for v, j in zip(c, js)]
                for k, B in enumerate(Bs, 1):
                    need(
                        B
                        == S
                        * 16**k
                        * sum(
                            (v * hs[j - k] for v, j in zip(beta, js) if j >= k), F(0)
                        ),
                        'right-shift identification',
                    )
            count += 1
    return count


def certificate(m, h, s, J):
    K = h + s + 1
    N = h + J + K
    X, O, lam, gamma, hs = literal_data(m, 3, N + 1)
    js = list(range(J, J + K + 1))
    A = [[gamma[j] for j in js], [F(1) for j in js]]
    A.extend([[hs[i + j] for j in js] for i in range(h)])
    A.extend([[hs[j - k] if j >= k else F(0) for j in js] for k in range(1, s + 1)])
    beta = solve(A, [1] + [0] * (len(A) - 1))
    if beta is None:
        return dict(m=m, h=h, s=s, J=J, K=K, feasible=False)
    raw = [v / lam[j] for v, j in zip(beta, js)]
    D = lcm(*(v.denominator for v in raw))
    c = [int(D * v) for v in raw]
    content = gcd(*c)
    c = [v // content for v in c]
    S = sum(v * X[j] for v, j in zip(c, js))
    P = sum(v * lam[j] for v, j in zip(c, js))
    need(
        S != 0 and P == 0,
        'same nonzero original source and canceled homogeneous multiplier',
    )
    r = min(O[j] - O[j - s] for j in js)
    divisor = 16**h * 3**r
    need(S % divisor == 0, 'simultaneous binary and ternary divisibility of one scalar')
    need(
        all(sum(v * hs[i + j] for v, j in zip(beta, js)) == 0 for i in range(h)),
        'all forward rows',
    )
    need(
        all(sum(v * hs[j - k] for v, j in zip(beta, js)) == 0 for k in range(1, s + 1)),
        'all backward rows',
    )
    need(sum(v * gamma[j] for v, j in zip(beta, js)) == 1, 'normalized actual source')
    need(sum(beta) == 0, 'homogeneous cancellation equals zero beta mass')
    # Genuine admission by this original through the complete last endpoint.
    x = m
    la = F(1)
    live = True
    for _ in range(4 * N):
        e = x % 2
        x = (3 * x + 1) // 2 if e else x // 2
        la *= F(3 if e else 1, 2)
        live = live and la >= 1
    need(x == X[N], 'last physical endpoint')
    return dict(
        m=m,
        h=h,
        s=s,
        J=J,
        K=K,
        feasible=True,
        forward_height=h,
        ternary_exponent=r,
        integer_vector=c,
        actual_source=S,
        guaranteed_divisor=divisor,
        source_quotient=S // divisor,
        source_bits=abs(S).bit_length(),
        coefficient_bits=max(abs(v).bit_length() for v in c),
        critical_norm=str(sum(abs(v) for v in beta)),
        terminal_step=4 * N,
        endpoint=x,
        all_paid_states_live=live,
    )


def main():
    count = identity_tests()
    cases = [
        (27, 1, 1, 1),
        (31, 1, 1, 1),
        (27, 3, 2, 2),
        (31, 3, 2, 2),
        (63728127, 4, 3, 3),
        (-5, 1, 1, 1),
        (-17, 3, 2, 2),
    ]
    out = dict(identity_tests=count, certificates=[certificate(*c) for c in cases])
    return out

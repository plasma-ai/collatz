"""Exact first tests of corrected tail, even carries, and full Schur update.

Finite evidence only. No finite test is an asymptotic supplier.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

UTIL = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
sys.path.append(str(UTIL))
from energy_tests import states, literal_data
from biadic import solve


def need(b, message):
    if not b:
        raise RuntimeError(message)


def orbit(m, N, a=3):
    x = [m]
    lam = [F(1)]
    odds = []
    for _ in range(N):
        e = x[-1] % 2
        odds.append(e)
        x.append((a * x[-1] + 1) // 2 if e else x[-1] // 2)
        lam.append(lam[-1] * F(a if e else 1, 2))
    return x, lam, odds


def phases(v):
    v = sorted(set(x % 1 for x in v))
    gaps = [v[i + 1] - v[i] for i in range(len(v) - 1)] + [1 + v[0] - v[-1]]
    return 1 - max(gaps)


def native_tail(m, H):
    x, lam, eps = orbit(m, H)
    sigma = next((i for i in range(1, H + 1) if lam[i] < 1), H + 1)
    N = 4 * (min(H, sigma - 1) // 4)
    # Minimal full-tail constant when the displayed word is followed by all odds.
    A = F(x[N] + 1) / lam[N]
    c = [A * lam[u] - x[u] for u in range(N + 1)]
    need(all(v >= 1 for v in c), 'all-odd completion gives c >= 1')
    need(all(c[u] >= 2 for u in range(N) if eps[u] == 0), 'even branch requires c >= 2')
    need(c[-1] == 1, 'terminal tail and its cost retained')
    for u in range(N):
        need(
            c[u + 1] == (3 * c[u] - 1) / 2 if eps[u] else c[u + 1] == c[u] / 2,
            'corrected offset recurrence',
        )
    partial = F(m + 1)
    for u in range(N):
        if not eps[u]:
            partial += 1 / lam[u]
    need(partial == A, 'even-increment source normalization')
    maxima = max((lam[u] / (u + 1), u) for u in range(0, N + 1, 4))
    return dict(
        m=m,
        H=H,
        N=N,
        sigma=sigma if sigma <= H else None,
        source_constant=str(A),
        max_offset=str(max(c)),
        fraction_span=str(phases(c)),
        maximizing_u=maxima[1],
        exact_optimum_exponential=str(maxima[0]),
    )


def greedy_shadow(N=256):
    c = [F(5, 4)]
    lam = [F(1)]
    eps = []
    # This selects branches by a real threshold, not by integer parity.
    for u in range(N):
        e = int(c[-1] < 2)
        eps.append(e)
        c.append((3 * c[-1] - 1) / 2 if e else c[-1] / 2)
        lam.append(lam[-1] * F(3 if e else 1, 2))
        need(1 < c[-1] < F(5, 2), 'invariant compact real interval')
        need(
            c[-1].denominator == 2 ** (u + 3), 'strictly increasing dyadic denominator'
        )
        need(lam[-1] >= 1, 'formal coefficient survival')
    Gamma = F(27) + c[0]
    x = [Gamma * l - v for l, v in zip(lam, c)]
    for u, e in enumerate(eps):
        need(
            x[u + 1] == (3 * x[u] + 1) / 2 if e else x[u + 1] == x[u] / 2,
            'same literal affine branch with fixed positive original',
        )
    fail = next(u for u in range(N) if x[u].denominator != 1 or x[u] % 2 != eps[u])
    need(fail == 2, 'formal tape is not admitted by m27')
    # Both positive carry representations, and a certified real tail remainder.
    odd_sum = sum((F(1, 3) / lam[u] for u in range(N) if eps[u]), F(0))
    even_sum = sum((1 / lam[u] for u in range(N) if not eps[u]), F(0))
    need(odd_sum + c[N] / lam[N] == c[0], 'odd mass plus exact remainder')
    need(even_sum + (c[N] - 1) / lam[N] == c[0] - 1, 'even mass plus exact remainder')
    need(len(set(c)) == N + 1, 'no repeated real state in the finite test')
    need(
        phases(c[:4]) == F(19, 32),
        'first four fractional parts already lack narrow confinement',
    )
    return dict(
        initial_offset='5/4',
        original=27,
        source_constant=str(Gamma),
        steps=N,
        first_admission_failure=fail,
        first_word=''.join(map(str, eps[:80])),
        min_offset=str(min(c)),
        max_offset=str(max(c)),
        first_four_circular_span='19/32',
        circular_fraction_span=str(phases(c)),
        final_lambda=str(lam[-1]),
        tail_remainder=str(c[-1] / lam[-1]),
        final_state_denominator=x[-1].denominator,
    )


def schur(m, h, K, Knew, a=3):
    old_summary, old = states(m, a, h, K)
    new_summary, new = states(m, a, h + 1, Knew)
    need(old[h]['feasible'] and new[h + 1]['feasible'], 'Schur test is feasible')
    d = old[h]['source_reserve']
    dw = new[h]['source_reserve']
    dn = new[h + 1]['source_reserve']
    release = dw - d
    drop = dw - dn
    P = max(F(0), 1 / dn - 1 / d)
    need(release >= 0 and drop >= 0, 'separate row and column projection masses')
    need(
        P == max(F(0), drop - release) / (d * dn), 'full simultaneous Schur comparison'
    )
    X, O, lam, gamma, hs = literal_data(m, a, h + Knew + 2)
    border = {}
    if Knew == K + 1:
        M = [
            [
                sum((hs[i + j] * hs[k + j] / (j + 1) ** 2 for j in range(K + 1)), F(0))
                for k in range(h)
            ]
            for i in range(h)
        ]
        rhs = [
            sum((hs[i + j] * gamma[j] / (j + 1) ** 2 for j in range(K + 1)), F(0))
            for i in range(h)
        ]
        pred = solve(M, rhs)
        need(pred is not None, 'old carry rows are independent in bordered test')
        v = [hs[i + K + 1] for i in range(h)]
        inverse_v = solve(M, v)
        w = F(1, (K + 2) ** 2)
        residual = gamma[K + 1] - sum(x * y for x, y in zip(pred, v))
        leverage = w * sum(x * y for x, y in zip(v, inverse_v))
        need(
            release == w * residual**2 / (1 + leverage),
            'one-column Schur complement with full source',
        )
        border = dict(
            source_prediction_residual=str(residual), column_leverage=str(leverage)
        )
    # For a=5 the correct shift is 1/(a-2), not 1.
    shift = F(1, a - 2)
    hp = [hs[i] + shift * (1 / lam[i + 1] - 1 / lam[i]) for i in range(len(hs))]
    need(
        all(v >= 0 for v in hp),
        'complementary literal carries retain native multiplier',
    )
    I = sum((hs[h + j] / (j + 1) ** 2 for j in range(Knew + 1)), F(0))
    Ip = sum((hp[h + j] / (j + 1) ** 2 for j in range(Knew + 1)), F(0))
    return dict(
        m=m,
        multiplier=a,
        h=h,
        K=K,
        new_K=Knew,
        positive_charge=str(P),
        old_carry=str(I),
        even_carry=str(Ip),
        combined_ratio=str(P / (I + Ip)) if I + Ip else None,
        combined_ratio_float=float(P / (I + Ip)) if I + Ip else None,
        old_projection=str(d),
        column_projection_gain=str(release),
        row_projection_loss=str(drop),
        new_projection=str(dn),
        old_source=old_summary['actual_source'],
        new_source=new_summary['actual_source'],
        old_vector=old_summary['integer_vector'],
        new_vector=new_summary['integer_vector'],
        terminal_step=4 * (h + 1 + Knew),
        endpoint=new_summary['endpoint'],
        border=border,
    )


def literal_alphabet():
    answer = []
    for word in product((0, 1), repeat=4):
        # Compute the affine numerator directly, preserving chronological bits.
        p = 1
        b = 0
        q = 1
        for e in word:
            b = (3 * b + q) if e else b
            p *= 3 if e else 1
            q *= 2
        bp = b + 16 - p
        need(bp >= 0, 'even carry alphabet is nonnegative')
        need((bp == 0) == all(word), 'only all-odd block has no even carry')
        answer.append(dict(word=''.join(map(str, word)), p=p, b=b, bplus=bp))
    return answer


def main():
    cases = [(m, H) for m in (27, 31) for H in (22, 55, 100)]
    cases += [(63728127, H) for H in (100, 375, 800)]
    cases += [(2**22 - 1, 21), (2**55 - 1, 54)]
    ans = dict(
        native=[native_tail(*case) for case in cases],
        shadow=greedy_shadow(),
        alphabet=literal_alphabet(),
        schur=[
            schur(31, 5, 6, 6),
            schur(31, 5, 6, 7),
            schur(27, 5, 7, 8),
            schur(63728127, 10, 18, 19),
            schur(63728127, 16, 24, 25),
            schur(7, 5, 7, 8, a=5),
        ],
    )
    return ans

"""Exact rational block reconstruction and signed pairing."""

from fractions import Fraction as F
from local_cost import numerator as rho
from checking import require


def blocks_family(H, k):
    ns = [3 * H + i % 3 for i in range(k)]
    t = sum(ns)
    a = (3**t).bit_length()
    cum = prev = 0
    As = []
    for n in ns:
        cum += n
        end = a * cum // t
        As.append(end - prev)
        prev = end
    words = []
    for i, (n, A) in enumerate(zip(ns, As)):
        p = [1] * (n - 1)
        f = H // 2 + i % 2
        s = f + H + i % 3 + 1
        p[f] = 2
        p[s] = 2
        words.append(p + [A - sum(p)])
    return (ns, As, words, t, a)


def block_start_values(H, ns, As, Rs):
    """Exact X_i, Y_i, U_i at block starts from the closed rational source."""
    B = 2**H
    c = B - 1
    k = len(ns)
    lam = [F(3**n, 2**A) for n, A in zip(ns, As)]
    beta = F(1)
    for l in lam:
        beta *= l
    s_off = F(0)
    u_off = F(0)
    s_mul = F(1)
    u_mul = F(1)
    for i in range(k):
        s_off = lam[i] * s_off + F(Rs[i], 2 ** As[i])
        s_mul *= lam[i]
        u_off = -lam[i] * u_off + F(c * Rs[i], 2 ** As[i])
        u_mul *= -lam[i]
    sig0 = s_off / (1 - s_mul)
    U0 = u_off / (1 - u_mul)
    sig = [sig0]
    U = [U0]
    for i in range(k - 1):
        sig.append(lam[i] * sig[-1] + F(Rs[i], 2 ** As[i]))
        U.append(F(c * Rs[i], 2 ** As[i]) - lam[i] * U[-1])
    X = [((B + 1) * s + u) / 2 for s, u in zip(sig, U)]
    Y = [((B + 1) * s - u) / (2 * B) for s, u in zip(sig, U)]
    return (lam, beta, sig, U, X, Y)


def paired(H, ns, As, Rs, lam, beta, U, j):
    k = len(ns)
    Lam = [F(1)] * (k + 1)
    for m in range(k - 1, 0, -1):
        Lam[m] = lam[(j + m) % k] * Lam[m + 1]
    Sig = F(0)
    for m in range(1, k - 1, 2):
        i = (j + m) % k
        Sig += Lam[m + 1] * F(Rs[i], 2 ** As[i])
    star = sum((U[(j + m) % k] * Lam[m] for m in range(1, k + 1)))
    return (Sig, star, Lam)


def family_test(H, k):
    ns, As, words, t, a = blocks_family(H, k)
    Rs = [rho(w) for w in words]
    B = 2**H
    c = B - 1
    lam, beta, sig, U, X, Y = block_start_values(H, ns, As, Rs)
    require(beta == F(3**t, 2**a), 'beta == F(3 ** t, 2 ** a)')
    for j in range(k):
        Sig, star, Lam = paired(H, ns, As, Rs, lam, beta, U, j)
        require(
            (1 - beta) * (c * Y[j] + U[j]) == F(B + 1, B) * star,
            '(1 - beta) * (c * Y[j] + U[j]) == F(B + 1, B) * star',
        )
        lhs = B * c * (1 - beta) * Y[j]
        rhs = (1 + B * beta) * U[j] + (B + 1) * c * Sig
        require(lhs == rhs, 'lhs == rhs')


def minimum_obstruction():
    H, k = 37, 41
    ns, totals, words, t, a = blocks_family(H, k)
    nums = [rho(word) for word in words]
    gains, beta, sigmas, differences, xs, ys = block_start_values(H, ns, totals, nums)
    require((t, a) == (4591, 7277), 'two-defect rational word totals')
    require(all(y > 48 for y in ys), 'rational returned minima exceed 48')
    require(
        all(x > y for x, y in zip(xs, ys)),
        'ordinary pairs have the asserted orientation',
    )
    require(min(range(k), key=lambda j: ys[j]) == 0, 'minimum is block zero')
    require(gains[0] > F(19, 10), 'edge at rational minimum expands')
    require(ys[1] / ys[0] > F(19, 10), 'next rational returned value grows')
    require(
        differences[0].denominator > 1,
        'counterexample is not an integer difference walk',
    )
    family_test(H, k)

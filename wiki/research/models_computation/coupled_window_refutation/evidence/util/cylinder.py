"""Exact least-residue form of a complete coupled-window certificate."""

from fractions import Fraction
from guard import require
from probe import advance, inspect


def cylinder(word):
    A, C = [0], 0
    for a in word:
        require(isinstance(a, int) and a >= 1, 'positive integral valuation')
        C = 3 * C + (1 << A[-1])
        A.append(A[-1] + a)
    N, E = len(word), A[-1]
    modulus = 1 << (E + 1)
    residue = ((1 << E) - C) * pow(3**N, -1, modulus) % modulus
    require(residue > 0 and residue % 2 == 1, 'positive odd cylinder residue')
    ns = [residue]
    for a in word:
        n, actual = advance(ns[-1])
        require(actual == a, 'least residue realizes every prescribed valuation')
        ns.append(n)
    require((ns[-1] << E) == 3**N * residue + C, 'affine identity')
    return residue, ns, A


def criterion(word, j, T):
    m, ns, A = cylinder(word)
    V = len(word) - 1
    require(0 <= j < T <= V, 'ordered window indices')
    w = [19 * i - 10 * a for i, a in enumerate(A)]
    mu0 = max(w[: j + 1])
    mu1 = max(w[1 : T + 1])
    muT = max(w[T : V + 1])
    args = [i - T for i in range(T, V + 1) if w[i] == muT]
    domain = word[0] == 1 and min(ns[: T + 1]) >= 33
    h0 = 2 ** A[j] <= m**8 < 2 ** A[j + 1]
    h1 = 2 ** (A[T] - 1) <= ns[1] ** 8 < 2 ** (A[T + 1] - 1)
    hy = 2 ** (A[V] - A[T]) <= ns[T] ** 8 < 2 ** (A[V + 1] - A[T])
    positive_x = mu1 > mu0
    gain_failure = muT - mu0 > 3 * T
    shell = 2 ** max(0, A[T] - 6) <= m**8 < 2 ** A[T]
    # AT >= H(m)+1 >= 41 in the stated domain, so no negative shell power.
    if domain and h0 and h1 and hy and positive_x:
        require(A[T] >= 41 and shell, 'positive-defect horizon shell')
    return dict(
        m=m,
        N=len(word),
        E=A[-1],
        A_T=A[T],
        j=j,
        T=T,
        V=V,
        domain=domain,
        old_horizon=h0,
        shifted_horizon=h1,
        endpoint_horizon=hy,
        word_record_increment_positive=positive_x,
        word_gain=muT - mu0,
        word_gain_failure=gain_failure,
        shell=shell,
        u=args[0],
        u_last=args[-1],
        counterexample=domain and h0 and h1 and hy and positive_x and gain_failure,
    )


def from_start(n):
    p = inspect(n)
    N = p['T'] + p['Jy'] + 1
    word, q = [], n
    for _ in range(N):
        q, a = advance(q)
        word.append(a)
    require(p['J'] < p['T'], 'fixture has a moving window')
    return criterion(word, p['J'], p['T'])


def fixtures():
    q = Fraction(629939303301171361891, 420491770248316829)
    rational_word = from_start(q)
    require(
        rational_word['N'] == 196 and rational_word['E'] == 292,
        'full rational window plus its exit valuation',
    )
    require(
        not rational_word['shell'] and not rational_word['counterexample'],
        'rational word has no integer retaining the window configuration',
    )
    coarse = from_start(52832768957887423)
    require(coarse['m'] == 52832768957887423, 'actual integer is least residue')
    for key in (
        'domain',
        'old_horizon',
        'shifted_horizon',
        'endpoint_horizon',
        'word_record_increment_positive',
        'shell',
    ):
        require(coarse[key], 'integer cylinder preserves ' + key)
    require(
        coarse['word_gain'] == 539 and not coarse['word_gain_failure'],
        'coarse failure survives the arithmetic sieve but satisfies G3',
    )
    return dict(rational_word=rational_word, integer_word=coarse)

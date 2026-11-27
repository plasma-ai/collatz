"""Exact full-word arithmetic for compensation evidence.

All inputs are complete exponent words. No free sum or difference numerator
is accepted. Failed checks raise even under python -O.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def v2(value):
    need(value != 0, "valuation of zero is undefined")
    value = abs(value)
    return (value & -value).bit_length() - 1


def numerator(word, p=3):
    value = total = 0
    for exponent in word:
        value = p * value + (1 << total)
        total += exponent
    return value


def signed_num(word, flags, p=3):
    value = total = 0
    for j, exponent in enumerate(word):
        sign = -1 if j in flags else 1
        value = sign * (p * value - (1 << total))
        total += exponent
    return value


def period(word):
    length = len(word)
    for d in range(1, length + 1):
        if length % d == 0 and all(word[i] == word[i % d] for i in range(length)):
            return d
    raise ArithmeticError("no period")


def compositions(total, length):
    for cuts in combinations(range(1, total), length - 1):
        edges = (0,) + cuts + (total,)
        yield [edges[i + 1] - edges[i] for i in range(length)]


def literal_word(H, word, flags):
    rows = [[], []]
    side = 0
    for j, exponent in enumerate(word):
        reverse = j in flags
        rows[side].append(exponent + H if reverse else exponent)
        rows[1 - side].append(exponent - H if reverse else exponent)
        side ^= reverse
    return rows[0] + rows[1]


def initial_pair(H, word, flags, p=3):
    need(H > 0 and word and min(word) > 0, "positive height and exponents")
    need(len(flags) % 2 == 1 and all(0 <= j < len(word) for j in flags),
         "odd admissible reversal set")
    need(all(word[j] > H for j in flags), "every reversed literal exponent positive")
    B = 1 << H
    X, Y = 1 << sum(word), p ** len(word)
    need(X > Y, "positive complete gain denominator")
    S = F((B + 1) * numerator(word, p), X - Y)
    W = F((B - 1) * signed_num(word, flags, p), X + Y)
    return S, W, (S + W) / 2, (S - W) / (2 * B)


def ordinary_source(H, gamma, flags, forcing=None, p=3):
    """Reconstruct beta=gamma^2 at its minimum forcing, or a prescribed one."""
    word = gamma * 2
    B = 1 << H
    S, W, ell, sigma = initial_pair(H, word, flags, p)
    minimal = lcm(ell.denominator, sigma.denominator)
    need(minimal % 2 == 1, "minimum forcing is odd")
    f = minimal if forcing is None else forcing
    need(f > 0 and f % 2 == 1, "positive odd forcing")
    if f % minimal:
        return None
    S, W = f * S, f * W
    need(S.denominator == W.denominator == 1, "initial integral sum and difference")
    S, W = int(S), int(W)
    S0, W0 = S, W
    pairs, sums, differences = [], [], []
    for j, a in enumerate(word):
        ell, rem1 = divmod(S + W, 2)
        sigma, rem2 = divmod(S - W, 2 * B)
        need(rem1 == rem2 == 0 and ell % 2 == sigma % 2 == 1,
             "all inverse phases odd integral")
        need(0 < sigma < ell < B * B * sigma, "positive inverse cone")
        pairs.append((ell, sigma))
        sums.append(S)
        differences.append(W)
        reverse = j in flags
        ae, ass = (a + H, a - H) if reverse else (a, a)
        el2, er = divmod(p * ell + f, 1 << ae)
        si2, sr = divmod(p * sigma + f, 1 << ass)
        need(er == sr == 0 and el2 % 2 == si2 % 2 == 1,
             "every literal exponent is its exact valuation")
        if reverse:
            el2, si2 = si2, el2
        S, rem1 = divmod(p * S + f * (B + 1), 1 << a)
        W, rem2 = divmod((-1 if reverse else 1) * (p * W - f * (B - 1)), 1 << a)
        need(rem1 == rem2 == 0 and (S, W) == (el2 + B * si2, el2 - B * si2),
             "literal and paired transports agree")
    need((S, W) == (S0, W0), "full source closure")
    n, A = len(gamma), sum(gamma)
    X, Y = 1 << A, p ** n
    D, M = X - Y, X * X + Y * Y
    literal = literal_word(H, word, flags)
    return dict(f=f, minimal_forcing=minimal, D=D, M=M,
                P=numerator(gamma, p), K=signed_num(word, flags, p),
                qD=D // gcd(D, f * (B + 1)), qM=M // gcd(M, f * (B - 1)),
                pairs=pairs, S=sums, W=differences, literal=literal,
                minimum=min(x for pr in pairs for x in pr),
                maximum=max(x for pr in pairs for x in pr), period=period(literal))


def rational_source(H, word, flags, p=3, f=1):
    S, W, _, _ = initial_pair(H, word, flags, p)
    B = 1 << H
    S, W = f * S, f * W
    S0, W0 = S, W
    pairs, sums, differences = [], [], []
    for j, a in enumerate(word):
        ell, sigma = (S + W) / 2, (S - W) / (2 * B)
        need(0 < sigma < ell < B * B * sigma, "positive rational cone")
        pairs.append((ell, sigma))
        sums.append(S)
        differences.append(W)
        S = (p * S + f * (B + 1)) / (1 << a)
        W = (-1 if j in flags else 1) * (p * W - f * (B - 1)) / (1 << a)
    need((S, W) == (S0, W0), "rational complete closure")
    return pairs, sums, differences


def context_change(oldword, oldflags, newword, newflags, intervals, p=3):
    """Check both affine composition laws, including the complete complement."""
    ds = dk = 0
    for start, end in intervals:
        old, new = oldword[start:end], newword[start:end]
        of = {j - start for j in oldflags if start <= j < end}
        nf = {j - start for j in newflags if start <= j < end}
        need(len(old) == len(new) and sum(old) == sum(new), "unchanged interval clock")
        need(len(of) % 2 == len(nf) % 2, "unchanged interval sign")
        scale = p ** (len(oldword) - end) * (1 << sum(oldword[:start]))
        ds += scale * (numerator(new, p) - numerator(old, p))
        dk += (-1) ** sum(j >= end for j in oldflags) * scale * (
            signed_num(new, nf, p) - signed_num(old, of, p))
    need(ds == numerator(newword, p) - numerator(oldword, p), "complete unsigned change")
    need(dk == signed_num(newword, newflags, p) - signed_num(oldword, oldflags, p),
         "complete signed change")
    return ds, dk

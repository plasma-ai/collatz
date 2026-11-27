"""Exact finite algorithms; failures remain active under Python -O."""

from fractions import Fraction as F
from .common import affine, native
from .optimizer import predecessor, replay, strip
from .passage import S, V


def oracle(code, M, reduced=False, cap=10000000):
    n, H, B = affine(native(code))
    z = F(3**H * (2 * M - 5) + B, 2**n)
    N, den = (z.numerator, z.denominator)
    k = den.bit_length() - 1
    if not (den == 2**k and M >= 3):
        raise ArithmeticError('den == 2 ** k and M >= 3')
    powers3 = [3**j for j in range(H + 1)]
    forbidden = native(code[-1])[::-1]
    count = 0
    capped = False

    def dfs(N, k, j, inverse):
        nonlocal count, capped
        count += 1
        if count > cap:
            capped = True
            return None
        if reduced and inverse.startswith(forbidden):
            return None
        if N < 1 << k:
            if not 3 * N >= 1 << k:
                raise ArithmeticError('3 * N >= 1 << k')
            return inverse[::-1]
        if k == 0 or j == H:
            return None
        J = min(H - j, k - 1)
        if (N + (1 << k)) * (1 << J) >= (1 << k + 1) * powers3[J]:
            return None
        if (N - (1 << k - 1)) % 3 == 0:
            w = dfs((N - (1 << k - 1)) // 3, k - 1, j + 1, inverse + '1')
            if w is not None or capped:
                return w
        return dfs(N, k - 1, j, inverse + '0')

    word = dfs(N, k, 0, '')
    row = dict(
        code=code, M=M, suffix_reduced=reduced, nodes=count, capped=capped, witness=word
    )
    if word is not None:
        a, c = predecessor(code, word)
        if not a * (2 * M - 5) + c < 1:
            raise ArithmeticError('a * (2 * M - 5) + c < 1')
        if not (len(word) < k and word.count('1') <= H):
            raise ArithmeticError("len(word) < k and word.count('1') <= H")
        row['g_floor'] = str(((1 - c) / a + 5) / 2)
        row['replay'] = replay(code, word)
    return row


def nonrecord():
    first = '000' + S
    second = '000000' + S
    code, word = (first + second, '1' * 12 + V)
    a, c = predecessor(code, word)
    level = ((1 - c) / a + 5) / 2
    if not 3 < level < 8:
        raise ArithmeticError('3 < level < 8')
    if not strip(code, word)[2] == 0:
        raise ArithmeticError('strip(code, word)[2] == 0')
    old = predecessor(first, '1' * 6 + V)
    if not ((1 - old[1]) / old[0] + 5) / 2 == 8:
        raise ArithmeticError('((1 - old[1]) / old[0] + 5) / 2 == 8')
    return dict(
        code=code,
        native_word=word,
        g_floor=str(level),
        preceding_floor=8,
        removed_suffixes=0,
        replay=replay(code, word),
    )

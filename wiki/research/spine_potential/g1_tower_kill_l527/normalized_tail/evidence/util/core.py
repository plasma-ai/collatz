from __future__ import annotations


def v2(x):
    x = abs(x)
    if not x:
        raise ValueError('zero')
    return (x & -x).bit_length() - 1


def det(m):
    a = [r[:] for r in m]
    n = len(a)
    prev = 1
    sign = 1
    if n == 0:
        return 1
    for k in range(n - 1):
        if not a[k][k]:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * p - a[i][k] * a[k][j]
                if num % prev:
                    raise ArithmeticError('nonexact Bareiss')
                a[i][j] = num // prev
            a[i][k] = 0
        prev = p
    return sign * a[-1][-1]


def data(depths, gaps):
    S = [0]
    T = [0]
    E = [0]
    for j, g in enumerate(gaps):
        S.append(S[-1] + depths[j])
        T.append(T[-1] + g + depths[j + 1])
        E.append(3 ** depths[j] * E[-1] + (2**g - 1) * 2 ** T[-2])
    return S, T, E

"""Tracked integer Smith transformations for a two-by-two output matrix."""

import arithmetic as mb
import kernels as pk


def mm(A, B):
    return [[sum((x * y for x, y in zip(row, col))) for col in zip(*B)] for row in A]


def det(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def inverse(A):
    d = det(A)
    pk.check(abs(d) == 1, 'unimodular inverse')
    return [[A[1][1] // d, -A[0][1] // d], [-A[1][0] // d, A[0][0] // d]]


def smith2(G):
    A = [row[:] for row in G]
    P = [[1, 0], [0, 1]]
    Q = [[1, 0], [0, 1]]
    for steps in range(10000):
        if not A[0][0]:
            ij = next(((i, j) for i in range(2) for j in range(2) if A[i][j]), None)
            pk.check(ij is not None, 'nonzero matrix')
            i, j = ij
            if i:
                A[0], A[1] = (A[1], A[0])
                P[0], P[1] = (P[1], P[0])
            if j:
                for row in A + Q:
                    row[0], row[1] = (row[1], row[0])
        if A[1][0]:
            a, c = (A[0][0], A[1][0])
            g, s, t = mb.egcd(a, c)
            T = [[s, t], [-c // g, a // g]]
            A = mm(T, A)
            P = mm(T, P)
            continue
        if A[0][1]:
            a, b = (A[0][0], A[0][1])
            g, s, t = mb.egcd(a, b)
            T = [[s, -b // g], [t, a // g]]
            A = mm(A, T)
            Q = mm(Q, T)
            continue
        if A[1][1] % A[0][0]:
            T = [[1, 0], [1, 1]]
            A = mm(A, T)
            Q = mm(Q, T)
            continue
        for i in range(2):
            if A[i][i] < 0:
                A[i] = [-x for x in A[i]]
                P[i] = [-x for x in P[i]]
        pk.check(mm(mm(P, G), Q) == A, 'exact Smith identity')
        pk.check(
            abs(det(P)) == 1 and abs(det(Q)) == 1, 'Smith transformations unimodular'
        )
        return (A, P, Q)
    raise AssertionError('Smith reduction termination scope')

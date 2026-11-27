"""Test whether column translation descends to the polynomial coefficient span."""

P = 1009


def rank(A, p=P):
    A = [row[:] for row in A]
    r = 0
    for j in range(len(A[0])):
        pivot = next((i for i in range(r, len(A)) if A[i][j] % p), None)
        if pivot is None:
            continue
        A[r], A[pivot] = (A[pivot], A[r])
        inv = pow(A[r][j], -1, p)
        A[r] = [x * inv % p for x in A[r]]
        for i in range(len(A)):
            if i != r:
                c = A[i][j]
                A[i] = [(a - c * b) % p for a, b in zip(A[i], A[r])]
        r += 1
        if r == len(A):
            break
    return r


def monic_coefficients(n, J, shift):
    from flint import nmod_mat

    top = 10 * (max(J) + shift) + n
    A, B = ([pow(2, 10, P)], [0])
    for i in range(top):
        g = (3 * (11 + i) + 9) // 10
        h = pow(3, 10 + i, P) * pow(2, -(10 + i + g), P) % P
        A.append(h * A[-1] % P)
        B.append((h * B[-1] + 1 - pow(2, -g, P)) % P)
    am = nmod_mat([[A[i + 10 * (j + shift)] for j in J] for i in range(n)], P)
    bm = nmod_mat([[B[i + 10 * (j + shift)] for j in J] for i in range(n)], P)
    return [int(c) for c in (-am.solve(bm)).charpoly()]

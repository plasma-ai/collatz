"""Finite-field linear combination solver with centered coefficients."""


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def solve_columns(cols, target, p):
    n = len(cols)
    mat = [[cols[j][i] % p for j in range(n)] + [target[i] % p] for i in range(3)]
    piv = []
    at = 0
    for j in range(n):
        pick = next((i for i in range(at, 3) if mat[i][j]), None)
        if pick is None:
            continue
        mat[at], mat[pick] = mat[pick], mat[at]
        inv = pow(mat[at][j], -1, p)
        mat[at] = [x * inv % p for x in mat[at]]
        for i in range(3):
            if i != at:
                fac = mat[i][j]
                mat[i] = [(x - fac * y) % p for x, y in zip(mat[i], mat[at])]
        piv.append(j)
        at += 1
        if at == 3:
            break
    if any(not any(row[:n]) and row[-1] for row in mat):
        return None
    out = [0] * n
    for i, j in enumerate(piv):
        a = mat[i][-1]
        out[j] = a if a <= p // 2 else a - p
    return out

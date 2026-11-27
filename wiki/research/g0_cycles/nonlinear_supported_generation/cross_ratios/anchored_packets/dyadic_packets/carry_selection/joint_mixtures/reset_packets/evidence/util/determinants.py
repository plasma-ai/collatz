"""Fraction-free exact rotation-moment determinants."""
def bareiss(Mx):
    n = len(Mx); M = [r[:] for r in Mx]; sign = 1; prev = 1
    for k in range(n-1):
        if M[k][k] == 0:
            for r in range(k+1, n):
                if M[r][k]:
                    M[k], M[r] = M[r], M[k]; sign = -sign; break
            else:
                return 0
        for i in range(k+1, n):
            for j in range(k+1, n):
                M[i][j] = (M[i][j]*M[k][k] - M[i][k]*M[k][j]) // prev
        prev = M[k][k]
    return sign*M[n-1][n-1]

def detM(w):
    l = len(w); rows = [[0]*l for _ in range(l)]
    for j in range(l):
        r = w[j:]+w[:j]; s = 0
        for i in range(l):
            rows[i][j] = 2**s; s += r[i]
    return bareiss(rows)

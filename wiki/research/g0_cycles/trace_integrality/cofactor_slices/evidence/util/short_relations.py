"""Capped short-relation list; the empty/nonempty decision is complete.

Used only on the explicitly stated small count cells. No asymptotic
claim or least-positive-density premise is encoded here.
"""

def short_relations(K, A, m=3, cap=20):
    D = 2**A - m**K
    N = abs(D)
    if N <= 1:
        return D, None
    pw = {}
    x = 1
    rels = []
    for t in range(K):
        if x in pw:
            # 3^t == 3^t0: the pure relation (0, t - t0)
            rels.append((0, t - pw[x]))
        else:
            pw[x] = t
        x = x * m % N
    inv2 = pow(2, -1, N)
    y = 1; z = 1
    for s in range(A):
        # 2^s == m^t  (s>=0,t>=0)
        if y in pw and (s, pw[y]) != (0, 0):
            rels.append((s, pw[y]))
        # 2^-s == m^t  i.e. (-s, t)
        if s > 0 and z in pw:
            rels.append((-s, pw[z]))
        y = y * 2 % N
        z = z * inv2 % N
        if len(rels) >= cap:
            break
    return D, rels

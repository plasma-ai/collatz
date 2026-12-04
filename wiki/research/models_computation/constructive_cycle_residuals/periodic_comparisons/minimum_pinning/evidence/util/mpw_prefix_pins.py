"""Exact full-period pin repair, including a negative-conductor comparison."""
from mpw_attack import *

def verify():
    inputs = [([1, 2, 2], '110'), ([1, 1, 3], '1001110'), ([1, 1, 1, 2, 3], '11100001001011011001000001110000101011011001111101111011100'), ([1, 1, 1, 3, 2], '100110010100101101001110100111110111101011001111010')]
    out = []
    for w, u in inputs:
        D, rr = word_data(w)
        need(min(rr) == rr[0], 'min(rr) == rr[0]')
        W = ''.join(('1' + '0' * (e - 1) for e in w))
        du, r = data(u)
        N = du * rr[0] - D * r
        c = v2(N)
        R = Q(N, D * 2 ** c)
        cert = check_certificate(w, u)
        for j in [1, 2, 3]:
            uu = W * j + u
            dj, rj = data(uu)
            Nj = dj * rr[0] - D * rj
            need(Nj == 2 ** (j * sum(w)) * N and Q(Nj, D * 2 ** v2(Nj)) == R, 'Nj == 2 ** (j * sum(w)) * N and Q(Nj, D * 2 ** v2(Nj)) == R')
            need(pinned(uu, True), 'pinned(uu, True)')
            need(dj > 0, 'dj > 0')
            need(Q(sum((a * b for a, b in zip(cert['even_vector'], rr))), D) == 1 - R, "Q(sum((a * b for a, b in zip(cert['even_vector'], rr))), D) == 1 - R")
        out.append(dict(word=w, original_u=u, comparison_D=du, N=N, c=c, residual=str(R), pinned_u=W + u, pinned_D=data(W + u)[0], even_vector=cert['even_vector'], even_mass=cert['even_mass'], even_height=cert['even_height'], even_support=cert['even_support']))
    D, rr = word_data([1, 2, 2])
    need(Q(rr[1] - rr[2], D) == Q(8, 5), 'Q(rr[1] - rr[2], D) == Q(8, 5)')
    out[0]['simplified_even'] = [0, 1, -1]
    out[0]['simplified_mass'] = 2
    return out

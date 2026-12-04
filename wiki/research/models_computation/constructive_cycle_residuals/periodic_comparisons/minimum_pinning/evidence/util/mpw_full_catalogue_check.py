"""Direct brute binary words check of the full, not prefix-reduced, catalogue."""
from mpw_attack import *

def verify():
    subjects = [(3, 1, [1, 1, 3]), (3, 1, [1, 2, 2]), (3, 1, [1, 1, 1, 2, 3]), (3, 1, [1, 1, 1, 3, 2]), (3, 1, [2]), (3, 1, [1, 1, 1, 1, 7]), (3, -1, [1, 2]), (5, 1, [1, 1, 5])]
    for p, off, w in subjects:
        D, rr = word_data(w, p, off)
        rho = min(rr)
        for strong in [False, True]:
            got = normalized(w, 12, p=p, offset=off, strong=strong)
            want = set()
            for n in range(2, 13):
                for mask in range(2 ** n):
                    bits = ''.join((str(mask >> j & 1) for j in range(n)))
                    if not pinned(bits, strong):
                        continue
                    du, r = data(bits, p, off)
                    if off == 1 and du <= 0:
                        continue
                    N = du * rho - D * r
                    if N and abs(N // 2 ** v2(N)) < D:
                        want.add((n, bits, v2(N), N // 2 ** v2(N)))
            need(want == {(h['n'], h['bits'], h['c'], h['q']) for h in got['hits']}, (w, strong))

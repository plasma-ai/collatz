#!/usr/bin/env python3
"""Cross-check: L47's b-free recursion (g_1, M_0, M_1 driven by s = nu jumps)
gives N_m(k) = sum_e g_k(e); compare with the word-first class counts of
repro.py for m in {3,5,7}, k <= 14.  This is the bridge L48(i) leans on
when it calls the class counts b-blind.  Exact integers."""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from repro_lib import survivors_wordfirst, nu_table  # noqa: E402

ok_all = True
for m in (3, 5, 7):
    K = 14
    nu = nu_table(m, K)
    g = {0: 1}  # g_1 = (1, 0, 0, ...)
    counts = {1: 1}
    for j in range(1, K):
        s_next = nu[j + 1] - nu[j]
        assert s_next in (0, 1)
        if s_next == 0:   # g'(e) = g(e) + g(e-1)
            g2 = {}
            for e in range(0, max(g) + 2):
                v = g.get(e, 0) + g.get(e - 1, 0)
                if v:
                    g2[e] = v
        else:             # g'(e) = g(e+1) + g(e)
            g2 = {}
            for e in range(0, max(g) + 1):
                v = g.get(e + 1, 0) + g.get(e, 0)
                if v:
                    g2[e] = v
        g = g2
        counts[j + 1] = sum(g.values())
    for k in range(1, K + 1):
        for b in (1, -1, 3):
            n_cls = len(survivors_wordfirst(m, b, k))
            ok = (n_cls == counts[k])
            ok_all &= ok
            print(f'  [{"ok" if ok else "FAIL"}] m={m} b={b:+d} k={k}: '
                  f'|S| = {n_cls}, L47 recursion N_m(k) = {counts[k]}')
print('ALL OK' if ok_all else 'MISMATCH')
sys.exit(0 if ok_all else 1)

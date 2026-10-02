"""Reviewer probe of the statement's parenthetical 'N_m(k) equals, by the
Terras bijection (L47 (iii)), the number of never-dipped residue classes
mod 2^k', for (m,b) in {(3,+1),(3,-1),(5,+1),(5,-1)}, k <= 12: own
parity words from the T-form map, bijection classes -> words, survivor
classes counted, compared with the raw-definition N_m(k) and with
tools.class_word."""
import sys
from tools import class_word
from indep_counts import counts_raw

def my_word(n, k, m, b):
    w = []
    for _ in range(k):
        p = n % 2
        w.append(p)
        n = (m * n + b) // 2 if p else n // 2
    return tuple(w)

def survives(w, m):
    a = 0
    for i, v in enumerate(w, 1):
        a += v
        if not (m ** a > (1 << i)):
            return False
    return True

ok = True
for m in (3, 5):
    N, _ = counts_raw(m, 12)
    for b in (1, -1):
        for k in range(1, 13):
            words = [my_word((r % (1 << k)) + (1 << k), k, m, b) for r in range(1 << k)]
            bij = len(set(words)) == (1 << k)
            cnt = sum(survives(w, m) for w in words)
            tw = [class_word(r, k, m=m, b=b) for r in range(1 << k)]
            ok &= bij and cnt == N[k - 1] and tw == words
        print('  [%s] (m,b)=(%d,%+d): classes->words bijective, survivor classes == N_m(k), == tools.class_word, k <= 12' % ('ok' if ok else 'FAIL', m, b))
print('ALL OK' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)

"""C9 closed independently: build the author's route-2 automata
F'_j = E_j minus (E_1 | ... | E_{j-1}) with the author's builders, then
compare each with MY independently built F_j by my symmetric-difference
product emptiness and canonical form."""
import random
import indep_dfa as I
from util.dfa import HashCons, complement, hopcroft, intersect, union
from util.first_dip import HighPartStates, LevelSweep, build_level_dfa

for (m, b, K) in ((3, 1, 18), (3, -1, 18), (5, 1, 12)):
    sig_all = [None] * (1 << K)
    for n in range(1, 1 << K):
        sig_all[n] = I.sigma(n, K, m, b)
    events = {i: I.level_events(i, m, b)[3:] for i in range(1, K + 1)}
    hb = HashCons(); high = HighPartStates(hb); sweep = LevelSweep(m, b)
    prev_events = hb.dfa(hb.DEAD)
    ok = True
    for k in range(1, K + 1):
        sweep.advance()
        thr_e = [(sweep.nj[c], sweep.uj[c]) for c in range(1 << k)]
        e_k = build_level_dfa(k, thr_e, hb, high)
        f_alt = hopcroft(intersect(e_k, complement(prev_events)))
        prev_events = hopcroft(union(prev_events, e_k))
        mine, _ = I.build_F(k, events, sig_all, m, b)
        theirs = I.to_my_dfa(f_alt)
        same = I.languages_equal(mine, theirs) and \
            I.canonical_form(mine) == I.canonical_form(I.hopcroft_min(theirs)) and \
            mine.n == theirs.n
        ok = ok and same
    print('(%d,%+d) route-2 automata equal my F_j at all %d levels: %s' % (m, b, K, ok))

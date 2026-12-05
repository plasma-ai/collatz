"""J03: the exact {1,2}-criterion.  For every {1,2}-necklace (primitive AND non-primitive) with
K in [Kmin,Kmax] and every A with 2^A > 3^K, A <= 2K, compare
   B(w)  (exact DFS decider)
with
   C(w): exists r with (e_r, e_{r+1}) = (1,2) cyclically and n_r < 3 (i.e. r_r < 3 Delta),
check every witness is m = e_{r+2} - e_r with (e_r,e_{r+1}) = (1,2), check all states >= 1,
and cross-check the decider against brute force when Delta <= brute_max."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jlib import wd, necklaces, brute_minJ, bdecide

Kmin, Kmax, brute_max = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
t0 = time.time()
tot = mism = bruted = brute_bad = struct_bad = states_bad = 0
holders = 0
maxmin_holder = None  # largest min state among holders
for K in range(Kmin, Kmax + 1):
    for A in range(K, 2 * K + 1):
        if (1 << A) <= 3 ** K:
            continue
        ws = necklaces(K, A, alphabet_max=2, primitive_only=False)
        cnt_h = 0
        for e in ws:
            w = wd(e)
            D = w['D']
            r = w['r']
            tot += 1
            if any(x < D for x in r):  # some state < 1
                states_bad += 1
            crit_r = [i for i in range(K) if K >= 3 and e[i] == 1 and e[(i + 1) % K] == 2 and r[i] < 3 * D]
            crit = len(crit_r) > 0
            if D == 1:
                ok, N, c, wit = False, None, 0, []
            else:
                ok, N, c, wit = bdecide(w, want_all=True)
            if ok != crit:
                mism += 1
                print('MISMATCH', e, 'B', ok, 'crit', crit)
            if ok:
                cnt_h += 1
                holders += 1
                mn = min(r) / D
                if maxmin_holder is None or mn > maxmin_holder[0]:
                    maxmin_holder = (mn, e)
                # witness structure
                exp = set()
                for i in crit_r:
                    m = [0] * K
                    m[i] -= 1
                    m[(i + 2) % K] += 1
                    exp.add(tuple(m))
                got = set(tuple(x[2]) for x in wit)
                if got != exp or c != len(exp):
                    struct_bad += 1
                    print('STRUCT', e, sorted(got), sorted(exp))
            if 1 < D <= brute_max:
                best, bt, cntb = brute_minJ(w)
                bruted += 1
                if (cntb > 0) != ok or cntb != c:
                    brute_bad += 1
                    print('BRUTE-DISAGREE', e)
        print(f'K={K} A={A} necklaces={len(ws)} B-holders={cnt_h}', flush=True)
print('TOTAL', tot, 'holders', holders, 'criterion mismatches', mism, 'witness-structure failures', struct_bad,
      'words with a state < 1', states_bad, 'brute-checked', bruted, 'brute disagreements', brute_bad)
print('largest min state among holders', maxmin_holder)
print('time %.1fs' % (time.time() - t0))

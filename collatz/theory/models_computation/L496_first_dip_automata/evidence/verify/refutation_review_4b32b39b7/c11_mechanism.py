"""How much of C11's emptiness at non-Beatty levels is beyond L21 (ii)'s
class-level mechanism? At a non-Beatty level j, a class c mod 2^j may
carry a level-j ray whose threshold N_j lies below the parent's folded
threshold minn_{j-1}; F_j is empty there only because no member of c
falls in [N_j, minn_{j-1} - 1]. Count such classes and the widest gap.
Also list the fresh pieces at (3,-1) per level and whether they have
members, and recompute h counting U = 0 bounds as content."""
import indep_dfa as I

def sweep(m, b, K):
    ev = {i: I.level_events(i, m, b) for i in range(1, K + 1)}
    return ev

for (m, b, K) in ((3, 1, 18), (3, -1, 18), (5, 1, 12)):
    ev = sweep(m, b, K)
    stair = I.beatty(K, m)
    print('=== rig (%d,%+d)' % (m, b))
    minn = {}      # per level: folded min ray threshold per class
    maxu = {}
    ever_any0 = [False]  # for h with U=0 counted
    h0 = []
    for i in range(1, K + 1):
        a, rho, d, N, U = ev[i]
        size = 1 << i
        pm = (1 << (i - 1)) - 1
        mn = [None] * size
        mu = [None] * size
        for c in range(size):
            pmn = minn[i - 1][c & pm] if i > 1 else None
            pmu = maxu[i - 1][c & pm] if i > 1 else None
            cand = [x for x in (pmn, N[c]) if x is not None]
            mn[c] = min(cand) if cand else None
            candu = [x for x in (pmu, U[c]) if x is not None]
            mu[c] = max(candu) if candu else None
        minn[i], maxu[i] = mn, mu
        # h counting U=0 bounds as content
        piece0 = [d[c] < 0 and rho[c] < 0 for c in range(size)]  # any bound, incl. U=0
        h0.append(sum(1 for c in range(size)
                      if (N[c] is not None or piece0[c]) and not ever_any0[c & pm]))
        ever_any0 = [ever_any0[c & pm] or N[c] is not None or piece0[c] for c in range(size)]
        if i in stair:
            continue
        # non-Beatty level: rays extending below the parent's fold
        below = 0
        widest = 0
        members_in_gap = 0
        for c in range(size):
            if N[c] is None:
                continue
            pmn = minn[i - 1][c & pm]
            assert pmn is not None, (i, c)   # parent already drift-positive (L21 mechanism)
            if N[c] < pmn:
                below += 1
                widest = max(widest, pmn - N[c])
                # members of c mod 2^i in [N[c], pmn-1]
                lo = max(N[c], 1)
                first = lo + ((c - lo) % size)
                if first <= pmn - 1:
                    members_in_gap += 1
        fresh_pieces = [(c, U[c]) for c in range(size)
                        if U[c] is not None and minn[i - 1][c & pm] is None
                        and maxu[i - 1][c & pm] is None]
        occupied = [(c, u) for (c, u) in fresh_pieces if (c if c else size) <= u]
        print('  level %2d (non-Beatty): rays with N_j < parent fold: %d, widest gap %d, classes with a member in the gap: %d; fresh pieces: %s occupied: %s'
              % (i, below, widest, members_in_gap, fresh_pieces[:4], occupied))
    print('  h counting U=0 bounds as content:', h0)

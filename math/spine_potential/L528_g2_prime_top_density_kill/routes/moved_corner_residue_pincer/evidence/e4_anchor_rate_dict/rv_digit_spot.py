"""One-off: exercise DIGIT-class certificates against long direct t-walks."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rv_periodic_t as base
from itertools import product

found = 0
for N in range(2, 13):
    for mid in product((0, 1), repeat=N - 2):
        bits = (1,) + mid + (0,)
        blocks = base.blocks_of_parity(list(bits))
        D = sum(d for d, _ in blocks)
        if 3**D <= (1 << N):
            continue
        Dp, Np, cP = base.period_data(blocks)
        m0 = 3**Dp - (1 << Np)
        g0 = math.gcd(cP, m0)
        a, m_red = cP // g0, m0 // g0
        if m_red == 1:
            continue
        p = base.mult_order_2(m_red, 30_000_000)
        g = math.gcd(Np, p)
        W = []
        pos = 0
        for d, gg in blocks:
            W.extend(range(pos, pos + d)); pos += d + gg
        Wg = {w % g for w in W}
        if len(Wg) == g:
            continue  # want DIGIT class only
        # long direct congruence walk: 400 blocks
        reps = 400 // len(blocks) + 2
        st, seq = base.unrolled_states(blocks, reps)
        nz = 0
        last_nz_j = -1
        for (j, d_next, Dj, Nj, cj) in st[1:-1]:
            n = base.n_min_plain(Dj, Nj, cj)
            n_plus = base.n_min_aug(Dj, Nj, cj, d_next)
            t = (n_plus - n) >> Nj
            Xw = base.seed_digits(a, m_red, Nj + d_next)
            t_dig = (Xw >> Nj) & ((1 << d_next) - 1)
            assert t == t_dig, (blocks, j)
            if t:
                nz += 1
                last_nz_j = j
        print(f"DIGIT word {blocks}: p={p} g={g} |Wg|={len(Wg)}<{g};"
              f" walk 400 blocks: t!=0 at {nz} blocks, last at j={last_nz_j}")
        assert nz > 0 and last_nz_j > 300
        found += 1
        if found >= 6:
            print("PASS rv_digit_spot: DIGIT certificates match long walks")
            sys.exit(0)
print("PASS (fewer than 6 DIGIT words at this horizon)", found)

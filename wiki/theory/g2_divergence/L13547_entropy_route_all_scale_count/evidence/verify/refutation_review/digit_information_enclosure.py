"""Independent enclosure of J_1..J_17 (the table p_h of Section 5).

Route, chosen to differ from the author's kernel:
  * the kernel PUSHES each coarse cell forward through 64 gaps and carries one
    UNIFORM error e_n = 2 e_(n-1) + 64 + tail;
  * this program PULLS each fine cell back, y -> x_g(y) = (2^g y - 1)/3 mod 3^(n-1),
    only over the gaps g of the parity forced by y mod 3, and carries a
    POINTWISE interval [lo_n(y), hi_n(y)] (floors for lo, ceilings for hi, and
    an explicit bound for the omitted gaps g > G), at scale 2^-SB.
  * J_n is bounded above by 3^-n sum_y hi_n(y)^2 / lo_(n-1)(parent) - 1, summed in
    float64 with an explicit relative slack far above the rounding error bound.
Usage: python digit_information_enclosure.py [max_level]
"""

import sys
import time

import numpy as np

MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 17
SB = 48
G = 54
S = 1 << SB
TABLE = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34, 10: 40,
         11: 46, 12: 53, 13: 61, 14: 69, 15: 79, 16: 89, 17: 100}
KERNEL = {10: (820111763609092131, 16620815899787526144),
          11: (2129014714554585924, 49862447699362578432),
          12: (5561627158041583320, 149587343098087735296),
          13: (14598342848427841193, 448762029294263205888),
          14: (38496256609490621131, 1346286087882789617664),
          15: (101923101138673044162, 4038858263648368852992),
          16: (270804108711791536535, 12116574790945106558976),
          17: (721826295116164556505, 36349724372835319676928)}
SLACK = 1e-6          # relative; the float64 summation error is below 2e-8 here
CHUNK = 3 ** 13

lo = np.array([S], dtype=np.int64)
hi = np.array([S], dtype=np.int64)
start_time = time.time()
for n in range(1, MAX + 1):
    mod = 3 ** n
    coarse = 3 ** (n - 1)
    pow2 = [pow(2, g, mod) for g in range(G + 1)]
    max_hi = int(hi.max())
    assert 3 * max_hi < (1 << 62)
    tail = -(-3 * max_hi // (1 << G))             # >= 3 * sup rho * sum_{g>G} 2^-g, in units
    keep = n < MAX
    if keep:
        new_lo = np.zeros(mod, dtype=np.int64)
        new_hi = np.zeros(mod, dtype=np.int64)
    info_sum = 0.0
    info_low = 0.0
    for start in range(0, mod, CHUNK):
        y = np.arange(start, min(mod, start + CHUNK), dtype=np.int64)
        c_lo = np.zeros(len(y), dtype=np.int64)
        c_hi = np.zeros(len(y), dtype=np.int64)
        for cls, first in ((1, 2), (2, 1)):          # y = 1 mod 3: even g; y = 2 mod 3: odd g
            sel = np.nonzero(y % 3 == cls)[0]
            ys = y[sel]
            acc_lo = np.zeros(len(ys), dtype=np.int64)
            acc_hi = np.zeros(len(ys), dtype=np.int64)
            for g in range(first, G + 1, 2):
                x = ((ys * pow2[g]) % mod - 1) // 3
                if n > 1:
                    x %= coarse
                else:
                    x[:] = 0
                acc_lo += (3 * lo[x]) >> g
                acc_hi += (3 * hi[x] + ((1 << g) - 1)) >> g
            c_lo[sel] = acc_lo
            c_hi[sel] = acc_hi + tail
        # y = 0 mod 3 has rho_n(y) = 0 exactly (Y is a 3-adic unit).
        # int64 -> float64 rounds to nearest (relative error <= 2^-53): inside SLACK.
        assert 3 * int(c_hi.max()) + (1 << G) < (1 << 63)
        parent = y % coarse
        unit = (y % 3 != 0)
        plo = lo[parent[unit]].astype(np.float64)
        phi = hi[parent[unit]].astype(np.float64)
        assert plo.min() > 0
        h_f = c_hi[unit].astype(np.float64)
        l_f = c_lo[unit].astype(np.float64)
        info_sum += float(np.sum(h_f * h_f / plo)) / S
        info_low += float(np.sum(l_f * l_f / phi)) / S
        if keep:
            new_lo[start:start + len(y)] = c_lo
            new_hi[start:start + len(y)] = c_hi
    j_up = info_sum * (1 + SLACK) / mod - 1
    j_lo = info_low * (1 - SLACK) / mod - 1
    line = f'level={n:2d} J in [{j_lo:.9f}, {j_up:.9f}] sup rho_(n-1) <= {max_hi / S:.1f}'
    if n in TABLE:
        ok = TABLE[n] * j_up < 2
        line += f'  p={TABLE[n]}: p*J_up={TABLE[n] * j_up:.6f} <2 ? {ok}'
        assert ok, n
    if n in KERNEL:
        kj = KERNEL[n][0] / KERNEL[n][1]
        line += f'  kernel J_up={kj:.9f} (>= our lower? {kj >= j_lo})'
        assert kj >= j_lo
    print(line + f'  [{time.time() - start_time:.0f}s]', flush=True)
    if keep:
        lo, hi = new_lo, new_hi
        # sanity: the true mean of rho_n is one (float sums, diagnostic only)
        assert lo.sum(dtype=np.float64) <= mod * float(S) * (1 + 1e-12)
        assert hi.sum(dtype=np.float64) >= mod * float(S) * (1 - 1e-12)

"""First test: fixed-dimensional moving forms after full-prefix elimination.
Regular deep ramp and shallow-burst H1 words; one integer M realizes the whole finite word."""

from checks import require
import sys, math
from chain import *

def anchors_of(word):
    """Anchors (start index, depth) and stretches of a parity word."""
    res = []
    i, n = 0, len(word)
    while i < n:
        if word[i] == 1 and (i == 0 or word[i - 1] == 0):
            j = i
            while j < n and word[j] == 1:
                j += 1
            res.append((i, j - i))
            i = j
        else:
            i += 1
    return res

def report(name, depths, stretches, kmax_list, rs=(2, 3, 4), any_r=3, any_kmax=9):
    w = word_from_blocks(depths, stretches)
    x0 = realizer(w)
    d0 = depths[0]
    require((x0 + 1) % (1 << d0) == 0, 'moving_points: (x0 + 1) % (1 << d0) == 0')
    M = (x0 + 1) >> d0
    print(f"\n=== {name}: word length {len(w)}, realizer x0 bits {x0.bit_length()}, log2 M = {lg(M):.2f}")
    print(" k     K     D   sumlogA   R0=K-lgM-sumlgA | r: margin=K-Bprim  hc/hx  hc/hy  log2outC")
    for k in kmax_list:
        ch = chain(depths[:k + 1], stretches[:k], M)
        K, D = ch['K'], ch['D']
        sA = sum(lg(a) for a in ch['A'])
        R0 = K - lg(M) - sA
        line = f"{k:3d} {K:5d} {D:5d} {sA:8.1f} {R0:9.1f}     |"
        for r in rs:
            if r > k + 1:
                continue
            b = best_consecutive(ch['terms'], K, r)
            line += f" r{r}: {b['margin']:8.1f} {b['hc']/max(b['hx'],1e-9):5.2f} {b['hc']/max(b['hy'],1e-9):5.2f} {lg(b['outC']):6.1f} |"
        print(line)
        if k <= any_kmax and any_r <= k + 1:
            b = best_any(ch['terms'], K, any_r)
            print(f"      best arbitrary r={any_r} partition: margin {b['margin']:.1f}, groups {b['groups']}, log2 outC {lg(b['outC']):.1f}, hc/hx {b['hc']/max(b['hx'],1e-9):.2f}")
    return M

if __name__ == '__main__':
    # 1. regular deep ramp, g=1
    d0, n = 5, 25
    depths = [d0 + j for j in range(n + 1)]
    stretches = [[0]] * (n + 1)
    report("regular deep ramp d_j=5+j, g=1", depths, stretches, [1, 2, 3, 4, 6, 8, 12, 16, 20, 25])
    # 2. shallow-burst H1 word: slow deep ramp with bursts of depth-2 runs 0(110)^n_i, G_i=1+3n_i<=d_(i+1)
    d0, n = 7, 20
    depths = [d0 + j for j in range(n + 1)]
    stretches = [[0] + [1, 1, 0] * ((depths[j + 1] - 1) // 3) for j in range(n)] + [[0]]
    report("shallow burst 0(110)^n, d_j=7+j", depths, stretches, [1, 2, 3, 4, 6, 8, 12, 16, 20])
    # 3. shallow-burst with depth-1 bursts 0(10)^n
    stretches = [[0] + [1, 0] * ((depths[j + 1] - 1) // 2) for j in range(n)] + [[0]]
    report("shallow burst 0(10)^n, d_j=7+j", depths, stretches, [1, 2, 3, 4, 6, 8, 12, 16, 20])
    # 4. staircase (plateau length 3) for geometric-collapse comparison
    d0, n = 5, 24
    depths = [d0 + j // 3 for j in range(n + 1)]
    stretches = [[0]] * (n + 1)
    report("staircase plateau 3, d=5+floor(j/3), g=1", depths, stretches, [2, 5, 8, 11, 14, 17, 20, 24])

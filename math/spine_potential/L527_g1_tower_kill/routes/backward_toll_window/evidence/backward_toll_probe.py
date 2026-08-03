#!/usr/bin/env python3
"""Kill-first probe: the backward (3-adic) toll window on w*, w_R, frontier.

Identity under test (exact algebra, composition of the hit recurrence):
  across blocks j = i-m..i-1:  2^K H_i = 3^D H_{i-m} + E,
  K = sum A_j, A_j = g_j + d_{j+1}, D = sum d_j, E = carry sum from e_j = 2^{g_j}-1.
  Hence H_i == eps_i := E * 2^{-K} mod 3^D  -- a congruence with d_i-keyed modulus.
Pinch: for a realizer M with dhat_i >= 0:  H_i <= (M+1) * 2 Lambda_i / 2^{t_i+d_i},
  so H_i >= 3^D forces log2(M+1) >= floor(D log2 3) - delta_i - 2.
  Otherwise H_i = eps_i exactly, and forward exactness demands
  v2(3^{d_i} eps_i + 2^{g_i} - 1) = g_i + d_{i+1} exactly (next run maximal).
"""
from math import log2

def ceil_div(a, b): return -((-a)//b)

def wstar_bits(blocks=7):
    out = []
    for i in range(1, blocks + 1):
        L = 1 << (i + 4)
        kappa = 25 * (i + 1)
        u = 3 * L
        depths = []
        while u > kappa:
            D = (u - 3) // 5
            assert D >= 1
            depths.append(D)
            u = u - 2 * D - 2
        out.append(0)
        for D in reversed(depths):
            out.extend([1] * D); out.append(0)
        out.extend([1] * L)
    return out

def geom_bits(d0, Rn, Rd, Bn, Bd, runs):
    depths = [d0]
    for _ in range(runs - 1):
        depths.append(ceil_div(Rn * depths[-1], Rd))
    gaps = [ceil_div(Bn * d, Bd) for d in depths[:-1]]
    out = []
    for i, d in enumerate(depths):
        out.extend([1] * d)
        if i < len(gaps): out.extend([0] * gaps[i])
    return out

def runs_from_bits(bits):
    out, n, N = [], 0, len(bits)
    while n < N:
        if bits[n] == 0: n += 1; continue
        s = n
        while n < N and bits[n] == 1: n += 1
        d = n - s; z = n
        while n < N and bits[n] == 0: n += 1
        out.append((s, d, n - z))
    return out

def prefix_data(bits):
    C = O = 0; at = {}
    for n, b in enumerate(bits):
        if b and (n == 0 or bits[n-1] == 0): at[n] = (O, C)
        if b: C = 3*C + (1 << n); O += 1
    return at

def v2(x):
    assert x > 0
    return (x & -x).bit_length() - 1

def T(x): return (3*x+1)//2 if x & 1 else x//2

def backward_window(runs, i, m):
    """Compose blocks i-m..i-1 forward; return (K, D, E)."""
    K = 0; D = 0; E = 0
    for j in range(i - m, i):
        d_j, g_j = runs[j][1], runs[j][2]
        A_j = g_j + runs[j+1][1]
        e_j = (1 << g_j) - 1
        E = pow(3, d_j) * E + (1 << K) * e_j
        D += d_j; K += A_j
    return K, D, E

def least_rep(bits, N):
    """R_N = (-C_N 3^{-O_N}) mod 2^N."""
    C = O = 0
    for n in range(N):
        if bits[n]: C = 3*C + (1 << n); O += 1
    mod = 1 << N
    return (-C * pow(pow(3, O, mod), -1, mod)) % mod

def analyze(name, bits, anchor_idx, mmax=4, verify_identity=True):
    runs = runs_from_bits(bits)
    at = prefix_data(bits)
    print(f"=== {name} ===")
    for i in anchor_idx:
        t, d, g = runs[i]
        O_t, C_t = at[t]
        Lam = pow(3, O_t) + C_t
        delta = (Lam.bit_length() - 1) - t - d
        dhat = (pow(3, O_t).bit_length() - 1) - t - d
        d_next = runs[i+1][1] if i + 1 < len(runs) else None
        row = {"i": i, "t": t, "d": d, "g": g, "delta": delta, "dhat": dhat,
               "d_next": d_next}
        margins = []
        kills = []
        for m in range(1, min(mmax, i) + 1):
            K, D, E = backward_window(runs, i, m)
            mod3 = pow(3, D)
            eps = (E * pow(pow(2, K, mod3), -1, mod3)) % mod3
            floor3 = int(D * log2(3))  # display only; exact form uses 3^D directly
            margins.append((m, D, floor3 - delta))
            # kill condition (needs d_next): forward exactness of the next depth
            if d_next is not None:
                x = pow(3, d) * eps + (1 << g) - 1
                v = v2(x)
                kills.append((m, eps % 2, v, g + d_next, v == g + d_next))
        print(f"block {i}: t={t} d={d} g={g} delta={delta} dhat={dhat} d_next={d_next}")
        print("   pinch margins floor(D*log2 3)-delta by m:",
              [(m, D, mg) for (m, D, mg) in margins])
        if kills:
            print("   kill checks (m, eps%2, v2(3^d*eps+e), g+d_next, MATCH?):", kills)
        # identity verification on the least representative
        if verify_identity and i >= 1:
            N = t + d + 1  # include the closing zero so depth is exact
            if N <= len(bits):
                R = least_rep(bits, N)
                x = R
                ok_word = True
                for n in range(t):
                    if (x & 1) != bits[n]: ok_word = False; break
                    x = T(x)
                if ok_word:
                    val = x
                    Hden = val + 1
                    if v2(Hden) == d:
                        H = Hden >> d
                        m = min(2, i)
                        K, D, E = backward_window(runs, i, m)
                        mod3 = pow(3, D)
                        eps = (E * pow(pow(2, K, mod3), -1, mod3)) % mod3
                        ok = (H - eps) % mod3 == 0
                        print(f"   identity check on R_N (m={m}): H=eps+k*3^D? {ok}"
                              f"  (H odd: {H%2==1}, H==eps exactly: {H==eps})")
                    else:
                        print(f"   identity check: R_N depth {v2(Hden)} != {d} (prefix slack)")
    print()

# --- w*: anchors are the 1^{2^{i+4}} runs ---
bits = wstar_bits(7)
runs = runs_from_bits(bits)
anchors = [idx for idx, (s, d, g) in enumerate(runs)
           if d in {1 << (k + 4) for k in range(1, 8)}]
print("w* runs:", len(runs), "anchor run indices:", anchors)
print("w* anchor depths:", [runs[i][1] for i in anchors])
# staircase depths just before the deepest computed anchor:
i_last = anchors[-1]
print("depths before last anchor:", [runs[j][1] for j in range(max(0, i_last-5), i_last+1)])
analyze("w* (THEOREM T rule, 7 blocks)", bits, anchors)

# --- w_R: d0=8, R=6/5, beta=3/10 ---
bits_wr = geom_bits(8, 6, 5, 3, 10, 22)
runs_wr = runs_from_bits(bits_wr)
analyze("w_R (6/5, 3/10)", bits_wr, list(range(6, 20, 3)), verify_identity=False)

# --- frontier (9/8, 1/10): forward-dead schedule ---
bits_fr = geom_bits(16, 9, 8, 1, 10, 26)
runs_fr = runs_from_bits(bits_fr)
analyze("frontier (9/8, 1/10)", bits_fr, list(range(8, 24, 4)), verify_identity=False)

# --- raw-orbit identity leg: every odd seed <= 401, every interior run ---
print("=== raw-orbit identity leg ===")
fails = checks = exact_faces = 0
for M in range(3, 402, 2):
    x = M; word = []
    for _ in range(220):
        word.append(x & 1); x = T(x)
    rs = runs_from_bits(word)
    for i in range(1, len(rs) - 1):
        t, d, g = rs[i]
        if rs[i][0] + d + g >= 218: break
        # H_i from the orbit
        y = M
        for _ in range(t): y = T(y)
        if v2(y + 1) != d: continue
        H = (y + 1) >> d
        for m in range(1, min(3, i) + 1):
            K, D, E = backward_window(rs, i, m)
            mod3 = pow(3, D)
            eps = (E * pow(pow(2, K, mod3), -1, mod3)) % mod3
            checks += 1
            if (H - eps) % mod3 != 0: fails += 1
            if H == eps: exact_faces += 1
print(f"checks={checks} congruence failures={fails} exact-face hits (H==eps): {exact_faces}")

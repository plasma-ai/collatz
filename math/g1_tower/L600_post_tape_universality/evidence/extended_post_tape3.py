"""NEW WORK, part 3: (i) y = (9^q-1)/8 has a FIXED residue mod 3^k for all
large q, so v_3 in the window is word-determined with no side condition;
(ii) non-vacuity: a post-tape window containing a nonempty generalized-exit
block (stretch >= 1) with access payment exactly 0.
"""
from __future__ import annotations


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


print("(i) 8y = 9^q - 1 = -1 mod 3^k once 2q >= k, so y = -8^{-1} mod 3^k")
for k in (1, 4, 8, 16):
    target = (-pow(8, -1, 3 ** k)) % 3 ** k
    vals = {((9 ** q - 1) // 8) % 3 ** k for q in range(k, k + 40, 2)}
    print(f"    k={k:2d}: residues of y mod 3^{k} over 20 odd q >= k: {vals} "
          f"| predicted {target} | constant & correct: "
          f"{vals == {target}}")
    assert vals == {target}, f"3-adic residue prediction fails at k={k}: {vals} != {{{target}}}"

print()
print("(ii) non-vacuity: post-tape window with a NONEMPTY block, access = 0")
H = 20
mod = 1 << H
for q in (1001, 1001 + mod):
    y = (9 ** q - 1) // 8
    xs = [y]
    for _ in range(H + 8):
        xs.append(T(xs[-1]))
    w = tuple(x & 1 for x in xs[:H])
    hops, r = [], 0
    while r < H:
        if w[r] == 1 and (r == 0 or w[r - 1] == 0):
            d = 0
            while r + d < H and w[r + d] == 1:
                d += 1
            g = 0
            while r + d + g < H and w[r + d + g] == 0:
                g += 1
            if r + d + g < H and w[r + d + g] == 1:
                dn = 0
                while r + d + g + dn < H and w[r + d + g + dn] == 1:
                    dn += 1
                if r + d + g + dn < H:
                    m = (xs[r] + 1) >> d
                    xn = xs[r + d + g]
                    mn = (xn + 1) >> v2(xn + 1)
                    hops.append({"r": r, "d": d, "g": g, "d_next": dn,
                                 "regime": (g == 1 and mn <= m),
                                 "v3_m": v3(m), "m>=2^g": m >= 2 ** g})
                else:
                    break
            else:
                break
        r += 1
    # blocks: maximal nonempty regime runs + the first exit
    blocks, run = [], 0
    for h in hops:
        if h["regime"]:
            run += 1
        else:
            if run >= 1:
                blocks.append({"stretch": run, "exit_r": h["r"], "exit_g": h["g"],
                               "type": "A" if h["g"] >= 2 else "B"})
            run = 0
    n = (1 << (2 * q)) - 1
    win_lo, win_hi = 2 * q + 3, 2 * q + 3 + H
    access = sum((n >> k) & 1 for k in range(win_lo, win_hi))
    print(f"    q={q}: n bitlength {2*q}; window [{win_lo},{win_hi}) is post-tape; "
          f"y has {y.bit_length()} bits")
    print(f"      hops: {[(h['r'], h['d'], h['g'], h['regime'], h['m>=2^g']) for h in hops]}")
    print(f"      NONEMPTY BLOCKS: {blocks}")
    print(f"      access payment over the window I_j-sum = {access}")
    assert blocks, f"q={q}: expected at least one nonempty block in the window"
    assert access == 0, f"q={q}: post-tape access payment must be 0, got {access}"

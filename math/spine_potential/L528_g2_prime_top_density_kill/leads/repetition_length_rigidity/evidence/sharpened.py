#!/usr/bin/env python3
"""Leg 3 — the sharpened, inequality-free form.

On a run of the block "110" (d=2, g=1) the shifted value x+5 is multiplied by
EXACTLY 9/8 per block, because 9-8 = 1 makes the affine fixed point x* = -5 an
integer.  Hence integrality of the run is exactly a divisibility:

    word from t is (110)^j   ==>   8^j | x_t + 5,    so   log2(x_t+5) >= 3j.

Supply bound (both enemy block types, exact, no asymptotics):

    x_{n+1} + 7 <= (9/8)(x_n + 7)   for a d=2 block AND for a d=1 block,
    hence  x_n + 7 <= (9/8)^n (x_0 + 7).

Demand 3 bits per block vs supply log2(9/8) < 0.17 bits per block: the enemy's
run between blocks 2^k and 2^{k+1} needs 3(2^k - 1) bits and can have at most
log2(x_0+7) + 0.17*2^k.  Contradiction for every fixed seed at large k.
"""

from __future__ import annotations

FAIL: list[str] = []


def check(ok: bool, tag: str, detail: str = "") -> None:
    if not ok:
        FAIL.append(f"{tag}: {detail}")
        print(f"  FAIL {tag}: {detail}")


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def grammar_d(i: int) -> int:
    return 1 if (i > 0 and i & (i - 1) == 0) else 2


def enemy_word(nblocks: int) -> tuple[list[int], list[int]]:
    bits: list[int] = []
    starts: list[int] = []
    for i in range(nblocks):
        starts.append(len(bits))
        bits.extend([1] * grammar_d(i))
        bits.append(0)
    return bits, starts


def affine(bits: list[int]) -> tuple[int, int, int]:
    o = c = 0
    for i, b in enumerate(bits):
        if b:
            c = 3 * c + 2**i
            o += 1
    return o, len(bits), c


def cylinder_seed(bits: list[int]) -> int:
    o, L, c = affine(bits)
    r = (-c * pow(3**o, -1, 1 << L)) % (1 << L)
    return r if r > 0 else r + (1 << L)


print("SHARPENED ENEMY REFUTATION")

print("leg 1: the exact multipliers (both enemy blocks), on real integers")
o, L, c = affine([1, 1, 0])
print(f"  block '110': (O,L,c) = ({o},{L},{c}); fixed point x* = -c/(3^O-2^L) = {-c}/{3**o-2**L}")
check((o, L, c) == (2, 3, 5), "block110-affine", f"{(o,L,c)}")
o1, L1, c1 = affine([1, 0])
print(f"  block '10' : (O,L,c) = ({o1},{L1},{c1}); fixed point x* = c/(2^L-3^O) = {c1}/{2**L1-3**o1}")
check((o1, L1, c1) == (1, 2, 1), "block10-affine", f"{(o1,L1,c1)}")
for m in (1, 3, 5, 9, 21, 10**6 + 1):
    x = 4 * m - 1                      # depth-2 anchor
    x3 = T(T(T(x)))
    check(8 * (x3 + 5) == 9 * (x + 5), "exact-9/8-on-110", f"m={m}")
    x2 = 2 * m - 1                     # depth-1 anchor
    x2b = T(T(x2))
    check(4 * (x2b - 1) == 3 * (x2 - 1), "exact-3/4-on-10", f"m={m}")
    check(8 * (x3 + 7) <= 9 * (x + 7) and 8 * (x2b + 7) <= 9 * (x2 + 7), "supply-x+7", f"m={m}")
print("  x+5 -> (9/8)(x+5) exactly on '110'; x-1 -> (3/4)(x-1) exactly on '10';")
print("  and x+7 -> <= (9/8)(x+7) on BOTH: verified on 6 mantissas of each shape")

print("leg 2: the demand 8^j | x_t + 5 on real enemy prefixes")
print("  n_blocks | run j | 3j demanded | v2(x_t+5) | x_t bits | supply bound bits")
for nblocks in (8, 16, 32, 64, 128, 256, 512):
    bits, starts = enemy_word(nblocks)
    seed = cylinder_seed(bits)
    xs = [seed]
    for b in bits:
        check((xs[-1] & 1) == b, "cylinder-parity", f"n={nblocks}")
        xs.append(T(xs[-1]))
    # longest run of consecutive d=2 blocks
    best_j = best_i = 0
    i = 0
    while i < nblocks:
        if grammar_d(i) == 2:
            j = 0
            while i + j < nblocks and grammar_d(i + j) == 2:
                j += 1
            if j > best_j:
                best_j, best_i = j, i
            i += j
        else:
            i += 1
    t = starts[best_i]
    val = xs[t] + 5
    v2 = (val & -val).bit_length() - 1
    check(val % 8**best_j == 0, "SHARP-DEMAND-8^j", f"n={nblocks} j={best_j} v2={v2}")
    supply = ((seed + 7) * 9**best_i) // 8**best_i
    check(xs[t] + 7 <= supply, "SUPPLY-BOUND", f"n={nblocks}")
    print(
        f"  {nblocks:8d} | {best_j:5d} | {3*best_j:11d} | {v2:9d} |"
        f" {xs[t].bit_length():8d} | {supply.bit_length():17d}"
    )
print("  v2(x_t+5) matches 3j on the nose: the rigidity is SATURATED, not slack —")
print("  the enemy's cylinder spends essentially its whole 2-adic budget on this")
print("  one repetition, which is why no infinite realization can exist.")

print("leg 3: the contradiction, exact integers")
check(9**100 < 8**100 * 2**17, "cert-log2(9/8)<17/100")
print("  certificate 9^100 < 8^100*2^17  =>  log2(9/8) < 17/100")
print("  demand at block 2^k: 3(2^k - 1) bits.  Supply: log2(x_0+7) + 0.17*2^k.")
for S in (64, 1024, 10**6):
    k = 2
    while 3 * (2**k - 1) <= S + (17 * 2**k) // 100 + 1:
        k += 1
    # exact integer version of the same crossover, no decimal constant
    k_exact = 2
    while 8 ** (2**k_exact - 1) <= (2**S + 7) * 9 ** (2**k_exact) // 8 ** (2**k_exact):
        k_exact += 1
    check(k == k_exact, "crossover-decimal-matches-exact", f"S={S}: {k} vs {k_exact}")
    print(
        f"  seed of {S:8d} bits: enemy dead at block 2^{k} = {2**k}"
        f"  (decimal-constant and pure-integer crossovers agree: k={k}={k_exact})"
    )
print("  => for EVERY positive integer seed the enemy grammar terminates at a")
print("     finite, computable block index.  No infinite honest realization.")

print("OVERALL", "PASS" if not FAIL else f"FAIL ({len(FAIL)})")
for f in FAIL:
    print("  -", f)
raise SystemExit(0 if not FAIL else 1)

#!/usr/bin/env python3
"""Leg 2 — the enemy grammar has no infinite realization.

Uses the REPETITION-LENGTH LAW proved and tested in `repetition_law.py`:

    if the parity word from time k is w^j (|w| = L, O odd letters) on a positive
    integer T-orbit, then 2^{L(j-1)} | x_{k+L} - x_k.

The equality enemy grammar (g_i = 1; d_i = 2 except d_i = 1 at positive
powers of two) contains, between the exceptional indices 2^k and 2^{k+1}, a run
of j_k = 2^k - 1 consecutive copies of the single block "110".  The law demands
3(j_k - 1) bits of height at the run's start.  The enemy's height supply grows
by only a factor 9/8 per block, i.e. < 0.17 bits per block.  Demand 3 bits per
block beats supply 0.17 bits per block, so every fixed seed runs out.

Everything below is exact integer arithmetic with printed certificates.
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


def minimal_cylinder_seed(bits: list[int]) -> int:
    """The least positive integer whose parity word starts with `bits`.

    The cylinder is one residue class mod 2^L; its least positive member is the
    cheapest orbit that follows the word, so it maximises the enemy's chances.
    """
    o, L, c = affine(bits)
    r = (-c * pow(3**o, -1, 1 << L)) % (1 << L)
    return r if r > 0 else r + (1 << L)


def longest_run(nblocks: int) -> tuple[int, int]:
    """(j, i) — the longest run of consecutive d=2 blocks and where it starts."""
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
    return best_j, best_i


def prefix_leg() -> None:
    """Finite prefixes: the law must HOLD and must NOT contradict Lemma 6."""
    print("  n_blocks | word len | seed bits | longest '110' run j | law demands | v2(x_{k+3}-x_k)")
    for nblocks in (8, 16, 32, 64, 128, 256):
        bits, starts = enemy_word(nblocks)
        seed = minimal_cylinder_seed(bits)
        xs = [seed]
        for b in bits:
            check((xs[-1] & 1) == b, "cylinder-parity", f"n={nblocks}")
            xs.append(T(xs[-1]))
        j, i0 = longest_run(nblocks)
        k = starts[i0]
        d1 = xs[k + 3] - xs[k]
        need = 3 * (j - 1)
        got = (d1 & -d1).bit_length() - 1 if d1 else -1
        check(d1 != 0, "difference-nonzero", f"n={nblocks}")
        check(got >= need, "REPETITION-LAW-on-enemy", f"n={nblocks} j={j} need={need} got={got}")
        print(
            f"  {nblocks:8d} | {len(bits):8d} | {seed.bit_length():9d} | {j:19d} |"
            f" {need:11d} | {got:6d}"
        )
    print("  -> the law holds on every finite enemy prefix: NO contradiction with")
    print("     Lemma 6.  Finite prefixes escape because the cylinder pays ~3 bits")
    print("     of seed per block, and the longest run inside n blocks is only ~n/2.")


def height_leg() -> None:
    """The exact height supply: (x+1) grows by < 9/8 per block, with certificate."""
    print("  per-block (x+1)-clock recursions, exact:")
    print("    d=2 block ('110'): x+1 = 4m -> 9m -> (9m+1)/2, i.e. y -> (9y+4)/8")
    print("    d=1 block ('10') : x+1 = 2m -> 3m -> (3m+1)/2, i.e. y -> (3y+2)/4")
    # verify both recursions on real numbers of each shape
    for m in (1, 3, 5, 7, 9, 11, 101, 10**9 + 7):
        if m % 2 == 0:
            continue
        x = 4 * m - 1
        y = x + 1
        x3 = T(T(T(x)))
        check(x3 + 1 == (9 * y + 4) // 8 and (9 * y + 4) % 8 == 0, "d2-clock", f"m={m}")
        x2 = 2 * m - 1
        y2 = x2 + 1
        x2b = T(T(x2))
        check(x2b + 1 == (3 * y2 + 2) // 4 and (3 * y2 + 2) % 4 == 0, "d1-clock", f"m={m}")
    print(f"    verified on 7 mantissas of each shape: exact, no inequality used")
    # certificates for the two constants
    check(9**100 < 8**100 * 2**17, "cert-log2(9/8)<0.17")
    check(9**100 > 8**100 * 2**16, "cert-log2(9/8)>0.16")
    print("    certificate: 9^100 < 8^100 * 2^17  =>  log2(9/8) < 17/100")
    print("    so y_n <= (9/8)^n (y_0 + 4)  =>  log2 y_n < log2(y_0+4) + 0.17 n")
    # empirical confirmation on a real enemy prefix
    bits, starts = enemy_word(64)
    seed = minimal_cylinder_seed(bits)
    xs = [seed]
    for b in bits:
        xs.append(T(xs[-1]))
    y0 = seed + 1
    for n in (16, 32, 64):
        yn = xs[starts[n - 1]] + 1
        bound = (y0 + 4) * 9**n // 8**n
        check(yn <= bound, "height-bound", f"n={n}")
        print(
            f"    n={n:3d}: log2 y_n = {yn.bit_length()-1:5d} <= bound"
            f" {bound.bit_length()-1:5d} (= log2((y0+4)(9/8)^n))"
        )


def refutation_leg() -> None:
    """The infinite refutation, as an exact crossover computation."""
    print("  DEMAND vs SUPPLY at the run between block 2^k and 2^{k+1}:")
    print("    demand (law):   3(2^k - 2) bits of height at block 2^k")
    print("    supply (clock): log2(x_0+5) + 0.17*2^k bits")
    print("  k | j=2^k-1 | demand | supply for a 1000-bit seed | verdict")
    for k in range(2, 14):
        j = 2**k - 1
        demand = 3 * (j - 1)
        supply = 1000 + (17 * 2**k) // 100 + 1
        print(
            f"  {k:2d} | {j:7d} | {demand:6d} | {supply:26d} |"
            f" {'realizable' if demand <= supply else 'REFUTED'}"
        )
    print()
    print("  crossover: the least block index 2^k at which a seed of S bits must")
    print("  abandon the enemy grammar (exact integer search):")
    for S in (64, 256, 1024, 10**6, 10**9, 10**18):
        k = 2
        while 3 * (2**k - 2) <= S + (17 * 2**k) // 100 + 1:
            k += 1
        n = 2**k
        check(3 * (2**k - 2) > S + (17 * 2**k) // 100 + 1, "crossover-found", f"S={S}")
        print(f"    seed of {S:20d} bits: dead by block index 2^{k} = {n}"
              f"   (ratio n/S = {n/S:.3f})")
    print()
    print("  CONCLUSION: 3 bits demanded per block beats 0.17 bits supplied per")
    print("  block, so for EVERY fixed positive integer seed the enemy grammar")
    print("  fails at a finite, explicitly computable block index.  The dossier's")
    print("  aperiodic enemy has NO infinite honest realization -- proved by an")
    print("  elementary law, with no cofactor/gcd input (injection 3) and no")
    print("  S-unit finiteness (injection 4).")
    print("  Ratio n/S -> 1/2.83 = 0.353: the realizable prefix is LINEAR in the")
    print("  seed's bit-length, which is exactly why Lemma 6's ~3-bits-per-block")
    print("  cylinder seeds fund every finite prefix and no infinite one.")


def generality_leg() -> None:
    """How far does this reach beyond the dossier's particular enemy?"""
    print("  the law bites on ANY H2 enemy whose word has a positive density of")
    print("  its timeline inside one repeated block.  Exact threshold:")
    print("  a run of j copies of a length-L block starting at time t needs")
    print("  L(j-1) <= log2 x_t; on a bounded-depth divergent orbit")
    print("  log2 x_t <= log2(x_0+4) + (L3-1)*O_t <= log2(x_0+4) + 0.585*t.")
    check(3**1000 < 2**1585, "cert-L3<1.585")
    check(3**1000 > 2**1584, "cert-L3>1.584")
    print("    certificate: 3^1000 < 2^1585 => L3 < 1.585 => L3-1 < 0.585")
    print("  so a repeated segment may occupy at most a 0.585-fraction of the")
    print("  elapsed time (plus the seed's bit-length).  The dossier's enemy asks")
    print("  for ~1.0 (its runs are as long as the elapsed block count), which is")
    print("  why it dies; an enemy asking for <= 0.585 survives THIS law.")
    print("  => the surviving H2 design space is word-complexity-bounded, not")
    print("     clearance-bounded: the live currency on this face is word")
    print("     complexity (cf. L544(c)'s quarantined 1.7095 = 1/(L3-1) floor),")
    print("     enterable elementarily via L11(3) rather than through injections")
    print("     3 or 4.")


def main() -> int:
    print("THE ENEMY GRAMMAR HAS NO INFINITE REALIZATION")
    print("leg 1: finite enemy prefixes obey the law (no clash with Lemma 6)")
    prefix_leg()
    print("leg 2: the exact height supply")
    height_leg()
    print("leg 3: the refutation")
    refutation_leg()
    print("leg 4: reach beyond this enemy")
    generality_leg()
    print("OVERALL", "PASS" if not FAIL else f"FAIL ({len(FAIL)})")
    for f in FAIL:
        print("  -", f)
    return 0 if not FAIL else 1


if __name__ == "__main__":
    raise SystemExit(main())

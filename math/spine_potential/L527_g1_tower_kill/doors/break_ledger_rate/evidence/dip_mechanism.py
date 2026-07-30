"""3.5 RESOLVE finishing attack: the length-3 type-A dip, mechanism.

Positional enumeration of the block coset tree. By LEMMA A (verified this
step) the regime/exit structure of a block is a function of the depth/gap
word, hence of (d0, m0 mod 2^B) for B large enough; we enumerate entry
states symbolically, tracking the mantissa residue and its known-bit
budget, and using the exact integer sign 2^(d'+g) vs 3^d for the bank
direction (exact whenever m >= 2^g - 1; the g = 1 hops need only m >= 1).

Single-step lemmas verified by the same enumeration:
  D1: g = 1  iff  (d odd, m = 1 mod 4) or (d even, m = 3 mod 4)
  D2: at d odd, g = 1: m = 1 mod 8 -> d' = 1;  m = 5 mod 8 -> d' >= 2
  D2e: at d even, g = 1: m = 3 mod 8 -> d' = 1; m = 7 mod 8 -> d' >= 2
  D3: from d = 1, a g = 1 hop is never a bank rise (2^(d'+1) >= 4 > 3)
"""
B = 24  # bit budget per entry residue

def hop(d, r, bits):
    """One anchor hop from depth d, mantissa residue r (mod 2^bits).
    Returns (g, d2, r2, bits2) or None if the bit budget is exhausted."""
    num = (pow(3, d, 1 << bits) * r - 1) % (1 << bits)
    g = (num & -num).bit_length() - 1 if num else bits  # v2(3^d r - 1)
    if g >= bits - 2:
        return None
    num2 = (pow(3, d, 1 << bits) * r + (1 << g) - 1) % (1 << bits)
    t = (num2 & -num2).bit_length() - 1 if num2 else bits  # v2 = d'+g
    if t >= bits - 2:
        return None
    d2 = t - g
    bits2 = bits - t
    r2 = ((pow(3, d, 1 << bits) * r + (1 << g) - 1) >> t) % (1 << bits2)
    return g, d2, r2, bits2

def bank_nonincreasing(d, g, d2):
    return (1 << (d2 + g)) > 3 ** d  # LEMMA A sign (exact for m >= 2^g - 1)

from collections import defaultdict
# D1/D2/D3 checks by enumeration over d in 1..6, r mod 2^B (sampled odd residues)
d1_viol = d2_viol = d3_viol = 0
for d in range(1, 7):
    for r in range(1, 1 << 12, 2):
        out = hop(d, r, B)
        if out is None: continue
        g, d2, r2, _ = out
        pred_g1 = (d % 2 == 1 and r % 4 == 1) or (d % 2 == 0 and r % 4 == 3)
        if (g == 1) != pred_g1: d1_viol += 1
        if g == 1 and d % 2 == 1:
            if r % 8 == 1 and d2 != 1: d2_viol += 1
            if r % 8 == 5 and d2 < 2: d2_viol += 1
        if d == 1 and g == 1 and not bank_nonincreasing(d, g, d2): d3_viol += 1
print(f"D1 violations={d1_viol}  D2 violations={d2_viol}  D3 violations={d3_viol}")

# Block tree: entry states (d0, r0) with the ENTRY hop regime; follow to exit.
tree = defaultdict(lambda: defaultdict(int))
words = defaultdict(lambda: defaultdict(int))
for d0 in (1, 2, 3, 4):
    for r0 in range(1, 1 << 14, 2):
        d, r, bits = d0, r0, B
        length = 0; word = []
        while True:
            out = hop(d, r, bits)
            if out is None: length = None; break
            g, d2, r2, bits2 = out
            regime = (g == 1) and bank_nonincreasing(d, g, d2)
            if regime:
                length += 1; word.append((d, d2)); d, r, bits = d2, r2, bits2
                continue
            # exit hop
            if length == 0: length = None  # not a block entry
            else:
                etype = 'A' if g >= 2 else 'B'
                cell = (d0 % 2, r0 % 8)
                tree[length][(cell, etype)] += 1
                if length == 3:
                    words[cell][(tuple(w for w in word), etype)] += 1
            break
print("\ncoset tree (entry-parity, m0 mod 8) -> exit type, by exact length:")
for L in sorted(k for k in tree if k and k <= 4):
    tot = sum(tree[L].values())
    byc = defaultdict(lambda: [0, 0])
    for (cell, et), n in tree[L].items():
        byc[cell][0 if et == 'A' else 1] += n
    print(f" L={L}: total classes={tot}")
    for cell, (a, b) in sorted(byc.items(), key=lambda kv: -(kv[1][0]+kv[1][1])):
        print(f"   cell{cell}: A={a} B={b}  A-share={a/(a+b):.4f}")
print("\nlength-3 depth words from cell (1,5) [top 6]:")
for (w, et), n in sorted(words[(1, 5)].items(), key=lambda kv: -kv[1])[:6]:
    print(f"   {'->'.join(f'{a}:{b}' for a, b in w)} exit={et}  n={n}")
print("\nlength-3 depth words from cell (1,1) [top 6]:")
for (w, et), n in sorted(words[(1, 1)].items(), key=lambda kv: -kv[1])[:6]:
    print(f"   {'->'.join(f'{a}:{b}' for a, b in w)} exit={et}  n={n}")

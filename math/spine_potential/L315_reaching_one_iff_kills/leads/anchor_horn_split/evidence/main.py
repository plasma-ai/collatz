import sys
# Does the ANCHOR BLOCK PROFILE carry L527/L528's checkpoint-depth and
# present-domination vocabulary?
# Definitions taken from lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean:
#   d3Term x k = 3*v2(T^k(x)+1) - 2k ;  d3 x = max_k d3Term x k (attained) ;
#   pdVal x = 3*v2(x+1) ;  IsPd x  <->  d3 x = pdVal x .
# Block decomposition (anchor card (1)): blocks are d_j>=1 odd steps then g_j>=1 even.

def T(x): return (3*x+1)//2 if x % 2 else x//2
def v2(m):
    v = 0
    while m % 2 == 0: m //= 2; v += 1
    return v

def d3_and_pd(x):
    """Exact d3 via a rigorous truncation.
    For m >= 0:  2^m (T^m x + 1) <= 3^m (x+1)  =>  v2(T^m x+1) <= log2(3^m(x+1)/2^m),
    so d3Term(m) <= 3*log2(1.5)*m + 3*log2(x+1) - 2m < 0 once m > 12.25*log2(x+1).
    K = 13*bitlen(x+1) + 10 is therefore past every possibly-maximal index."""
    K = 13*(x+1).bit_length() + 10
    y, best = x, None
    for k in range(K):
        t = 3*v2(y+1) - 2*k
        best = t if best is None else max(best, t)
        y = T(y)
    return best, 3*v2(x+1)

def blocks_of(n, nblocks):
    """Decompose n's T-orbit into (d_j,g_j) blocks; return blocks and the
    anchor values x_{r_j} (value at the END of block j, i.e. start of block j+1)."""
    x = n
    while x % 2 == 0: x //= 2          # discard the finite opening even segment
    open_anchor = x
    bl, anchors, cur = [], [], x
    for _ in range(nblocks):
        d = 0
        while cur % 2 == 1: cur = T(cur); d += 1
        g = 0
        while cur % 2 == 0 and g < 10**6:
            nxt = T(cur)
            g += 1
            cur = nxt
            if cur % 2 == 1: break
        bl.append((d, g)); anchors.append(cur)
    return open_anchor, bl, anchors

print("== PROP 1:  d_{j+1} = v2(x_{r_j} + 1)   (block profile == checkpoint depths) ==")
bad = tot = 0
for n in [7, 27, 31, 255, 703, 9663, 77671, 1000003, 3141593, 4194303]:
    op, bl, anc = blocks_of(n, 12)
    seq = [op] + anc[:-1]                   # opening anchors of blocks 1..12
    for j,(d,g) in enumerate(bl):
        tot += 1
        if d != v2(seq[j]+1): bad += 1
    print(f"  n={n:>8} opening={op:<9} blocks={bl[:6]}...")
    print(f"           depths v2(x+1)={[v2(s+1) for s in seq[:6]]}...  match={all(bl[j][0]==v2(seq[j]+1) for j in range(len(bl)))}")
print(f"  TOTAL block/depth comparisons={tot}  mismatches={bad}")

print("\n== PROP 2: at an anchor, D3 is attained at an anchor, and")
print("   D3(x_{r_j}) = max_{j'>=j} [ 3 d_{j'+1} - 2 (N_{j'} - N_j) ] ==")
bad2 = tot2 = 0
for n in [7, 27, 255, 703, 9663, 77671]:
    op, bl, anc = blocks_of(n, 14)
    seq = [op] + anc[:-1]
    N = [0]
    for d,g in bl: N.append(N[-1] + d + g)
    for j in range(6):                       # compare only where the future is in-window
        x = seq[j]
        d3, pdv = d3_and_pd(x)
        formula = max(3*bl[jp][0] - 2*(N[jp] - N[j]) for jp in range(j, len(bl)))
        ispd_direct = (d3 == pdv)
        ispd_comb = all(3*bl[jp][0] - 2*(N[jp]-N[j]) <= 3*bl[j][0] for jp in range(j+1, len(bl)))
        tot2 += 1
        if d3 != formula or ispd_direct != ispd_comb: bad2 += 1
        if j < 3:
            print(f"  n={n:<7} j={j} x={x:<9} D3={d3:<4} formula={formula:<4} pdVal={pdv:<4}"
                  f" IsPd(kernel def)={ispd_direct} IsPd(block-combinatorial)={ispd_comb}")
print(f"  TOTAL anchor comparisons={tot2}  mismatches={bad2}")

print("\n== PROP 3 (algebraic): the retired H2_V clause IS the one-step pd inequality")
print("   with the depth term capped by a uniform V. ==")
print("   pd at consecutive anchors j -> j+1 requires (from PROP 2, j'=j+1):")
print("     3 d_{j+2} - 2(N_{j+1}-N_j) <= 3 d_{j+1}")
print("     i.e.  3 d_{j+2} <= 3 d_{j+1} + 2(d_{j+1}+g_{j+1}) = 5 d_{j+1} + 2 g_{j+1}")
print("   Reindexing j+1 -> j :   3 d_{j+1} <= 5 d_j + 2 g_j")
print("   The retired H2_V clause (anchor card section 5) is:")
print("                            3 d_{j+1} <= 5 V   + 2 g_j")
print("   => H2_V is EXACTLY the one-step present-domination inequality with the")
print("      varying depth d_j replaced by a uniform constant V.")
print("   Consequence 1 (gap explained): the exhibited gap word (d_j,g_j)=(j,1),")
print("      having d_j = j -> infinity, is an H1/L527-class word, and no choice")
print("      of V repairs the H2_V coverage.")
print("   Consequence 2 (NO horn containment): the cofinal H2_V word class is NOT")
print("      contained in the H2/L528 horn — counterexample checked below.")
gap = [(j,1) for j in range(1, 9)]
print(f"   gap word first blocks={gap}")
print(f"   its depth sequence d_j = {[d for d,g in gap]} -> infinity  (H1 class)")
for V in (0, 3, 23, 100):
    firstfail = next(j for j in range(1, 400) if 3*(j+1) > 5*V + 2*1)
    print(f"     V={V:<4}: first block index where 3 d_(j+1) > 5V + 2 g_j  is j={firstfail}")

print("\n== COUNTEREXAMPLE (section 3, consequence 2): the word W with g_j = 1,")
print("   d_j = 1 (j odd), d_j = 4^(j/2) (j even) is eligible, H2_V-cofinal at")
print("   V=1, and has NO pd position at all (H1 class). ==")
H = 40  # blocks in horizon
dW = [0] + [1 if j % 2 else 4 ** (j // 2) for j in range(1, H + 1)]  # d[1..H]
gW = [0] + [1] * H
DW = [0] * (H + 1)
NW = [0] * (H + 1)
for j in range(1, H + 1):
    DW[j] = DW[j - 1] + dW[j]
    NW[j] = NW[j - 1] + dW[j] + gW[j]
bad3 = 0
# (i) eligibility: R_j = 3^{D_j}/2^{N_j} -> infinity with a convergent inverse
# ledger, via R_j >= 2^j WITHOUT giant integers: 3^12 = 531441 > 524288 = 2^19,
# so 3^D > 2^(19 D / 12), and 19 D >= 12 (N + j) suffices for R_j >= 2^j; then
# R_j -> infinity and sum R_j^{-1} <= sum 2^{-j} on the tail.
if not (3 ** 12 > 2 ** 19): bad3 += 1
for j in range(4, H + 1):
    if not (19 * DW[j] >= 12 * (NW[j] + j)): bad3 += 1
print(f"  (i) eligibility: R_j >= 2^j for 4 <= j <= {H} via 3^12 > 2^19 — violations so far: {bad3}")
# (ii) H2_V cofinal at V=1: at every even j, d_{j+1} = 1 and 3 <= 2 g_j + 5.
even_hits = sum(1 for j in range(2, H, 2) if 3 * dW[j + 1] <= 2 * gW[j] + 5)
if even_hits != len(range(2, H, 2)): bad3 += 1
print(f"  (ii) H2_V (V=1) holds at all {even_hits} even j in horizon (cofinal by the pattern)")
# (iii) no pd position: every anchor, deepest odd offset, and first even offset
# in the horizon has a witnessing future block violating its IsPd criterion,
# with witness margins growing along both parities.  Beyond-horizon: the term
# at big block 2m from any fixed position is >= 3*4^m - 2*((4^m-4)/3 + 3m)
# -> (7/3)*4^m -> infinity, so d3 terms are unbounded and no pdVal is maximal.
margins = []
for j in range(0, H - 4):
    found = None
    for jp in range(j + 1, H):
        if 3 * dW[jp + 1] > 3 * dW[j + 1] + 2 * (NW[jp] - NW[j]):
            found = 3 * dW[jp + 1] - (3 * dW[j + 1] + 2 * (NW[jp] - NW[j]))
            break
    if found is None: bad3 += 1; found = 0
    margins.append(found)
    for i in (dW[j + 1] - 1, dW[j + 1]):  # deepest odd offset; first even offset
        ok = False
        for jp in range(j + 1, H):
            lhs = 3 * dW[jp + 1]
            if i < dW[j + 1]:
                rhs = 3 * dW[j + 1] + 2 * (NW[jp] - NW[j]) - 5 * i
            else:
                rhs = 2 * (NW[jp] - NW[j] - i)
            if lhs > rhs: ok = True; break
        if not ok: bad3 += 1
for par in (0, 1):
    tail = margins[par::2][-4:]
    if not all(tail[i] < tail[i + 1] for i in range(len(tail) - 1)): bad3 += 1
print(f"  (iii) no pd position in the {H}-block horizon; witness margins grow along")
print(f"        both parities (last margins parity0={margins[0::2][-2:]} parity1={margins[1::2][-2:]})")
print(f"  counterexample violations: {bad3}")

print(f"\nFAIL-CLOSED GATE: prop1_mismatches={bad} prop2_mismatches={bad2} cex_violations={bad3}")
if bad or bad2 or bad3:
    print("ANCHOR HORN SPLIT CHECKS FAIL")
    sys.exit(1)
print("ANCHOR HORN SPLIT CHECKS PASS")

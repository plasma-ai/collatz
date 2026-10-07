---
name: theory/wall/wallb/d1/L294_coast_pin
desc: |
  L294 (the coast pin): the two-sided pd cone
  2(k-1) <= 3 v(x_p) <= D3(x_s) + 2k pins the first arrival after
  a coast EXACTLY — v(x_p) = floor(2k/3), zero freedom; chain
  anatomy D3(2^i y) = max(0, D3(y) - 2i) with exit depth
  ceil(D3(y)/2) independent of entry
  depth; the second currency is a prepayment mirror of the first;
  the funnel sharpened — deep coasting is self-defeating, the
  residual coast face is bounded-storage. Proved; map: T, q = 3.
tags: []
sources: []
id: L294
statement: |
  q = 3 throughout; no general-q claim. T is the 2-branch map
  T(x) = (3x+1)/2 for odd x, x/2 for even x (the shared tools
  package fixes the definitions); v(x) = v_2(x+1) is germ(-1)
  depth (the FIRST currency); D3(x) = max_{k>=0} (3 v(T^k(x)) -
  2k), attained under the certified stopping rule 3^3 < 2^5, with
  the W2 recursion D3(x) = max(3 v(x), D3(Tx) - 2); x is pd iff
  D3(x) = 3 v(x); a COAST time is a pd time with D3 = 0
  (equivalently an even pd time, equivalently pd with v = 0 — the
  AS0 degeneracy of L293). The SECOND currency is v_2(x). Consumed
  inputs, cited: RL-defer(b) and RL1 (L265), the OL0 pd predicate
  and the W2i recursion (L241), M1 certified stopping (L304,
  re-derived where consumed), Theorem FN and Lemma AS0 (L294's
  in-cluster predecessor L293). CP0-CP3 are UNCONDITIONAL
  any-orbit statements; ONLY CP4 rides Theorem FN's hypotheses.
  LEMMA CP0 (PD CONE, both sides): any orbit, any time s, any
  k >= 1, p = s + k the FIRST pd time after s. Then
  2(k - 1) <= 3 v(x_p) <= D3(x_s) + 2k. The pin window has width
  D3(x_s) + 2: width < 3 — at most one multiple of 3 inside — is
  possible ONLY at D3(x_s) = 0. The coast is exactly the rigidity
  locus of the arrival economy.
  THEOREM CP1 (THE COAST PIN): s a coast time, p = s + k the first
  pd time after s. Then 3 v(x_p) lies in {2k-2, 2k-1, 2k} — three
  consecutive integers containing EXACTLY ONE multiple of 3 — so
  v(x_p) = floor(2k/3) EXACTLY: the first-arrival depth after a
  coast is a DETERMINISTIC function of the gap, zero freedom. The
  attained endpoint by residue: 3 v = 2k at k == 0 mod 3, 2k - 2
  at k == 1, 2k - 1 at k == 2. At k = 1: v = 0, the arrival is
  itself a coast — adjacent-coast chaining, AS0's zero-gap
  re-derived forward.
  LEMMA CP2 (COAST-CHAIN ANATOMY): for odd y and i >= 0,
  D3(2^i y) = max(0, D3(y) - 2i) — an EXACT identity. With
  i0(y) = ceil(D3(y)/2) >= 2 (odd y has D3 >= 3v >= 3):
  (a) on a maximal halving run 2^m y -> ... -> y the coast points
  are exactly the prefix {2^i y : i0 <= i <= m} (present iff
  m >= i0), one maximal ADJACENT chain — maximal at the bottom
  (2^{i0-1} y has D3 > 0 = 3v, fd) and at the top (the run entry's
  predecessor is odd or the orbit start; odd points are never
  coast); (b) the chain's EXIT depth is v_2(exit) = i0(y) EXACTLY
  — INDEPENDENT of the entry depth m: engineered deep zones 2^j y
  buy coast LENGTH, never exit depth; (c) the i0 - 1 points after
  the exit coast are even and non-pd, so the first pd after a
  maximal chain sits at distance k >= i0 and carries
  v = floor(2k/3) >= 1: it is ODD. Chains are separated by odd
  arrivals; no coast chain is followed first by another.
  THEOREM CP3 (SECOND-CURRENCY CONVERSION): c the last coast of a
  maximal chain, y its odd part, m = v_2(x_c) = i0(y) the exit
  depth, p the first pd after c at distance k. Then k >= m and
  v(x_p) = floor(2k/3) >= floor(2m/3) >= floor(D3(y)/3): coast
  depth (second currency) converts into a germ(-1) arrival (first
  currency) at exchange rate 2/3 of the exit depth — at least 1/3
  of the odd part's stored charge. MIRROR IDENTITY: if y is itself
  pd then p = y, k = m = ceil(3 v(y)/2), and the pin returns
  v(x_p) = floor(2 ceil(3 v(y)/2)/3) = v(y) EXACTLY — the
  prompt-exit coast stores nothing and loses nothing; it mirrors
  the arrival its own odd part had already scheduled. Deferral
  past y (k > m, y not pd) manufactures strictly more, at
  RL-defer's rate. The second currency is a PREPAYMENT MIRROR of
  the first, never an independent store.
  THEOREM CP4 (THE FUNNEL SHARPENED; rides FN): a divergent
  T-orbit under Theorem FN's hypotheses satisfies AT LEAST ONE of:
  (I) FN-i in its committed windowed form; (II) THE POINTWISE
  SCORE HORN — for every M >= 1 there are cofinally many pd times
  p with v(x_p) > M, so MS_alpha([p, p]) > M on SINGLETON windows
  (the naked MS clause; the per-road window forms of FN-i are NOT
  claimed for these arrivals); (III) BOUNDED-STORAGE COASTING —
  cofinally many coast times AND some D0 bounds D3(y) at the odd
  parts y of all but finitely many maximal coast chains. Deep
  coasting is SELF-DEFEATING: deep chains mirror deep arrivals
  into (II).
  WHAT IS NOT CLAIMED (load-bearing): (1) NO kill on the coast
  horn — whether a divergent tail can walk (III) is open exactly
  as the realizability walls stand; CP4 narrows FN-ii, it does not
  close it. (2) (I)/(II)/(III) are NOT exclusive and no divergent
  orbit is claimed to realize any of them. (3) CP1's determinism
  is the FIRST arrival only; later arrivals from the same coast
  obey the cone, not the pin — realized negative control: the same
  (D3, k) = (3, 2) off-coast cell realizes v in {1, 2}. (4) The
  battery is convergent prefixes plus engineered members —
  calibration of the lemma logic, never divergence evidence;
  forward scans are horizon-fenced with skips counted (realized:
  zero skips). (5) The mirror identity needs y pd; for y not pd
  the conversion is a one-sided floor. (6) (III) does NOT bound
  the chain ENTRY depth m — deep entries over flat odd parts
  remain legal. (7) q = 3 committed domain throughout. Every
  quantitative leg is machine-checked in exact integer arithmetic
  by this claim's evidence [map: T, q = 3]
status: proved
tier: 0
depends_on:
  - L293
created: 2026-07-24T01:50:00Z
updated: 2026-10-07T20:26:20Z
---

# theory/wall/wallb/d1/L294_coast_pin

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L294_coast_pin/_proof|_proof]]: Proof of L294 (the coast pin): CP0 by RL-defer(b) below and the
iterated W2 recursion above; CP1 by the width-3 window containing
exactly one multiple of 3, per residue of k mod 3; CP2 by
splitting D3's defining sup at the halving prefix; CP3 by
chaining CP2(c), CP1, and floor monotonicity, with the mirror by
two-case (parity) evaluation; CP4 by finiteness of chains plus the
limsup dichotomy on odd-part storage.

[[theory/wall/wallb/d1/L294_coast_pin/evidence/_index|evidence/]]: Machine evidence for L294: pin and mirror arithmetic (exhaustive
to k = 3000, a = 2000), the 148-coast census pin with the forward
cone, the in-vivo pin at all 128 realized coasts (zero skips),
chain anatomy/exit parity/conversion at all 71 maximal chains,
engineered zero-storage zones and planted-deep mirrors, the cone
with the off-coast negative control, and the (III) classification
datum. 13 checks + 1 data line, exact integers; quick ~0.5 s,
full ~0.8 s, exit 0 = green.

***

**Significance.** The pin round of the F2 face program (the chain runs
L266, L291, L292, then
[[theory/wall/wallb/d1/L293_manufacture_funnel/_index|L293]], this claim,
L295, L296, and onward to L298, L307, L322). L293's funnel leaves the
coast horn as new terrain with one definitional handle — the forward
cap 3 v(x_{s+k}) <= 2k. This claim runs the confrontation that handle
invites: the cap and RL-defer's floor carry the SAME constant 2/3 on
OPPOSITE sides, and squeezing them yields exact rigidity rather than a
mere bound. Three consecutive integers contain exactly one multiple of
3, so the first-arrival depth after a coast is pinned to the gap —
zero freedom (CP1); the chain identity pins every coast chain's
convertible depth to its odd part's storage, independent of how deep
the zone was entered (CP2); and the exit arrival returns exactly what
the odd part had already scheduled (CP3's mirror). The consequence for
the funnel is CP4: walking the coast deep is self-defeating — deep
chains mirror deep arrivals, which is exactly what the score horn
reads — so the residual coast face is BOUNDED-STORAGE coasting, the
(III) face the chain's next round
([[theory/wall/wallb/d1/L295_flat_return_ledger/_index|L295]]) prices.

**Conventions.** T is the 2-branch map; step counts are T-steps and
never comparable across maps. pd, D3, and the certified stopping rule
are exactly those of
[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]]; evaluators fail
loud at their cap, never returning a cap artifact. A coast time is a
pd time with D3 = 0; on the committed domain this coincides with the
even pd times and with v = 0 (L293's AS0). Maximal coast chains are
maximal blocks of consecutive coast times; their odd part is the odd
part of any member. All verdict arithmetic is integer; no floats
anywhere.

**Scope.** q = 3, integral T-orbits, committed domain of the door-1
program. CP0-CP3 hold on ANY orbit with no divergence hypothesis —
the split between them and the FN-conditional CP4 is part of the
statement. Consumed committed objects — RL-defer(b) and RL1 (L265),
OL0 and W2i (L241), M1 (L304, re-derived where consumed), FN and AS0
([[theory/wall/wallb/d1/L293_manufacture_funnel/_index|L293]]) — are cited,
not re-proved. Engineered families (coast zones 2^j y to member scale
above 2^180, planted-deep odd parts y = 2^a z - 1 to a = 40) are
finite grids with caps stated on every evidence block.

**Rigidity against the cone (instructive).** CP0 alone reads as one
more inequality pair; the content of the round is where it becomes
equality. Off the coast the pin window has width D3 + 2 >= 5 and
genuinely admits multiple arrival depths at the same gap — the
evidence keeps a realized negative control ((D3, k) = (3, 2) with both
v = 1 and v = 2 attained) precisely so the claim cannot drift into
"the cone determines arrivals". On the coast the window narrows to
three consecutive integers and the multiple-of-3 constraint selects
one: determinism is a property of the D3 = 0 locus and of nothing
else. The same discipline applies to the chain-anatomy leg: exit-depth
independence is checked as the two-sided CP2 identity — fd depths
below i0 positive and non-pd, coast depths at or above i0 zero and pd
— because the one-sided v_2 reading is a definitional tautology that
constrains nothing.

**Area frame.** [[theory/wall/_index|The wall chapter's squeeze discipline made
exact: the funnel's cap and the deferral floor carry the same constant
2/3 on opposite sides, and where they meet the wall turns rigid — the
first arrival after a coast has zero freedom — so deep coasting defeats
itself and the coast face narrows to bounded storage]].

**Standing.** Proved (see [_proof.md](_proof.md)); every displayed
constant and identity is exercised by this claim folder's evidence in
exact integer arithmetic — the pin arithmetic exhaustively to
k = 3000, the census pin at every windowed battery coast, the in-vivo
pin at every realized coast point with zero horizon skips, the chain
anatomy with exit parity and conversion at every realized maximal
chain, the engineered zero-storage zones and planted-deep mirrors, the
general cone with its off-coast negative control, and the (III)
classification datum under its convergent-data fence. The open face is
the door: bounded-storage coasting, the (III) residual that CP4 leaves
standing and the chain's later rounds narrow. On 2026-10-07 the
statement's citation of the W2 recursion was corrected from L304 to
L241's (W2i), where that recursion is stated; L304 supplies M1 only.
On 2026-10-07 the proof's mirror-identity evaluation was corrected from
a three-case split on a mod 3 to a two-case split on the parity of a,
which is what ceil(3a/2) depends on (_proof.md, CP3). On 2026-10-07 the
proof's strictness step for y not pd was corrected from bare floor
monotonicity, which gives only floor(2k/3) >= floor(2m/3), to the fd
stretch identity 3 v(x_p) = D3(y) + 2(k - m) >= 2m + 1 from the W2
recursion, which gives v(x_p) >= floor(2m/3) + 1 (_proof.md, CP3).

## Roadmap

- [x] Proved as stated: the two-sided cone CP0, the coast pin CP1
  (zero freedom, with the off-coast negative control), the chain
  anatomy CP2, the second-currency conversion and mirror CP3, and
  the sharpened funnel CP4, all machine-checked in exact integer
  arithmetic (13 checks + 1 data line; quick ~0.5 s, full ~0.8 s,
  exit 0).
- [x] Tier 0, author-recorded; CP0-CP3 are unconditional any-orbit
  statements, only CP4 rides FN's hypotheses — the split is part of
  the statement.
- [x] Deep coasting is self-defeating (deep chains mirror deep
  arrivals into the score horn), so the coast horn narrows to the
  flat face.
- [ ] Bounded-storage coasting —
  [[research/wall/wallb/d1/coast_pin_l294/doors/bounded_storage_coasting/_index|bounded_storage_coasting]]:
  CP4's residual (III), open; (III) does not bound the chain ENTRY depth, so any
  closure must read something other than entry depth.

**Next:**
1. Price the flat returns: what a walk confined to bounded-storage
   re-certification must pay per segment while log2 x diverges —
   the terrain of the chain's next round
   ([[theory/wall/wallb/d1/L295_flat_return_ledger/_index|L295]]) and its
   successors (L296, L298, L307, L322).
2. Exploit the pin's determinism as a rigidity tool on the (III)
   face: first-arrival depths after coasts are exact functions of
   gaps, so a bounded-storage tail's arrival schedule is
   combinatorially constrained — read that schedule, not the entry
   depth.

## Research

Approaches and exploratory work concerning L294 are collected in
[[research/wall/wallb/d1/coast_pin_l294/_index|its research collection]].

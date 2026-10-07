---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/block_compression
title: Block compression and the cover-pricing wall
desc: |
  Two lemmas and a certificate-size verdict on the mod-Delta collider's
  certificate mechanism: the exact m-block compression of the corner
  residual (the 92-variable reduction), and the lattice-resolution
  floor on any interval-closure certificate — N_occ >= 2^70.02,
  CONDITIONAL on the open finite-net transfer, so >= 2^67.09 leaves
  against the door's 2^64.44 census ceiling once the transfer lands.
  The parity-cylinder P(n) floor is demoted to a measurement. Tier 0,
  rungs per result.
tags: []
sources: []
created: 2026-07-31T00:38:52Z
updated: 2026-10-07T21:35:31Z
---

# Block compression and the cover-pricing wall

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|..]]

***

**Tier: 0 (author-recorded).** Rungs are stated per result below; no
verification tier is asserted anywhere on this page. The independent
verification cited under Lemma D's corollary has no report retained in this
repository (the five-subject batch report under `evidence/verify/` does not
read this page), so its verdicts stand on this page's record alone; recorded
2026-10-07.

## Lemma A (m-block compression) — rung: candidate proof

Write a cycle word of the cell \((K,A)\) in block form: \(m\) blocks, block
\(j\) an odd run of length \(k_j\ge1\) then an even run of length \(e_j\ge1\),
\(K=\sum k_j\), \(A-K=\sum e_j\). Put \(P_j=\sum_{l<j}(k_l+e_l)\),
\(I_j=1+\sum_{l<j}k_l\). Then the initial residual is the exact \(m\)-term sum

\[
H_0=B_A=3\sum_{j=1}^{m}\frac{2^{P_j}}{3^{I_j}}
\Bigl(1-\bigl(\tfrac23\bigr)^{k_j}\Bigr)+\delta,
\qquad \delta=\frac{2^A-3^K}{3^K}.
\]

*Proof.* \(B_A=\sum_{i=1}^{K}2^{s_{i-1}}/3^{i}+2^A/3^K-1\) for letter partial
sums \(s_i\). Inside block \(j\) the letters are \(k_j-1\) units then
\(1+e_j\), so the block's terms are \(2^{P_j}3^{-I_j}(2/3)^r\), \(r<k_j\),
summing to \(3\cdot2^{P_j}3^{-I_j}(1-(2/3)^{k_j})\). \(\square\)

At the corner cell this makes \(H_0\) an exact function of **184 integers** —
the 92 block lengths — for a word of \(3.26\times10^{20}\) letters, with no
approximation. Two corollaries:

- **Blockwise ceiling (all depths).** Every term is positive and
  \(1-(2/3)^{k_j}\ge1/3\), so each block boundary obeys
  \(2^{P_j}/3^{I_j}\le H_0\le(X^*+1)/T\), i.e.
  \(P_j-I_j\log_23\le0.6172204\). L619's budget bound is this shape truncated
  at depth 122; the block form holds at every depth.
- \(\min\mathcal R_{K,A-K}=(2^A-2^K)/3^K>1\) iff \(\Delta>2^K\), so the
  window's floor \(H_0>1\) is internal to the language.

## Lemma C (certificate floor for interval closure) — rung: candidate proof

Let \(\Lambda_+=\{(x+1)/T: T<x\le X^*,\ x\equiv3\pmod4\}\), let the band be
\((1,(X^*+1)/T]\), let a *cell* be a \(4\delta\)-interval of the band, and let
\(N_{\rm occ}\) count cells containing at least one point of
\(\mathcal R^{92}_{\rm corner}\). Then any certificate for
\(\Lambda_+\cap\mathcal R^{92}_{\rm corner}=\varnothing\) whose every leaf is
closed by *lattice-disjointness* (its rational interval contains no permitted
lattice point) carries at least \(\lceil N_{\rm occ}/2\rceil\) intervals —
the floor is on the certificate's **total interval count** (a leaf carrying a
finite union of \(u\) intervals excludes the lattice only if each of its
\(u\) pieces has length \(<4\delta\)).

*Proof.* Consecutive points of \(\Lambda_+\) are exactly \(4\delta\) apart, so
each cell contains exactly one, so an interval containing none has length
\(<4\delta\) and meets at most two cells. The leaves' intervals cover every
language point in the band, hence every occupied cell. \(\square\)

**Corner constants** (Decimal, precisions 200 and 400 agreeing to 21 digits;
independently reproduced at 160/320 by a second author-side engine):
\(\log_2T=73.2504184291943385161\); band top \((X^*+1)/T=1.53391691602650261472\);
\(4\delta=2^{-71.250418429194338516}\);
\(N_{\rm cells}=(X^*-t_0)/4=1499639363615231875015=2^{70.3451055927698571468}\).

**The criterion.** Against the door's \(2^{64.44}\) census finishing ceiling,
interval closure lowers the door's finishing cost only if
\(N_{\rm occ}<2\cdot2^{64.44}=5.0050\times10^{19}\) — occupancy **below
3.337 %** of the cells.

## The measurement — rung: computational evidence

Full enumeration of the m-block class at analog cells (convergent cells of
\(\log_23\) with \(\Delta>0\)), counting cells of the *same* band shape:

| cell | m | in-band points | cells hit / available | occupancy |
|---|---|---|---|---|
| (41,65) | 2 | 464 | 22 / 22 | 100.00 % |
| (41,65) | 3 | 65486 | 22 / 22 | 100.00 % |
| (306,485) | 2 | 27149 | 244 / 245 | 99.59 % |
| (41,65) sub-octave | 3 | 55996 (28.4 %) | 12 / 12 | 100.00 % |
| (306,485) sub-octave | 2 | 26875 (49.5 %) | 131 / 131 | 100.00 % |

Saturation appears as soon as the class outnumbers the cells (by 21× and 111×
here). At the corner the m=92 class has
\(\binom{K-1}{91}\binom{A-K-1}{91}\approx2^{11279}\) members against
\(2^{70.35}\) cells, with an in-band fraction measured at 28–50 %. The
(306,485) m=3 row was started and not completed; recorded NOT
VERIFIED, corroboration only.

## Measured at the corner cell — rung: computational evidence

Lemma A makes the corner residual a function of 184 integers, so the class can
be sampled at the corner itself. The explicit descending-comb sub-family —
blocks \(j\le91\) with \((k_j,e_j)\) in the descending regime
\(0.5<\lambda k-e<4\) (\(\lambda=\log_23-1\)), block 92 absorbing the
remainders (weights exact by construction, closure automatic since
\(\lambda K-(A-K)=-\theta\)) — gives, at Decimal precision 80:

| alphabet | depth | members | in band | distinct 4δ-cells | min gap / 4δ |
|---|---|---|---|---|---|
| {5,6}×{1,2} | 9 | 262144 | 226224 (86.3 %) | **226224** | 3.312×10¹⁰ |
| 16-letter | 4 | 65536 | 58394 (89.1 %) | 58394 | 6.880×10¹¹ |

So \(N_{\rm occ}\ge226{,}224\) **at the corner cell**, with every in-band member
in its own cell. The family's maximum gap decays geometrically with depth
(ratio ≈0.37 per knob level, four consecutive ratios within 0.035) — the
interval-attractor signature, not the Cantor stall.

## Lemma D (the IFS attractor is an interval) — rung: candidate proof for the attractor statement; the finite-family transfer is OPEN

By Lemma A a comb member's residual is exactly the coding map of the affine IFS
\(f_{(k,e)}(x)=c_k+r_{(k,e)}x\), \(c_k=3(1-(2/3)^k)\),
\(r_{(k,e)}=2^{-(\lambda k-e)}=2^{k+e}/3^k\) (a **rational** map system): the
closure of the family's residual set is \(\tfrac13V+\delta\) with \(V\) the
attractor. For the alphabet \(\{5,6\}\times\{1,2\}\), \(V\) is the **full
interval** \(I=[1995/601,\,633/115]=[3.319467\ldots,\,5.504347\ldots]\).

*Proof.* \(V\) is the unique nonempty compact invariant set (Hutchinson). Each
\(f_i\) is increasing, so \(\min V,\max V\) are the extreme branches' fixed
points, giving \(I\). The four images of \(I\) cover \(I\) with no gap —
overlap margins 0.223894, 0.152333, 0.316101, verified in **exact rational
arithmetic** by a second author-side engine (the fixed points and image
endpoints are exact fractions). So \(I\) is invariant, hence \(V=I\).
\(\square\)

**Corollary (the occupancy figure) — REFUTED-AS-STATED; the occupancy
conclusion is OPEN pending a finite-net lemma.** The original display
claimed the depth-91 truncation lies within
\(r_{\max}^{91}|I|=2^{-83.03}\) of every attractor point, hence
\(4\delta\)-density and "every in-band cell is occupied, proved" with
\(N_{\rm occ}\ge1.2005\times10^{21}=2^{70.0242}\) (engine print
1200537821090292886602). The independent verification (a fresh-context
verifier's exact-`Fraction` closed-form endpoints against the
author's iterative `Decimal`) refuted the absorbing-tail error bound as
stated: the **finite** corner family is the depth-91 truncation *set*,
not an \(r_{\max}^{91}\)-net of the attractor — the identification of
the finite family with the infinite attractor is exactly the unproved
step. What stands: Lemma D's attractor statement (\(V=I\), exact
covering with positive overlap margins — that leg survived the same
pass), the cell-count arithmetic of the interval (the engine rows above
reproduce and are exit-determining), and the depth-20 affine-image
variants (\(N_{\rm occ}\ge2^{68.0938}\) at \(k_1=20\), \(2^{68.51}\),
\(2^{68.92}\) at 21, 22) **as interval cell counts, conditional on the
open transfer**. The named open act: an absorbing-tail finite-net lemma
with conservative exact counts (fixed-depth variant included) — until it
lands, the occupancy conclusion carries no "proved" label and the
mode-5a walling exponent is the only consumer kept available.

## The verdict — rung: candidate proof for mode 5a, CONDITIONAL on the open finite-net transfer

**The interval-closure mechanism (mode 5a) of the mod-Delta collider
cannot lower this door's finishing cost, conditional on the corollary's
open finite-net transfer.** Lemma C + the interval cell counts force
\(\ge2^{67.09}\) intervals (depth-20-compliant; \(\ge2^{69.02}\)
unconstrained) against the \(2^{64.44}\) ceiling — \(6.3\times\) to
\(24\times\) over the finish it was meant to undercut — **once** the
finite family's \(4\delta\)-density in its interval is proved (the
corollary's named open act). The occupancy margin (80 % against the
3.337 % threshold) is the interval's, not yet the finite family's. The
verdict is stated for mode 5a only; the 5b (cylinder) branch's floor is
demoted below.

**Scope.** Lemma D covers exactly the class the collider's design defines
(weight \(A\), \(K\) odd letters, min rotation, m=92 profile; the
L573/L574/L575 predicates are explicitly optional and not held). Family
membership is by construction — positive runs, exact weights via block 92,
automatic closure (\(\lambda K-(A-K)=-\theta\)), and min rotation by the
ascending-comb theorem: odd steps map \(v\to(3v+1)/2>(3/2)v\) and even steps
halve exactly, so each knob block multiplies its start by more than
\(2^{\lambda k_j-e_j}>1\) and the block starts ascend strictly; within a block
the odd run ascends and the even run descends by exact halvings to the next
start, and block 92's even run descends by exact halvings ending at \(x_0\)
itself — so every position after 0 exceeds \(x_0\), and the minimum sits at
block 1's start, the boundary of MINIMAL excess. The held-class membership of
the comb family is machine-checked (`comb_membership.py`): the theorem's
hypotheses hold exactly per member (exhaustive at knob depth 4; 4,096 random
depth-91 members, both alphabets), and the theorem's logic is verified on
1,684 exact rational orbits with a sharp planted control (64/64 violating
words displace the minimum). No held predicate prunes the family.

## The second horn — rung: candidate proof (floor) + computational evidence (scale)

A mode-5b leaf closes on a depth-\(n\) parity cylinder, which by L118(A) is one
class mod \(2^n\) — the design text carries one cylinder per node, so a
cylinder closure kills one shared-prefix class at a time (the per-class
reading, the one the design text supports). A class
word's prefix must obey \(B_i\le H_0\le(X^*+1)/T\) at every depth (an
inequality of the same shape as L619's, cited as definitional context —
the page consumes no L619 clause as a premise). **DEMOTED from a floor to
a measurement:** the budget condition is *necessary* for a class word, so
\(P(n)=\#\{\)length-\(n\) words with \(B_n\le(X^*+1)/T\}\) counts the
budget-surviving cylinders, and reading it as "leaves needed \(\ge P(n)\)"
reverses a necessary condition into a lower bound — that reversal is
refuted-as-stated (the design may close many budget-surviving classes under
one leaf unless an extendability/equality theorem is supplied, which this
page does not hold). What stands is the measurement itself, by exact DFS:
\(P(16)=2835\), \(P(24)=282764\), \(P(32)=34028047\), marginal growth 0.872
bits/letter rising toward \(H(1/\log_23)=0.950\); extrapolated
\(P(73)\approx2^{60.8}\), crossing \(2^{64.44}\) at depth 73–77 — the
window's own scale \(\log_2T=73.25\).

That is not a win for the design: enumerating surviving shared-prefix classes
and excluding each **is** L619's method, and its cost is what the door's
census ceiling already records. (Stated as prose judgment: it rests on reading
the design's operation 5 as a shared-prefix class exclusion — the only reading
under which a cylinder closes more than one integer at a time. Under the
narrower per-integer reading the floor is \(2^{70.35}\) and the horn exceeds
the ceiling outright.)

## Complete bar verdict

| closure mode | floor on certificate size | vs \(2^{64.44}\) |
|---|---|---|
| 5a, lattice-disjoint intervals | \(\ge2^{67.09}\) (depth-20-compliant; \(2^{69.02}\) unconstrained), CONDITIONAL on the finite-net transfer | over by 6.3–24× once the transfer lands |
| 5b, parity cylinders | no floor held — \(P(n)\approx2^{60.8}\) is a measurement of budget-surviving cylinders, not a leaf floor (necessary-condition reversal, refuted as stated) | open pending an extendability/equality theorem |

**The mod-Delta collider's 5a mode does not clear the restated bar once the
finite-net transfer lands; the 5b mode carries no held floor.** Its design
survives every pre-kill gate and its first lemma's attractor statement
holds; the page's verdict is conditional exactly where stated above, and
the two named open acts (the finite-net lemma; the 5b
extendability/equality theorem) are the only routes to strengthening it.

**The one open horn, named.** A theorem-grade floor for the parity-cylinder
mode (or the design's re-scoped 5b semantics) remains open; L118 does not
close it (its blindness is stated *without cyclic closure*, and the
certificate consumes closure). Any 5b-heavy certificate must also be
reconciled with the design's own gate 1, since by L118(A) each such closure is
exactly one congruence class mod \(2^{n(w)}\), i.e. finite local data.

**Where the content must come from instead.** At every analog cell tested the
number of in-band words with an *integral* affine fixed point is zero, and the
heuristic says why: the demand is \(\Delta\mid S(w)\) with
\(\log_2\Delta\approx A-73.25\), so the expected count over the whole class is
\(2^{11279-3.26\times10^{20}}\). The target is overwhelmingly true and
overwhelmingly not a covering theorem; the kill must consume \(\Delta\)'s size
arithmetically at the full modulus (the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/full_modulus_exponential_congruence/_index|full_modulus
lead]]).

## Runnable checks

All engines live in `evidence/block_compression/` (interpreter: any Python 3
with stdlib):

```sh
python3 evidence/block_compression/block_compression.py <output-dir>
python3 evidence/block_compression/suboctave_fast.py
python3 evidence/block_compression/corner_comb_family.py <output-dir> 9 basic
python3 evidence/block_compression/ifs_interval.py <output-dir>
python3 evidence/block_compression/ifs_depth20.py
python3 evidence/block_compression/prefix_entropy.py
python3 evidence/block_compression/comb_membership.py
```

The first prints `BLOCK COMPRESSION PASS: 0 failures` — Lemma A verified
exactly (Fractions) on 1387 block configurations and against \(\delta(x+1)\)
at each rational fixed point, the corner scale at two Decimal precisions, the
integral-fixed-point census, and the occupancy table's first three rows. The
second prints the two sub-octave rows; the third prints the corner-cell row
(`in_band=226224 ... distinct cells=226224`, `cells per in-band member =
1.0000`) and the max-gap ladder. The fourth prints
`COVERING CHECK: PASS -- V = I, an interval   gaps=[]` with the four image
intervals, the overlap margins, the depth-91 error \(2^{-83.03}\), and
`N_occ >= 1200537821090292886602 = 2^70.0242`; the fifth prints the
depth-20/21/22 hardened rows; the sixth prints the \(P(n)\) census through
n = 32 (the committed range covers every quoted row); the seventh prints
`COMB MEMBERSHIP PASS: 0 failures`.

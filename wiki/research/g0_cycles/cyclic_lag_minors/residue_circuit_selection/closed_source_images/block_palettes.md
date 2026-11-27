---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/block_palettes
desc: "Arbitrary mechanical block mixtures, exact native controls and the gap-free partition obstruction."
tags: []
sources: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/block_palettes

***

Use the palette notation of
[[theory/g0_cycles/L2994_closed_block_palette_spacing/_index|L2994]]:
D_V=2^A-3^K and M is the complete common native boundary modulus.
Use F0=43289/1909, Fbar=45198/1909 and delta=1-3^K/2^A for the core envelope;
H denotes the numerical minimum inequality m<(2^18433/3)K^(17/3).

For adjacent mechanical rotations P,Q with coprime totals, raising the
unique prefix B_p by one gives

    S_Q-S_P=3^(K-1-p)*2^B_p=M.

The equality includes the full native gcd, with neither exponent dropped.
If D_V>0, their normalized fixed-point width is 1/D_V<=1. Every
nonconstant P/Q mixture is therefore excluded, for every number and order
of blocks. The constant mechanical cases have the already-held coprime
numerator proof. No global logarithm or verification-range premise enters
this palette theorem.

## Defects and varying blocks

For a single extra terminal halving, its fixed point is zero. If P and Q
are positive contracting mechanical rotations, all boundaries lie in
(0,f_max), f_max=max(S_P,S_Q)/D_V. Whenever f_max<M, the bound N<=E+1 excludes N>=3
with arbitrary P/Q choices. The unaccelerated endpoint immediately before
the extra halving may be even. It is not counted as a good-good odd
boundary, and no false exact-valuation assumption is placed there.

The finite test uses (A,K)=(485,306), neighboring mechanical rotations, and
N=3,8,32, with and without the extra halving. All six exact closed words
and all declared boundary congruences replay. Four multiple-defect patterns
also replay. The pattern (P,Q,U,P,Q,U) repeats: its equal good-good labels
show why primitivity cannot be omitted from the count. It is retained as a
failed overstatement, not silently treated as a primitive example.

There is also a symbolic extension of the repeated mechanical construction with genuinely varying
block choices. Use A=325919355854421968365 and K=205632218873398596256 and the certified g_-<g=A-K*log2(3)<g_+ from the closing-splice note.
Let h=A^(-1) mod K, let P be the mechanical word and Q its rotation by h.
They differ at p=K-h=77692117359936589403, away from both ends. Both begin
with one, end with two and have isolated ones. Take N=2^157 blocks, with
the ith choice the parity of popcount(i), then add one terminal halving.
The unique exponent three proves primitivity. No three consecutive choices
are equal, since each aligned pair of popcount parities is complementary;
this asserts only the absence of constant-symbol runs of length three,
not absence of every compound repeated word.

For each mechanical rotation, its fixed point lies between
f_min=K/(6g_+) and f_max=2K/g_-. A partial block multiplier lies between
lambda/2 and two, where lambda=2^(-g)>1/2. Its additive part is below
2K/3. Once lambda^N<=1/2, the closing equation and these partial rows give
every odd label the paid bounds

    u=K/(72g_+) < x < v=6K/g_-.

Indeed the composition of N palette blocks has fixed point in
[f_min,f_max]. After the terminal halving its root is between f_min/3 and
f_max/2 when lambda^N<=1/2. Subsequent block boundaries remain between
f_min/3 and f_max. An internal row has multiplier between lambda/2 and two
and additive part between zero and 2K/3, giving the displayed bounds.
The chosen N satisfies N*g_->2, so lambda^N<1/2.

The exact rational inequalities in `evidence/output/palette.json` verify
u>2^71 and 3v<2^18433. These are numerical properties of this family,
not a proof of H for arbitrary sources. With
c_0=(u-F0)/(v-F0), T=ceil(8/(c_0*g_-)) and B=(T+2)K-1,
any segment longer than B has multiplier at most

    4*lambda^T <= 4/(1+T*g_-/2) < c_0.

Two end fragments cost the full factor four; intervening full blocks cost
lambda each, and the extra halving only lowers the multiplier. An F0-core
must have multiplier greater than c_0, so every eligible core has length
at most B. Isolated ones give L=r, and the already-derived numerical core
bound gives M_core<=40r-1. The retained choice N=2^157 satisfies

    NK*Fbar > (1+40B)*(2^71+1).

Hence every core parsing, at every cyclic cut and with arbitrary allowed
h, still fails the displayed rFbar/delta envelope. But the native palette
spacing is

    M=3^(K-1-p)*2^floor(Ap/K) >= 2^(K-1) > f_max.

Thus the bound N<=E+1 excludes this entire primitive mixed family as an ordinary unit
source. This is a new arithmetic repair of the ordinary-blind cover
failure, not a new counterexample to the conjecture. No huge word is
materialized; the floor formulas, block coefficients and rational bounds
are exact symbolic inputs. Arbitrary P/Q mixing is permitted by the
exclusion, not just the displayed popcount sequence.

## Full boundary contexts and the contraction-partition limit

A 32-block word on
three nearby mechanical rotations, with a closing halving, passes the
exact test of this alternative. All 31 native/cleared controls retain
their actual class and ordinary source.

However, the proposal to obtain the real interval by partitioning every
source into contracting blocks has an exact geometric obstruction. Under
the gap-free condition (GF), namely that no integers 0<j<K,b satisfy
0<b*log(2)-j*log(3)<Lambda=A*log(2)-K*log(3), every proper positive block logarithm is
strictly greater than the whole-cycle logarithm Lambda. Two or more such
blocks cannot sum to Lambda. Therefore no proper partition into several
contracting blocks exists, at any cyclic cut. The certified dyadic
logarithm brackets verify GF for both (485,306) and (24727,15601), hence for
all five stress words. Their totals are also coprime; after removing one
extra halving, the gcds are respectively two and one. Neither a complete
equal-slope partition nor the N>=3 single-halving palette construction
covers those actual words. Their conditional core certificates remain
available, but there is no proved uniform disjunction.

**Controls and clearing.** Native 5x+1 through 13 and 17 gives equal-slope
blocks with D_V=3, M=4 and fixed points 13,17. Both constant words remain
ordinary; their nonconstant mixtures are excluded by width equal to M.
Native 3x-1 through 5 and 7 has D_V=-1, M=2 and fixed points 5,7; the inverse
contraction proof applies. The negative 3x+1 counterpart and the literal
5/7 and 19/5 clearings are retained. In all, 620 short native/cleared
mixtures and all 31 original controls pass. Literal clearing of each of
the six positive mixed examples by q leaves M unchanged because
gcd(q,6)=1, changes r to qr modulo M, and scales the real heights by q.
The cleared distinct boundary gap is at least M. Counting qM as the full
class modulus would again be false.

[[theory/g0_cycles/L2994_closed_block_palette_spacing/_index|L2994 supplies the precise palette, defect and complete-context spacing implications]].
The unit mechanical comparison used here is also derived by expanding the
numerator sum: only prefix p changes, so its single summand doubles and the
difference is the stated monomial. The fixed-point estimates and logarithm
brackets are supplied with the explicit
[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/closing_splices|mechanical counterfamily]].
The uniform source supplier remains open, including paid real heights for
mixed expanding/contracting contexts.

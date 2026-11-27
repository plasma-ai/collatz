---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/repair_tests
desc: "Signed and two-prime repairs, fully guarded finite tapes and the exact limits of their evidence."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/repair_tests

## Signed elimination retains a large denominator

On an e_i=1 word, successive adjacent relations eliminate the offset
coordinates but leave the pair (X,U_0) with constant ratio 3^{k_0}v_0.
The word is now in b_r=sum_{j<r-1}U_j/U_0 and the equation
X+b_rU_0=2^Dv_{r-1}. In lowest terms the denominator of b_r is exactly
3^{N-k_0}: clear this denominator; the last summand contributes a power
of two and every earlier summand is divisible by three. Hence its rational
height is at least 3^{N-k_0}. A slow-moving-coefficient premise fails for
this elimination even if b_r is bounded in the real place. Retaining the
denominator restores the word's height. Other signed constructions are not
excluded by this test.

## Two-prime prefix forms give zero gain on e=1

Use all nested prefix sums Sigma_h at both 2 and 3, and keep coordinates
at infinity. These are unimodular form systems. Every nonzero full minor
from the combined coordinate and prefix rows is 1 or -1: expand along
coordinate rows, then subtract successive selected prefix rows, leaving
disjoint interval supports. The joint determinant height stays one.

Direct valuations give

\[
P_{\mathrm{nested}}=P_{\mathrm{old}}3^{-R_r},\qquad
R_r=\sum_{j<r-1}\{v_3(v_{j+1})-v_3(2^{e_j}-1)\}. \tag{1}
\]

The two form systems at two give the same product of 2-adic factors:
v_2(Sigma_h)=a_h and v_2(U_j)=a_j; D=a_{r-1} makes their sums equal.
At three, substituting the partial-sum identities cancels the remaining
powers of three and yields (1). Unimodularity preserves primitive gcd.
If e_j=1, the burst relation gives v_3(v_{j+1})=0, so the gain is exactly
zero. In general, if t_i=v_3(v_i) and h_i=v_3(2^{e_i}-1), then
 t_{i+1}=min(k_i+t_i,h_i) unless these arguments are equal. Equality
can create arbitrarily large ternary reserve, but this may spend source
height: n_0=16*3^{h-1}-3, h>=2, has k_0=k_1=1, e_0=2, v_1=3^h.
Its dimension-two nested product is exactly 1-1/(8*3^{h-1})>1/4.
No cumulative lower bound on R_r that pays dimension is proved.

## Source-bearing saturation and nonconstant tapes

For k_i=2+(s_2(i) mod 2), e_i=1, least positive parity-cylinder realizers
of 8,16,32,64,128 bursts, including the next odd boundary bit, have source
bit lengths 29,50,113,225,449. Every intermediate valuation is replayed.
All bursts grow, their non-anchor primitive row coefficients are at most
27, and none of these finite burst tapes contains three consecutive copies
of a nonempty block. The sources change with tape length. These tests reject
a finite combinatorial forcing shortcut, not an infinite fixed-source
occurrence theorem.

The index formula of L8170 is tested by exact maximal minors and by
recovering nonlocal primitive relations as integer combinations of its
local rows. The native 3x-1 cycle at 17 has index 343 over eight bursts;
the other checked native cycles have index one there. Index growth is not
itself a usable height credit: no transformed form product follows merely
by subtracting its logarithm. The long retained original has 411 intervening
tails at least three, index logarithm about 1235.40, and primitive line-height
logarithm about 11876.21. These are diagnostics only.

## Full short-chain conductors

The finite primitive short-chain stress test reconstructs its original and
unchanged companion rather than selecting an isolated boundary word. Let

\[
B=3^7(3^8\cdot699598486275416597+11185\cdot2^{53})+8479\cdot2^{67},
\qquad M=3^{54}.
\]

Take the odd representative v_* modulo 2M satisfying
v_*=(9(5*2^{78}+B)-2^{83})2^{-85} mod M. For each tested r choose t by

\[
t=(9v_*+1)2^{-(3r+1)}\pmod{9M},\qquad t=7\pmod8.
\]

Adding multiples of 72M preserves these conditions; choose the first such
t with gcd(18*8^{r-1}t-1,9^{r-1}-8^{r-1})=1. Then set

\[
v=(2^{3r+1}t-1)/9,\quad u=(1+4v)/9,\quad
n=(2^{78}(32u-5)-B)/3^{51},\quad m=(3n+11)/4.
\]

The executable checks every division, positivity and parity, advances n
86 literal steps and m 78 literal steps, and verifies boundaries
9*8^r*t-5 and 24u+1. Along the first original prefix it checks that the
rank 2^{v_3(o+1)}(o+1)/3^{v_3(o+1)}, with o the odd part of the state,
never drops below n+1. At r=4,8,32,64,128 the primitive lift counts are
1,0,0,0,0. The boundary has k_i=2, intervening e_i=1 and final e_{r-1}=2;
the grouped content is checked exactly. This is a finite reconstruction,
not a proof that the search for a primitive lift ends for every r. Each
r changes the original; no substitution into a previously fixed orbit is
permitted. Its odd counts refute no odd-excess-only supplier by themselves.

## Even-tail and large-gap tests

A proposed conditional half-frequency test cannot condition on both k_i
and v_i mod 8: e_i=1 is already determined by 3^{k_i}v_i=3 mod 4.
For instance n=32h+11 always has k=2 and e=1. A useful replacement must
bound the actual cumulative tails from information that has not already
fixed the event; no independence assertion is available.

For every odd source below 2^14, stopping at first arrival at 1, the longest
observed windows with all connecting gaps at least 3,4,6 have respectively
17,9,5 bursts. Their maximal A_window-H_start values are about 32.1486,
11.6985, and exactly 6. The first is attained at source 14779 with A=46
and 17 bursts; the last at source 4095 with A=18 and two bursts. This
refutes a zero additive charge, not an unspecified uniform additive bound.
The gap-at-least-two version with any fixed additive constant is false
on repeated bursts of the 1 cycle. The versions with gap at least three
remain open here, and even a proof would leave mixed or short gaps.

These first tests locate the missing premises; none licenses replacing a
fixed positive original by a 2-adic word, by separately realized finite
tapes, or by a statistical density statement.

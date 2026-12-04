---
name: research/moving_height_block_potential/weighted_population
desc: |
  Native source-ratio weights, exact two-block congruence guards, an unbounded paid tail and the remaining incidence inequality.
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-29T06:22:23Z
---

# research/moving_height_block_potential/weighted_population

***

This construction counts actual original integers with their full affine
carry. Its first-block estimate and extreme two-block tail are proved;
the native continuation needed for convergence is open. All proved and
refuted claims here are author-recorded, tier 0.

## End-to-end sketch

Let B be the moving-height odd block, absorbing at 1. For h>=1 put

\[
E_j(h)=\{x\text{ odd}:2^h\le x<2^{h+1},\ B^i(x)\ge x
                  \text{ for }1\le i\le j\},\qquad
W_j(h)=\sum_{x\in E_j(h)}\sqrt{B^j(x)/x}.
\]

Thus W_0=2^(h-1) and |E_j|<=W_j. Internal odd iterates may fall below
x; they are not discarded. Every boundary comparison retains x.

The [[theory/models_computation/moving_height_blocks/L9777_native_first_block_weight/_index|native first-block theorem]]
proves W_1<2*lambda^h*W_0, where
lambda=(1+sqrt(3))/(2sqrt(2))<29/30. The proposed continuation is

\[
W_{j+1}(h)\le c_h W_j(h),\qquad
c_h=\frac73(29/30)^h,\quad h\ge71,\quad 1\le j\le31. \tag{NW32}
\]

This is [[theory/models_computation/moving_height_blocks/L9780_native_weighted_continuation/_index|an open claim]],
not a consequence of independence or a fitted exponent. If it holds,
|E_32|<=2^(h-1)c_h^32<1 for every h>=71. The exact checks at h=71
and for increasing h are
2^70*7^32*29^2272<3^32*30^2272 and 2*29^32<30^32.
An integer count below one is zero. With the separately stated premise
that every positive integer below 2^71 converges, ordinary strong
induction proves Collatz. This page neither verifies that finite base
nor strengthens it to any block horizon. It gives no D16 implication.
No necessity of NW32 for Collatz, or strict weakening relative to
Collatz, is established.

An [[research/moving_height_block_potential/source_carry_phase/absolute_completion|absolute alternative]]
asks directly for W_j<=W_0*c_h^j through depth 32. Its first bound is
proved, its second needs the same native payment, and its later bounds
are open. Once the allowance is below one it requires exact emptiness
of the surviving original population. It avoids the particular relative
inequalities but does not remove this pointwise tail obligation.

## The native first block and the fresh-law comparison

For an odd original of height h, its first h shortcut parity bits have
one fixed leading one and h-1 freely represented bits. Their odd count
K_h has the exact native count 1+Bin(h-1,1/2). A surviving first block
has t<=K_h+1 and A>=h+1. Its full carry satisfies C<3^t x/2.
These facts prove L9777's weighted bound. The same theorem proves the
unweighted native upper bound

\[
|E_1(h)|\le(2^\theta-1)2^{(1-I)h},\quad
\theta=\log_2\frac{L}{L-1},\quad
I=-\log_3\frac{3^{\theta-1}}{2^\theta-1},\quad L=\log_2 3.
\]

No native matching lower rate is claimed. A complete first-block
valuation word fixes its original modulo 2^(A+1), while A>h. Hence
there is at most one such original in its height interval. Conditioning
on that complete word does not leave a new uniform family of sources.

For comparison only, independent geometric valuations stopped above H
have t=1+Bin(H,1/2), A=H+1+R, with an independent nonnegative
geometric R. Their homogeneous half-moment is

\[
\mathbb E\sqrt{3^t/2^A}
=\frac{\sqrt3}{2\sqrt2-1}\lambda^H.
\]

The weaker carry allowance multiplies this by sqrt(3/2), giving
a_* lambda^H with a_*=3/(4-sqrt(2))<7/6. Thus the native comparison

\[
W_{j+1}(h)\le2a_*\sum_{x\in E_j(h)}
 \sqrt{B^j(x)/x}\,\lambda^{\lfloor\log_2 B^j(x)\rfloor} \tag{NC}
\]

would imply NW32, since every surviving boundary has height at least h.
NC is also open. Its right side explicitly retains the source weights;
the fresh-law moment is only the reference constant. Neither a native
conditional law nor an integer-to-model comparison follows from it.

## Sharp carry, paid tail and remaining core

The sharp clock bound already proved in
[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733]]
is

\[
C\le3^{t-1}+2^{H-t+2}(3^{t-1}-2^{t-1}),\qquad
\frac C{3^t y}<\frac1{3y}+\frac4{3\,2^t}.
\]

Its [[theory/models_computation/moving_height_blocks/L9778_high_odd_count_tail/_index|explicit high-height corollary]]
is that on a block with y>=x>=2^71 and B(y)>=x, t>=45 and
delta=C/(3^t y)<2^-44. Through J<=32 surviving boundaries,
C_total/(3^T x)<2^-38. For the homogeneous sum Q_j over the same
full-carry survivor set, Q_j<=W_j<sqrt(1+2^-38)Q_j when that set is
nonempty. This does not license replacing the survival guards by
3^T>=2^A: sources arbitrarily close to that boundary still need the
positive carry and their exact integer threshold.

Write k=K_h(x). Define b_h(x)=sqrt(B^2(x)/x) on E_2(h) and zero
otherwise. L9778 proves the unbounded region estimate

\[
\sum_{k\ge99h/100}b_h(x)<4\,2^{22h/25}
 <\tfrac12W_0(h)c_h^2\qquad(h\ge71).
\]

The proof bounds each actual endpoint by its clock and carry and counts
the possible initial parity words. It never resamples the second block.
The low-count region
(2^44+1)3^(k+1)<=2^(h+45) contains no first-boundary survivor.
Consequently the remaining core is precisely the source set with

\[
100k<99h,\qquad(2^{44}+1)3^{k+1}>2^{h+45}. \tag{core}
\]

The first local construction target is the open inequality
sum_core b_h(x)<=W_0(h)c_h^2/2, for h>=71 (CORE2). Together with
the proved tail it would give the absolute bound W_2<=W_0 c_h^2.
That absolute bound is weaker than W_2<=c_h W_1 and cannot be
iterated as NW32 without another argument. This is a live repair
target, not a replacement of the acceptance condition for NW32.

The [[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/_index|native clock and first-projection reduction]]
pays the originals where positive carry changes the first endpoint
height by less than one 128th of the CORE2 allowance. The remaining
auxiliary word groups share exact original intervals. Their projection
onto the native first-word congruence has weight below
(3/2)W_0*lambda^(2h). The
[[research/moving_height_block_potential/native_phase|remaining signed high-conductor estimate]]
Rhat_core<=(6/5)W_0*(29/30)^(2h) would finish CORE2, but is open.
Exact
[[research/moving_height_block_potential/local_phase_failures|local and reflected-cell counterexamples]]
exclude cellwise phase compensation. The
[[research/moving_height_block_potential/certificate_scope|invariant-certificate floor]]
requires validity under arbitrary rearrangements and does not exclude
this native source/carry-dependent construction.


## Two-word incidence retains every original guard

For a fixed first valuation word with (t,A,C), and second word with
(u,D,E), let y be their common boundary. Let A^- and D^- denote
the respective valuation sums before the last edge. For a nonabsorbing
surviving pair the exact conditions include

\[
x=\frac{2^A y-C}{3^t}\in[2^h,2^{h+1}),\quad A^-\le h<A,
\qquad 2^{D^-}\le y<2^D,
\]

\[
y\equiv C2^{-A}\pmod{3^t},\qquad
y\equiv\rho_2\pmod{2^{D+1}},\quad
\rho_2=(2^D-E)3^{-u}\pmod{2^{D+1}},
\]

\[
(3^t-2^A)y+C\ge0,
\qquad
(3^{t+u}-2^{A+D})y+3^tE+2^D C\ge0. \tag{original guards}
\]

The first word's native exact-valuation congruence is also required;
equivalently require its inverse source x to realize that word. Odd y
and the affine inverse of a specified positive valuation word give
this congruence automatically: 3^t x+C=2^A y has an odd quotient.
The height constraints ensure that each chosen word ends at its first
clock crossing. The two displayed moduli are coprime, giving one
residue class modulo 3^t*2^(D+1) before intersecting the inequalities.

For each pair the weight is
sqrt(3^t(3^u y+E)/(2^D(2^A y-C))). Summing it over these exact
integer intersections recovers the native two-block quantity, with
original multiplicities. The difficulty is a uniform bound on this
sum over the core's word pairs. Counting only formal pairs, or treating
the congruences as independent random tests, supplies no such bound.
The full source word also prevents replacing the original by a new
rational or integer lift between the two blocks.

## Exact failures and tested repairs

The [[theory/models_computation/moving_height_blocks/L9779_weighted_drift_refutations/_index|weighted drift counterexamples]]
separate two false strengthenings from the still-open NW32:

- Requiring NW32 at all heights is false. At h=5 the entire surviving
  sets at boundaries four and five are {41,47,55,63}; their exact
  square-root enclosures prove W_5>c_5 W_4.
- Requiring the high-height inequality on every shared partial-prefix
  cell is false. At h=75, the four sources congruent to
  3558041424740990114919 modulo 2^73 in the height interval satisfy
  W_2(cell)>c_75 W_1(cell). There are two unfixed source bits, so merely
  retaining some free bits does not repair conditional contraction.
  This is not a counterexample to the whole-height h=75 inequality.

The corresponding four-source cell around
2174656603859814802187746871 at h=90 also fails. For each of this
seed and the displayed height-75 survivor 60226439219176732679271,
the cells leaving 4,6,8,10,12 source bits free pass the same comparison
by exact root enclosures. This specified finite repair test proves no
uniform amount of averaging sufficient for all sources and heights.

At h=11 the single k=11 source 4095 has boundaries 33215 and 89785;
its ratio sqrt(89785/33215)>c_11 refutes a further all-height
odd-count-fibre strengthening. It does not refute a high-height fibre
estimate. The low-count cut and extreme-tail proof avoid both false
local contraction premises. The unchanged-source guard is essential:
41 to 161 to 155 contracts its second start but still has not paid 41.

A deterministic importance sample, tilting the h-1 initial bits with
probability 1/log2(3), uses 50000 actual originals at each of heights
60,75,90. At heights 75 and 90 its W_2/W_0 estimates are about
0.00170321 and 0.000610244, below the proposed half budgets about
0.0168436 and 0.00609168. These finite diagnostics motivate CORE2
but give no confidence bound or control of an unseen tail. The
[[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence]]
reconstructs the samples, native parity words and endpoints, and also
checks complete extreme strips at h=71,90,100. The symbolic tail
proof, not these finite tests, establishes the unbounded class.

The remaining attack is therefore a weighted bound on the displayed
native CRT intersections in the core, with original multiplicities and
full affine guards. It must subsequently address either the relative
continuation or the absolute completion, including the pointwise tail.
This mechanism survived its first tests;
there is no assertion that these open inputs are available.

## Controls and other routes

Native 3x-1 cycles at 5 and 17, and 5x+1 cycles at 13,17,27,
remain unpaid through 32 ordinary block boundaries. The carry clock
alone does not exclude them. The 3x-1 first-block upper bound also
decays, but its ordinary convergence base is false. For 5x+1 the
homogeneous factor (1+sqrt(5))/(2sqrt(2)) exceeds one. These identify
the precise control-sensitive premises of the conditional completion.

The [[research/moving_height_block_potential/ternary_credit|proper ternary-credit selector]]
remains a different route. Its periodic behavior is now separated by
[[theory/models_computation/moving_height_blocks/L9781_periodic_ternary_credit/_index|the shifted-carry dichotomy]]:
all-one periods gain credit without bound on finite native runs, whereas
positive shifted carry stabilizes the endpoint valuation under its strict
guard. A claim that every expanding periodic word has bounded credit
would wrongly discard the first case. This correction neither solves
the residual selector nor proves infinite integer realizability.

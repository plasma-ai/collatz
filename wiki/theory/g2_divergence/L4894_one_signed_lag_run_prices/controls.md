---
name: theory/g2_divergence/L4894_one_signed_lag_run_prices/controls
title: "Negative-band preparations with complete original prices"
desc: "A finite repair reaches burst length twenty-five, while every nested ordinary source increases and its fixed continuation fails the next prescription."
tags: []
sources: []
created: 2026-10-28T14:20:00Z
updated: 2026-10-28T14:20:00Z
---

# Negative-band preparations with complete original prices

***

These are author-recorded finite controls for
[[theory/g2_divergence/L4894_one_signed_lag_run_prices/_index|the one-sign argument]].
All words, sources, original lifts and complete futures are reproducible
from the accompanying evidence. No infinite ordinary source is asserted.

## Exact finite search and its scope

The L4887 entry has 60 letters, X weight 43, and takes the initial
state (a,c)=(1,0) to (-4,-69201), with C=-c/q=2563/3. Search blocks
e=u1^ell subject to all of the following:

- Throughout the block, -5<=a<=-1 and c<0.
- The scheduled Y burst starts at a=-1.
- The first X letter is zero, and each local X-one-run score
  3*length-2*starting_offset is at most 12.
- The final state admits a next X-zero step; in this band that excludes
  a=-5 with odd c.

The objective is C_end/lambda, where lambda=3^(X weight)/2^(block length).
Its original normalization divides again by the entering G. At a fixed
preparation depth the search retains the largest X weight among histories
with equal (a,c,current X-run length,its starting offset). Their future
feasibility is identical and the larger weight improves this objective.
Induction proves this dominance for the finite minimum and absence tests.
It does not preserve the least source representative or its original price.
Tie choices follow the retained implementation; no source-price optimality
is claimed.

The complete entry tests for ell=6,7 with preparation p<=floor(5ell/4)
have zero candidates after 66 and 119 states. Beginning at ell=8 instead
gives a complete chain through ell=24, with every selected normalized
ratio (C_end/lambda)/C_start strictly below one. At its next fixed start
(-5,-16371541800), ell=25 with p<=31 has no candidate after 409090 states.
This is a fixed-start failure with the displayed restrictions.

Allowing p<=floor(11ell/8) repairs that instance. The complete search
through p=34 visits 726158 states and finds eight candidates. Its selected
block has

    p=34, (a_end,c_end)=(-5,-115078234140), C_end=473572980,
    lambda=4052555153018976267/576460752303423488,
    (C_end/lambda)/C_start
        =115580380836836409344/115595174051332910145 <1.

The literal selected words and all intermediate finite minima are in
evidence/assets/one_sign_search.json and one_sign_repair.json. Every
search terminates completely within its stated state ceiling; a ceiling
failure is not interpreted as an absence certificate.

There is a conditional infinite criterion. If blocks with ell tending to
infinity continued with the same quietness conditions and p<=11ell/8,
then their leading X zeros separate runs, and all future block-local
scores imply full D_X<=12 at every block start. At any preparation point,
the next Y burst gives D_Y>=3ell-2p>=ell/4. Inside a burst with z ones
remaining, that burst and the following one give

    D_Y >= max(3z,ell_next/4-2z) >= 3ell_next/20.

Thus such an infinite chain would have formal input H2 and companion H1.
Existence of that chain, decay of its whole normalized product to zero,
reciprocal summability and realization by one positive ordinary original
are four separate open obligations. The 18 finite normalized decreases
multiply to about 0.0000951932273937443; this finite positive number proves
none of those infinite conclusions.

## One fixed positive original

The entry and 18 blocks have 698 letters. Prepend one common odd letter,
which preserves (1,0). Reconstruct the least half-source for the resulting
699-letter Y word, then add 2*2^699 to it. The resulting n=2h+1 has
702 bits, is 1 modulo 3 and is 3 modulo 4. Its exact n,h and the separate
final ternary lift are in evidence/assets/one_sign_ordinary.json.

For this single original, every X_t in the displayed prefix is at least n;
the first X_t<n is t=903. Both complete actual tracks first reach 1 at
pair clock 4416. Their terminal 1,2 cycles determine the full infinite
envelopes. At the 18 block cuts the D_X values are

    0,1,5,7,7,7,7,12,0,3,1,1,2,0,11,1,0,1.

All 18 least-half-source increments between nested unpadded block words are
positive, as are all 18 with the actual one-letter padding included.
The assets retain the exact lift and prefix power of two for each.
Actual full-prefix normalization includes the extra factor 3/2; its
unpadded counterpart is stored separately. The final padded half-source increment
is 507513209284992999*2^640, before the final ternary lift of two.

At the next boundary t=699 the state is (-5,-115078234140), with
D_X=12 and D_Y=6. The next 36 possible preparation-start offsets have
maximum Y depth 2. None supplies a burst of length 26 within p<=35.
The actual lag first reaches zero after entry at t=716. A free word
extension and this fixed original's continuation are distinct questions.
The 700-bit least representative before the final ternary lift is also
a different source; none of its future is substituted for the 702-bit
source's checked future.

The next finite formal instance is ell=26 from (-5,-115078234140),
p<=35, with the same band, local score and next-zero conditions.
It remains untested here. A source-preserving continuation would additionally
have to retain the original representative. Finite positive lifts alone
give no infinite stabilization or nonstabilization theorem.

## Other exact controls

The run ledger and initial-clock bound are checked on complete histories
of n=27,23547,17023, the L4893 847-bit original and this 702-bit original.
There are respectively 33,62,77,2736,2344 Y-run checks, including quiet
cuts before the run. These are finite checks of the proved interfaces.

On the 847-bit original, the exact zero-lag product has 84 nontrivial
excursions before merging, six with negative factors. Its last excursion
is t=1383 to 1386, c=-1 to 0, L=3, S=1, R=-3 and rho=1. The
702-bit original has 25 excursions, four negative factors, and the same
final parameters at t=1900 to 1903. These are finite annihilations on
convergent histories, not infinite decay on two divergent tracks.
The smaller controls retain their separate sources and clocks.

The L4887 feedback path is replayed for 64 blocks and 636 letters.
All 626 negative-tail clocks satisfy the finite one-sign mass inequalities.
Every finite identity retains its terminal D_H; no finite horizon is
identified with the infinite tail.

The native signed odd inverses are

    3x+1: -1+(2/3)^j(y+1), eventually negative;
    3x-1:  1+(2/3)^j(y-1), positive for y>=1.

They are checked for y=5,7,10 through j=19. For odd multiplier m and
offset b the half-unit U=x+b/(m-1) satisfies

    U'=m^f U/2+b/[2(m-1)].

The check covers (m,b)=(3,1),(3,-1),(5,1). The native quinary cycle
1,3,8,4,2 has homogeneous multiplier 25/32. Generic half-unit algebra
therefore gives no quinary exponential growth or convergence conclusion.

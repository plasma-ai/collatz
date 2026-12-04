---
name: research/moving_height_block_potential/local_phase_failures
desc: |
  Exact high-height failures of local phase comparison and its sign-reflected repair, with the surviving one-bit identity.
tags: []
sources: []
created: 2026-10-29T00:50:00Z
updated: 2026-10-29T00:50:00Z
---

# research/moving_height_block_potential/local_phase_failures

***

Let B be the moving-height block and let Q_2 be its homogeneous
weight over actual originals surviving both boundaries against their
original value. Put lambda=(1+sqrt(3))/(2sqrt(2)), rho=29/30,
a0=sqrt(3)/(2sqrt(2)-1). The same conventions for the native 3x-1
control are used when the sign is negative.

The following attempts strengthen the whole-height native phase
comparison to each prescribed parity cell. They are false, including
at heights above 71. The conditional reference is explicitly a model
quantity: a fixed initial parity prefix, a real original uniformly
distributed over its full height interval with total mass 2^(h-m), and
independent subsequent reference bits. This equals the sum of the
complete-word interval volumes with that prefix; it is not a native
conditional law.

Fix a source height h and its first m shortcut parities, with k odd bits,
where m<=h. The corresponding native cell has N=2^(h-m) originals.
Put w_m=sqrt(3^k/2^m) and b0=sqrt(2)/(2sqrt(2)-1).
For the explicitly defined continuum reference, conditioning on this
prefix gives first-block homogeneous half-moment

    w_m b0 lambda^(h+1-m).

This follows by summing the independent reference bits in positions
m,...,h and the geometric terminal overshoot. It is a property of the
reference measure only. A surviving second reference block has height
at least h, so

    V_2(cell) <= N w_m a0 b0 lambda^(2h+1-m)
               < (3/4) N w_m rho^(2h+1-m) = U(cell).       (cell-volume)

Indeed a0*b0=sqrt(6)/(9-4sqrt(2))<3/4. The exact rational bounds
sqrt(6)<49/20 and sqrt(2)<99/70 prove the last comparison.

## Exact high-height counterexamples

The proposed local strengthening Q_2(cell)<=3V_2(cell) is FALSE.
All values below are for the same original throughout both blocks.

* h=75, m=73, r=3558041424740990114919, x=r+2^73 q,
  q=4,5,6,7. Here k=49. There are two E_2 originals, and the certified
  lower bound on Q_2/U exceeds 4.174396398.
* h=90, m=88, r=8261535110399321114279479, x=r+2^88 q,
  q=4,5,6,7. Here k=58. Its E_2 original is
  x=2174656603859814802187746871, with boundaries
  12411238207961651008810428041 and
  26562613422740356754072660681. The total word has T=119,A=185.
  The certified lower bound on Q_2/U exceeds 6.988518333.

The first cell's two originals and every affine datum are regenerated
by the exact cell checker. Comparisons use integer square-root enclosures
at 72 bits and rational upper bounds; decimals above are only labels.
These failures refute cellwise compensation, not a whole-height PH3.

There is a genuine native sign-reflection identity. For odd x of height h,
put x*=3*2^h-x, also an odd original of height h. Run the shortcut 3x+1
map from x and the shortcut 3x-1 map from x*. Their first h parities
coincide. After i<=h steps their sum is 3^(k_i+1)2^(h-i), by induction,
so after h steps it is odd. Their next parities are therefore opposite.
This proves an unconditioned one-extra-bit cancellation. Complete checks
through h=16 agree with the identity.

That identity does not persist. For h=3, x=13, x*=11, the states after
h+1 steps are 8 and 2, both even. More decisively, pairing the height-90
cell above with its reflected native 3x-1 cell does not repair the
conditional phase bound. The reflected residue is
301223474710945747610501577; it has no E_2 original. Both reference
upper bounds in (cell-volume) are the same, so

    (Q_plus+Q_minus)/(U_plus+U_minus)>3.494259166>3.

Thus the paired factor-three cell inequality is also FALSE. The
height-75 paired cell does not refute it, but the height-90 cell does.
The repair must compensate across cells or otherwise use aggregate
phases. The one-bit identity alone is not an iterated coupling.

**Verification.** The
[[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/evidence/_index|shared exact checker]]
reconstructs every source, parity prefix and block endpoint, and checks
the strict inequalities with integer square-root enclosures. The
reflection is checked through height 16 as a construction test of its
algebraic proof. All conclusions are author-recorded, with no independent
review or formal verification.

**Remaining repair.** The counterexamples refute local and paired-local
inequalities. They do not refute the
[[research/moving_height_block_potential/native_phase|whole-height signed phase estimate]].
Compensation across actual source cells remains a possible mechanism;
no uniform averaging width or native fresh-bit law is established.

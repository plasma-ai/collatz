---
name: theory/models_computation/non_well_founded_loop_exclusion/L5366_singleton_phase_obstruction
desc: "A singleton phase exchanged with a positive block cannot give strict descent."
tags: []
sources: []
id: L5366
statement: |
  Let F=((0,p),(u,0)) and T=((0,q),(v,0)), with u,v strictly
  positive columns of the same finite dimension and p,q nonzero
  nonnegative rows. Let a>0 and r>=0 be nonzero. There is no
  positive-state nonnegative mixed-base certificate with these binary
  matrices: no nonnegative A,B,C satisfy AF>=FA, BF>=TA, CF>=FB,
  AT>=TB, BT>=FC, CT>=TC, Aa>=Ta, Ba>=F^2a, Ca>=TFa,
  rF-r>=0, rT-rC>=0, with at least one dynamic row nonzero.
  All matrix and vector comparisons are entrywise. Zero columns in
  F or T and unequal block sizes are allowed.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T01:45:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5366_singleton_phase_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5366_singleton_phase_obstruction/evidence/_index|evidence/]]: Exact products and periodic factor tests for the singleton phase family.

***

These binary matrices exchange a singleton coordinate with the remaining
coordinates. No binary product is entrywise positive: an even product
preserves the two blocks, and an odd product exchanges them. The result
therefore treats a case outside the positive-product hypothesis of
[[theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/_index|L5363]].
It also allows both binary ranks to be two. Its elementary phase
calculation does not depend on that claim's analytic proof.

## Integer comparisons and observable phases

Write p_0=p, p_1=q, u_0=u, u_1=v, and put d_ab=p_b u_a>0.
Reading a binary word below its leading unit gives S(n)=M_w a and
H(n)=r S(n)>0. The displayed carry and boundary comparisons give
H(n)>=H(Phi(n)) for n>1, by pushing a ternary digit left across
the binary digits and normalizing at the leading unit. An even step
from 2m drops at least e S(m), e=rF-r; an odd step from 2m+1 drops
at least o S(m), o=rT-rC. At least one of e,o is nonzero.

For a p-bit repeated block w of value 0<U<N=2^p-1, write 3U=kN+U'.
For any fixed suffix length l choose s so that s+k 2^l is nonzero
modulo 3. Let d in {1,2} be that residue and set Q=(s+k 2^l-d)/3.
Then 0<=Q<2^l and

    3[J w^j Q]+d=[(3J+k) (w')^j s],

for every positive prefix J, where w' is the p-bit block U'. The
source of the actual Collatz segment is 2m+1 if d=2 and 4m+1 if d=1,
with m=[J w^j Q]. Fixed prefixes and suffixes affect only constants
in growth estimates. Taking j-th roots in weak descent gives

    rho(M_w)>=rho(M_w'),

provided an allowed endpoint suffix sees a maximal spectral block.
For odd p, multiplication by 3 permutes the nonzero residues modulo N,
so iteration gives equality of these radii.

Here the visibility condition always holds. A nonempty even binary
product has a scalar first block and a rank-one second block with
strictly positive column factor. Any nonzero row in the second block
sees that block's spectral radius. An odd product exchanges the blocks
and has its positive spectral radius visible from either block. Each
appended digit swaps the nonzero block of a row supported in one phase.
Thus suffix lengths one and two supply access to both phases from any
nonzero nonnegative r. For either length, at least one suffix satisfies
the residue restriction above. If r has both phases, it already sees
both. This also covers zeros within p or q; no positive column sums
are being assumed.

## Three periodic tests pin all two-step factors

For an odd-length cyclic word w, direct multiplication gives

    rho(M_w)^2=product_{cyclic adjacent bits a,b in w} d_ab.

Indeed M_w is off-diagonal with one block a positive column and the
other a nonzero nonnegative row. Squaring gives a scalar block and a
rank-one block with the same nonzero eigenvalue. For an even-length
word, the radius is the maximum of the two products of d_ab over the
two alternating sets of cyclic adjacent pairs.

Apply the odd-period equality at p=3, U=1. Its words are 001 and 011,
so cancellation of the positive cross factors gives d00=d11=:D.
Next use p=5, U=3. The words 00011 and 01001 have squared radii

    D^3 d01 d10,       D (d01 d10)^2.

Their equality gives d01 d10=D^2. Finally use the directed comparison
at p=6, U=7. Its words are 000111 and 010101. If E=max(d01,d10),
their radii are respectively D^2 E and E^3. Thus E<=D. Together
with d01 d10=D^2, this forces

    d00=d01=d10=d11=D.

The even-period inequality is essential. The preceding odd-period
equalities alone allow d01!=d10; maximizing over the two phases would
hide that discrepancy in odd periods.

## Uniform state bounds and strictness

Put lambda=sqrt(D). An even word of length 2k>=2 has a scalar block
D^k and a second block D^{k-1} u_b p_c for some two bits b,c.
An odd word of length 2k+1 has blocks D^k p_c and D^k u_b.
There are only four possible boundary pairs b,c. Since a,u,v are
strictly positive and p,q are nonzero, there are constants c_0,C_0>0
such that, for every finite word of length L and every coordinate,

    c_0 lambda^L <= (M_w a)_i <= C_0 lambda^L.

The finitely many short words are absorbed into these constants.
The same bounds, with different constants, hold for H(n).

If lambda<1, H(2^K n) tends to zero, contradicting even descent
H(2^K n)>=H(n)>0. If lambda>1, the exact all-odd segment

    Phi^j(2^K M-1)=3^j 2^{K-j} M-1, 0<=j<=K,

with fixed M>=2 contradicts weak descent, because the endpoint binary
length exceeds the source length by K(log_2 3-1)+O(1). Hence lambda=1.
All canonical states now have a uniform positive coordinate lower bound,
and H is bounded above. A nonzero e or o therefore gives a fixed
positive drop on every step of that parity. Arbitrarily long even
segments or the all-odd segments above contradict this bounded output.

## Standing and scope

Author-recorded, tier 0. No independent review or Lean verification is
claimed. The [[theory/models_computation/non_well_founded_loop_exclusion/L5366_singleton_phase_obstruction/evidence/_index|finite exact checks]]
verify the product identities and three periodic comparisons; the
displayed argument is the universal warrant.

The proof uses actual positive integer segments and their finite binary
expansions. The factor 3 and the two specific affine endpoint offsets
are part of the argument. It supplies no certificate for the positive
3x-1 or 5x+1 control loops, and no integer-cycle theorem for 3x+1.
General block permutation structures with larger blocks on both sides,
zero-column supports without a phase partition, and reducible carry
slack remain outside its scope.

## Roadmap

The stated singleton-phase exchange obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Treating general block-permutation structures with larger blocks on both sides, non-partitioned zero-column supports, and reducible carry slack remains open.

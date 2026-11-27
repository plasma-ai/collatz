---
name: theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/_proof
desc: |
  Soundness of common-gcd cancellation, a strict improvement at conductor
  1805, and two prime-conductor counterexamples to cut characterization.
tags: []
sources: []
created: 2026-10-27T15:08:20Z
updated: 2026-10-27T15:08:20Z
---

# theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/_proof

***

This is an author-recorded derivation with exact executable checks.
Use the word numerator and conductor defined on [the claim](_index.md).
The cut congruence and its unit-symbol consequence are derived in
[[theory/g0_cycles/L2880_fixed_block_cut_compression/_proof|L2880's
cut algebra]]. A chord is one unordered pair of distinct cyclic vertices;
reversing the arcs gives the same test.

## Cancellation and exact witnesses


Suppose closure forces `a rho(u)+b rho(v)=0 (mod N)` with a,b
units modulo N. If both segment gcds equal g>1, division gives

    a (rho(u)/g)+b (rho(v)/g)=0 (mod N/g).

Compare both gcds again at N/g, and apply the symbol law when they
are units. In fact both reduced numerators are already units modulo N/g, since
gcd(rho(u)/g,N/g)=gcd(rho(v)/g,N/g)=1. An implementation may
repeat the check; no further nonunit stage is possible after cancelling
the full common gcd. This is a stronger
necessary test, still not sufficient for closure.

For w=(1,1,2,4,3), Delta=1805=5*19^2, rho=475, all ten original
chords pass. At the cut u=(1,1,2), v=(4,3), both segment numerators
are 19. Cancel g=19 and use modulus 95. The reduced left side is
1, while `(-3^2*2^4|95)=(-144|95)=-1`. Therefore this repair
excludes ordinary 3x+1 closure on this word.

The same word remains a valid native 3x+19 control, with orbit
5,17,35,31,7. Its native necessary modulus is 1805/gcd(19,1805)=95,
not 1805; cancellation there gives modulus 5 and matching bits.
Applying the ordinary full-modulus demand to the native c=19 orbit
would be a forcing error.

The repair does not characterize closure, even at prime conductors.
The word (1,3,1,4,3) has (K,A)=(5,12), rho=887 and prime
Delta=3853. Every segment numerator at every cut is a unit, and
all ten original symbol comparisons agree. Thus the cancelled-gcd
repair is identical and also passes, while 3853 does not divide 887.
An instance inside the bounded L717 family is
(1,1,1,8,10), with rho=2243 and prime Delta=2096909; all ten
unit chords and the repair pass. Its parameters are
`m=2, k=1, h=9, k'=4, h'=7`, with C' first.

Odd-radical saturation guarantees all unit chord bits, not every
degenerate comparison. The word (1,2,3,2) has Delta=175=5^2*7
and rho=133, divisible by the odd-exponent radical 7. The cut at
position 1 of length 1 has gcds 1 and 5, so it is rejected. This
distinguishes the unit-symbol blindness from the full original test.


## Finite certificate

The defining exponent words above are the retained witnesses. The evidence
recomputes their conductors and numerators, checks primality by all trial
divisors from 2 through the exact integer square root, and checks all ten
unordered vertex pairs. Their primality and nonzero segment residues imply
that cancellation never changes either prime-conductor witness. Since
0<887<3853 and 0<2243<2096909, neither is ordinarily integral.
The same checker verifies the original and reduced tests at conductor 1805
and every native control, with its correct forcing modulus.

A positive ordinary cycle would force the congruence at every rotation.
For the native affine branch map, closure gives c*rho=Delta*x_0 and
therefore forces rho=0 modulo |Delta|/gcd(c,Delta). This explains both
why cancellation is necessary for ordinary closure and why retaining the
full ordinary modulus in a nonunit-forcing control would be invalid.

---
name: theory/g2_divergence/L11828_source_shadow_and_price
title: Source-shadow floor costs and the price of reusing an actual past
desc: Actual half-offset returns force a congruent source shadow and explicit original-floor costs; pulling a local half-output back through the unchanged input past cannot pay the original once its modulus is too large.
tags: []
sources: []
id: L11828
statement: |
  For positive shortcut 3x+1, suppose an actual return satisfies
  x=T^t(n)=2y+c, where n,x,y are positive integers and c is odd.
  Put r=v2(y+1), z=c-2 and P_z(s)=3^O_z(s)/2^s.
  Then x=z modulo 2^(r+1), the first r+1 parity bits agree,
  and T^s(x)=P_z(s)*(x-z)+T^s(z) for 0<=s<=r+1.
  If the unchanged original supplies T^(t+s)(n)>=n throughout
  this window, x>=z+(n-T^s(z))/P_z(s) at every such s.
  For c=5 and r>=3, T^4(x)=(9x+5)/16<x. For c=5 and
  r>=4, j=floor((r-4)/2) gives the source-floor requirement
  x>=3+(32/9)*(4/3)^j*(n-1).
  Separately write 2^t*T^t(n)=3^O*n+C for the actual input
  prefix and let w=(T^t(n)-c)/2 be integral. Its affine
  pullback through that same prefix is
  m=n/2-(C+c*2^t)/(2*3^O). If m is integral, m=n modulo 2^t.
  Hence this pullback cannot satisfy 0<m<n when 2^t>=n.
  The latter restriction does not cover non-prefix pullbacks.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:45:00Z
updated: 2026-10-29T20:50:18Z
---

# Source-shadow floor costs and the price of reusing an actual past

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11828_source_shadow_and_price/evidence/_index|evidence/]]: Local entry point for L11828, retaining exact finite inputs and fail-fast checks; infinite scope belongs to the mathematical proof.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The proofs below
retain the original integer and the entire relevant parity word.
No independent review, formal verification, or general
source-conditioned impossibility theorem is claimed.

## Proof of the source restriction

The equality $x=2y+c$ gives
$x-(c-2)=2(y+1)$, which has valuation $r+1$.
For the shortcut map, two integers congruent modulo $2^R$ share their
first $R$ parities: an equal branch reduces the guaranteed modulus
by only one power of two. Induction also gives the affine difference
formula

$$
T^s(x)=P_z(s)(x-z)+T^s(z),\qquad 0\le s\le r+1.
$$

The shadow $z$ may be nonpositive; it is a congruence witness, not
a proposed positive output. The floor inequality follows by
substituting the actual bound $T^{t+s}(n)\ge n$ and dividing by
the positive $P_z(s)$.

For $c=5$, the shadow is 3, whose first four bits are 1100.
For $r\ge3$ these force
$T^4(x)=(9x+5)/16<x$, since $x=2y+5>1$.
For $r\ge4$, put $j=\lfloor(r-4)/2\rfloor$ and $s=5+2j\le r+1$.
The orbit $3,5,8,4,2,1,2,1,\ldots$ gives

$$
P_3(s)=(9/32)(3/4)^j,\qquad T^s(3)=1.
$$

Substitution proves the exponential source-height cost in the
statement. Thus an actual future minimum has offset-five output
run at most two. At a later return the unchanged original floor
only forces a larger current height; it is not an absolute later
run-length bound.

For comparison, offset three has shadow 1: a positive output odd
run forces $x\equiv1\pmod4$, and $T^2(x)=(3x+1)/4<x$ for $x>1$.
Offset one has shadow $-1$ and instead
$v_2(x+1)=v_2(y+1)+1$, without this contraction.

## Proof of the same-past price restriction

Inverting the actual prefix affine map at $w=(T^t(n)-c)/2$ gives

$$
m=(2^t w-C)/3^O
 =n/2-(C+c2^t)/(2\cdot3^O).
$$

If $m$ is integral, reduction of
$3^O m+C=2^t w$ modulo $2^t$, followed by comparison with the
same identity for $n$, gives $m\equiv n\pmod {2^t}$.
There is no positive integer strictly between 0 and $n$ in this
residue class when $2^t\ge n$.

More generally, any two positive originals sharing their first $s$
parities are congruent modulo $2^s$, by the affine identity and
invertibility of $3^{O(s)}$ modulo $2^s$. Thus changing only a
bounded terminal part of a sufficiently long input past cannot
preserve a strict original price. This does not exclude an output
that splits near the start, an arbitrary non-prefix smaller
ancestor, or a different source-conditioned inverse branch.

## Controls and scope

For the native odd map $(qz+\epsilon)/2$, the corresponding shadow
is $c-2\epsilon/(q-2)$ and the initial odd-run length is
$v_2((q-2)y+\epsilon)$, with infinite length when its argument is
zero. Such a shadow is an odd-denominator rational congruence
witness. For signed three, $(x,y,c)=(5,1,3)$ has infinite output
odd run, while the source shadow follows the cycle $5,7,10$ and
does not contract below 5. The positive-three contraction is not
a map-independent argument excluding the controls.

## Roadmap

The restrictions are proved, but neither constructs a surviving
paid candidate. The
[[research/g2_completed_coordinate_selection/source_tests|source tests]]
show the remaining gap: all three candidates at 27 pass the initial
source-shadow floor and still repeat before the source first descends.
A hypothetical permanent least divergent H2 source is a stronger,
unrefuted premise.

## How to verify

Run the entry point in
[[theory/g2_divergence/L11828_source_shadow_and_price/evidence/_index|the
exact evidence]]. It distinguishes each finite window from the source's
first descent and keeps the native maps and cycle guards.

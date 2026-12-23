---
name: theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields
desc: |
  Matveev's real logarithm bound gives an effective ceiling
  on both starts when two distinct positive odd integers share
  an ordered pair of consecutive quadratic fields. Multiples
  of three are allowed.
  A first gap of one rules out a collision. Larger gaps
  leave a finite region undecided.
tags: []
sources:
- E. M. Matveev, An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II (2000), Corollary 2.3.
id: L14215
statement: |
  Assume Matveev (2000), real additive Corollary 2.3.
  For every positive odd integer x write 3x+1=2^(a(x)) Sx
  with Sx odd. Let D(x)=Q(sqrt(3x(3x+1))), P(x)=(D(x),D(Sx))
  and R(x)=([x],[Sx],[S^2 x]) with [u] the rational square class.
  For all positive odd x,x', P(x)=P(x') iff R(x)=R(x').
  If x!=x' and P(x)=P(x'), then a(x)=a(x')>=2 and
  ln(max(x,x'))<10^139. Thus the number B of starts occurring
  in any such collision is finite and computable, with multiples
  of three allowed. Among K>=3 distinct consecutive odd sites
  there are at least K-2-B different ordered pairs and as many
  different triples starting in the first K-2 positions. On a
  least odd period of length K>=1 read cyclically the lower
  bound is K-B. [map: positive odd return S]
status: proved
tier: 0
depends_on: [L10642, L10643, L14036]
created: 2026-12-22T23:09:17Z
updated: 2026-12-22T23:15:24Z
---

# theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/_proof|_proof]]: Take separate gcds of the Pell indices in the two fields.
The middle sites give the same divisor on both sides.
Bound the reduced indices and the gap by two real linear
forms in logarithms. Use L10642 at gap one.

[[theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/evidence/_index|evidence/]]: Reuse the L10642 certificates for all 16,666 small gap-one
divisors. Test the final congruences on 36 index pairs,
the numerical margins and examples of the middle gcd.

***

**Only finitely many positive odd starts share their ordered pair
of consecutive fields with another start. The bound is effective
and allows starts divisible by three.**

## Statement

Assume Matveev's real additive Corollary 2.3. For a positive odd
integer $x$ write $3x+1=2^{a(x)}Sx$ with $Sx$ odd. Call $a(x)$
the gap. For $[u]$ the class of $u$ modulo rational squares put
$$
 D(x)=\mathbb Q\big(\sqrt{3x(3x+1)}\big),\qquad
 P(x)=(D(x),D(Sx)),\qquad R(x)=([x],[Sx],[S^2x]).
$$
For all such $x,x'$,
$$
 P(x)=P(x')\quad\Longleftrightarrow\quad R(x)=R(x').
$$
A collision means $P(x)=P(x')$ with $x\ne x'$. Every collision
satisfies
$$
 a(x)=a(x')\ge2,\qquad \ln\max(x,x')<10^{139}.
$$

Let $B$ count all starts in any collision. On $K\ge3$ distinct
consecutive odd sites, the first $K-2$ positions give at least
$K-2-B$ different pairs and the same number of different triples.
In particular, if $F$ counts different fields and $H_s$ different
site square classes on the $K$ sites, then
$$
 \min(F^2,H_s^3)\ge K-2-B .
$$
On a least odd period of length $K\ge1$ read cyclically, all $K$
positions are available and the lower bound is $K-B$.

## What it says

Each field determines the gap and the square classes on its edge.
If two paths repeat the same pair of fields, the greatest common
divisor $g=\gcd(Sx,Sx')$ fixes a parameter in both Pell equations.
Two logarithm estimates then bound the larger site even when
the gcd is one. The paths can come from different orbits.

## What it does not give

The bound leaves possible collisions at larger gaps. It does not
classify unequal powers of a common divisor in the general Pell
equations. The count supplies no upper bound on the number of
available fields and rules out neither cycles nor escape.

## What was on file and what is new

L7884 splits the endpoints of an odd-index unit row by odd squares.
L14036 normalizes Pell indices to count primes on cycles.
At equal core powers $r=s=1$, L10643 bounds the indices by
$10^{291}$ for $g>1$ and both indices prime to three. Here taking
the gcd of the two indices separately in each field identifies
the same $g$ on the two edges. The bound $10^{109}$ for the reduced
indices covers $g=1$ and allows the incoming index to be divisible
by three. The exclusion at gap one uses the existing proof and
certificate of L10642. Its statement restricts both indices to be
prime to three. Its proof already covers the odd indices used here.
L10644 also treats the fixed matched case $g=11$.

**The search behind "new".** The comparison on 2026-12-22 covered
the ledger, theory and research pages and library cards. Search
terms included "consecutive fields", "ordered field pairs",
"adjacent square classes", "matched junction", "proportional Pell",
$3x(3x+1)$ with several variable names, $W_j(6g+1)$ and
$V_J(2cg-1)$. This compares scope within the repository.
There was no literature search or priority assessment.

## Standing

Proved at tier 0 on the stated input, recorded by Plasma AI.
Work on adjacent square classes supplied the question. A separate
derivation by Plasma AI gave the common divisor argument and the
extension to unrestricted starts. Two mathematical readers (Astra),
distinct from the source writers and the card author, checked the
extension and the gap-one reduction. The card author derived the
reduction in both directions, the two bounds and the count, and
replayed the finite certificate. The integer approximation lemma of
L10642 and the published logarithm bound are taken as inputs.
There is no formal proof or independent verification record here.

**Dependency roles.** The proof uses the odd-index normalization
and square identities in
[[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_index|L14036]],
without its cycle or descent bounds. It uses the factor polynomials
and equal-core comparison in
[[theory/g0_cycles/unit_support/L10643_proportional_junction_finite_bound/_index|L10643]],
checking their scope for all odd indices. At gap one it uses the
three independent integer forms and small-core certificate of
[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/_index|L10642]].
All three cards are at tier 0.
[[../library/matveev_2000_linear_forms/_index|Matveev's Corollary 2.3]]
supplies lower bounds for a three-logarithm form in degree at most
four and a form with three or four logarithms in degree two.
The gap-one certificate uses the former bound with fixed height
parameters. The library records the statement and height conventions
as claims checked. The proof of the corollary is not verified here.

## How to verify

In the [[theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/_proof|proof]],
check coprimality within each field, the second form at $g=1$
and the use of the unrestricted intermediate bounds of L10642.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/evidence/main.py
~~~

The [[theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/evidence/_index|finite checks]]
include the strict cutoff at all 16,666 small cores and the final
congruences. The infinite ranges require the proof.

## Roadmap

The bound leaves the existence of a collision at any gap above one
undecided. The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|general junction problem]]
also requires control of unequal core powers and a reason for a
cycle to supply a proper junction.

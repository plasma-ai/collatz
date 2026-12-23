---
name: theory/models_computation/L14499_coupled_mahler_count
desc: |
  In every translated interval of length X at least one, the number
  of Mahler Z-numbers at base 3/2 is O(X^0.485938). A finite test
  gives the same bound for distinct integer parts. Two integer
  certificates control the initial blocks and the final segment.
tags: []
sources: []
id: L14499
statement: |
  Assume the published finite-place rational Subspace Theorem.
  For real A>=0 and X>=1 put h=max(1,ceil(log_2 X)) and
  N=h+floor(5h(log_2 3)/21). The number of distinct floors of
  positive real xi in [A,A+X) with fractional part of xi (3/2)^i
  below 1/2 at every integer 0<=i<=N is O(X^0.485938). With the
  same test for all integers i>=0 the bound counts xi themselves.
  The implied constants are independent of A and ineffective.
  The set consisting of zero and the reciprocals of all positive
  reals passing every test has upper box dimension at most 0.327025.
  [map: powers of 3/2]
status: proved
tier: 0
depends_on:
  - L13533
created: 2026-12-23T07:14:28Z
updated: 2026-12-23T07:14:50Z
---

# theory/models_computation/L14499_coupled_mahler_count

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14499_coupled_mahler_count/_proof|_proof]]: Count the last segment exactly modulo a power of two.
Use three groups of earlier blocks and project the differences
in each group onto two sevenths of its blocks.

[[theory/models_computation/L14499_coupled_mahler_count/evidence/_index|evidence/]]: Reconstruct two supports from accepted words and test the fourfold
inequalities on 1,352,295 and 9,056,256 coordinates. Enclose the
exponential rates with rational bounds.

***

**An interval of length $X\ge1$ contains $O(X^{0.485938})$
Mahler $Z$-numbers at base $3/2$, uniformly in its location.**

## Statement

Assume the finite-place rational Subspace Theorem. For real
$A\ge0$ and $X\ge1$ put
$$
 h=\max(1,\lceil\log_2 X\rceil),\qquad
 N=h+\left\lfloor\frac{5h\log_2 3}{21}\right\rfloor.
$$
Among positive real $\xi\in[A,A+X)$ satisfying
$$
 \{\xi(3/2)^i\}<1/2\qquad(0\le i\le N)
$$
there are $O(X^{0.485938})$ distinct integer parts. Braces
denote fractional part and $i$ is integral. For the set $Z$
of positive reals passing every test $i\ge0$ this bounds
$\#(Z\cap[A,A+X))$. Both constants are independent of $A$.
The upper box dimension of $\{0\}\cup\{1/\xi:\xi\in Z\}$
is at most $0.327025$.

## What it says

The last $N-h$ digits contribute a multiple of $2^{h-N}$
to the phase of the starting floor. This is exactly the
resolution needed for an interval of $2^h$ floors. We can
therefore count coincidences on this segment directly modulo
$2^{N-h}$. The earlier digits use a different estimate,
a norm of order $7/2$ of the count of word quadruples with a
given difference of pair sums.

## What it does not give

The threshold is ineffective. The finite test may admit
intervals of reals. The bound leaves
[[problems/diophantine/mahler_three_halves_problem/_index|Mahler's existence question]]
open.

## What was on file and what is new

[[theory/models_computation/L14479_mahler_three_halves_count/_index|L14479]]
gives exponent $0.498914$ with a test through
$\lceil h/(1-(\log_2 3)/6)\rceil$. The smaller exponent here
improves the infinite count. The finite test here runs longer
for large $h$, about $1.3774h$ steps against $1.3590h$.
[[theory/models_computation/L14478_mahler_counts_in_rational_bases/_index|L14478]]
assumes denominator at least three.

**The search behind "new".** The comparison covers the
ledger, the problem page and proposed counting bounds for
rational bases. It concerns the stated estimates and makes
no claim of priority or optimality.

## Standing

Proved at tier 0 under the cited input. The split at $h$, the
two integer witnesses and the infinite count come from working
notes on Mahler numbers. The proof here includes the finite
deadline, the rounding losses and the derivation from the
witness inequalities.

**Dependency roles.** Tier 0
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533(a)]]
gives the separation used in Section 5. It imports the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three in six variables for the seven-block
proof. The optional variant in Section 6 uses more variables.
The other counts above are comparisons only.

## How to verify

In the [proof](_proof.md), check the order in which each
language reads digits and the sign when the two pairs of
states are exchanged. The [evidence](evidence/_index.md)
specifies the finite checks. Section 5 gives the margin for
separation at the stated deadline.

## Roadmap

An improvement can come from reducing either growth factor
in (1), or from using the compatibility of adjacent blocks
that the counting argument discards.

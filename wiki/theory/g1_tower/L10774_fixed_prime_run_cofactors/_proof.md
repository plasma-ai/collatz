---
name: theory/g1_tower/L10774_fixed_prime_run_cofactors/_proof
desc: |
  Fixed-group rank and complete subsum nondegeneracy for the three-term
  normalization of an integer run transition.
tags: []
sources: []
created: 2026-10-28T23:23:54Z
updated: 2026-10-28T23:23:54Z
---

# theory/g1_tower/L10774_fixed_prime_run_cofactors/_proof

***

## Published input

The needed premise is: for a fixed finite-rank subgroup
$\Gamma\le(\mathbb C^*)^3$ and fixed nonzero coefficients
$a_1,a_2,a_3$, only finitely many solutions in $\Gamma$ of
$\sum_i a_ix_i=1$ have no vanishing nonempty subsum.

This is the finiteness conclusion of Evertse, Schlickewei and Schmidt,
*Linear equations in variables which lie in a multiplicative group*,
Annals of Mathematics 155 (2002), 807--836, Theorem 1.1.
The [journal's published statement](https://annals.math.princeton.edu/2002/155-3/p04)
specifies the fixed finite-rank group, nonvanishing proper subsums and a
finite bound depending on dimension and rank. The whole sum is one, so
including it among the tested subsums makes no difference.

The
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|library
statement]] identifies the retained text as an author version with
Theorem 1.1 on its page 2. Its definitions and statement were
read; it is not represented as a visual inspection of the journal PDF.
The premise used here is the published finiteness conclusion, not an
unrefereed extension or an unverified preprint claim beyond that conclusion.
Neither its proof nor a height estimate is imported as a local derivation.

## The fixed group

The
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|run-coordinate
lemma]] gives at least one run and positive odd integers $z,z'$ satisfying

$$Q^r z-s=2^e(A^{r'}z'-s),\qquad r,r',e\ge1.$$

Put $n=dr$ and $b=hr'$. Rearranging gives

$$s q^n z+2^e-s2^{e+b}z'=1. \tag{1}$$

Every triple $(q^nz,2^e,2^{e+b}z')$ belongs to the fixed subgroup generated
by $q$ and the primes in $P$ in the first coordinate, the primes in $P$
in the third coordinate, and powers of two independently in the second
and third coordinates. Its rank is at most $2|P|+3$. The coefficient
vector $(s,1,-s)$ is fixed. Neither $h$ nor the run lengths change this group.

## Every solution is nondegenerate

For $s=1$, the first two terms of (1) are positive. The first and third
cannot cancel because one is odd and one even. The last two cannot cancel
because $2^b z'>1$.

For $s=-1$, the only negative term is odd, whereas each positive term is
even. Neither pair involving the negative term can cancel; the pair of
positive terms cannot cancel either. Singleton terms are nonzero, and the
whole sum equals one. These observations check all nonempty subsums.

The published theorem therefore gives only finitely many possible triples
in (1) for this fixed $P$. Their first coordinates satisfy $q^nz\ge q^d$,
because $r,z\ge1$. Finiteness of those coordinates bounds $d$. No injection
from entire cycles to triples is needed for this consequence.

## Integrality and limits

The positivity and integrality of the run cofactors are indispensable.
The conclusion is not a statement about rational periodic points or a
density of words. Different cycles may have different sources, and the
argument creates no fixed-source infinite orbit.

As $P$ changes, the group changes. Even a bound uniform in group rank on
the number of solutions gives no uniform bound on where those solutions
occur or how large their first coordinates are. Thus a fixed cardinality of
$P$ is not enough to infer bounded depth. This is the exact point where a
construction introducing new primes escapes the argument.

The proof applies directly to natural five without a logarithm measure,
unlike the numerical part of L10772. The negative-three condition
$Q-A\ge2$ excludes the zero transformed banks of the small fixed points.

## Verification standing

This specialization is author-recorded. The shared evidence checks (1) and
all its subsums on ten exact run transitions from the known integer
controls. Those checks neither verify the external theorem nor replace
the uniform rank and nondegeneracy argument above.

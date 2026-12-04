---
name: theory/g0_cycles/L8593_growing_nonclosing_support/_proof
desc: "Strict rarity for original members in one growing nonclosing interval."
tags: []
sources: []
created: "2026-10-28T07:09:56Z"
updated: 2026-10-28T07:11:11Z
---

# theory/g0_cycles/L8593_growing_nonclosing_support/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the literal mixed source and original-family conventions]].
Here D=2^E-3^K, n_i=D*x_i, h_i=floor(log2 x_i), alpha=log2(3), and
N(z)=|z|*|z|_2*|z|_3. A nonzero form is strict when N(T)<1.
Every primitive divisor is the actual integer gcd. Heights and coefficient
recipes are proposed before exposing free block permutations; realization
remains part of the event. These are rational-source statements, with no
assertion that a source is an integer cycle.

### Statement and inputs

At the author standing of L8581 and L8587, with probability 1-o(1) on BOD,
there is no strict nonzero ORIGINAL canonical, pair, or bounded member whose
active labels all lie in a standard nonclosing interval [f,l] of length

    a=l-f <= J/1000,

where J is its maximum active height. The bound includes growing a and actual
combined primitive division. Nonzero formal constants and aligned forms are
handled deterministically. This is only a subclass of B-S.

The proof uses L8581's source law, |a_i|<64 for the backward closing
pullbacks, x0>=1, and b0->infinity; it uses L8587's ordinary lower bound for
the original family. These are author inputs, not newly independently
verified claims. The estimates below supply their missing bounded-family
prime payment for this subclass.

### Coefficients and a real lower bound

For a nonclosing step with x>=1,

    3/8 <= x_(i+1)/x_i <= 2.

Consequently the active height width in [f,l] is at most 2a+1. The original
canonical formula, |p|,|q|<=3, and actual primitive division give the safe bound

    C=sum |c_m| <= 64*2^(3a).

Pair reductions, equal-height fallback and inactive-anchor presentations
also satisfy it: a cancelled genuine-triangle label is replaced at its same
height, while an irrelevant inactive pair-presentation label affects no
coefficient. Put Phi=sum_(i=f)^(l-1) e_i and

    M=sum c_m*3^(m-f)*2^(Phi-Phi_m).

Then log2|M|<=6a+6 when M is nonzero. If M=0, T is a dyadic formal constant.
It also belongs to D^-1 Z, with D odd, so it is an integer and cannot be
strict. Otherwise L8587 gives |T|>=c*2^J for an absolute c>0. Write
Lambda=J-c0, with c0 fixed sufficiently large.

Take the complementary gap G=l->f, which contains the closing step. Its
response coefficient is EXACTLY M. Thus

    sigma2 + alpha*sigma3 <= 6a+6.

No nearest-cluster approximation is used in this part of the proof.

### Enough interval before the closing step

Let L=K-1-l and eta=1/1000. Suppose L>=eta*J. For sufficiently large J,
strictness implies a binary excess at least J/4 or a ternary excess at
least J/(4*alpha), by [[theory/g0_cycles/L8591_single_gap_decoding/_index|the fixed-recipe tail implication]] and a<=J/1000.

The first floor(eta*J) nonclosing steps of G have exponent sum at most
3*eta*J. Their complete blocks therefore lie inside the required binary
window, apart from a bounded boundary loss. The last floor(eta*J) steps
of G similarly lie inside the required ternary window. A closing step in
this latter window loses only a bounded number of blocks; it costs one
ternary step, not k ternary steps.

Both windows contain at least eta*J/4-O(1) complete block positions. To
check room, the elementary D>=1 bound and E<2K give x0<=64*2^E. Each
nonclosing step increases a state by at most a factor two, so J<4K for
large K. Hence K-a is long enough for these windows. Conditional decoding,
then averaging types, gives at most

    2*(5/8)^(eta*J/4-O(1))

for this fixed proposed recipe. This is a sum of two prime tails.

### Closing-blocked binary window: deterministic repair

Now suppose L<eta*J. Let a_(K-1)=-1/3 and
a_i=(2^e_i*a_(i+1)-1)/3. Put

    beta=sum c_i*a_i.

It has denominator dividing 3^(K-f), and |a_i|<64. If beta is nonzero,
the integer 3^(K-f)*beta is nonzero and satisfies

    v2(beta) <= log2(64*C) + alpha*(K-f)
             <= 5a + 2L + 14.

On the literal cycle,

    x_i-a_i = 2^(k+sum_(j=i)^(K-2)e_j)*x0/3^(K-i).

Thus T-beta has binary valuation at least
k+sum_(j=l)^(K-2)e_j. In particular it is at least k. Since
k>=k0>0.08K for large K and J<4K, we have k>0.02J. The displayed bound
on v2(beta) is at most 0.007J+14, which is below k for large J. Therefore

    v2(DT)=v2(beta) <= 0.007J+14.

This is deterministic for every completion with the stated recipe and
geometry, not a fitted bound on the samples. If beta=0, the aligned-form
identity gives N(T)=x0*strip23(M_int)>=x0>=1 for nonzero T. Such a form is
not strict.

For every remaining strict member, ordinary size now forces a ternary
excess at least J/(2*alpha), after subtracting sigma3 and fixed constants.
The last floor(eta*J) steps of G again supply the one-prime bound
(5/8)^(eta*J/4-O(1)). The event beta!=0 need not be conditioned on: strictness
already implies the required high ternary valuation, since the aligned
alternative was excluded deterministically.

### All-height sum and limitation

Fix proposed positions, integer heights, order, p,q and primitive recipe
before exposing free permutations. The bounds are uniform in all the outside
words. L8581's height occupation places labels of height at most J within
the first O(J+1) rows, so these choices cost a fixed polynomial in J.
Summing that polynomial times exp(-c1*J), from b0->infinity, tends to zero.
No independence from properness is used. This proves the stated subclass.

The ordinary-size constant and the resulting onset are not numerically
certified here. Genuine finite strict presentations at small height do not contradict the
eventual statement.
The full bounded family can have several separated active clusters or a
short support arc that crosses the closing step. This proof does not cover
those configurations and proves nothing about integer cycle exclusion.

## Evidence and scope

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the literal source law and deterministic height geometry]]; [[theory/g0_cycles/L8587_one_drop_ordinary_size/_index|L8587 supplies ordinary size and the integer constant alternatives]]; [[theory/g0_cycles/L8591_single_gap_decoding/_index|L8591 supplies the fixed-recipe affine decoder and type average]].

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/_index|The literal exact replay]] preserves the declared
finite domains and counterexamples. The probability estimates are the author
arguments above, not consequences of a finite pass. The q=3,c=1 source and
its ternary decoder do not exclude the native 3x-1 or 5x+1 control cycles.

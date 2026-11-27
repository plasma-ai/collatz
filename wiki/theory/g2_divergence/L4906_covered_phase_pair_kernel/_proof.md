---
name: theory/g2_divergence/L4906_covered_phase_pair_kernel/_proof
title: "Covered ideal phases have one primitive pair kernel: proof"
desc: Every complete ideal phase matrix has rank twice its palette size; its owner-pair kernel has only unit or ternary-unit boundary firings.
tags: []
sources: []
created: 2026-10-27T09:50:00Z
updated: 2026-10-27T09:50:00Z
---

# Covered ideal phases have one primitive pair kernel: proof

***

Use [[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/dictionary|the exact bank and ideal-phase definitions]]. All initial and evaluated levels in this proof are nonnegative.

## General ideal kernel

Normalize the initial current shifted value to q0 in [2,6). A threshold a has
two distinct cuts in this interval:

```text
b_a = norm_3(a),       c_a = norm_3(2a).
```

All 2k cuts are distinct: equality would force either a power of 3 between
distinct3-free thresholds or a factor 2 between two odd thresholds. The cut 2
is c_1. The cut 3 is b_1. The current channel changes its normalization at c_a;
the previous channel changes it at b_a.

Take the last cut at or before q0, except that an initial actual even step
landing exactly at b_a excludes that b_a: its previous shifted value is 2z_t-1, so the
previous normalization has not yet crossed it. Let c* be this last cut and
a* its unique owner. In an initial odd step the relation z_(t-1)=2z_t/3 and the
one smaller odd count cancel, giving the same ideal previous coordinate 2q0.
Thus these are all nonnegative-level initial profiles.

The ideal phase matrix has rational rank 2k and integral kernel

```text
Z*(e_current(a*) + e_previous(a*) - e_constant).
```

In particular the primitive kernel vector has its two coefficients equal to 1,
even when the owner's initial adjacent count difference is 1. This is a rank
and primitive-kernel theorem, not a general Smith formula.

Here is an explicit proof. Suppress the common original odd count and retain
the fixed initial column factors3^Op_initial. For q in[2,6), set

```text
F_a(q)=3^ell_a(q) floor(q/(3a3^ell_a(q))),
G_a(q)=3^ell_a(2q) floor(2q/(4a3^ell_a(2q))).
```

The row's common alignment factor has exponent 1 for q<c* and 0 for q>=c*,
up to a fixed constant common to all rows. This follows directly because a
normalization level differs from its initial one by -1 exactly when its cut
has been crossed initially but not at q. The baseline current cut 2 prevents
the maximum exponent from dropping below 0. Dividing a putative row relation
by this alignment factor turns the constant column into the step function

```text
R(q)=1/3 for q<c*,       R(q)=1 for q>=c*.
```

When c*=2, R is identically1 on the interval. The other columns become fixed
nonzero rational multiples of F_a and G_a.

For a!=1 put b=b_a. If2<b<3, then c_a=2b. With a positive power-of-three
factor v, the jumps of(F_a,G_a) at b,c_a are respectively

```text
(v,-v),       (-v,3v).
```

Their determinant is 2v^2. If3<b<6, then c_a=2b/3 and the jumps at c_a,b are

```text
(-v,3v),      (3v,-3v),
```

with determinant-6v^2. Every nonowner a!=1 therefore has both coefficients
zero: R has no jump at either of its cuts, and no other threshold contributes
a jump there. Fixed initial column factors do not alter invertibility.

For a=1, F_1 is 0 below 3 and1 above 3; G_1 is 1 below 3 and 0 above 3. If1 is not
the owner, the jump equation at 3 gives alpha-beta=0. The endpoint equation
f(6-)-3f(2+) gives alpha-3beta=0: every other threshold and R has zero such
endpoint discrepancy, because its cut is interior and c*>2. Hence these two
coefficients also vanish. Only the owner's two columns and R remain. The
owner columns are independent. Checking their complementary cells with the
specified alignment shows their row values sum to 1. Thus the displayed
primitive vector spans the entire rational nullspace and the integer kernel.

## Actual even-boundary rows

Away from all cuts, an actual row equals its ideal row. At an even step,
z_prev=2z-1. The only changes with nonnegative levels are at the exact integer
states z=2a3^ell or z=3a3^ell.

At c_(a*) the owner's previous quotient loses 1; its current quotient is 0.
The primitive kernel therefore fires -1. At b_(a*) both owner quotients
become 1. If c* was the owner's current cut, the alignment gives firing +1.
If c* was its previous cut, the increased maximum alignment multiplies the
current term by 3 and gives firing +3. At another threshold's cut its two
coefficients are zero. Its even correction cannot increase the maximum
alignment: any newly maximal previously crossed cut would contradict the
definition of c*. Hence the primitive vector gives 0 there.

Consequently its complete firing alphabet is{-1,0,1,3}. A bank whose kernel
annihilates all ideal phase rows has either zero kernel or this one primitive
direction. Multiplying the vector changes neither its primitive original
pair nor its primitive quality. By [[theory/g2_divergence/L4905_coarsening_primitive_quality_bound/_index|L4905's full-content bound]], whenever
the baseline original count O'_1(T)>=1,

```text
Q_primitive <=9 K_n(T).
```

This bound includes all coefficient choices, odd content and firing targets
in the covered bank, and is independent of the number or size of thresholds.
The ordinary finite-completion premise bounds the right side on a divergent
source. This argument does not prove that a growing palette's actual bank
forces all ideal rows. It identifies the necessary escape precisely: some
ideal cell must remain unconstrained, or a charged negative-level crossing or
a different observable must be used.


## Controls and standing

This is a finite-dimensional algebraic theorem at arbitrary palette size,
proved by the jump equations above. It does not assert that an actual
growing-palette bank visits all ideal cells. The bound is on a supplier and
excludes no quinary or signed-control orbit. Ordinary integer coefficients
and the full original-source primitive form enter through L4905; the ideal
rank calculation by itself concerns formal phase rows. No general formula
for the Smith invariants is asserted. ∎

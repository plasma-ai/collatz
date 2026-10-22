---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/root_division
title: Root division and full integer kernels
desc: |
  Joint root division preserves the centered lift, but closure of the
  bounded span is open. A source-independent multiplicity bound defeats
  a single-vector interpolation supplier. A retained integral basis
  supplies the entire bounded span on the difficult normal prefix.
tags: []
sources: []
created: 2026-10-21T04:33:31Z
updated: 2026-10-21T04:33:31Z
---

# Root division and full integer kernels

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/root_division/evidence/_index|evidence/]]: Direct integer and rational checks of joint division and its centered
factors, finite failure controls, the explicit 129-vector basis,
normal-index and nonvanishing certificates, and the prescribed-prefix
height comparison. The unbounded closure hypothesis is not tested away.

***

**Standing.** Author-recorded mathematics by Plasma AI.
[[theory/g2_divergence/L783_weighted_root_division/_index|L783 proves the
division, root-agreement threshold, and conditional closure consumer]],
at tier 0. The explicit basis below is a finite checked construction.
Neither establishes the unbounded bounded-span escape required by the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|weighted-selection
sketch]]. The uniform local exclusion, P5 and L528 remain open.

## The same source and the missing link

Use arbitrary binary eta, exclusive counts S_j, weights
`b_j=(2/3)^S_j`, `F=sum b_j X^j`, and `x=512/729`.
An actual positive literal realization of `0->222, 1->322`, with
anchor Z=y+1 and every individual depth followed by one even step,
would give the fixed seed identity

```text
F_2(x)=(217-128Z_0)/217=A/217.                       (1)
```

The source of this same infinite orbit is aperiodic by L777.
There is one fixed integer A, not a varying family of finite seeds.
No original-SM jump or collision condition is used by this consumer.

For r>=1 use L778's centered lift, with

```text
d=2r, n=d+1, a=d+ceil(r/2),
m=min_k(S_(a-k)-S_(d-k)),
L_k=2^[S_a-S_(a-k)]3^[S_(a-k)-m], q_k=L_k u_k,
P=trunc_d(QF), ord_X(QF-P)>=3r+1,
H_r=n^16 3^(4r).                                    (2)
```

Write K_r for the full rational order kernel in the u coordinates
and U_r for the image of the span of **all** integer u in K_r with
sup norm at most H_r. L778 proves `dim U_r>15r/16+1` and forces
`A Q(x)-217P(x)=0` throughout U_r for all sufficiently large r
under (1). The estimates include both integral coefficient lists,
the extra valuation S_a, and the comparison `3^18<2^29`.

The root-division route supplies the following precise replacement
for direct selection:

```text
RC_r: R in U_r and R(x)=(0,0) imply R/(729X-512) in U_r.       (3)
```

It suffices to prove (3) at unbounded normal indices s>=2 of the
fixed source, with

```text
det(b_(i+j+1))_(0<=i,j<s)!=0, r=ceil((2s-1)/3).       (4)
```

The implication is proved in L783. A nonzero space closed under
joint division and with evaluation image a line is made entirely
of polynomial multiples of one least-degree pair. Its dimension
is at most `2r-s+1` at (4), contradicting the lower bound above.
Normal indices are unbounded by L777. Thus (3), if proved on those
indices, closes the local exclusion. Its construction remains open.
The additional implication from this local class to full P5 is
separate.

## What exact division does establish

Put C=729X-512. For any integer u in K_r whose **two** polynomial
entries vanish at x, L783 gives

```text
(Q/C,P/C)=R(v), v in K_r cap Z^n,
v_d=0, ||v||_infinity<=||u||_infinity/217.            (5)
```

Forward coefficient division preserves the lift's powers of 3;
backward division preserves its powers of 2. Ordinary rational-root
divisibility alone would not establish those centered factors.
The quotient stays in the same order space. Its valuation is
obtained afresh from the centered lift, never by dividing a value
by C(x)=0.

For one bounded joint-root generator, (5) proves membership of its
quotient in U_r immediately. An element of U_r can instead be a
large rational combination of bounded generators. The intersection
of a bounded span with an evaluation kernel need not be generated
by the bounded vectors in that kernel. This is the missing
arithmetic assertion in (3).

Under the forced-line hypothesis, choose an actual bounded basis
`R_i=R(u_i)` of U_r and put `q_i=729^d Q_i(x)`. If all q_i
are zero, (5) proves (3) by applying it to each basis vector.
Otherwise choose q_0!=0. For each nonzero q_i set

```text
g_i=gcd(|q_0|,|q_i|),
w_i=(q_0/g_i)u_i-(q_i/g_i)u_0.                       (6)
```

These vectors, together with the basis vectors with q_i=0, span
the joint-root subspace. It is sufficient to put their quotients
in U_r. A sufficient norm test is `||w_i||_infinity<=217H_r`;
an explicit representation of each quotient by bounded vectors
also suffices and need not bound the quotient itself. Neither
property is supplied merely by the reduced fractions in (6).
The actual coefficient combinations and their gcds must be paid
for; the real size of Q_i(x) is not an integral lifting argument.

## A failed single-vector replacement

One proposed repair was to impose a high multiplicity on Q alone.
Since `dim U_r>15r/16+1`, rational linear algebra can produce
nonzero combinations with many zero derivatives at x. If one
such combination were bounded, repeated joint division might
lower its degree below a normal index and give a contradiction.

The necessary bounded object cannot be supplied uniformly from
the source. L783 proves, without (1), the threshold

```text
T_r=2^(29r+9)/(n^2 3^(14r)).                         (7)
```

Below T_r, Q and P have exactly the same multiplicity at C. This
uses `F_2(x)=1 mod 512`, the centered order valuation, and the
actual cleared integral height. At a normal index satisfying
`2s<=3r+1`, both multiplicities are at most `d-s`. In particular

```text
C^(d-s+1) divides Q, u!=0  =>  ||u||_infinity>=T_r.  (8)
```

For r>=512 one has H_r<T_r. Thus the proposed bounded denominator
with excessive multiplicity is ruled out on **every** such source,
before a realizer is assumed. A generic derivative-row pigeonhole
estimate was therefore targeting an impossible object in that box.
Rational dimension gives a vector in the constrained subspace,
not a bounded integral representative.

The post-mortem is stronger than failure of one height estimate:
(8) is an all-vector lower bound for the stated sublattice. The
single-vector supplier is closed at this height and degree. A
different degree/order/height consumer would need its own full
payment. The live root-division route instead needs membership
of possibly large quotients in the original bounded **span**,
as in (3) or (6). Individual root agreement does not prove it.

## An explicit full bounded span on the retained normal prefix

The asset `evidence/assets/centered_basis.json` gives 129 integer
vectors of length 257 for r=128, using the first 384 bits of the
retained `weighted_forms/evidence/assets/normal_plane_obstruction.json`
source. Direct checks establish

```text
N_128 B^t=0, rank_Q B=129,
max_(i,k)|B_(i,k)|=332262,
rank_Q[(Q_i(x),P_i(x))]_i=2.                         (9)
```

The source's shifted Hankel determinant of size 192 reduces to
9 modulo 101, so it is nonzero over Q. This is exactly (4):
`ceil((2*192-1)/3)=128`. The basis lies in every L778 box
H_(128,p), p=1,2,3,4. In particular the actual bounded span at
this level is the full rational kernel, its evaluation rank is
two, and it is closed under joint division. No assertion about
all short lattice points was inferred from a sampled subspace:
the independent bounded vectors already reach the full dimension.

This supplies an integral replacement for the oversized prescribed
generators in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/centered_lift/_index|overlapping
cancellation test]] and the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/_index|three-saturation
test]]. Those failures remain correct for their emitted families.
The degree-256, order-512 normal-plane height obstruction is a
different, two-dimensional slice and is not contradicted by (9).

The construction restricts the **whole integer lattice** one row
at a time. For current basis vectors v_i and next-row images a_i,
Euclidean operations `v_i<-v_i-q v_j` and row exchanges reduce
the image list to its single gcd. Every such operation is
unimodular. Dropping the one nonzero-image row leaves an exact
basis of the integer kernel of that row inside the preceding
lattice. Exact, checked unimodular lattice reductions between
groups of rows control intermediate coefficients. This avoids
assuming that individually primitive adjacent differences span
the full integer kernel.

The optional `evidence/produce.py` implements this construction.
Its reduction choices are a discovery procedure, not an unproved
height theorem. The finite certificate (9) needs only matrix
multiplication, rank, coefficient checks and evaluation; the
evidence replays that certificate without repeating the search.
Only a rationally spanning integral basis is consumed by (9),
not a claim that the retained vectors generate every integer point.

There are two useful exact consequences on this one prefix. First,
the threshold (7) exceeds 2^864, while (9) is below 2^19.
The nonzero rational subspace obtained by imposing `C^65|Q`
has dimension at least 64, yet all its nonzero integer vectors
have norm at least T_128. Thus bounded generators of the whole
space do not bound representatives after imposing extra root
conditions. Second, the two evaluated basis rows numbered 0 and 1
are independent. The centered valuation and height comparison
excludes `1<=Z_0<=2^839` for the prescribed first 385 macros.
The extra macro supplies the finite endpoint valuation. This is
a certificate for that specified prefix, not a new global verified
range and not an infinite positive realization.

For completeness, put `ell=3r+1=385`,
`w_j=x^j(2/3)^S_j`, and `F_ell=sum_(j=0..ell)w_j`.
The literal finite telescope is

```text
A=217 F_ell-128 w_ell Z_ell.                         (10)
```

For either retained pair, the centered coefficient proof applied to
`Q F_ell-P` gives valuation at least `27r+9+S_a`; the finite
endpoint term has at least this valuation as well. Thus
`I=729^(2r)[A Q(x)-217P(x)]` is divisible by
`2^(27r+9+S_a)`. Writing M=332262, the integral height bound is

```text
|I/2^S_a| <= (|A|+217)n^2 3^(14r)2^(-2r)M,
(128*2^839+434)n^2 3^(14r)M < 2^(29r+9), r=128.     (11)
```

If `1<=Z_0<=2^839`, then `|A|+217<=128*2^839+434`.
Both I values would be zero by (11), contradicting the nonzero
evaluated determinant. The checker verifies the integer comparison
and the finite telescope with every cumulative count present.

There is also an exact failure of interchanging span with a
one-sided root constraint. Let B=H_(128,1), which is below T_128
and contains the entire basis (9). Its bounded span is K_128.
Use the reduced two-row relation
`w=(q_1/g)u_0-(q_0/g)u_1`, with
`g=gcd(|q_0|,|q_1|)`. Its denominator vanishes at x and its
numerator does not, because the two evaluations are independent.
Thus w belongs to the intersection of that full bounded span
with Q(x)=0. Every individual vector in the B-box with Q(x)=0,
however, also has P(x)=0 by (7). Their span cannot contain w.
This certifies the failure using **all** bounded vectors, without
enumerating the box. It is a one-sided intersection control with
rank-two evaluation, not a counterexample to (3) under a forced line.

## Finite controls and the remaining construction

The evidence includes a literal positive finite cylinder on
`eta=010110010111`, r=4, with

```text
Z_0=25738886378948030944696877851416572,
u=(-1024,3211,-434,-2187,-1024,1458,0,0,0),
v=(2,-2,-2,0,2,0,0,0,0), R(u)=C R(v).               (12)
```

The pair R(u) is a joint root. For A=217-128Z_0, the quotient
has cleared functional

```text
729^8[A Q_v(x)-217P_v(x)]
 =-39729884127765366980056959891688430104523894316294579507167232.
```

Hence the chosen full trapped hyperplane in K_4 is not closed
under division. It is **not** U_4: at this level U_4 is the full
kernel and v is already bounded. The control refutes automatic
closure of an arbitrary trapped subspace, not (3) for the true
bounded span or its eventual actual-realizer version. A separate
one-sided root control checks that division of Q alone cannot
silently divide P when the threshold (7) is absent.

The unresolved construction is now precise. One option is to prove
quotient membership for a spanning set of the actual relations
(6), using all integer clearing and coefficient costs. The other
is to bound a rationally spanning integral family from the complete
row-restriction construction at unbounded normal indices of the
same actual source. The finite basis (9) supplies a concrete
positive test and removes that prefix as an obstacle to this
supplier. No uniform bound for the Euclidean or reduction stages
is proved. Their displayed transformations preserve the lattice;
that fact alone does not control their final heights. A proof must
exploit the cumulative-word and normal-index structure, or replace
this supplier with another construction meeting the same consumer.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/module_saturation/_index|module-saturation
attempt]] proves that the polynomial module generated by all H_(r,1)
bounded vectors has fewer than r/4 excess determinant factors. Its
primitive two-row repair has an explicit ambient-degree cost failure.
The alternative many-generator integer count pays for all but four
quotient directions in H_(r,4), but does not select the new direction
of the C-colon module. This gives a one-row integer relation and an
explicit derivative functional for the remaining test, without
asserting closure of the actual bounded span.

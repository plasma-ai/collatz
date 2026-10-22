---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/centered_lift
title: Centered integral lifting and the remaining escape direction
desc: |
  A centered lift gives many budgeted integer directions for every binary
  source. Overlapping gcd cancellation spans the rational kernel but can
  miss the entire prescribed box. Primitive and monomial deflation repair
  two forms on the retained hard prefix, without a uniform escape theorem.
tags: []
sources: []
created: 2026-10-21T00:03:55Z
updated: 2026-10-21T00:07:06Z
---

# Centered integral lifting and the remaining escape direction

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/centered_lift/evidence/_index|evidence/]]: Direct rational convolution checks the centered integral lift and
numerator content. Literal finite cylinders check its valuation.
The retained overlap construction fails its fixed box on one hard
prefix, while two deflated forms give a finite joint certificate.

***

**Standing.** Author-recorded mathematics by Plasma AI.
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778 proves
the centered integer lift and a quantitative bound on the dimension missed
by short vectors]], at tier 0. The construction tests below are finite.
No theorem here joins shortness to arithmetic escape for every positive
realizer.

## The replacement quantitative interface

Keep `S_j=sum_(i<j)eta_i`, `b_j=(2/3)^S_j`, `F=sum b_j X^j`,
and `x=512/729`. The literal source is `0->222`, `1->322`, with
each individual depth equal to the anchor's actual valuation and one even
shortcut step afterward. A positive realizer z necessarily gives
`F_2(x)=A/217`, `A=217-128z`, by
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777's
literal telescope]]. This remains necessary, not sufficient, for realization.

For `d=2r`, center the r order rows at `a=d+ceil(r/2)`. Their
normalized entries are

```text
h=j-a,             e=S_(j-k)-S_(a-k),
N[j,k]=2^e 3^(h-e)                 if h>=0,
N[j,k]=2^(-h+e)3^(-e)              if h<0,
sum_j |h|=floor(r^2/4).                              (1)
```

Set `m=min_(0<=k<=d)(S_(a-k)-S_(d-k))`. Every integer kernel
vector u has the explicit lift

```text
q_k=2^[S_a-S_(a-k)]3^[S_(a-k)-m]u_k,
Q=sum q_k X^k,             P=trunc_d(QF).             (2)
```

Both polynomials are integral, of degree at most d and order at least
`3r+1`. All terms contributing to their coefficients have nonnegative
2- and 3-exponents whose sum is `S_a-m<=d`. In particular

```text
||Q||_1+||P||_1 <= (2r+2)3^(S_a-m)||u||_1.            (3)
```

The same lift supplies the extra valuation in

```text
I=729^(2r)[A Q(x)-217P(x)] in Z,
v_2(I)>=27r+9+S_a                     if I!=0.         (4)
```

Dividing (4) by `2^S_a`, and using
`3^(S_a-m)/2^S_a<=(3/2)^(2r)`, pays for this height budget:

```text
H_r=(2r+1)^16 3^(4r),              ||u||_infinity<=H_r.
```

For each fixed A, every such form has I=0 at all sufficiently large
r under the seed identity. The exponential comparison is exactly
`3^18<2^29`; fixed seed factors and polynomial factors in r are
retained in L778's proof. This is a different budget from L777's B_r.

Let W_r be the rational span of all the vectors in this box that lie
in `ker_Z N`. The actual integer fiber count proves

```text
codim_(ker_Q N) W_r < r/16.                           (5)
```

The matrix need not have full row rank. More generally the budget
`(2r+1)^(4p)3^(pr)` gives codimension below `r/(4p)` for
`p=1,2,3,4`. A separate smaller-box argument gives a nonzero vector
of sup norm at most `(2r+1)3^ceil(r/4)`.

The remaining selection statement is precise: for an actual positive
realizer, the functional (4) must be nonzero on W_r at unbounded levels.
L777 gives unbounded nonvanishing on the full rational kernel, and the
diagonal lift identifies that kernel with the same order space. An
evaluation hyperplane can still contain W_r. In particular, a bound on
its codimension, even one, does not discharge the selection statement.

Thus the centered construction improves the uniform integral estimates
and supplies many short directions, while the local exclusion remains
open. It neither invokes original SM nor substitutes for its actual
full/untrapped 5-or-23 jumps and `E_r<r/10`. The broader P5 and L528
composition is also open.

## A prime-three test using the actual macro anchors

The literal recurrence supplies an arithmetic condition on every tail
beginning after at least two macros. If Z_t is the actual macro anchor,
put `U_t=Z_t+4` and `A_t=217-128Z_t`. Composition gives

```text
U_(t+1)=(729/512)U_t                     if eta_t=0,
U_(t+1)=(729/1024)(3U_t-4)                if eta_t=1,
A_(t+1)=-[3^(6+eta_t)/2^(2+eta_t)]Z_t.              (5a)
```

Since the U_t are integers, `729|U_t` for t>=1. Thus Z_t is
coprime to three there, and the literal first depth makes the last
identity integral with `v_3(A_t)=6+eta_(t-1)` for t>=2.
This concerns actual macro anchors; an arbitrary proposed rational
value of F need not have that divisibility.

Fix t>=2 and form (1)--(4) for the shifted source `eta_(t+j)`
and the fixed seed A_t. If `p_d=[X^d]P`, then

```text
I=-217*512^d p_d (mod 729).                          (5b)
```

Every lower-degree numerator term carries a factor 729, while
`729|A_t`. Both 217 and 512 are units modulo 729. Hence a vector
in the same centered box with `729` not dividing p_d would escape
the seed functional. Such vectors at unbounded r for one fixed
shift would close the local exclusion by (4). L778 proves this
sufficient consumer, and the literal finite-cylinder checks exercise it.

The proposed source-prefix selector is still unproved. Its exact integer
functional is

```text
Psi_r(u)=sum_(k=0..d) u_k
  *2^[S_a-S_(a-k)+S_(d-k)]
  *3^[S_(a-k)-S_(d-k)-m].                           (5c)
```

It asks for an integer vector in `ker N` and the stated height box
with `Psi_r(u) not=0 (mod 729)`. The needed congruence concerns
the lifted numerator. A vector in the kernel of N modulo three
is not an exact integer order vector. Also, a nonzero restriction of
Psi_r to the rational kernel does not imply that its bounded integer
image leaves `729 Z`. Primitive normalization or saturation must
carry their height and valuation losses if used to repair that issue.
This is a sharper sufficient test, not an equivalence with all possible
arithmetic escape.

## The overlapping split and its genuine integral quotient

For L777's original normalized columns C_k,

```text
C_(k+1)(j)/C_k(j)=(3/2)^eta_(j-k-1).
U_k=C_(k+1)-C_k,             V_k=3C_k-2C_(k+1).       (6)
```

The outputs have disjoint nonnegative supports. On a zero bit they are
`(0,C_k)`; on a one bit they are `(C_k/2,0)`. The latter entry
is integral because C_k contains that event's factor two. In coefficient
space write `u_k=e_(k+1)-e_k`, `v_k=3e_k-2e_(k+1)`.
The two-column change has matrix `[[-1,3],[1,-2]]`, determinant
-1 and `l1` operator norm five.

Keeping every overlap gives a surjective integer map from the frame of
these 2d columns to `Z^(d+1)`. Its full integer kernel is generated by

```text
3u_k+v_k-2u_(k+1)-v_(k+1)=0,          0<=k<d-1.       (7)
```

Indeed `e_k=2u_k+v_k` and `e_(k+1)=3u_k+v_k`. The coefficient
-1 on each successive v_(k+1) eliminates all but v_0, leaving the
integer basis `v_0,u_0,...,u_(d-1)`. Explicitly,

```text
v_k=v_0+3u_0+sum_(1<=i<k)u_i-2u_k,       k>=1.        (8)
```

Normal-form reduction costs at most d+4 in `l1` norm, and direct
lifting costs at most five. Relations (7) lift to zero and cannot
count as order forms. These are exact integer statements, but the
quotient is equivalent to the original coefficient lattice; it does
not by itself supply an escaping short vector.

Two controls prevent a false iteration of (6). On the constant-one
row `[4,6,9]`, replacing the first pair gives `[2,0,9]` and
loses the consecutive ratio property. On
`eta=00101101100010`, the first four entries of row j=9 at r=4
are `[32,48,72,72]`. The outputs U_0 and U_2 are 16 and 0;
applying the split to those outputs gives `(-16,48)`, not a
nonnegative support partition. Overlaps and transformed support
labels must therefore be handled explicitly.

## A complete cancellation rule, and where its height fails

There is an exact way to continue past those controls. Suppose integer
columns `q_1,...,q_t` are rationally independent and span the kernel
of the rows already imposed. Let their evaluations on the next row
be `c_1,...,c_t`. Keep every column with c_i=0. List the remaining
indices in their current order. For every adjacent pair i,j in this
list retain

```text
[c_j/gcd(c_i,c_j)]q_i-[c_i/gcd(c_i,c_j)]q_j,          (9)
```

divided by the gcd of its integer coordinates. Place each cancellation
at the later of its two positions, retaining zero columns in their
old positions. If the row is identically zero, keep the whole family.

For a nonzero row with t' nonzero entries, the t'-1 adjacent vectors
in its coefficient coordinates are independent and span the rational
kernel of that single row. Together with the retained zero coordinates,
they have exactly the required dimension. Since the old column map is
injective, the lifted columns are nonzero and independent. Primitive
division preserves their rational span. Induction proves that (9)
constructs a rationally spanning family of actual integer kernel
vectors. It does not prove that the family is a saturated integer basis.

The actual coefficient loss of a cancellation is governed by
`(|c_i|+|c_j|)/gcd(c_i,c_j)`, followed by the content of the
lifted column. This is not uniformly five. Even nonzero entries that
start as powers of two and three can develop other prime factors.

The literal 511-bit input of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/normal_index_height|saturated-plane
obstruction]] gives a decisive test at r=128 in the larger degree-256,
order-385 kernel. Apply (9) to (1), processing rows by increasing
`(|j-a|,j)` and beginning with the unit coordinate columns. The
result has 129 integer columns. Their `l1` norm bit lengths range
from 1049 to 1619, while H_r has bit length 940. Direct integer
comparison gives

```text
min_i ||u_i||_1 > 257 H_r.                           (10)
```

Thus every column produced by this particular rule lies outside the
prescribed box. Yet (5) guarantees at least 122 independent budgeted
integer vectors in the same kernel, whose rank is 128 on this input.
The excess height is a failure of the construction, not a lower bound
on the lattice. The uncentered version on the same input has norm
bit lengths from 1158 to 1713. Its smallest norm is larger than
the explicit comparison `(2r+1)^16 5^(2r)` at this r.

**Post-mortem.** Keeping overlaps repairs the lost-column problem and
primitive gcd cancellation supplies a valid lift. It does not control
the heights of the surviving directions or their integer index.
An asymptotic argument cannot charge a constant factor per row merely
because the first split has that cost. A larger unspecified polynomial
factor is not refuted by this one finite example; no asymptotic lower
bound for every cancellation method is claimed. Reopening this rule
needs controlled integer recombination or saturation after cancellation,
with the same budget and the evaluation functional retained.

## Primitive and monomial deflation on that exact input

Failure of the fixed box does not make every resulting arithmetic form
useless. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/centered_lift/evidence/_index|retained
two-row certificate]] selects columns 125 and 128 of the just-defined
zero-indexed family. Lift them by (2), divide each pair by its joint
integer content, and remove its common power of X. The resulting pairs
have, respectively,

| Pair | Maximum degree | Guaranteed order | Guaranteed valuation of its cleared form |
| --- | --- | --- | --- |
| 125 | 137 | 266 | 2503 |
| 128 | 128 | 257 | 2419 |

These numbers include the valuation of the removed content and the
removed powers `X^119` and `X^128`. Let the two pairs be (Q_i,P_i)
and put `q_i=729^deg_i Q_i(x)`, `p_i=729^deg_i P_i(x)`.
The exact certificate checks

```text
q_1 p_2-q_2 p_1 != 0,
|217(q_i-p_i)|+128*2^33*|q_i| < 2^V_i,       i=1,2. (11)
```

At least one of the two integers
`217(q_i-p_i)-128z q_i` is nonzero for every fixed z. A literal
positive realization of the first 385 macros gives its asserted
valuation, by the finite telescope; the omitted seed tail has still
larger valuation. For `1<=z<=2^33`, (11) contradicts that
nonzero integer's size. This is a finite prescribed-prefix exclusion
and a check that degree freedom, primitive normalization and monomial
deflation can compose on the previously retained hard input. It is
not a new global finite verification range, an infinite positive
realizer, or an unbounded selection theorem.

The full short-span question therefore survives this discrimination.
The centered lift gives an explicit way to pay for recombination, and
the fiber argument bounds the missing dimension. What is still owed
is control of an escaping integer direction in that remaining quotient,
or an actual-realizer restriction that forces escape at unbounded
levels. A rationally spanning elimination family, primitive individual
columns, and a saturated lattice must not be interchanged in that step.
The prime-three alternative (5c) provides a precise first test for a
construction using the actual-realizer restriction: control the image
of bounded integer kernel vectors modulo 729, rather than infer it
from the size of their rational span.

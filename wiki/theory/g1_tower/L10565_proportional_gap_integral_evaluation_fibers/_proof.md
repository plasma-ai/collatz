---
name: theory/g1_tower/L10565_proportional_gap_integral_evaluation_fibers/_proof
desc: "Integral evaluation fibers give a full fixed-input lattice and an intrinsic degree-four coefficient lower bound at h12."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10565_proportional_gap_integral_evaluation_fibers/_proof

***

## Integral evaluation fibers

Let $M(x)$ be any rational polynomial matrix with $n$ columns and
$K_d=\{U\in\mathbb Z[x]^n:\deg U\le d,\ MU=0\}$. Let $b/c$ be
reduced, $c>0$, and put $E_d(U)=c^dU(b/c)$, an integer vector.
Then, for $d\ge1$,

```text
ker(E_d|K_d)=(cx-b)K_(d-1).                              (1)
```

Every integer polynomial vanishing at $b/c$ is divisible in
$\mathbb Z[x]$ by the primitive polynomial $cx-b$, by Gauss's lemma.
Divide each component and cancel $cx-b$ from $MU=0$. This proves one
inclusion; the converse is immediate. For $d=0$ the kernel is zero.
This is the kernel of the evaluated **input**, not of its scalar outputs.

Let $L_d=E_d(K_d)$ and let $v$ be a primitive integer vector in its
rational span. If the rows of $B$ form an integer basis of $L_d$, solve
$zB=v$ over $\mathbb Q$. The coordinates are unique. The least positive
integer $c_v$ such that $c_vv\in L_d$ is exactly the lcm of their
denominators. Thus $c_v$ is intrinsic; a denominator arising from a
particular rational section is merely an upper bound.

Equip coefficient space with any positive diagonal Euclidean metric.
For a lift $U_0$ of $c_vv$, its real orthogonal component $R(c_vv)$
modulo the fiber span is fixed. For an integer basis $B_i$ of the fiber
with exact Gram--Schmidt vectors $B_i^*$, nearest-plane rounding leaves
coefficients of absolute value at most $1/2$ in the orthogonal expansion.
There is consequently an integral lift satisfying

```text
||U||^2 <= ||R(c_vv)||^2 + (1/4) sum_i ||B_i^*||^2.        (2)
```

This bounds the same input's representative. It does not produce useful
scalar classes or preserve a price that was never proved for the input.

## The two exact input lines

Use [[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|L10562's rational-parameter matrix and safe-source normalization]]
at $a=3,h=12,d=4$, with $b=2^{13}$ and $c=3^{10}$. There are 120
input coordinates and 600 polynomial coefficients.

The two original safe-source input vectors $v^{\rm old}$ are the two
rows named `pair` in
`assets/phase_polynomial/paid_pair_h12_a3.json` of the proportional-gap
evidence. Their primitive scalar pairs have $(V,H)=(2564,2558)$ and
$(2561,2555)$, respectively. This identifies the inputs by exact retained
integer witnesses, not by their scalar pairs alone.

For each window divide the corresponding field input by
$F_\delta(1)/s_\delta$, clear the common rational coordinate denominator,
and divide the whole input's gcd. Call the resulting primitive
120-vector $v$. Both $v$ have maximum-coordinate bit length 142.
Define the integral lattice

```text
T_v={(U,k): U in K_4, E_4(U)=k v}.                        (3)
```

A rational multiple of primitive $v$ that is integral has an integer
multiplier. Hence (3) includes **every** integral polynomial tuple whose
evaluated input lies on that rational input line, including the zero
input. Projection to $U$ is injective because $v\ne0$.

## Full integer-kernel certificate and lower bound

The defining integer system in (3) has 601 columns. A modular minor
proves rank at least 580. The retained 21 rows satisfy every equation
exactly, and their Smith invariant factors as a submodule of
$\mathbb Z^{601}$ are all one. Thus they have rank 21 and are primitive
in the ambient integer lattice. They span the rational kernel, so they
are the **full** integer kernel. This certificate does not depend on
trusting a discovery algorithm's congruence bookkeeping.

Give coefficient $x^s$ weight $2^s$. For any integer lattice basis,
a nonzero integer combination has Euclidean norm at least the smallest
Gram--Schmidt length: take its last nonzero integer basis coordinate and
project onto the corresponding orthogonal vector. Therefore, for
$H(U)=\max_{j,s}|U_{j,s}|$,

```text
H(U)^2 >= min_i ||B_i^*||^2 / sum_(j,s) 4^s.              (4)
```

The denominator is $120(1+4+16+64+256)=40920$. Exact rational
Gram--Schmidt on each retained full basis gives the right side of (4)
at least $2^{1986}$. Hence every nonzero tuple in either lattice has
$H(U)\ge2^{993}$. For each lattice a retained tuple with $k\ne0$ has
coefficient bit length 998, hence $H(U)<2^{998}$. The lower bound is
within a factor 32 of these explicit upper bounds.

For the two input lines the minimum positive $k$ have bit lengths 23
and 24. Retained minimum-multiple lifts have coefficient bit lengths
1043 and 1042. Their real orthogonal lift norms are bounded by $2^{113}$
and $2^{115}$, while a reduced integral fiber basis gives a covering
radius bound $2^{1047}$ in each case. These bounds are checked by exact
rational Gram--Schmidt and (2). The same full basis supplies the minimum
positive multiplier as the gcd of its last column.

The primitive scalar pairs of these lifts are the held pairs up to an
overall sign. Their original weighted-input bit lengths remain 141 and
142, and both scalar margins remain 6. Thus the large polynomial cost
here is an intrinsic integral constraint at the fixed input and degree,
even though the real lift is small.

## The quantifier boundary and a smaller-order comparison

Bound (4) applies to the two **fixed input lines** at degree at most four.
It does not apply to all inputs with the same scalar pair, other scalar
directions, larger degrees or an unbounded sequence of orders. The
[[theory/g1_tower/L10566_proportional_gap_scalar_preserving_lifts/_index|explicit scalar-preserving repair]]
changes the inputs and lies outside these hypotheses.

At $h=6$ the same fiber identity can reduce the polynomial representative
of an actual degree-two pair: the retained representatives have coefficient
bit lengths 104 and 104, weighted coefficient norms of bit length 111,
and unchanged actual weighted-input bit lengths 71. Their primitive
pairs are $(V,H)=(818,830),(816,833)$, margins $-12,-17$.
This is a paid finite representative, not a positive cofinal estimate.

## Verification status and controls

The two gzip assets `target_lattice_0.json.gz` and
`target_lattice_1.json.gz` contain the complete integer bases. The selected
polynomials are in `evaluation_witnesses.json`. The evidence rebuilds
the defining systems, proves their rank lower bounds, substitutes all
basis rows, checks their ambient Smith invariant factors, and computes
(4) by exact rational arithmetic. Every selected tuple is checked against
the formal equations and original safe-source map.

This is author-run evidence, not independent review. Equation (1) is
general algebra and does not distinguish Collatz from either control;
no orbit conclusion follows without the useful scalar price. Sign
reflection preserves the result, and the positive multiplier-5 bank must
still obey its original integer chart. No changing family of finite
realizers replaces the single original bank.

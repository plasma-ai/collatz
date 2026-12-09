---
name: theory/g0_cycles/L2317_parity_separated_block_sources/_proof
desc: "Literal climb/descent product sources have bounded closing words, controlled height occupation and exact residue atoms."
tags: []
sources: []
created: 2026-10-27T16:52:22Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L2317_parity_separated_block_sources/_proof

This is the argument for [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317]]. Standing is author-recorded only.


## Literal block law, including even periods

Write alpha=log2(3). For a sufficiently large upper convergent E/K, put
Lambda=E-K*alpha, so 0<Lambda<1/K and gcd(E,K)=1. If K is odd, use one
closing row r=E mod 6, with zero represented by six. If K is even, let
r=2+(E-2) mod 6 and use the two closing rows (1,r-1). Let l be their
number, s=(E-r)/6, Mc=(K-l)/2-s, and Md=s-Mc. Then

```text
K=4Mc+2Md+l,                 E=6(Mc+Md)+r,
Mc/K -> (3-alpha)/6>0,       Md/K -> (2alpha-3)/6>0.
```

Choose Mc independent uniform permutations of (1,1,1,3), then Md independent
uniform choices (2,4) or (4,2), and append the closing word. Every exponent
is at most six; the closing part has at most two rows and seven parity bits.
The four climb affine maps are (81x+c)/64 with c in {65,89,125,179}; the
two descent maps are (9x+c)/64 with c in {7,19}. These follow by composing
the literal row x -> (3x+1)/2^a, without a rational relaxation of a row.

For A_j=a_0+...+a_(j-1), define

```text
D=2^E-3^K>0,
S=sum_(j=0)^(K-1) 3^(K-1-j)*2^A_j,
x0=S/D,                    3x_i+1=2^a_i*x_(i+1).
```

The full affine return fixes x0. All states are positive and are units at
two and three: D is prime to six, every numerator is odd, and reduction
of the recurrence modulo three gives x_i nonzero. A common reduced
denominator is prime to six. If the orbit had a smaller odd period, its
exponent word would repeat, forcing gcd(E,K)>1. Thus its period is K.
Properness is not asserted for each draw.

## Uniform real geometry

Let rc=81/64, rd=9/64 and rho=3^K/2^E. The complete return is rho*x+T.
The climb contribution equals rho times the sum of beta_j*rc^(-j-1);
it is between rho*65/81 and 179/17. The descent contribution is at most
(9/4)*(19/55), and the closing contribution at most 5/4. For Lambda
sufficiently small,

```text
1/4 <= T <= 16,       x0=T/(1-rho)=Theta(1/Lambda).
```

For fixed K,E all offset weights are fixed and positive. Each random
offset ranges by a factor less than three. Therefore T, and hence x0,
vary by a factor less than three across all draws.

The positive correction identity from
[[theory/g0_cycles/L2316_slope_phase_identities/_index|L2316]] is

```text
log2(x_i)=log2(x0)+i*alpha-A_i+epsilon_i,
0<=epsilon_i<=Lambda,
Lambda=sum_i log2(1+1/(3x_i)).
```

It gives xmin>=1/[3(2^Lambda-1)], which tends to infinity along upper
convergents. Block-end deterministic heights rise by 4alpha-6 on the
climb and fall by 6-2alpha on the descent. Partial blocks have bounded
deviations. Each height band of width W contains O(W+1) labels, and its
intersection with either region lies in O(W+1) consecutive rows. Each
fixed label has only O(1) possible floor heights across all draws, since
the completed-block sums are fixed, its partial block is bounded, and
x0 varies by less than three. Maximum height is O(K+log(1/Lambda)).
These estimates are uniform in block choices.

## Residue atoms and cross-region pairs

For any literal source, x_i=2^(-a_(i-1)) modulo three. Interior climb
states are two modulo three, and interior descent states one modulo three.
For shortcut dynamics, equal first m parity bits are equivalent to equal
residue modulo 2^m: after an equal parity bit the difference is multiplied
by either 1/2 or 3/2. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) An odd exponent a has future parity string 1 followed
by a-1 zeros. A climb future starts 11 or 1001, whereas a descent future
starts 101 or 1000. Thus an interior climb-descent difference has v3=0
and v2<=3. Junction labels are excluded from this last statement.

A whole climb block has four distinct six-bit future strings, so m
independent such blocks have future residue atom at most 4^-m modulo
2^(6m). Backwards, the four constants are distinct modulo 81. Reducing
the endpoint map modulo 81 recovers the last constant, then the preceding
endpoint modulo the remaining power of three. Iteration gives atom 4^-m
modulo 3^(4m). The two descent constants are distinct modulo nine; the
corresponding atoms are 2^-m modulo 2^(6m) and modulo 3^(2m).

Known partial endpoint blocks and the bounded closing word cost only an
absolute number of bits or rows. Consequently a mixed fresh cylinder has
atom at most C*2^(-m/6) at future precision 2^m and C*2^(-n/4) at past
precision 3^n. Only disjoint fresh blocks are used; no claim conditions
on a realized height while retaining its distribution.

For an integer coefficient form, collapse each literal cluster forwards
over Z[1/2] and backwards over Z[1/3]. The algebraic content lemma of
[[theory/g0_cycles/L2310_cluster_content_reduction/_index|L2310]] removes
the minimum valuations of the variable coefficients and total constant.
For each prime choose a unit variable coefficient after that removal,
unless the constant alone is a unit. With disjoint fresh cylinders the
selected variable solves one unit congruence; condition on the other
cylinders and use its atom bound. The two primes can choose different
variables. No joint independence between primes is required.

## Scope and tests

The construction uses q=3,c=1 through its displayed affine constants,
positive correction and two/three residue laws. It supplies rational
sources for testing selectors; it excludes no integer cycle. The literal
3x-1 cycles through 5 and 17 and 5x+1 cycles through 13 and 17 remain.
The even-period test K=306,E=485 has Mc=72,Md=8 and closing (1,4);
its retained word is proper and has heights 11 through 38. The exact
small mixed-cylinder test enumerates all 2048 words and five fixed forms,
retaining formal zeros and testing every internal-block context.

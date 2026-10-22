---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/short_image_selection
title: Short divided images and a direct quotient-plane selector
desc: |
  Principal whole spaces have automatic short supply. Primitive
  divided-image content gives a paid two-input escape criterion.
  A qualifying nonprincipal window defeats the entire short
  sum-zero family, but a direct two-parameter lift supplies a short
  integral selector at that same level. Uniform occurrence stays open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T09:20:34Z
---

# Short divided images and a direct quotient-plane selector

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

***

**Standing.** Author arguments and exact finite construction by Plasma AI.
The source-uniform selector remains open. All uses of SM and its
seed interface retain their candidate author standing; neither P5
nor L528 is proved here.

## Target and the supplied objects

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus
consumer's]] conventions

```text
M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r,
F=sum a_j X^j, a_j in {-1,1},
S0={q in Q[X]:deg q<=2r,M_rq=0,q(1)=0}.
```

At each consumed level require the actual difference-complexity jump,
rank_p M_r=r, rank_p[M_r;ones]=r+1, and E_r<r/10 for the
same source, prime p in{5,23}, and level. The target is a fixed
c<5 and unbounded such levels of every remaining fixed aperiodic
source, carrying an integral escape or a full rational span of
integer kernel vectors of height at most2^(cr).

SM(b) does not require saturation of its displayed rational span.
SM(a) needs a literal integral vector with nonzero sum modulo the
same prime. A modular solution with an unpaid lift supplies neither.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evaluation_division/_index|division-at-one
construction]] completes a supplied whole short S0 at height
4r^3H^2, or makes the whole S0 principal. Its sufficient input
budget can be relaxed: for r>=64,

```text
H<=2^(2r) implies 4r^3H^2<=2^((9/2)r).                  (1)
```

At r=64, 4r^3=2^20<=2^32. Its increment ratio is at most
(65/64)^3<sqrt(2), proving (1) thereafter. More generally an
input rate a<5/2 permits any fixed output rate2a<c<5 eventually.
This is a paid change in the allowable input, not a supply theorem.

## Principal supply needs no short-basis hypothesis

Suppose the actual whole space is

```text
S0=G Q[X]_(degree<=r-1), G primitive, degG<=r+1.
```

The actual-jump argument on the division page gives G(0) a unit
at the same prime. Then
[[theory/g2_divergence/L807_principal_sum_zero_supply/_index|L807
supplies a full short span automatically]]:

```text
there is nonzero q in S0 cap Z[X], H(q)<=4(2r+1)^2,
||G||_1<=2^(r+3)(2r+1)^(5/2),
H(G),...,H(X^(r-1)G)<=2^(2r), r>=16.                    (2)
```

The proof counts images of an integer cube under[M_r;ones], then
uses the primitive-factor inequality rederived in L806. It requires
the equality of the whole rational space, not a principal proper
subspace found among short vectors. L807 also proves that243X-128
cannot divide this G, by forcing an extra independent relation
if that factor were present.

This removes the height supplier in the genuine principal case.
With the polynomial-height q in (2), L806 gives, whenever its first
failure guard holds,

```text
|u|+(243/115)|v|>2^(12r-9)/(4(2r+1)^(5/2)), F_2=u/v.    (3)
```

Unbounded qualifying principal levels with that guard therefore
exclude a fixed rational value. The occurrence of those levels and
noncancellation remain unproved. G(128/243)!=0 does not say that
the evaluated tail GF-P is nonzero. L805's modular first-failure
consumer separately requires its two units and every W/T16 bound
at the new level.


The [[theory/g2_divergence/L809_principal_block_certificate/_proof|finite-block
argument]] gives the same bound whenever some block numerator
B_m=sum_(j<m)[GF]_(N+j)128^j243^(m-1-j) has valuation below
7m+1. Its length adds no height cost. L809 supplies one fully
qualifying principal window where the one-term test fails and a
two-term test succeeds. Neither principal occurrence nor a passing
block at unbounded levels of each fixed source is established.

## Two short inputs can suffice, with primitive content checked

Take any finite family q_i in S0 cap Z[X] of height at most H.
It need not span S0. Define

```text
q_i=(1-X)p_i, c_i=[p_i F]_(2r), e_i=p_i(1).
```

Partial sums of the coefficients give integral p_i of height at
most rH. The order equations give M_r p_i=c_i ones, and
|c_i|,|e_i|<=2r^2H.

If c_i=0 and e_i is a p-unit, p_i already escapes. For a pair
with d_ij=gcd(|c_i|,|c_j|)>0, the polynomial

```text
Q_ij=(c_j/d_ij)p_i-(c_i/d_ij)p_j                        (4)
```

is integral and lies in ker M_r, with

```text
Q_ij(1)=(c_j e_i-c_i e_j)/d_ij,
H(Q_ij)<=4r^3H^2/d_ij.                                 (5)
```

A same-prime unit in (5) pays SM(a), using (1) when
H<=2^(2r). There is no unpriced rational lifting step.

The exact criterion for the supplied family is particularly small.
If c is nonzero, put g=gcd_i c_i>0 and
h=gcd_(i<j)(c_i e_j-c_j e_i)>=0. Then

```text
{e dot x:x in Z^m,c dot x=0}=(h/g)Z.                    (6)
```

An empty minor list has gcd0. To prove (6), an integral unimodular
change sends c to(g,0,...,0). The gcd of the two-row minors becomes
g times the gcd of the remaining e coordinates; these remaining
coordinates generate exactly the displayed evaluation image.
This coordinate change proves the identity and is not used for
its height.

If p does not divide h/g, a pair in (4) already succeeds. Choose
i with v_p(c_i)=v_p(g). The rows c/g and e have rank two
modulo p, so some minor using column i is a unit after division
by g. For that j, v_p(d_ij)=v_p(g), and (5) is a p-unit.
Conversely every pair is an integral relation in (6). If c is
identically zero, the criterion is that some e_i be a p-unit.

Raw rank of c,e modulo p can give the wrong answer: for
c=(5,10), e=(1,3), g=5 and h=5, primitive cancellation has
evaluation -1 although the raw rows have rank one modulo5.
Rational rank two alone also does not suffice: c=(1,1),
e=(0,5) has h/g=5.

The entire finite box B_r(H)=S0 cap Z[X] cap[-H,H]^(2r+1)
can be used in (6). Success of a subfamily certifies success for
the box. Failure of a chosen pair does not certify box failure.

## A whole-family failure with a paid same-level repair

[[theory/g2_divergence/L808_short_sum_zero_image_separation/_index|L808]]
tests precisely that whole-box distinction. Change the last symbol
of the literal L803 base window at r=8191. The changed word still
has the actual23jump, both ranks8191/8192, and complete score
E_r<14630/250<r/10. Put

```text
G=(1-X^8144)(1+X^16+X^32+X^48).
```

The entire sum-zero integer lattice has the exact form

```text
S0 cap Z[X]=Z Q* + XG Z[X]_(degree<=r-2), Q*(0)=D,
D has41016bits and D>2^(5r).                            (7)
```

Its constant-coefficient image is exactly DZ. Consequently the
whole height2^(5r) sum-zero box spans only XG Q[X]_(<=r-2),
of dimension r-1. The actual full S0 has dimension r and is
nonprincipal. On every q=XG S in that box,

```text
(c(q),e(q))=(558S(1),32576S(1)).                        (8)
```

All c-cancelling combinations have zero evaluation. This refutes
an all-level supplier that requires either a successful short
divided image, a complete short S0, or a principal whole S0.
The failure concerns the entire family, with ample height slack.
It does not refute source-uniform unbounded-level supply.

There is nevertheless a direct selector at this same level. Let
H=(GF_old)_[0,r+1], delta=2, U=X^(3r)H^(-1) modulo G and
V=XU modulo G. Every integral kernel vector is uniquely

```text
Q(k,b)+XG S,
Q(k,b)=(-delta kU+bV)+(k-[-delta kU+bV]_0)G,
degS<=r-2, -delta kU+bV integral.                       (9)
```

The proof gives the complete congruence lattice of (k,b), including
its integral content. Its index has41028bits. The two retained
parameter pairs are proved to be a basis of that lattice; their
two lifts have20514-bit height and sums7 and21 modulo23.
Together with the height-one shifts in (9), they are an integral
basis of the whole kernel below2^(3r). No later level or changed
prime is needed for this repair.

The distinction is algebraic: restricting the quotient plane to
the line b=delta k enforces Q(1)=0 and can make its first lattice
point much larger than two independent points in the plane.
A short full kernel span need not give a comparably short span
of its sum-zero intersection. L808 proves this inside the actual
qualifying class, with both heights and the prime test paid.

There is a general quadratic conversion, but it explains the height
loss rather than removing it. If q_0,...,q_r are independent integer
kernel vectors of height K and q_0(1)!=0, then

```text
q_0(1)q_i-q_i(1)q_0, 1<=i<=r,
```

are independent and span S0, with height at most2(2r+1)K^2.
Independence follows by comparison in the original basis, and the
height bound uses |q_i(1)|<=(2r+1)K. In L808 one may take
K<2^20514, while every full S0 family needs a vector of height
at least D>=2^41015>2^(-13)K^2. Thus a nearly quadratic loss
already occurs in the qualifying class.

## Post-mortem and current proof sketch

The attempted local supplier was to pay two divided inputs from
the whole short sum-zero box, separating off genuinely principal
spaces first. Its integral normalization works, and principal
supply is automatic by (2). But the proposed exhaustive local
alternative fails at (7)--(8): a nonprincipal whole S0 can hide
its last direction beyond rate five while all short divided
images are proportional. More reduction of a chosen pair, a
larger tested subfamily, or primitive scalar normalization cannot
repair that window.

The direct quotient-plane construction (9) repairs the same window.
The reason to retain this alternative is stronger than a successful
sample: it characterizes the entire integer kernel and exposes
the arithmetic information lost by the sum-zero restriction.
The generic construction still owes a height bound for its
parameter lattice and reconstruction map. Its finite index and
short representatives do not imply such a bound at other windows.

The source-uniform proof therefore retains three sufficient paths.
Direct short escapes or full short kernel spans feed SM. A supplied
whole short nonprincipal S0 can still feed the division completion,
but is not a necessary supplier. Genuine principal whole spaces
need only their occurrence and a paid noncancellation consumer;
their height has been supplied. The extension beyond pair balance
remains with the separate weighted argument.

The next discrimination for (9) is a source-conditioned bound on
the two parameter minima and the reconstruction norm, or a rigorous
transition to a favorable later level when they fail. It must
apply to unbounded actual qualifying levels of one fixed source.
An estimate for degree alone, a bound on the product of minima,
or another finite bad level is insufficient. No such uniform
estimate or occurrence theorem is established here. The generic
short-space and first-failure gaps are retained, rather than
replaced by an assertion that the observed quotient indices are
always small.

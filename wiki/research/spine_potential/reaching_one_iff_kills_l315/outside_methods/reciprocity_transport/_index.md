---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocity_transport
desc: |
  Quadratic-symbol transport through exact odd-run resets. Primitive
  content and the positive carrier compose, but edge symbols do not
  telescope. Actual pd triples defeat a symbol-preserving pair lift;
  reanchoring has a fixed conductor. No whole-H1 exclusion follows.
tags: []
sources: []
created: 2026-10-20T21:06:16Z
updated: 2026-10-20T21:06:16Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocity_transport

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocity_transport/evidence/_index|evidence/]]: Exact primitive-symbol and finite-composition checks, named failures
of telescoping and pair invariance, and full-future pd certificates
for the natural controls. No finite diagnostic tests H1.

***

## Target and attempted implication

The consumer is step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K exclusion sketch]].
For the shortcut map `T(n)=(3n+1)/2` on odd positive integers and
`T(n)=n/2` on even ones, put `d(n)=v_2(n+1)`. A time `t` is pd when
`3d(T^(t+j)n)<=3d(T^t n)+2j` for every `j>=0`. The whole hypothesis is

```text
H1: for every V there is K such that
    t>=K and t is pd imply d(T^t n)>V.
```

The attempt was to transport a negative quadratic symbol through the
primitive odd cores at successive maximal runs, compose it along the
whole-H1 future-minimum chain, and exclude an endpoint forced by that
chain. Such an exclusion of positive natural H1 seeds would supply the
sketch's missing link. The transport operation below is exact. The
proposed invariant and endpoint interface fail their specified tests;
no positive H1-exclusion link is obtained.

The consumer retains both signs of `Delta=2^A-3^K`, the permanent
`{0,1}` keyhole collision, and the distinction between `NatKR`/`EZ`
and L568's `Read`. Consolidating EZ to a natural seed uses spread
condition (S); exporting a G1-K kill to L527 would separately use (T)
and the tier-0 L601/L687 tape bridge. None of these directions is
reversed. L714 and every keyhole conjunct remain open.

## The source interface

Rickards and Stange, *Reciprocity obstructions in semigroup orbits in
SL(2,Z)*, [arXiv:2401.01860v3](https://arxiv.org/pdf/2401.01860v3),
Definition 2.1 and Proposition 2.2, printed page 4, concern a
nonnegative unimodular semigroup `Psi` inside `Gamma_1(4)` preserving
the Kronecker symbol on nonnegative pairs with odd second coordinate.
Theorem 2.5, page 5, excludes square coordinates on its orbits from
specified primitive negative-symbol pairs. The transport proof in
Section 3, pages 8–11, uses determinant one, including
`d(ax+by)-b(cx+dy)=x`. The stated specialization and this proof were
inspected; the orbit-classification and density arguments are unused.
No theorem from the paper is a premise of an H1 exclusion here.

A direct affine import already fails. A nonempty shortcut block has
projective matrix

```text
M = [[3^O, C], [0, 2^N]],       N>0.
```

Its scalar- and conjugacy-invariant quantity is

```text
tr(M)^2/det(M) = (3^O+2^N)^2/(3^O*2^N),
v_2(tr(M)^2/det(M)) = -N.
```

An `SL(2,Z)` representative would instead have the integer square
of its trace. Therefore no fixed rational projective conjugacy,
scalar normalization, or nonempty finite blocking gives the source
action. The carrier does not enter this particular obstruction.
It leaves state-dependent or nonlinear lifts as separate proposals.
The primitive-pair proposal is tested below, with its carrier retained.

## Primitive reset transport

Write consecutive maximal odd-run starts as

```text
n_i=2^d m-1,       n_(i+1)=2^D m'-1,
d,D>=1,           m,m'>0 odd.
```

After the `d` odd steps the state is `3^d m-1`. If its exact binary
valuation is `e>=1`, the following `e` even steps give the next start.
Thus, with the literal positive carrier `k=2^e-1`,

```text
2^(D+e) m' = 3^d m+k.                                  (1)
```

The common content is exactly
`r=gcd(m,m')=gcd(m,k)`, since two is a unit modulo the odd `m`.
Put `a=m/r`, `b=m'/r`, and `c=k/r`. These are positive odd
integers with `gcd(a,b)=gcd(a,c)=1`. For the Jacobi symbol `J`,
including `J(z,1)=1`, reduction of (1) modulo `a` gives

```text
J(b,a) = J(2,a)^(D+e) J(c,a).                          (2)
```

This is an arithmetic operation on the actual normalized cores.
It has no unimodularity hypothesis. By reciprocity its carrier factor
can also be evaluated as

```text
J(c,a) = (-1)^(((a-1)/2)*((c-1)/2)) J(a,c).             (3)
```

The modulus in the last factor divides `2^e-1`. It can vary without
bound only when the even-gap length does. No argument here deduces
that condition from H1.

For the negative companion, use its own coordinate
`n_i=2^d m+1` and `T_-(n)=(3n-1)/2` on odd integers. Its reset is
`2^(D+e)m'=3^d m-k`, so (2) has the extra factor `J(-1,a)`.
Thus the reset operation can read the carrier sign. These are
different branch domains, not a sign change on the same realized word.

Content cannot be discarded or kept fixed throughout a chain.
For example, actual resets `35 -> 5 -> 1` have cores `9,3,1`.
Their consecutive gcds are `3,1`, while the first reset has
`(d,e,D,k)=(2,4,1,15)`. An unstripped symbol on the first pair
is zero; the primitive symbol is `J(1,3)=1`.

## Composition with a fixed initial core

For a finite sequence of realized resets, let
`b_i=d_(i+1)+e_i` and `k_i=2^(e_i)-1`. Define

```text
A_0=B_0=C_0=0,
A_(s+1)=A_s+d_s,
B_(s+1)=B_s+b_s,
C_(s+1)=3^(d_s) C_s+2^(B_s) k_s.
```

Successive substitution in (1) proves, for every `s>=1`,

```text
2^(B_s) m_s = 3^(A_s) m_0+C_s.                         (4)
```

Here `C_s` is odd and positive. Let
`g_s=gcd(m_0,m_s)=gcd(m_0,C_s)`. Reducing the primitive version
of (4) modulo `a_s=m_0/g_s` gives the exact endpoint operation

```text
J(m_s/g_s,a_s) = J(2,a_s)^(B_s) J(C_s/g_s,a_s).         (5)
```

Every common factor is removed at this endpoint; no compatibility
between different `g_s` is assumed. For fixed `m_0`, the right side
is determined by `C_s mod m_0` and `B_s mod 2`: the residue determines
`g_s`, and division by that gcd determines `C_s/g_s mod a_s`.
Thus reanchoring the entire prefix gives a symbol with denominator
dividing the one fixed integer `m_0`. Its update can be computed by
retaining `C_s mod m_0`, `2^(B_s) mod m_0`, and `B_s mod 2`.
This is an exact composition, but it supplies no negative invariant
or increasing modulus on its own. A further use of this finite
arithmetic state would need a new whole-H1 theorem.

The exponent `B_s` is a core-normalization exponent, not elapsed
shortcut time: at successive starts it equals elapsed time plus
`d_s-d_0`. Whole-future pd records need not be consecutive maximal
run starts. Every intervening reset must be composed; a terminal
partial odd run has the separate update `m -> 3^h m`,
`d -> d-h`. One may not replace that interval by a single carrier
`2^e-1`. No such replacement is used here.

In contrast, multiplying the moving symbols (2) does **not** give
(5). On the actual resets

```text
43 --1^2 0--> 49 --1^1 0--> 37,
odd cores: 11, 25, 19,
```

all pairwise gcds are one, but

```text
J(25,11)=1,       J(19,25)=1,       J(19,11)=-1.
```

Here the composite data are `(A_2,B_2,C_2)=(3,4,7)` and
`16*19=27*11+7`. Formula (5) gives the negative endpoint
symbol correctly. The product of edge symbols gives the wrong
answer even without any content change. Multiplicativity with a
fixed denominator does not telescope changing denominators.

## A state-dependent pair lift also fails

The natural state proposed for the source is the primitive pair
`v_i=(m_(i+1)/r_i,m_i/r_i)`. On the actual resets
`33 -> 25 -> 19`, the cores are `17,13,5`, all congruent to one
modulo four, and both gcds are one. Nevertheless

```text
J(13,17)=1,       J(5,13)=-1.
```

There is no matrix in `Psi` mapping the first primitive pair to
the second. Choosing a different Bezout completion at each step
cannot fix that failed necessary condition.

The failure also occurs at three deep actual pd starts, with all
cores one modulo eight. The following compact parameters specify
the witness without a seed search:

```text
(d_0,d_1,d_2)=(20,22,24),       (e_0,e_1)=(3,5),
(b_0,b_1)=(25,29),
C=7*3^22+31*2^25,              M=2^55,
u=[(2^54-C)*3^(-42)]_M,
m_0=u+4M,
m_1=(3^20*m_0+7)/2^25,
m_2=(3^22*m_1+31)/2^29.
```

The cores are exactly

```text
167788542763063785,
17435624407910473481,
1019143255175601503705.
```

Consecutive gcds are one and their moving symbols are `-1,+1`.
This again forbids the proposed `Psi` transition. The symbols
are checked both by the Euclidean Jacobi algorithm and independently
using the prime carriers 7 and 31 with reciprocity.

The natural states are `n_i=2^(d_i)m_i-1`. Each is pd, certified
by the whole-future bound in
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|L825's selected-return argument]]:

```text
2^(3d(T^j x)-2j) <= (x+1)^3*(27/32)^j.
```

For the three deep states, the first integers `H` with
`(x+1)^3*27^H<32^H` are `946,1052,1148`. Every earlier score is
checked, and the bound puts every later score strictly below zero.
This is a finite certificate of pd with a proved infinite-tail bound.
The immediate successors of all three states are also pd, with
depths `19,21,23`. Therefore these are not successive records of
the minimum depth over the whole future. No finite control here
is an H1 witness or a refutation of an H1-dependent invariant.

The retained additional control fixes `(d,D,e)=(20,30,11)` and
both core residues modulo 1680 while obtaining either sign in
(2). It rejects a correction using only those data. It does not
reject every arithmetic state or every possible conductor.

## Where the attempted exclusion stops

The source supplies a square obstruction once its action and a
negative invariant are available. The proposed action is unavailable:
direct blocks fail the projective test, and the primitive-pair lift
fails on actual pd triples. The alternative of multiplying reset
symbols loses the endpoint relation. Reanchoring repairs that
relation, but returns (5), whose conductor divides the initial core.
None of these repairs proves that the symbol is preserved on the
whole-H1 record chain.

There is a second, separate missing implication. H1 forces selected
depths to grow; it supplies no proved square value, fixed norm class,
or other endpoint contradictory to a negative symbol. An exclusion
of square cores would not itself exclude all integer cores.
At `e=1`, the carrier is one, so (2) reduces to a supplementary
symbol. In fact, for `D>=2`, integrality forces
`m=-3^(-d) mod 8`, whence

```text
J(m',m)=(-1)^(d*(D+1)).
```

There is no primitive content in that case. Increasing the two
depths does not increase this sign's information. This observation
does not assume that a natural H1 orbit with only such gaps exists.

The failed bet tested quadratic classes of exact reset carriers,
rather than the additive mass or binary labels of earlier attempts.
It retained ordinary odd-integer normalization throughout. Its
failure is therefore a new application failure at this stated
interface, not an invocation of the rational reset countermodel.
It does not establish a general obstruction to reciprocity methods.

A retry must construct a different state with an actual transport
law and an endpoint implication from the whole H1 tail, or prove a
new H1-specific restriction that defeats the controls above. A
larger residue menu, an arbitrary unimodular completion, or another
product of the same edge symbols supplies neither obligation.
The combined sketch still owes its positive-natural exclusion;
this bounded source transfer is not a replacement proof of it.

## Evidence and standing

The arguments and applications are author-recorded by Plasma AI.
The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocity_transport/evidence/_index|exact checker]]
reconstructs the named witnesses, checks content and composition on
its declared finite domains, and certifies the asserted pd flags
against the infinite score bound. It tests neither H1 nor the source
theorems. No independent tier or global novelty claim is made.

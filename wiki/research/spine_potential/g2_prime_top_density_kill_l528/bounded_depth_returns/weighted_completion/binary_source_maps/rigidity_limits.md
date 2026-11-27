---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_source_maps/rigidity_limits
title: What affine rigidity does and does not supply at an integer source
desc: "Whole-cylinder classification, thin accepted languages, complete-guard late failures, and incomparable formal repetition properties delimit the source-coverage input without excluding it."
tags: []
sources: []
created: 2026-10-27T23:45:00Z
updated: 2026-10-27T23:45:00Z
---

# What affine rigidity does and does not supply at an integer source

***

Put P=243,Q=128,D=115,rho=Q/P. Write
U(s)=(1-rho) sum s_i rho^i, with U_2 and U_inf denoting its
2-adic and real values. Let C be the full binary 2-adic digit set.
The original integer sources satisfy y=107 modulo115, y>=107.

[[theory/g2_divergence/L4572_binary_padic_affine_rigidity/_index|L4572]]
classifies every affine self-embedding of the entire C when Q>=4:
it prefixes a finite word, optionally after complementing all digits.
[[theory/g2_divergence/L4573_companion_domain_dichotomy/_index|L4573]]
classifies the interior and boundary of a bounded integral companion
domain for every Q=2^v<P. At an ordinary positive source, interior
membership gives an orbit shift. A smaller interior companion is
a predecessor and cannot descend from a least infinite source.
Every other accepted tape belongs to a closed null boundary with
an exponential prefix rate below one.

These are domain theorems. Countable null domains can contain
ordinary integer tapes; those tapes themselves form a countable
set. Membership in an arbitrary thin regular language supplies
neither the complete companion guard nor its real-shadow ratio,
positivity, original class or strict descent. Only a theorem about
the particular fully guarded domains would address the minimum.

## A point does not supply a cylinder or positive measure

The rational r=128/371 is U_2((01)^infinity). The map chi(z)=2z-r
fixes it but maps no full input cylinder into C: after restricting
to a length-n cylinder its slope valuation is1+7n, not a multiple
of7, contradicting L4572. The integer fixed point1 gives the same
control with chi(z)=2z-1. Neither is a putative original source
y>=107; they refute the point-to-cylinder inference without that
additional, still unproved, minimum-specific hypothesis.

For Q>=4, every expansion

```text
h=(1-rho) sum delta_i rho^i,       delta_i in {-1,0,1},
```

is unique when it exists. At the first difference of two expansions,
the coefficient difference has valuation at most1, while later terms
have at least v>=2 additional bits. Thus C intersect(C+h) is
described by one signed difference tape. Each nonzero digit fixes
both binary digits; each zero leaves a free common digit. Its
Bernoulli measure is zero when infinitely many differences are
nonzero, and it contains cylinders when only finitely many are.
A nonzero finite signed sum ending at position m has reduced
denominator P^(m+1): its numerator is a unit at every prime dividing
P. It is not an ordinary integer. Consequently every nonzero
ordinary integer translation has null overlap, even if the overlap
is nonempty. In particular C intersect(C+1)={1}.

This rules out a bare positive-measure-overlap repair, without
excluding an isolated integer source. The evidence checks all
signed patterns through length6 for (P,Q)=(5,4),(243,128),(3125,128)
and their exact free-bit multiplicities.

## A full guard can fail arbitrarily late

Use the three-letter rule of
[[theory/g2_divergence/L4570_guarded_binary_block_descent/_index|L4570]]:

```text
001 -> 010,       110 -> 101,
y'=(44329y+14720)/73769.
```

For any k>=0, impose the actual input prefix(001)^k01 of length
L=3k+2, the original class y=107 modulo115, and
2y=1 modulo73769. Their moduli Q^L,115,73769 are coprime, so CRT
gives an ordinary positive source with

```text
107<=y<73769*115*Q^L,
107<=y'<y,       y'=107 mod115.
```

Both histories use these fixed integers throughout. The output is
(010)^k0 and then has residue2 modulo128. Indeed the carry returns
to -14720 after each001, is -27945 after the next0, and at the
following input1 the companion relation forces residue2. Thus the
complete odd guard and arbitrarily long finite input legality do
not supply the next output letter. Literal tests use
k=0,1,2,4,8,16,32, and replay both native shortcut histories.

The sources grow with L; they are not one infinite source or
persistent source minima. A theorem restricted to persistent
minimum cells is neither refuted nor proved by these controls.
At a fixed y, complement-centered rules also require b|2y-1 and
hence b<=2y-1. Their formal contraction tending to zero cannot be
applied without this finite arithmetic restriction.

## Thin companion membership and early repeats are incomparable

The following statements concern formal tapes. They supply no
ordinary integer source.

Encode independent fair bits by001 and110. Every such tape lies
in the proper companion boundary for ratio44329/73769. Nevertheless,
almost every tape has, for each fixed C_0, no pair of equal length-m
windows starting below C_0 m for all sufficiently large m.
A repeat at displacement d imposes affine equations on the
independent block bits. Choose one position class modulo3 crossing
a block boundary under that displacement. At least floor(m/3)-1
equations join block indices i and i+h for a fixed h>=1. Their
edges are disjoint chains, so the equations are independent unless
inconsistent. The probability is at most2^(-floor(m/3)+1).
The union bound over at most(C_0 m+1)^2 starting pairs is summable,
which proves the assertion. The exact XOR-rank check covers10962
cases with m<=60,7363 inconsistent; all others satisfy the bound.

Conversely, let B_n concatenate all binary words of length n and
define nested words t_0 empty, w_n=t_(n-1)B_n, t_n=w_n w_n.
The limiting tape contains every finite word, while its prefix of
length2|w_n| repeats at displacement |w_n|. These are arbitrarily
long linear-distance repeats. Such a disjunctive tape belongs to
no finite-state companion boundary: from every nonfull subset state
there is a killing word of uniformly bounded length, so for large
ell fewer than2^ell words occur from all boundary states combined.
Some word would be absent everywhere. The finite construction is
checked through n=7, with final length7168 and repeated half3584.

Therefore the companion boundary condition and the charged early
repetition supplier remain distinct. Entropy below one does not
imply the required short repeat; early repeats do not imply a
finite-state null domain. An ordering restricted to integer tapes
would need a separate arithmetic theorem.

## The exact arithmetic input still missing

With N=y-1 and Q<P<2Q, the binary recurrence is exactly

```text
N_next=ceil(PN/Q),       N modQ in {0,Q-1},
Q N_next-PN=D(1-s),     N=106 mod115.
```

For a single allowed residue, the additive term is fixed and
iteration would force Q^n to divide one fixed nonzero integer.
Here it varies with the entire binary prefix. No periodicity or
early repetition follows from the two-residue condition alone.
At Q=2 the residues exhaust the alphabet. For P=3125,Q=128 the
condition P<2Q fails; at y=128 the two purported endpoints are
3124 and3101. Thus neither control may be silently excluded by
this reformulation.

At a hypothetical least infinite original source y, one needs
smaller original integers below this same y with arbitrarily long
legal futures. Finite pigeonhole would then give an infinite
smaller source. The guard-free temporal construction of
[[theory/g2_divergence/L4574_integral_temporal_binary_descent/_index|L4574]]
addresses initial integrality, while its actual future is the open
coverage condition. Neither the whole-domain theorem, thinness,
nor a succession of growing CRT lifts supplies it.

---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_companions
title: Guarded integer companions and the source-coverage gap
desc: "Proper-block recodings give conditional source descents with arbitrarily strong ternary contraction; complete guards and actual input languages remain unforced at the minimum-dependent carry step."
tags: []
sources: []
created: 2026-10-27T20:58:30Z
updated: 2026-10-27T23:44:31Z
---

# Guarded integer companions and the source-coverage gap

***

The binary source problem uses P=243, Q=128, D=115,
F(Qa+s)=Pa+s, s in{0,1}, and positive y=107 modulo 115.
The target of this route is to exclude an infinite such integer
orbit. The whole target remains
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's arbitrary bounded-depth pd horn]];
a binary exclusion still needs the unproved extraction described in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/source_arithmetic|the labelled arbitrary-return source analysis]].

The attempted replacement for a direct short-interval carry inequality
is a smaller original integer source with at least the same legal
future. The new proved input is
[[theory/g2_divergence/L4570_guarded_binary_block_descent/_index|a conditional block descent with a complete ordinary-integer guard]].
It has arbitrarily strong formal contraction. What is missing is a
theorem forcing both an applicable input language and its full guard
on a least infinite source, or on a hypothetical short cell with both
endpoints extendible. The result does not close that coverage step.
All proofs and computations on this page retain author standing.

## Exact finite carry interface

An infinite original integer orbit has y_j=xi(P/Q)^j+e_j with
xi>0 and 0<=e_j<=1. Suppose a smaller companion has coefficient
xi'=(a/b)xi, where0<a<b are coprime integers. Its full carry obeys

```text
c_j=a y_j-b y'_j,       -b<=c_j<=a,
Q c_(j+1)=P c_j-D(a s_j-b t_j),
c_j=(a-b)107 modD.
```

These are necessary conditions. The exact original-source guard is
stronger than the conductor condition on c. Writing y=107+Dk gives

```text
k = a^(-1) [c-(a-b)107]/D mod b,
y'=(a y-c)/b in 107+D Z.
```

This formula retains the full modulus bD, including when b and D
share factors. A graph path without this guard and the actual input
tape is not an ordinary integer companion. No assertion that arbitrary
smaller orbits have rationally related coefficients is used.

At a fixed state, subtracting the congruences of two outgoing edges
shows that branching requires b=0 modQ or a=0,b,-b modQ. Otherwise
every state has at most one outgoing edge, so an infinite path in the
finite graph is eventually periodic. An eventually periodic binary
tape has the same rational seed value in the real and 2-adic
completions, lying in [0,1]; it cannot be an ordinary source greater
than one.

The exact scan of all reduced0<a<b<=2047 therefore needs only 25882
candidate ratios. Of these509 have recurrent components but no
branching recurrent component. The only ratio with a branching
recurrent component is128/243, with states c=-115,0 and edges
c_next=-115s, t=-c/115. This is precisely the ordinary predecessor:
the complete source guards are y=1 or 0 mod 243, respectively.
Even an eventual predecessor relation pulls back to the original
source by injectivity of F. It cannot descend from a least infinite
source, which has no legal predecessor. This is a computed bounded
denominator limitation, not an all-denominator theorem. The ratio
Q^2/P^2 gives the expected four two-predecessor carries outside the
bound. In the control class 58, ratio115/371 already has a branching
component, so the original conductor class matters.

## Repair by infinitely many block edits

[[theory/g2_divergence/L4571_binary_finite_edit_limits/_index|Finite aligned edits and nonconstant full-alphabet uniform morphisms fail for exact denominator reasons]].
They do not forbid a recoding on a proper block language. The rule

```text
001 -> 010,    110 -> 101,
y'=(44329y+14720)/73769
```

is such a recoding. Its complete five-state carry component has cycles

```text
-14720 -> -27945 -> 13225 -> -14720,
-14720 -> -1495 -> -42665 -> -14720.
```

It strictly contracts every ordinary source y>1 for which the output
is integral. The exact guard is73769|2y-1, after which the output
remains107 modulo 115. A positive finite pair is

```text
input  001110001110110001,
output 010101010101101010,
y =599863351468038342359333417059356846663811072,
y'=360467710111654918440630766918681690896719232.
```

Both126-step native shortcut histories are replayed. For the same
input prefix, the positive original source
1685176965786119875440967375731621773312 has
(2y-1) mod 73769=67919. Its proposed output is not an integer.
More generally finite legality fixes only the parity modulus Q^L and
conductor D. These are coprime to the reduced b of the complement
construction, so CRT permits every residue modulo b while keeping
the same finite prefix and positive original class. No guard is
forced by finite block geometry alone.

L4570 supplies complement-block rules with contraction tending to zero.
Exact first tests at thresholds2^-8,2^-16,2^-32,2^-64,2^-128 give
block lengths8,16,31,69,136 and denominator bit lengths57,120,239,540,
1071. The eight-letter rule00011111->01111010 and its complement
has contraction less than 1/(2P). If a short cell r<P mu_n had the
compatible2n-letter source word and this rule's full guard, its
companion would have2n legal letters from a source below a_(2n).
That conditional minimum consumer is proved. Its hypotheses are open
at a hypothetical joint extension.

For a fixed rule, the gcd of 2y-1 with b is invariant at block
boundaries. Waiting along that code cannot repair a failed guard.
For one fixed positive source, b|2y-1 also requires b<=2y-1.
Thus neither arbitrarily strong formal contractions nor arbitrarily
late block boundaries supply a usable descent automatically.

## Complete primitive pullback

The original coordinate is z=x+1 and the full pullback is
z'=(az-308(h/D))/b, where b-a=2h. For a known output residue
r'=z' mod 2^N, the retained pair is

```text
(A,B)=(a,-308(h/D)-b r'),
A z+B=b(z'-r').
```

The evidence keeps its entire gcd and checks nonzero evaluation and
precision on the same indices. In the three-letter positive example
N=126, the full gcd is1, the actual valuation is128 and
2^138<|A|+|B|<2^139. In the eight-letter example N=168, the full
gcd is1, the actual valuation is168 and
2^223<|A|+|B|<2^224. Both guaranteed surpluses are negative.
This is a source-descent construction, not an achieved height saving.
The denominator cannot be dropped by treating the output as a new
unpriced seed.

The weak three-letter identity also has a quinary positive pair with
P=3125,Q=128,D=2997,class 881 and
(a,b,h)=(9382009,10149241,383616). Its guard remains necessary.
The strong-family existence proof is specifically ternary: the
quinary ratio Q/P<1/2 gives the lower contraction bound 2869/3125
proved in L4570. The signed-cycle and full-source zero controls are
retained separately; none is interpreted as a nonzero surplus.

## Repairs beyond one center or one grammar

For pairs of distinct length-k input and output blocks, retain all
positive contracting affine maps with integral common carry and
original conductor. With R(U)<R(V), R(A)<R(B), the exact conditions
are

```text
a/b=(R(B)-R(A))/(R(V)-R(U)),
cH=a R(U)-b R(A),    c=(a-b)107 modD.
```

Every full carry cycle is checked. The exhaustive finite counts are
counts of distinct triples(a,b,c), not counts of block witnesses:

| k | All maps | Ordinary predecessor | Center1/2 | Other centers |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 0 | 0 |
| 2 | 2 | 2 | 0 | 0 |
| 3 | 11 | 6 | 1 | 4 |
| 4 | 55 | 14 | 3 | 38 |
| 5 | 411 | 30 | 31 | 350 |
| 6 | 2440 | 62 | 70 | 2308 |

For example000/101->000/011 gives y'=(47488/75433)y, guarded by
75433|y. The checker constructs a positive12-macro pair and replays
both 84-step native histories. Hence the conductor does not force
every nontrivial map to be centered at 1/2.

For each odd-denominator nonpredecessor map, extend its input domain
to every length-k word mapped to a binary output word by that same
affine relation. There are5,39,375,2316 eligible maps at k=3,4,5,6,
with largest domains2,3,4,7. None passes either the complete word
condition or the full source guard on any of the 682 retained short
cells at depth24. This consumes the listed positive sources and
replays their48-letter histories; it does not claim a new minimum
census or independent completeness verification of that panel.

A broader test discards the chosen block grammar and common carry.
For each of 908 distinct nonpredecessor ratios from this atlas and the
strong-family tests, it tries every original-class integer y' with
-b<=ay-by'<=a and 1<y'<y. The candidate interval has length less
than 2, so there is at most one candidate in a class of spacing115.
Following both the actual output digits and the full carry gives:

| Sources | Initial full guards | Full survivors | Longest surviving prefix |
| --- | ---: | ---: | ---: |
| 682 depth-24 short cells | 8406 | 0 | 1 |
| 24 retained source minima | 322 | 0 | 1 |
| Two constructed positive pairs | 21 | 2 | 24 |

For the short cells,8333 failures are output-digit failures and 73 are
carry-bound failures. For the minima the split is321 and 1. The two
constructed pairs pass their full18- and 24-letter tests, so the
procedure has positive controls as well as exclusions.

All states reachable from the common carry close in the six tested
rules of lengths3,8,16,31,69,136. Their return components have
5,15,31,61,137,271 vertices and exactly the two constructed block
cycles, with no additional return edge. The last graph has eight
other reachable vertices, all removed by dead-end pruning; no tested
graph has a live vertex outside its return component. Allowing
arbitrary returns within these particular components therefore adds
no input tapes. Other components and source-adapted ratios are not
classified.

## The remaining link

These tests decide against the tested bounded-denominator and fixed-code
repairs as a general cover of the retained short interval. They do
not refute a theorem restricted to hypothetical joint extensions,
since the panel has none, or a source-adapted unbounded family.
The open mathematical input is a joint coverage theorem: continued
legality and the full original carry must force an actual smaller
integral companion with enough known future. Formal contraction,
an allowed graph component and a small real error do not provide it.

A next construction must address source-dependent guards and the
actual input language together, or supply a different original-integer
consequence for the minimum inequality. A first diagnostic for any
proposed adaptive family is its full-carry transport on these exact
sources, with the constructed positive pairs retained as controls.
No uniform growth, whole-H2 extraction, or strictly weaker keystone
standing is claimed.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_source_maps/_index|Source-dependent temporal filters pay the initial integer guard automatically and have aperiodic formal domains]].
Their complete output-language coverage remains open. The same analysis
retains the whole-domain rigidity theorem, the all-subset companion
dichotomy, the exact ordinary-prefix image price and the failed native
recoding repairs. Neither nullness of companion boundaries nor a
smaller native encoding of an unchanged canonical source closes the
minimum-dependent link.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The shared evidence entry point reconstructs every stated finite test from retained inputs]].

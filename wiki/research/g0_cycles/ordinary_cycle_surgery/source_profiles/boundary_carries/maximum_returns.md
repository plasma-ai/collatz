---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/maximum_returns
desc: "Complete maximum-return graph tests distinguish local nonemptiness, successful kernels, and failed source-coordinate seeds."
tags: []
sources: []
created: 2026-10-28T19:10:21Z
updated: 2026-10-28T19:10:21Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/maximum_returns

Target: L526 through a globally least maximum. This is separate from the
fixed-count primitive-rank consumer in [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/exact_boundaries|the fixed-count boundary equations]]. All results
here are author-recorded. Ordinary source-forced graph nonemptiness is open.

## Why pointwise contraction does not pay the fixed-count consumer

If two positive cycles for 3x+c, c>0, have the same presented K and total
A, their product identities are both 2^A=product_i(3+c/x_i). A target
with y_i<=x_i at all aligned phases and strict inequality somewhere makes
that product strictly larger. Thus no such pointwise contraction exists.

On the boundary coordinates, u_j<=v_j gives, at every forced-run phase,

    y_(j,i)=3^i*2^(ell_j+1-i)u_j-c
           <=x_(j,i)-2c.

It therefore cannot close with the old total A. This kills the proposed
source box for the fixed-count rank route, independently of integrality.
Allowing a larger total repairs the product contradiction but changes the
consumer. It must be justified by a genuine smaller maximum, not by the
old block rank.

Nonnegative synchronous phase mixing is also unavailable on a primitive
binary word: every next dyadic multiplier is a convex average of two and
four, so an exact power of two forces all supported phases to have the
same letter at every position. Only a source rotation survives. The
[[research/g0_cycles/synchronous_mixing/_index|synchronous-mixing argument]]
gives this existing rigidity result. Signed or translated constructions
are outside that obstruction.

## The exact graph consumer

L2949 proves the complete graph construction and its converse for odd
positive forcing c, odd bound M and a repeated forced-run pattern ell.
The vertices satisfy

    floor(c/2^ell_j)+1 <= u_j <= floor((M+c-2)/(2*3^ell_j)).

The unique candidate successor is obtained by taking k=v_2(n) for
n=3^(ell_j+1)u_j-c and setting

    u_next=(n/2^k+c)/2^(ell_next+1).

It is an edge exactly when this is an integer in the next interval.
Every graph cycle yields actual odd integer rows of a 3x+c cycle with
all states above c and maximum below M. Conversely the graph represents
every target in this repeated pattern, with arbitrary clock and lap count.
The target pays its own determinant; the source determinant need not persist.

For an ordinary nontrivial binary source and either no retained old two or
one retained old two, every local interval is nonempty. This is part of
[[theory/g0_cycles/L2949_boundary_maximum_cycle_consumer/_proof|L2949's full proof]];
it does not force the graph to have a cyclic kernel. A source-forced nonzero
nonnegative circulation would supply that missing kernel.

## Complete tests and the source-conditioning failure

The natural allocation and its one-transfer neighbours give no strict
maximum target on any of E9,E29,E17,E10. Complete larger same-count faces
give the following best maxima. Counts are face memberships; repetitions
of a word across different free-edge choices are counted again.

| source | tested | admitted | source maximum | smallest target maximum |
| --- | ---: | ---: | ---: | ---: |
| E9 | 532 | 27 | 21209 | 23897 |
| E17 | 202488 | 2767 | 26328923 | 18823727 |
| E10 | 1344 | 90 | 41459 | 31847 |
| G241 | 5551 | 14 | 2594533 | 6963529 |

For E17 retain source site5. Its exact target is

    (2,2,2,1,1,3,1,1,2,1,2,1,2,1,3,1,1).

Its free-boundary u, in order, is

    (892419,6041707,4549159,857437,730167,2473253,2791349,3149207).

For E10 retain site7 and use

    (2,2,2,2,1,1,1,3,1,1),
    u=(1563,10675,8131,6223,599).

Both pass (G1)-(G2). They are changed-forcing cycles, at c=71515 and499,
not ordinary suppliers. A target may exceed the source at individual
aligned phases while decreasing the global maximum.

Complete graph tests, without a clock or lap cutoff, give:

- E9: the no-retained graph and every one-retained graph are acyclic.
  All their intervals are nonempty. Enlarging the clock or allowing an
  arbitrary number of laps does not repair this native source in this family.
- E17: the no-retained graph has40,851,250 vertices and no cycle. At
  retained site5 there are43,696,787 vertices and five decorated boundary
  cycles, each of block period8; the least maximum is18823727.
- E10: the no-retained graph has61,458 vertices and no cycle. At site7
  there are64,357 vertices and two decorated boundary cycles, each of
  block period5; the least maximum is31847.
- G241: every one-retained pattern and the no-retained pattern has an
  empty phase interval, already preventing a cycle. A reported skipped
  edge scan here is not a claim that all other phase edges are absent.

The positive E17/E10 tests preserve a live larger family. E9 refutes a
forcing-uniform nonemptiness law, even with all individual intervals
nonempty. It is not an ordinary counterexample.

The explicit source-based seed rules were u=v, floor(v/2), ceil(v/2),
and the least positive u congruent to -v modulo
2^(2ell_next+1+delta_j). Every phase and every retained-site choice was
tested on the four fixed controls and G241. All1728 walks exit the graph;
the longest takes eight inspected states. They do not reach even the
successful E17/E10 kernels. This is a complete first test of those seed
rules, not a refutation of arbitrary source-dependent initialization.

## Remaining link and post-mortem

[GAP G] From the actual unit-forcing source boundary equations, force a
nonempty kernel in at least one strict-maximum graph, or construct a
different admitted target. A globally least ordinary maximum source
would then be contradicted. The binary restriction still leaves nonbinary
sources, and its strict relation to the whole target is not classified.

The pointwise box is impossible at fixed counts. The global box escapes
that obstruction and repairs two native controls, but local nonemptiness,
source halving and source residue reflection do not force its kernel.
Any circulation argument must use normalized source integrality c=1
beyond the properties shared by E9. A generic positive shadow is not such
a circulation: the K3,A5 integral-shadow counterexample already separates
positive module data from literal cycle decomposition.

The direct larger-pole repair is settled by [[theory/g0_cycles/L2948_dominating_pole_literal_classification/_index|the direct pole classification]];
it restores nonbinary positivity but cannot supply a literal output.
The unclassified possibilities are coupled coordinate corrections and a
source-derived kernel or circulation law. No such law is asserted here.

Open questions and minimal hard instances: the ordinary unit-forcing
kernel supplier, the complete E9 acyclic graphs, the missed successful
E17/E10 kernels, and nonbinary coverage. No implication involving a
recognized external open problem other than cycle exclusion is known.

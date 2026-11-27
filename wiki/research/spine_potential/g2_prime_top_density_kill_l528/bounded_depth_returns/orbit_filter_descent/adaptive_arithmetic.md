---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_arithmetic
title: "Arithmetic state and a single prefix payment"
desc: "A precise finite adaptive recoding consumer, an arbitrary-clock residue obstruction, and tested limitations of two arithmetic libraries."
tags: []
sources: []
created: 2026-10-26T17:26:00Z
updated: 2026-10-26T20:22:08Z
---

# Arithmetic state and a single prefix payment

***

The open link is still a smaller literal divergent H2 source at the
original least source. A contraction at a later large state does not pay
that source. The
[[theory/g2_divergence/L4509_arithmetic_later_target_pullback/_index|odd-congruence pullbacks]]
give particular original-source repairs, without a supplier for all
actual sources. The construction below separates the initial payment
from the later rule that preserves one output orbit.

## Exact arithmetic-clock obstruction

On a depth-{2,5} input, normalized anchors v=(x+5)/36 satisfy
2^(d+1)*v'=3^d*v+c_d, where c_2=0,c_5=-19. Both transitions
multiply v mod19 by13. The covered zero residue admits
y=(473/19)*v-5 and the output words110,011111. Its original-source
factor is473/608. Every nonzero residue stays nonzero.

[[theory/g2_divergence/L4510_residue_clock_source_obstruction/_index|L4510 classifies the full nonzero residue graph with arbitrary edge clocks]]:
state is the preceding depth and v mod19, slopes and offsets lie in
(1/19)Z, every slope is at most32, and every state pays its original
odd prefix. The sole map has slope32, offset-5 and returns the original
source. Its proof derives its entire offset and clock domains; it is
stronger than a bounded common-slope solver failure.

This does not require an adaptive construction to pay the prefix again
at every later state. That extra condition can be removed as follows.

## A finite collection of changing affine rules

Fix an odd q coprime to3 and a finite collection of integer pairs (p,B),
p>0. At the actual normalized endpoint v, a pair represents

\[
 y=(p v+B)/q,
 \qquad p v+B=0\pmod q.                              \tag{1}
\]

For a next input depth d, an edge to (p',B') has a binary output word
of length L, weight A and carry C. Require the exact identities

\[
 \frac{p'}p\frac{3^d}{2^{d+1}}=\frac{3^A}{2^L},\qquad
 2^L\left(\frac{p'c_d}{2^{d+1}}+B'\right)-3^A B=qC.  \tag{2}
\]

The target congruence in (1) then follows from the source congruence
and the input residue transition. Because both endpoints are ordinary
integers, (2) locks the entire literal output word. Choosing a different
edge changes the clock at which that same output orbit is sampled; it
does not replace the output seed by a fresh finite lift.

Only the initial pair must pay the original source. If the first depth
is r, put h=r-2, a=p/q, b=B/q. Impose

\[
 p+8B+8q=0\pmod {3^h},\qquad 0<a<32.                 \tag{3}
\]

The resulting integer source is

\[
 z=\frac a{32}n+\beta_r,\qquad
 \beta_r=\frac a{32}-1+(2/3)^h(a/8+b+1).              \tag{4}
\]

It reaches y_1 through h odd steps. The finite tests require
(a/32-1)*(2^r-1)+beta_r<0. Since n>=2^r-1, this proves z<n
on the entire specified source domain. Later pairs need neither (3)
nor a<32.

### Why a finite compatible path suffices

Suppose the one input has its entire future in the specified bounded
depth language and there is an infinite compatible path beginning at a
paid pair. The finite collection has a positive minimum slope and a
bounded offset, so y_j tends to infinity along input anchors. Exact
edges put these values on one literal output orbit. Nonpositive integers
are forward invariant under the positive shortcut map; hence its earlier
values, including z, must be positive.

The multiplier equation supplies a useful zero-count identity. Write
u(p)=v_2(p)+v_3(p). Then each edge has

\[
 L=d+1+v_2(p)-v_2(p'),\quad
 A=d+v_3(p')-v_3(p),\quad
 L-A=1+u(p)-u(p').                                  \tag{5}
\]

Across k input returns, the number of output zeros is k+u(p_start)-
u(p_end). A run of zero-free whole output words therefore has at most
max u-min u edges. All edge lengths are bounded, so all output odd runs
are bounded. Output time tends to infinity by the same identity, and
bounded edge lengths transfer divergence from the anchors to every
output time. Thus the output is divergent H2 and 0<z<n.

This proof uses bounded input depths. It does not infer H2 transfer for
arbitrary H2 profiles merely from bounded odd-count discrepancy.

There are two distinct input-only coverage tests. A greatest safe set
requires that for every allowed next input depth there is a successor
still in that set. It gives a causal choice of rules. A more permissive test
allows the initial choice and all later choices to depend on the entire
future: propagate the set of all reachable rules under each input word.
If this set is nonempty for every finite prefix, the finite branching
tree has an infinite compatible path. Universality of this finite
automaton is therefore also a sufficient supplier. It is not inferred
from the causal safe-set calculation.

## Exact first tests and their limits

The tested collection consists of all integral states

```text
q = 17 or 19; 1 <= p <= 64q; -20q <= B <= -q.
```

A state is retained only when its congruence (1) has a solution.
Integer affine rules, where q divides both p and B, are included.
All legal output words are tested: (5) determines their counts from
each pair of slopes, with no additional word-length cutoff.
The bounds on the collection itself are chosen first-test bounds;
they are not a theorem restricting all adaptive operations.

For q=17 the causal safe set contains only six states from the integer
unit-slope component, none paid. For q=19 there are seventeen safe
states; the paid states cover only v=0 mod19. They include the known
473/19 map and a weaker554/19 map with depth-five output101111.
No additional source residue is supplied.

Allowing all future-dependent choices does not repair these finite
collections. Exact subset propagation finds a killing word of at most
six depths for each of the34 first-depth/residue classes modulo17 and
each of the36 nonzero classes modulo19. The two zero classes modulo19
are universal. For example, after first depth5 with v_1=0 mod17,
the future-depth word5,2,5,5 eliminates every paid starting rule in
this collection. Its successive numbers of surviving rules are
399,100,64,12,0. CRT supplies an ordinary positive integer with that
finite parity prefix and residue; the evidence constructs and replays
one. This is a counterexample to the finite collection's coverage, not
an infinite divergent input or a refutation of an unrestricted supplier.

The short killing words suggest restricting the profile. The first
such repair forbids consecutive depth-five returns. The product with
that two-state input automaton has twelve safe states for q=17 and
thirty-four for q=19. Its paid residue coverage is still empty and
{0}, respectively. Thus this particular restriction does not repair the
tested collections. A source-specific language is not excluded in general.

The shared evidence recomputes the graphs, exact carries, safe sets,
subset witnesses and the ordinary finite fixtures. It reads no cached
success output. The results remain author-recorded, tier0.

## Remaining link

The finite-state construction has an exact consumer, but no collection
is supplied that covers the actual least H2 source. General H2 input
profiles and arbitrary entry prefixes remain uncovered cases.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/shadow_transport|fixed-source continuation]]
repairs the displayed word 5,2,5,5 by allowing coefficients with
denominator nine, while preserving the original source and literal
output. It also gives an unbounded-state consumer:
[[theory/g2_divergence/L4512_negative_pole_strip_transport/_index|a negative pole strip controls divergence and output H2]],
without a positive minimum slope or bounded offsets. With resets it
requires normalized multiplier growth and a positive pole-defect budget.
Neither budget is supplied for the actual least H2 source.

There is a sharper obstruction to simply extending the old initial
palette. [[theory/g2_divergence/L4513_fixed_source_shadow_barrier/_index|A finite common cylinder makes all 399 transported shadows cross above -1]].
Exact continuation from those initial rules then requires positive pole
gaps and leading-order positive offsets. Merely enlarging the later
coefficient collection with subleading offsets cannot repair it. A
one-point coefficient reset escapes this hypothesis on a fixed ordinary
fixture; its infinite growth budget remains open.

The original later-target arithmetic route remains open as well. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/prefix_coverage|cumulative prefix analysis]]
proves nesting of its accepted dyadic pullbacks, but does not eliminate
the joint parity/congruence residual by ordinary-integer height. Neither
this finite library nor the residue-clock theorem turns that residual
into an impossibility result.

The ternary carry identities are essential controls. Under 3x-1 the
negative offset cycles become the positive signed cycles; the equality
map of L4510 remains equality. The quinary system has different input
multipliers and deposits, so these are not convergence arguments for
5x+1. The source congruence and literal endpoint conditions in (1)-(4)
are where one ordinary positive integer, rather than unrelated words
or finite lifts, enters the construction.

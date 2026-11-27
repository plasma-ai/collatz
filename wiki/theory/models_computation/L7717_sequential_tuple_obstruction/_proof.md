---
name: theory/models_computation/L7717_sequential_tuple_obstruction/_proof
title: "Proof: Finite ternary sequential tuples cannot pay all unit edges"
desc: "Full author argument and its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Proof: Finite ternary sequential tuples cannot pay all unit edges

***

The proof uses [[theory/models_computation/L7716_joint_radix_windows/_index|L7716]] through its
[[theory/models_computation/L7716_joint_radix_windows/derivation/concentration|deterministic head estimate]],
[[theory/models_computation/L7716_joint_radix_windows/derivation/periodic_tails|periodic-tail rates]], and
[[theory/models_computation/L7716_joint_radix_windows/derivation/literal_blocks|same-integer block construction]].

Write F_a for each coordinate and put U={n>=1:3 does not divide n}.
Suppose, for contradiction, that the tuple strictly decreases on every
unit source n>1. A readout includes rational initial, transition and final
weights. Its terminal override at one is irrelevant to the large witnesses.
Finite sums of readouts in one direction can be combined by a product
machine. Define theta=log_3 2 and alpha_a=mu_a+beta_a log_2 3.

### Step 1

For each reading direction take the product of its finitely many DFA
state machines. Choose any
closed strongly connected component reachable after an allowed first
digit 1 or 2,
and fix a canonical prefix entering it. Such a component exists in a
finite complete graph. Use the linked literal-block construction to put every measured endpoint
in the same high prefix interval and/or low prefix cylinder. Other closed components may have different
rates; they never enter this argument and need not be homogenized.

### Step 2

In a closed component the uniform-input transition mean mu_a is rational,
since it is computed from a finite rational stationary distribution.
Averaging the full coordinate over long ordinary positive integers in
that prefix interval, with the unit restriction, gives
alpha_a=mu_a+beta_a log_2 3>=0. Indeed a negative leading mean would
contradict the assumed lower bound. The fixed-centre valuations have
bounded expectation there by the elementary geometric congruence count;
bounded terminal coefficients do not change that fact. For a low read
prefix the averaging is over its fixed residue modulo a power of three;
the same coprime congruence count bounds the binary valuation means. A
nonzero leading or final canonical digit changes only a bounded boundary.

### Step 3

If alpha_a=0, irrationality of log_2 3 and rationality of mu_a,beta_a
give mu_a=beta_a=0. Every cycle in the closed component then has
nonnegative total transition weight. For otherwise fix an accessible
prefix, pump the negative cycle, and use a fixed unit-ending suffix.
Choose one resulting positive integer and a binary precision at which
all its finitely many centre valuations are determined. The map of a
ternary cycle on residues modulo that power of two is an affine
permutation. Pumping in a multiple of its finite permutation order
preserves those residues and the terminal state. The full coordinate
would tend to minus infinity with fixed budget corrections, a
contradiction. This is an ordinary-integer pumping argument; it does
not assert that its increasing-length words are one forward orbit.
For least-significant-first reading the same assertion follows directly
from x_k=A+B(M^k-1)/(M-1)+D M^k, where M=3^(cycle length):
x_(k+1)=M x_k+(1-M)A+B is again an affine permutation modulo
a power of two. Fix the nonzero most significant final digit in the
unpumped suffix to keep every word canonical. An auxiliary finite state
need not stay fixed: with every valuation depth fixed, its possible
corrections remain bounded, which is sufficient for the contradiction.

### Step 4

A finite strongly connected weighted graph with no negative cycle has
potentials making each reduced transition weight nonnegative. The
uniform stationary flow gives positive mass to every transition.
Its zero mean therefore makes every reduced transition weight zero.
All path weights within this component are differences of potentials,
hence bounded. After the chosen common prefix, W_a and all endpoint
budget corrections are consequently bounded for every alpha_a=0.

### Step 5

For alpha_a>0, use the deterministic head estimate. The older prescribed tails
can have signed weights, but their absolute cost is at most C times
their length. This only changes C'_a in the increment estimate below. The periodic-tail
coefficient still tends to (1-theta)alpha_a>0. The same escalating
blocks make all these coordinates increase simultaneously. The finite
zero-alpha tuple is exhausted below.

## Simultaneous increases and finite exhaustion

Let B be the number of possible vectors of the zero-alpha coordinates
at measured endpoints, and put B=1 when there are none. The common
prefixes, finite endpoint valuation depths, bounded potentials and finite
auxiliary states make B finite independently of the long block lengths.
Take M=B macroblocks. Choose j_i=R^(i-1)s0 for a fixed integer R>1.
All h_i are chosen from a fixed finite set, sufficiently large that the
periodic-tail rate rho_(a,h) in either reading direction obeys

```text
rho_(a,h)-theta mu_a+beta_a(log_2 3-1)>delta_a>0
```

for every positive-alpha coordinate. The left side tends to
(1-theta)alpha_a>0. Let J_(i-1) count all preceding odd steps, and let
r be the fixed low-prefix length. The new j_i periodic trits, the head
width change, signed bounds on the old tail and the binary length change
give, simultaneously for finitely many coordinates and endpoints,

```text
F_a(n_i)-F_a(n_(i-1))
  >= delta_a j_i-C_a(J_(i-1)+r)-O(1)+o_P(s0).
```

The head mean is mu_a H with H=L-theta K_i+O(1), not mu_a L;
retaining this O(s0) width change gives the term -theta mu_a above.
The older tails have absolute cost at most a constant times their length.
Choose R large enough to dominate these costs on all M blocks. The entire
parity precision is K=O(s0), whereas L=ceil(s0^(5/4)). The joint-window
head estimate applies inside the initial parity progression. A union bound
selects one positive integer on which every positive-alpha coordinate
increases on every block. It never conditions on a previously zero drop.

Strict lexicographic payment on every native edge implies strict payment
on each macroblock. Its first changing coordinate therefore has zero
alpha: a positive-alpha first change would point the wrong way. Consequently
the subtuple of zero-alpha coordinates strictly decreases at all B blocks.
It has only B possible values and B+1 successive endpoints, a contradiction.

This excludes the stated sequential tuple class. In particular it excludes
state-dependent finite binary valuation corrections on any fixed finite
ternary word machine, not merely a prescribed list of readout coefficients.
It asserts nothing about arbitrary two-tape relations or sparse min-plus
systems with essential unbounded relative path costs.


## Verification record

Author-recorded argument, tier 0. The full argument on this page has been
checked by its author, with exact finite controls in the linked evidence.
There is no independent examination, Lean proof, or external mathematical
premise. The finite checks do not prove the limiting estimates or the
universal exclusion. The Collatz conjecture remains open.

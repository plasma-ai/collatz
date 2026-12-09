---
name: theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity
desc: >-
  L1133: the complete return to the section 2 modulo 3 is equivalent
  to positive cycle exclusion. Every bounded forward simulation by
  rational functions on the two parity classes only changes cycle phase.
tags: []
sources: []
id: L1133
statement: >-
  Let T(n)=n/2 for even positive integers n and T(n)=(3n+1)/2 for odd n.
  On nonnegative integers define S(y)=(3y+1)/2 for odd y, S(y)=3y/4
  for y=0 modulo 4, and S(y)=(y-2)/4 for y=2 modulo 4.
  The first return of T to the section n=2 modulo 3, in coordinates
  n=3y+2, is S, with return time tau(y)=1 for odd y and 2 for even y.
  Its positive periodic orbits correspond to the nontrivial positive
  periodic orbits of T. Suppose H_0,H_1 in Q(y), at least one nonconstant,
  define H(n)=H_(n modulo 2)(n). Suppose there is an integer L>=0 such
  that for every sufficiently large nonnegative integer n, H(n) is a
  positive integer and T^ell(n)(H(n))=H(S(n)) for some integer
  0<=ell(n)<=L, using the actual forward T-iteration.
  Then H_0 is either (3y+2)/2 or 3y+2, and H_1 is either 3y+2 or
  (9y+7)/2. All four pairs satisfy the condition for every nonnegative
  integer input with L=3. They have the form
  H(y)=T^epsilon(y)(3y+2), where epsilon is independently 0 or 1 on
  each parity class. They admit the clocks
  ell(y)=tau(y)+epsilon(S(y))-epsilon(y), whose forward paths around
  an S-cycle traverse the same original T-cycle. In particular, if H_0=H_1 as rational
  functions, their common value is 3y+2.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T15:48:21Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/_proof|_proof]]: Complete first-return calculation and classification of rational simulations on the two parity classes by pole sets, degree comparison and the slopes and translations of forward words.

[[theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/evidence/_index|evidence/]]: Exact checks of the complete ternary return, all four rational chart pairs and their clocks, the affine candidate equations, and integer, rational and negative cycle controls.

***

**Significance.** The smaller coordinate $(n-2)/3$ closes under a
three-branch return map, but mapping it back by a rational formula for
each parity can only recover the original cycle. This rules out that
particular construction of a descent for
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The [[research/g0_cycles/ternary_return_descent/_index|complete descent argument]]
identifies the missing orbit-changing operation.

**Conventions.** A nontrivial positive $T$-cycle is one other than
$1\to2\to1$. Cycles are considered up to their starting point. A clock
of length zero is allowed in the simulation hypothesis. A uniform bound
on clocks permits the word and its length to depend arbitrarily on the
input; no periodic or computable choice rule is assumed. The hypothesis
holds on all sufficiently large integers, not merely the states of one
unknown finite cycle.

**Proof and evidence.** The [proof](_proof.md) uses finite pole sets,
polynomial coefficient comparison and the affine coefficients of actual
forward parity words. It has no external theorem premises. The
[[theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/evidence/_index|exact finite checks]]
test the return formulas, all four realizing maps and the parity and sign
controls. These checks supplement the proof; they do not establish its
universal classification by sampling.

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination, formal proof or exclusion of nontrivial positive cycles is
claimed.

**Scope.** The theorem permits arbitrary rational degree and any finite
clock bound. It does not classify more than two residue formulas,
nonrational maps, unbounded clocks, inverse branches, or rules required
only on cyclic inputs. Constant maps are excluded from the hypothesis;
they discard the orbit information needed by the proposed descent.
Comparing only the sampled values $H(y)$ also discards intervening
$T$-states. Expanding the displayed realizing paths retains the original cycle
and its maximum.

## Roadmap

The stated rational-chart rigidity theorem is closed at author standing (tier 0; no independent review or Lean formalization). Finding an orbit-changing descent operation beyond bounded-clock two-parity rational maps in [[research/g0_cycles/ternary_return_descent/_index|the ternary-return descent sketch]] remains open.

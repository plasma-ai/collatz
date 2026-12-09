---
name: theory/g1_tower/coherent_carry/L12613_original_height_odd_bill
desc: The open source-height payment for the actual complete-word continuation potential, sufficient to exclude H1 integer orbits.
tags: []
sources: []
id: L12613
statement: |
  There exist a finite real constant C_0>=0 and a function
  G: positive integers -> nonnegative finite reals such that for
  every positive odd integer M, every integer B>=1 with M<2^B,
  and every N>=0 on its shortcut-3x+1 orbit,
  W(x_N)-W(M)+D(N)-2N <= G(B)+C_0 N,
  where D(N)=sum_{n<N}v_2(x_n+1) and
  W(x)=max_{h>=0}(D_x(h)-2h-S_x(h)^2).
status: open
depends_on: [L12610, L12612]
created: 2026-10-29T19:37:44Z
updated: 2026-12-09T06:46:49Z
---

# theory/g1_tower/coherent_carry/L12613_original_height_odd_bill

[[theory/g1_tower/coherent_carry/_index|..]]

***

**Standing.** Open. The explicit test case $C_0=0$,
$G(B)=B(B+1)/2$ has no retained integer counterexample, but finite
tests do not prove it or the existential statement above.
The bound uses the same original $M$ and $B$ at every prefix.

**Dependency role.**
[[theory/g1_tower/coherent_carry/L12612_actual_word_phase/_index|L12612 constructs the finite potential and pays its even-step boundary exactly]].
It does not provide this cumulative inequality.

The left side is exactly the signed bill

$$
\sum_{\substack{n<N\\x_n\text{ odd}}}(2q_n-1+\sigma_n)
+\sum_{\substack{n<N\\x_n\text{ even}}}\sigma_n,
$$

where $q_n$ and $\sigma_n\le0$ are the complete changed-continuation
terms in L12612. Its terminal term cannot be discarded while testing
this statement.

## Conditional consequence

If the statement holds, nonnegativity and the initial bound
$W(M)\le3B^2/8$ give
$D(N)\le(2+C_0)N+G(B)+3B^2/8$.
[[theory/g1_tower/coherent_carry/L12610_h1_depth_average/_index|L12610 makes that upper bound incompatible with H1]].
After deleting a finite even prefix, every positive integer source
has a positive odd source, and H1 is invariant under this deletion.
Consequently this statement would imply
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
No converse or strict weakening is asserted; this is an unproved
sufficient estimate, not an independently confirmed weaker keystone.

[[theory/g1_tower/coherent_carry/L12616_equivalent_depth_payments/_index|L12616 proves equivalence with a universal bounded-depth-average estimate and a fresh-depth second-moment bound]],
allowing changed constants and source reserves. The explicit
triangular reserve for the second moment is false; that fact
does not refute the different bill stated here.

## How to investigate

The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/depth_payment|complete-word sketch]]
gives exact one-, two-, and three-pd-block failures of free local
payment, the unpaid growing endpoint term, and native source-contact
cells. Its evidence is a falsification test, not evidence of the
universal bound. The
[[theory/g1_tower/coherent_carry/L12614_relaxed_depth_payment/_index|formal-word refutation of state-eliminated closure]]
shows why original-source integrality must enter the payment again.

## Roadmap

Bound the signed endpoint refreshes using their simultaneous complete
source congruences, or find a fixed-source integer counterexample.
Pay initial, terminal and changing-cell terms with one fixed original
height. A weaker bound confined to the H1 prefixes used by L12610
would also suffice for the target, but would be a different statement.
The
[[research/spine_potential/g1_tower_kill_l527/coherent_carry/quotient_payment|completed quotient tests]]
retain growing ternary denominators and an unpaid signed switch.
Their local counterexamples and formal all-memory floor witnesses
do not settle this cumulative integer estimate.

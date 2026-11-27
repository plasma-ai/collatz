---
name: theory/g0_cycles/L2831_unit_complementary_reversal_exclusion
desc: "Open exclusion of order reversal for complementary ordinary unit half paths with primitive nonconstant words."
tags: []
sources: []
id: L2831
statement: |
  Let t>=1 and a be integers with 3^t<2^a<4^t. Let e,f be positive
  integer words of length t, with sums a+h,a-h and h>=0. Suppose
  w=ef is primitive under cyclic repetition and its height sequence
  H_i=abs(sum_{j=0}^{t-1} w_{i+j}-a), with cyclic indices, is
  nonconstant. Let x_0,...,x_t and y_0,...,y_t be positive ordinary
  3x+1 paths with exact words e,f, such that all 2t initial values
  x_0,...,x_{t-1},y_0,...,y_{t-1} are distinct and greater than one.
  If x_0+2^h y_0=2^h x_t+y_t, then
  (x_0-2^h y_0)(2^h x_t-y_t)>=0.
status: open
depends_on: [L2830]
created: 2026-10-27T10:00:13Z
updated: 2026-10-27T13:11:42Z
---

# theory/g0_cycles/L2831_unit_complementary_reversal_exclusion

[[theory/g0_cycles/_index|..]]

***

This is a proposed arithmetic exclusion, not a proved monotonicity
statement. The common normalized sum is necessarily
$S=(\rho(e)+2^h\rho(f))/(2^a-3^t)$.

It is the restriction of the existing open
[[theory/g0_cycles/L2126_ordinary_boundary_pair_orientation/_index|L2126 orientation assertion]]
to primitive concatenated words with distinct initial values above
one, after orienting $h\ge0$. Indeed its height recursion is
$h_{i+1}=h_i+f_i-e_i$, exactly the half-window height of $ef$.
Thus the orientation mechanism is inherited. The separate card
records the source-sufficient filtered domain used by the explicit
count; it does not claim a newly discovered orientation principle.

**Dependency role.**
[[theory/g0_cycles/L2830_complementary_path_lattice/_index|L2830 supplies the exact integer pair domain and reversal count]].
Filtering that count by the primitivity, height and distinctness clauses
gives the precise count whose asserted value is zero here. The stronger
unfiltered assertion is also unproved. Ordinary paths without the
sum-closure hypothesis can reverse order, even with distinct initial
odd values and equal exponent totals.

## Conditional consequence

A positive ordinary unit cycle in the nonconstant-height even-even
class, of primitive period $2t$ and total exponent $2a$ in the stated
slope range, splits into paths with $x_t=y_0$ and $y_t=x_0$. Orient the
cut to make $h\ge0$. It therefore has $U_t=-U_0$, where
$U_0=x_0-2^hy_0$. This difference is nonzero: at $h>0$ the two terms
have different parity, and at $h=0$ equality would repeat a value within
the primitive cycle. A nontrivial unit cycle never meets one. Such a
cycle would violate the proposed assertion.

Thus this open assertion would exclude that restricted source class.
It would in particular imply, by contradiction, the restricted
shorter-half reconstruction implication for a globally least primitive
source in the class. It does not construct a half target, does not use
global leastness, and does not cover constant height or omitted parity
classes. Its strength relative to the restricted reconstruction target
has not been independently assessed. No keystone status is asserted.

**Standing.** Open. Finite word cells and explicit ordinary pairs are
checked by the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence/_index|exact finite evidence]],
which proves no all-parameter vanishing. Run it from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence/main.py
```

## Roadmap

[[theory/g0_cycles/L2836_joint_defect_terminal_count/_index|L2836]]
constructs the joint defect recurrence and exact integer interval count.
It bounds the number of reversals per fixed unit word by one. The
remaining open step is to exclude that last residue on the exact
sum-closed face, after the filters in this statement. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|phase continuation]]
records the false forcing-uniform no-addition surrogate, the false
negative-defect unit wedge, and the unrefuted all-cyclic-cut repair.
The cyclic weighted identity retains the full conductor but does not
evaluate the count. The finite nonzero-closing-defect ranks of L2127
do not resolve this: an actual source has zero closing defect.

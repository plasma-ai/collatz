---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/inverse_differences
desc: "Exact finite pair tests repair the inverse-graph obstruction, while all-height arithmetic selection remains open."
tags: []
sources: []
created: 2026-10-29T17:32:49Z
updated: 2026-10-29T17:32:49Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/inverse_differences

The full inverse family in
[[theory/g0_cycles/L12547_minimal_predecessor_retraction/_index|L12547]]
consists of distinct source-paid integers, all in the source basin.
For different members \(u,v\), the number
\[
 d=\frac{|u-v|}{2^{v_2(u-v)}3^{v_3(u-v)}}
\]
is a positive integer. Taking this difference loses the source-basin
property; it may equal one, and an ordinary base exit is not a contradiction.
The graph obstruction of
[[theory/g0_cycles/L12548_native_all_height_inverse_separation/_index|L12548]]
does not apply to these arithmetic seeds.

For the 1001 bounded predecessors of the nonbinary source, the complete
pair minimum is subunit. Its labels (target phase, inverse exponent) are
\((1,3),(177,3)\), with valuations \((24,2)\). Equal exponents make
this the same two-and-three-free part as a difference of original
successor phases, so it is not a separate mixed-level mechanism.

Require both different inverse exponents and different relative heights
from the original phases to test that mechanism separately. There are
385441 such pairs. The exact minimum has labels
\((126,6),(32,2)\), relative levels \((2,0)\), valuations \((2,5)\)
and \(6<d/c<7\). It fails strict smallness. Its actual first row has
exponent two and error below \(2c\). The actual seven-row word
\((2,1,2,3,3,1,3)\) ends strictly between zero and \(c\).
This repairs the finite input by coupling size to a literal excursion.

For the large binary source, enlarge to all 31202 seeds
\(\{x_i\}\cup\{4x_i+c\}\). These are distinct and have the stated
immediate source successors. The complete pair minimum is unchanged
from the original source family: both levels are zero, phases are
15569 and 15549, valuations are \((22,0)\), and \(9<d/c<10\).
The first row has exponent three and error greater than \(5c\), so the
minimum seed does not satisfy the one-row exponent-two repair. There
is no claim that all other pairs fail every useful prefix.

That same minimum seed has the literal eleven-row excursion
\[
 (3,1,1,2,1,3,1,3,1,1,5)
\]
with a positive endpoint strictly below \(c\). Exact integer replay
pays every row and the final bound. This repairs that native control,
but does not select such a prefix uniformly for ordinary sources.
The pair algorithm and its full finite coverage are explained in the
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/quotient_separators|quotient tests]].

**Exact remaining gap.** The all-height graph theorem concerns only
closeness of an inverse seed to a source phase. It is not an all-height
arithmetic pair minimum. No complete pair minimum is claimed for the
5610005-element family or for either infinite family. After removing
a common inverse level, an arbitrary pair leads to a form
\(4^h(3r_i+c)-(3r_j+c)\); its normalized part still needs a
source-conditioned size or excursion law. A finite height census cannot
supply that implication. The same-source full conductor, positivity,
nonzero differences, endpoint one and original primitive rank must
remain in any proposed repair.

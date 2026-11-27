---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/binary_carries
desc: "Source-paid normalized binary blocks admit a literal rank-reducing reconstruction conditional on a periodic integer carry."
tags: []
sources: []
created: 2026-10-29T11:00:00Z
updated: 2026-10-29T11:15:22Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/binary_carries

This construction preserves one actual closed source through a change of
coordinates. Its local identities and conditional consumer are proved
below at author scope and recorded in
[[theory/g0_cycles/L12544_binary_normalized_carry_reconstruction/_index|L12544's conditional ordinary reconstruction]].
Ordinary target admission and arbitrary nonbinary
coverage remain open; the binary subcase alone has no asserted
equivalence or strictly weaker classification against L526.

## Exact height laws

Let x>c be an actual source phase, c positive odd and prime to three.
Write x=c+2^h q, with h>=1 and q positive odd. If y=S_c(x)>c,
its normalized coordinates satisfy:

| h | Actual exponent | New coordinates |
| --- | --- | --- |
| 1 | 1 | h'=v2(3q+c), q'=S_c(q) |
| at least 3 | 2 | h'=h−2, q'=3q |
| 2 | 2+v2(3q+c) | y=S_c(q), then normalize y−c |

These follow respectively from y=2c+3q, y=c+3·2^(h−2)q and
3x+c=4(3q+c). The new explicit 306-row source checks 155,129,22
rows of these three types. Forgetting height is not a literal target:
the second branch has q'=3q divisible by three, whereas every S_c
image is prime to three.

## Binary source blocks

Suppose the primitive source word is binary and wholly above c.
Cut at each exponent-one row; let t_j be the number of twos following
that row before the next one, and x_j its starting state. At such a
cut h=1, so q_j=(x_j−c)/2 is positive odd. The height after the one
must be 2t_j+1: the intervening twos decrease height by two, and
height two would force an exponent above two. Their odd parts each
multiply by three. Hence

\[
 u_j=q_j/3^{t_{j-1}}\in\mathbb Z_{>0},\qquad
 2^{2t_j+1}u_{j+1}=3^{t_{j-1}+1}u_j+c.                \tag{1}
\]

Each u_j is odd and prime to three, since it is an actual S_c image
of the preceding q. The divisions are paid by this closed source,
not chosen independently. Put r_j=t_(j−1)+1 and a_j=2t_j+1.
Their totals are K and A.

A block with a_j<r_j cannot allocate a positive exponent to each odd
row. A block with r_j>1 has forcing numerator one, whereas any literal
word of r_j positive exponents has numerator at least
3^(r_j)−2^(r_j)>1. Thus (1) is an integral source identity, not
itself a literal ordinary target word.

## Coalescing and restoring literal words

From any cyclic cut, combine consecutive blocks until the accumulated
twos A_j are at least the accumulated odd count R_j. If the final
group has a deficit, merge it with preceding groups until payable.
This terminates because the whole excess A−K is positive. Multiple
predecessors may be needed. Exact composition retains

\[
 2^{A_j}u_{j+1}=3^{R_j}u_j+c\chi_j,                 \tag{2}
\]

where chi_j is positive odd and the u here name the group endpoints.
The literal candidate v_j=(1^(R_j−1), A_j−R_j+1) has the same
counts and at most one high letter. Any placement of that one high
letter has this property. The number of groups is at most the number
of source ones, 2K−A. Since 3^K<2^A implies 2A>3K,
2K−A<A−K, the binary source's number of high letters. Thus every
such concatenated target has a strictly smaller displayed rank.

Only admission remains for an ordinary source. Write rho_j=rho(v_j).
The correction z_j=u_j+c eta_j gives the exact cyclic equations

\[
 2^{A_j}\eta_{j+1}-3^{R_j}\eta_j=\rho_j-\chi_j.      \tag{3}
\]

At c=1, full target admission is equivalent to a periodic integer
solution of (3). For the forward direction, integer carries make all
block endpoints integral; reducing (3) modulo two makes every eta_j
even. The endpoints are odd, and the backwards divisibility argument
of [[theory/g0_cycles/L10824_joint_integer_near_return_window/_index|L10824]]
pays each intermediate literal row. Conversely an admitted target has
integer endpoints and their differences from the integral u_j give
the periodic integer carries. Equivalently, composition of (3) pays
the entire target determinant, not just separate prime factors.

Positivity requires no extra ordinary supplier after admission: every
rotated numerator is positive and D>0. All target states are positive
odd integers. If one equals one, literal iteration gives the base word
of all twos, contrary to unchanged A<2K. Therefore every target state
exceeds one and the rank contradiction is valid. For c>1, being
positive does not automatically mean above c; that guard stays separate.

## Complete first tests and the remaining gap

At every exponent-one cut, the end-position construction gives:

| Source | Cuts | Count defects before grouping | Offset defects before grouping | Admitted targets | Target mu |
| --- | --- | --- | --- | --- | --- |
| pole source, c=71515 | 7 | 1 | 1 | 0/7 | 1 |
| binary source, c=14303 | 7 | 2 | 4 | 0/7 | 1,2,3 |
| binary 306-row source, c=D | 127 | 41 | 78 | 127/127 | 46–49 |

All exact words come from the neighboring integer-return assets or the
local long-word input. The last row is automatically admitted because
c=D; it is not evidence of ordinary admission. The complete replay
needs two backward predecessor merges on one long-source cut.

[GAP B] Choose each group's high-letter position jointly with a
periodic integer carry in (3), using ordinary source admission. The
forcing-uniform first test already fails at c=14303: every grouped
candidate has mu<=3, below
[[theory/g0_cycles/L10823_native_primitive_rank_floor/_index|L10823's complete native floor]].
Every positive (17,27) word has each rotated numerator at least
3^17−2^17>D, so any admitted candidate would be wholly above c.
The floor therefore excludes every high-letter placement, not just
the end placements in the table.

The local count and literal-word defects are repaired. The missing
ordinary-only implication is full periodic integer admission in (3).
Producing rational solutions or enlarging a native census does not pay
it. [GAP N] A source whose primitive word is nonbinary also needs a
construction; it is not covered by (1).

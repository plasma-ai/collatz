---
name: research/record_depth_duality/escaping_images/record_clocks/binary_macros
desc: "The binary seven-step macro grammar is an explicit unpaid FAST instance; exact finite cylinders and periodic exclusion leave the nonperiodic source floor open."
tags: []
sources: []
created: 2026-10-28T14:40:00Z
updated: 2026-10-28T14:40:00Z
---

# research/record_depth_duality/escaping_images/record_clocks/binary_macros

***

Call the assertion in
[[theory/models_computation/L9568_binary_macro_exclusion/_index|L9568]]
GE_bin: no positive integer has an infinite shortcut parity word in
$\{1101110,1110110\}^{\mathbb N}$. This is an explicit remaining
target, not a theorem inferred from a finite census.

[[theory/models_computation/L9567_binary_macro_interface/_index|L9567]]
proves the exact native maps

$$M_0(x)=\frac{243x+287}{128},\quad x\equiv91\pmod{128},\qquad
M_1(x)=\frac{243x+251}{128},\quad x\equiv39\pmod{128}.$$

A hypothetical positive infinite chain diverges with exact rate
$r_{\rm bin}=(5\log_2 3-7)/7$ and has $v_2(x_n+1)\le3$ at every
time. Its odd density is $5/7$ at block boundaries. Therefore a uniform
LR$_{\rm dist}(p,\beta)$ with $p\le5/7$ and $\beta>0$ would
exclude it by applying the source floor at lengths $7j$. That input is open.
Valuation-reset tests cannot settle a grammar with uniformly bounded valuation.

For the SLOW$_C$/FAST$_{C'}$ consumer with $C<C'$, FAST excludes this
instance when $C'\ge1/r_{\rm bin}$. If $C'<1/r_{\rm bin}$, the
SLOW assertion itself is incompatible with the exact rate. Thus the complete
conditional consumer covers it, but neither supplier is proved. For the
large constants of the proposed depth estimates, this is an unpaid FAST
subproblem. Hard-factor recurrence alone does not discharge it.

## Least-source floor and finite price

Let $\mu_{\rm bin}(j)$ be the least positive original source of any
$j$-block word. L9567 proves that GE_bin is equivalent to
$\mu_{\rm bin}(j)\to\infty$. An exponential floor suffices but is
stronger than necessary. The exact source/image recursion has $2^j$
distinct rows with $O(j)$-bit integers; flat enumeration through depth
$16$ constructs $65536$ terminal cylinders.

| Blocks | Minimum positive source | One attaining code |
| --- | --- | --- |
| 1 | 39 | 1 |
| 2 | 4699 | 00 |
| 3 | 244391 | 101 |
| 6 | 61570880603 | 011110 |
| 15 | 187514304134603531135242843 | 001101000111011 |
| 16 | 1990154519345679494715849383 | 1001101011000100 |

Every row is reconstructed from the entire finite grammar and its minimizing
path replayed. A factor-$64$ growth rule already fails from depth two to
three and from five to six. These finite failures neither refute nor prove
eventual unbounded or exponential growth. Separate CRT lifts at every depth
do not select one positive infinite source.

## Periodic exclusion and the remaining domain

For any fixed nonempty macro word, L9567's positive fixed numerator proves
that no positive source repeats it forever, even after a transient. The
unresolved case is an arbitrary nonperiodic macro code.

After one block of an infinite chain its anchors may be written
$x=36v-5$, and the normalized recurrence is
$128v_{\rm next}=243v-9+\epsilon$ with $\epsilon\in\{0,1\}$.
The [[theory/spine_potential/L1550_integer_filter_completion_descent/_index|integer-filter descent]]
is a contextual alternative: its contracting polynomial requires binary
output at every index on the actual tape. That domain hypothesis is not
supplied here. A finite admissibility test cannot substitute for it.

The retained continuation is a uniform original-source certificate for the
nonperiodic cylinder tree, or an equivalent actual-integer exclusion.
Its first finite test is above. The computational price of more flat rows
is exponential, and no claim is made that they establish the required floor.

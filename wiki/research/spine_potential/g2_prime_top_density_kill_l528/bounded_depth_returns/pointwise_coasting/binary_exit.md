---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/binary_exit
title: The binary-block ordinary exclusion remains open
desc: "GE_bin is an explicit additional target: exclude one positive integer following the two expanding bounded-depth blocks forever, or supply a valid paid descent."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# The binary-block ordinary exclusion remains open

***

**GE_bin (open).** No positive ordinary integer has its entire shortcut
parity word in $\{M_0,M_1\}^{\mathbb N}$, where
$M_0=1101110$ and $M_1=1110110$.
This is the binary subproblem RC in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_completion|existing binary-completion analysis]],
not a new exclusion theorem. No converse reduction from arbitrary H2
is asserted.

The [paid-source sketch](_index.md) does not presently exclude this
ordinary language. Both block maps are exact:

$$
F_0(x)=\frac{243x+287}{128},\quad x\equiv91\pmod{128},
\qquad
F_1(x)=\frac{243x+251}{128},\quad x\equiv39\pmod{128}.
$$

If one positive integer followed these blocks forever, then
$x_{7k}\ge(243/128)^k n$. Intermediate steps lose at most a factor
64. Hence the orbit would diverge with
$\liminf_t\log(x_t)/t\ge\log(243/128)/7>0$.
Every odd run has length at most three, including across block boundaries,
so $d(x_t)\le3$ and $D(x_t)\le9$. By L4506 it has H2.
It is neither coasting nor word-complete: it never contains 00.
Thus L528 implies GE_bin, but ordinary coasting exclusion plus a consumer
restricted to word-complete inputs does not settle this additional target.

The required input is an ordinary zero-tail exit theorem for these two
domains: no fixed $n>0$ remains in residues $\{39,91\}$ modulo 128
at every block cut. An alternative would construct a smaller paid source
merging with such an orbit. For a descent restricted to GE_bin, minimize
over the shift- and merger-closed class of sources eventually entering
this language, and return a smaller source in the same class. A generic
affine incidence that only certifies H2 may leave that class. It could
serve the full L528 supplier, which is also open.

## First arithmetic test and controls

The [portable evidence](evidence/_index.md) checks the exact branch
identities and least one- and two-block ordinary sources:

| Block word | Least positive source | Endpoint | Next residue modulo 128 |
| --- | ---: | ---: | ---: |
| 0 | 91 | 175 | 47 |
| 1 | 39 | 76 | 76 |
| 00 | 4699 | 16942 | 46 |
| 01 | 5211 | 18787 | 99 |
| 10 | 15015 | 54121 | 105 |
| 11 | 15527 | 55966 | 30 |

All six least lifts leave at the next block. Other lifts of these same
prefixes can continue; longer words have their own compatible residues.
This finite check proves neither uniform exit nor an infinite ordinary
source. A sequence of least representatives is not one fixed integer.

The signed-three branch carries are $-287,-251$ with multiplier
$243/128$, legal residues 37,89 and least-lift endpoints 68,167.
The positive-five carries are 1187,1087 with multiplier $3125/128$,
legal residues 9,93 and endpoints 229,2279. These native identities
provide controls, not ordinary infinite exclusions.

The [shared source-bit recurrence](recurrence_supplier.md) retains the
same initial integer throughout every horizon. Its zero-tail restriction
is the proposed arithmetic input to an exit or paid-merger argument;
no positive-three invariant producing that conclusion is proved.
[[theory/g2_divergence/L4396_binary_center_source_identity/_index|L4396's exact source-center identity]]
already explains why two-sided finite restrictions alone do not add
independent precision at no source cost. The missing fixed-source
exclusion remains explicit.

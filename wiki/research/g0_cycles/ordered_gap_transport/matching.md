---
name: research/g0_cycles/ordered_gap_transport/matching
title: Matching local integer edges and coupling shared values
desc: >-
  Defines the rank-domain matching relaxation, its explicit rational-center
  lift, and two tested repairs. Fixed-width residue refinement finds a finite
  deficiency; shared-value propagation empties finite rational boxes, without
  a uniform cycle-exclusion argument.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T09:56:48Z
---

# Matching local integer edges and coupling shared values

For each ordered rank choose a finite domain $D_i$ of positive odd integers.
The domains can be all allowed residues in a real interval. Put an edge
$i\to j$ between two copies of the rank set when

\[
 mu+c=2^e v\quad\text{for some }u\in D_i, v\in D_j, e\ge1. \tag{4}
\]

An actual orbit with its $i$th value in $D_i$ supplies a perfect matching.
Thus $|N(S)|<|S|$ for any source set $S$ is a valid deficiency certificate.
It suffices to find a deficient consecutive interval, but there is no claim
that checking only consecutive intervals is sufficient for arbitrary graphs.
Hall's full finite theorem is rederived in the
[[research/g0_cycles/ordered_gap_transport/sources|selected source note]].

## Explicit lift and first test

Suppose the centers $y_i=p_i/q$ are a positive rational cycle with odd
numerators and common odd denominator coprime to $2mM$. Let $E=\max e_i$,
$R=M\max(2m,2^{E+1})$, and use

\[
 D_i=\{u\in\mathbb Z_{>0}:u\text{ odd},
 y_i\le u\le y_i+R, u\equiv y_i\pmod M\}. \tag{5}
\]

[[theory/g0_cycles/L2161_residue_matching_lift/_index|L2161 constructs]]
an integer edge for every original $i\to\pi(i)$, including its exponent.
Hence (4) has a perfect matching, and coarsening the ranks into consecutive
intervals with their rank capacities also has a feasible transport. All
capacitated neighborhood inequalities follow by counting the same matching.

The following exact tests use $M=12$ and the centers in the
[[research/g0_cycles/ordered_gap_transport/_index|ordered-gap comparison]].
An inconsistent rank means its constructed outgoing source integer differs
from the incoming target integer of its predecessor.

| Centers and literal map | Width $R$ | Inconsistent ranks | Shared-value propagation |
| --- | --- | --- | --- |
| Six-state rational $3x+1$ | 192 | 4 | All domains empty |
| Six-state integer $3x+59$ | 192 | 0 | Original cycle retained |
| Critical 918-state rational $3x+1$ | 768 | 657 | All domains empty |
| Mechanical 306-state rational $3x+1$ | 96 | 202 | All domains empty |

The evidence repeats the lift at $M=1,4$ and preserves every other prescribed
integer control. For the mechanical fixture the rank gaps exceed 163, so its
width-96 intervals are pairwise disjoint and separated by more than two.
Any selections from the domains are ordered distinct odd integers. The
matching therefore survives even after that ordinary integer spacing is
enforced. The obstruction is agreement of the two values at a shared rank.

For a fixed permutation and exponent assignment, that agreement would force
the original rational solution: differences of two solutions obey
$\delta_{\pi(i)}=m\delta_i/2^{e_i}$. Around the whole cycle their product
is $m^K/2^{\sum e_i}\ne1$ since $m$ is odd and at least 3. Hence every
difference is zero. This explains why local pairs do not automatically glue;
it is not offered as a new fixed-word exclusion instrument.

## Residue refinement at fixed width

For the mechanical centers, keep width 96 and vary $M$ in (5), without
increasing the width along with the modulus. The residues are those of these
specified centers. Enumerate the exact integer edges (4), allowing every
positive exponent, and compute a maximum matching:

| $M$ | 1 | 4 | 12 | 24 | 48 |
| --- | --- | --- | --- | --- | --- |
| Matching size | 306 | 306 | 306 | 306 | 179 |

At $M=48$ every individual domain is nonempty, but 127 source ranks have
no neighbor. Each is an explicit singleton Hall deficiency. This is an
effective finite refinement, not a counterexample to L2161: its guaranteed
width here is $8M=384$, rather than 96.

The missing implication is a way to obtain comparably narrow domains and
their residue pattern for every putative orbit without first specifying its
values. An actual integer cycle always retains its exact edges at every
modulus. Covering all possible centers, scales and residue patterns has not
been reduced to the tested finite graph.

## Repair by a shared value

Keep each possible integer value in $D_i$, rather than just its rank label.
Delete a value if it has no surviving outgoing value or no surviving incoming
value. For the fixed-row version, retain only exponent $e_i$ and target
rank $\pi(i)$; for the relaxed version allow every exponent and target rank
in (4). Repeat synchronously until no deletion occurs. A genuine cycle in
these domains survives every deletion, by induction on the rounds.

Both versions empty the three rational fixtures' domains at $M=1,4,12$.
At $M=12$ they both empty the mechanical fixture in four rounds. The
ordinary integer controls keep their original values throughout. These are
finite, exact consistency computations; they do not assume that a fractional
center is itself an allowed integer.

For fixed finite domains the deletion process terminates, because every
nonstationary round removes a value. Its nonempty fixed point is a finite
directed graph with an outgoing edge at each remaining vertex, and therefore
contains a directed cycle. In the fixed-row version that graph also carries
the rank labels; in the relaxed version a repeated actual value gives an
ordinary affine cycle. This observation does not prove emptiness: excluding
nontrivial cycles from every bounded positive domain is exactly the cycle
problem again. A useful repair needs a uniform quantitative argument or a
new structure on these domains. None is supplied by the finite propagation
test or Hall's theorem alone.

The [[research/g0_cycles/shared_integer_values/_index|shared-value
continuation]] makes fixed-row propagation an exact local congruence and
window condition. It also retains actual integer differences across
contexts to obtain a narrow-spread period bound. The unrestricted
integer-cycle supplier remains open there.

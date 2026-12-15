---
name: theory/g2_divergence/L13878_first_contact_after_a_rise
desc: |
  In every specified binary class with an initial rise, a
  majority avoid all smaller positive orbits through the first
  halving. A second halving gives the exact first contact.
tags: []
sources: []
id: L13878
statement: |
  Let T(2v)=v and T(2v+1)=3v+2 on positive integers. Let B(x)
  be the first i>=0 with T^i x=T^n y for some positive y<x and
  some n>=0, with B(x)=infinity if none exists. For r>=2 and
  r+1<=p<=m/100, take all x in [2^m,2^(m+1)) in any one class
  modulo 2^p whose input parities start with r ones then zero.
  Uniformly, the proportion with B(x)>r+1 is greater than 251/500
  for all sufficiently large m and at most 394/729+o(1).
  If the class prescribes another zero at the next date,
  B(x)>r+1 is equivalent to B(x)=r+2. The proportion with
  B(x)>r+1 among x=1 mod 3 in the class exceeds 253/500 for
  all sufficiently large m.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T05:57:51Z
updated: 2026-12-15T06:10:27Z
---

# theory/g2_divergence/L13878_first_contact_after_a_rise

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13878_first_contact_after_a_rise/_proof|_proof]]: Restart a smaller source at its last visit below the start.
Bound long approaches by counting parity words. For short
approaches, enumerate the offsets at a cut and bound the
union of the necessary residue classes.

[[theory/g2_divergence/L13878_first_contact_after_a_rise/evidence/_index|evidence/]]: Check the offsets, five retained residue classes and uniform majority margin.

***

**After an initial rise, a majority of each specified binary class avoids the entire union of smaller orbits through the first halving.**

## Statement

On positive integers set $T(x)=x/2$ for even $x$ and
$T(x)=(3x+1)/2$ for odd $x$. Define
$$
B(x)=\min\{i\ge0:\ T^i x=T^n y\text{ for some }1\le y<x,\ n\ge0\}.
$$
Set $B(x)=\infty$ if the set is empty. Only the date on the path
from $x$ is minimized. The competing start has unrestricted time
and residue.

**Theorem.** Fix integers $r\ge2$ and $r+1\le p\le m/100$. In
$[2^m,2^{m+1})$ take all $x$ in any one class modulo $2^p$
whose initial input parities begin with $1^r0$. For all sufficiently
large $m$, more than $251/500$ of this sample satisfy $B(x)>r+1$.
If $p\ge r+2$ and the prefix is $1^r00$, more than $251/500$ satisfy
**$B(x)=r+2$**. The threshold is uniform in $r,p$ and the class. The fraction with $B(x)>r+1$ is at most $394/729+o(1)$.
Among the inputs congruent to one modulo three it exceeds
$253/500$ for all sufficiently large $m$.

## What it says

Every smaller positive integer can run for unlimited time. A second consecutive halving fixes the exact first contact date for the same majority.

## What it does not give

The estimate is uniform in the binary class. The starts vary with the scale, so it supplies no infinite avoidance statement for one fixed input.

## What was on file and what is new

The [[theory/g2_divergence/L11809_paired_shallow_join_delay/_proof|complete orbit unions in L11809]],
[[theory/g2_divergence/L11811_first_merger_costs/_proof|first meetings in L11811]]
and [[theory/models_computation/source_elimination/L12714_balanced_word_edit_obstruction/_index|the example in L12714]]
address individual starts. The [[theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction/_proof|cut in L8230]]
gives the same dyadic interval with a bound on the incoming odd count.
The [[theory/models_computation/sparse_transport/L5158_later_endpoint_shadow/_proof|inverse comparison in L5158]]
uses the same contraction on magnitudes. The shorter path from
$(x-1)/2$ already occurs in the
[[theory/models_computation/pair_trace/L6020_high_clock_unequal_join/_proof|proof of L6020]].
The [[theory/g1_tower/L3919_finite_prefix_signed_boundary_compiler/_index|construction in L3919]]
gives a meeting for selected continuations of a word ending in $10$.

Earlier estimates for long initial rises exclude unrestricted
smaller sources on a positive fraction of starts. The assertion
here gives a majority in every indicated binary class, including
fixed $r$ and arbitrary further prescribed low bits up to $p$.

## Standing

Tier 0, author-recorded. The elementary proof derives the interval cut, the word count and the earlier meeting directly. The links above are comparisons. The finite arithmetic concerns the offsets and residue counts only.

## How to verify

In the [[theory/g2_divergence/L13878_first_contact_after_a_rise/_proof|proof]], check the last restart below $x$, the count of exceptional targets and the signed offset constraint. The [[theory/g2_divergence/L13878_first_contact_after_a_rise/evidence/_index|exact replay]] checks the finite calculation. Check the uniform error separately.

## Roadmap

The stated estimates are complete. The exact limiting proportion would require controlling the remaining reverse words and their overlap.

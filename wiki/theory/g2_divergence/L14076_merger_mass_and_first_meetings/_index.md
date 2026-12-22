---
name: theory/g2_divergence/L14076_merger_mass_and_first_meetings
desc: |
  Sum the mass lost from competing inputs at each date.
  Keep both clocks and the site of a first meeting.
tags: []
sources: []
id: L14076
statement: |
  Use positive shortcut T and its odd return. Let a=.90679804,
  s>1, p>a/s, W_x(w)=(1+|w-x|)^(-s). On either clock start
  with masses bounded by W_x and delete any prescribed sets
  of output sites varying by date. At step h let D_h total
  the deleted mass plus all incoming site masses except one
  largest per surviving output. For peak P_h before the step,
  sum_h |P_(h+1)-P_h|^p <= sum_h D_h^p <<_{s,p} 1 uniformly.
  For pairs weighted at most W_x(w) W_y(v), take the first
  allowed meeting in lexicographic order of shortcut dates
  i,j. Group by both dates, both prior odd counts and site.
  The sum of p powers of group masses is uniformly bounded.
  Allow any common subset of these labels. At odd meetings
  from odd starts one can also retain both histograms of
  gap blocks of any fixed length after selection.
  Both bounds persist under changes to odd outputs on sets
  with V^o(1) members in every interval of length V, even
  in examples with escape. Use L14043 with its finite-place
  Subspace Theorem and L13886 integer checks.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14043]
created: 2026-12-17T20:19:26Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14076_merger_mass_and_first_meetings

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14076_merger_mass_and_first_meetings/_proof|_proof]]: Admit translated shells at logarithmic dates. Charge each
merger to the decrease of a concave power sum.

***

## Mass at a common date

Let $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and write
$J_i(w)$ for the number of odd departures before date $i$.
Use either $T$ or its odd return map on positive odd integers.
Put
$$
 a=.90679804,\qquad s>1,\qquad p>a/s,\qquad
 W_x(w)=(1+|w-x|)^{-s}.
$$
For any real $x$ start with nonnegative masses bounded by
$W_x$. At each step transport the site masses and delete any
prescribed set of output sites. The set may vary at every date.
Write $P_h$ for the largest mass at date $h$, zero on extinction.
Let $D_h$ be the total removed in the next step plus the sum
over all surviving outputs of the incoming mass except for
one largest incoming site mass at each output. Ties give the
same sum. Then
$$
       \sum_{h\ge0}|P_{h+1}-P_h|^p
       \le \sum_{h\ge0}D_h^p\ll_{s,p}1 .
$$
This includes absorption at one. For $s=2$ any $p>.45339902$
works. Taking the powers separately by output can fail at
every date for $sp\le1$ even without deletion.

## Two arrival dates

For any real $x,y$ take joint weights on pairs $(w,v)$ between
zero and $W_x(w)W_y(v)$. Allow any common subset of the labels
$$
 \lambda=(i,j,J_i(w),J_j(v),z),\qquad T^i w=T^j v=z,
 \qquad i,j\ge0.
$$
Use the lexicographically first allowed date pair on each
pair of paths. Pool the weights of pairs with no such meeting
in a separate cell. For the cell masses $B_\lambda$, including
that cell, one has
$$
                   \sum_\lambda B_\lambda^p\ll_{s,p}1.
$$
For odd starts and meetings restricted to odd sites this
retains both odd return indices as well as both elapsed
shortcut times. After selection one may also record the
counts of all consecutive blocks of $r$ halving gaps along
each history up to the meeting, with a constant depending
also on fixed $r$. Putting the second weight at a single
site gives the first entrance law for its entire orbit.

## Roadmap

The proof uses [[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043]]
with zero corrections, including its finite-place rational
Subspace Theorem and integer checks.
[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_index|L14035]]
groups by equal odd return classes.
[[theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_index|L13905]]
retains a parent per endpoint across choices of clocks. Here
the largest input can change at every date. The second estimate
keeps the meeting site and the times on both orbits.

Both estimates hold even after changing odd shortcut outputs
to positive integers on a set with $O_\delta(V^\delta)$ sites
in every interval of $V\ge2$ integers for each $\delta>0$.
The constants may depend on this set. The proof gives an
escaping example preserving the whole odd image set and
agreement modulo any prescribed power of three. Thus the
estimates alone give no exclusion of escape.

## Verification

Check the power sum at the admission date separately from the
merger cost. For a meeting before one admission and after the
other, count all transient preimages on the known suffix. For
the modified rule count first changes before applying concavity.

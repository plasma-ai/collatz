---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_ancestry
desc: |
  Ordered integer carry tests for the G1-K exclusion. Live labels
  recycle across consecutive certified pd advances; exact sensitivity
  allows every finite profile after the initial binary support;
  conservative colored mass has no normalized loss. The full-H1
  resource and its consumption law remain open.
tags: []
sources: []
created: 2026-10-20T18:53:41Z
updated: 2026-10-20T18:53:41Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_ancestry

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|..]]

***

The target is step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]]:
exclude a positive natural shortcut orbit satisfying H1, by using
its complete ordered binary normalization. The map is
`T(n)=(3n+1)/2` on odd positive integers and `T(n)=n/2` on
even ones. Put `d(n)=v_2(n+1)`. A time `p` is pd precisely when
`3d(T^(p+j)n)<=3d(T^p n)+2j` for every `j>=0`.
H1 says that these pd depths tend to infinity on the whole future.
It does not say that every later odd-run depth tends to infinity.

The question is whether the long forced block at each actual reset
must use a new part of a finite resource supplied by the initial
integer. Three concrete constructions have negative answers at
their stated scopes. Live labels are preserved and can be reused
across consecutive finite pd-floor advances. Exact bit sensitivity
does not force new nonzero digits in a finite profile. Conservative
origin masses have invariant normalized totals and no integer
quantum. None of these conclusions excludes a natural H1 tail.

## Editable argument and remaining link

Assume H1 and eventual zero readings on the designated spread
subsequence. The existing tier-0 consolidation argument uses (S) to
obtain a natural seed. Zero fails H1. For a positive natural seed,
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|L825 supplies attained future score maxima and unbounded pd times]].
After any tail start, choose the last occurrence of the least future
pd depth, and repeat after that time. H1 makes every such last
occurrence finite. This gives times `p_i` tending to infinity,
strictly increasing depths, and a lower bound `d_(p_(i+1))`
on every pd depth after `p_i`.

A finite integer resource together with irreversible consumption at
each of these records would contradict this infinite chain. A
well-founded integer-derived state decreasing on the chain would also
suffice. The construction of that resource and its H1 consumption
law are both obligations; neither is a consequence of tagging a grid.

The held links are
[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/_index|L838's complete-grid preservation and mass transport]],
[[theory/g1_tower/L839_finite_pd_record_ancestry_recycling/_index|L839's finite recycling controls]],
and
[[theory/g1_tower/L840_post_support_pd_profile_completion/_index|L840's post-support finite-profile construction]],
all author-recorded at tier 0. They select against the three
constructions below. They do not advance the positive exclusion
link: no finite resource and full-H1 consumption theorem compose.
The exact obligation remains a decrease or positive resource
cost at every sufficiently late member of the selected chain,
proved using that chain's entire future.

G1-K is the intended conclusion of this conditional contradiction.
Export to L527 uses the distinct (T) per-rung direction and the
recorded L601/L687 interface. Both signs of the keyhole conductor,
the permanent `{0,1}` collision, the pd-free convention on arbitrary
words, and every unbounded tail quantifier remain as stated in
the linked G1-K sketch. No keyhole iff or kill is presumed proved.

## Full grid and union-origin convention

At consecutive actual maximal odd runs, write
`x+1=2^d m` and `x'+1=2^D m'`, where `m,m'` are positive
odd integers, and let `g>=1` be the intervening maximal even gap.
The literal reset and its forced low residue are

```text
2^(D+g)m' = 3^d m + 2^g-1,
3^d m mod 2^(D+g) = 1+2^g(2^D-1).
```

Perform `d` complete rows of multiplication by three, written as
`m+2m`. In a row, with zero extension beyond the finite input,
`b_(-1)=0` and `c_0=0`, use

```text
s_j=b_j+b_(j-1)+c_j,
o_j=s_j mod 2,       c_(j+1)=floor(s_j/2).
```

Flush the entire upper boundary. Then add the literal finite
carrier `2^g-1` by the same binary addition rule and cut the
lowest `D+g` output positions. All input digits, row carries,
upper flushes and carrier origins are part of the object.
There is no fixed-width truncation.

Each initial one bit has a distinct label equal to its position.
A zero wire has no active label. Each carrier one bit has a
distinct new boundary label. In a cell, take the union of the
labels on all active input wires. Assign that union to each live
output wire and to the outgoing carry when it is live. Thus a
cell with sum three puts the same union on its output and carry;
multiplication also copies a source to its shifted input. This
is a live-wire convention, not a partition of conserved tokens
or the full set of inputs on which a Boolean output depends.

Every input label survives one row. A positive cell sum has a
live output or outgoing carry; following that wire in the finite
flushed row reaches an output. After the final addition, all
outputs below the quotient cut are zero. Hence none of the live
labels can disappear at the cut. All initial labels and all
injected carrier labels remain present in every later core.

More specifically, the carrier creates a carry at position one.
The forced zeros at positions `1,...,g-1`, together with the
carrier ones, propagate it to position `g`. The forced ones at
positions `g,...,D+g-1` then propagate it through the cut.
Because `m'` is odd, the product digit at the cut is zero and
the incoming carry becomes the unit bit of `m'`. Every label
on the forced block, and every carrier label, therefore reaches
that unit bit. Its ancestry persists at the unit bit through
every subsequent reset.

This is the universal preservation part of
[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/_proof|L838's proof]].
It applies also to every reset of a hypothetical natural H1 tail.

## Repeated finite advances use the same initial origins

[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829 realizes finite parity profiles and bounds every later score]].
For its completion of a word of length `L` and one-count `O>=3`,
time `L` is pd of depth zero, and the full-orbit pd decisions
through `L` equal finite suffix-score decisions. This is a
proved infinite bound justifying the finite diagnostic.

Take `a>=3` and successive odd-run lengths `d_i=5(a+i)`,
separated by single zeros, and put `t_(i+1)=t_i+d_i+1`. In every nonfinal
run the last pd position is

```text
p_i=t_i+2(a+i)-3,       depth at p_i=3(a+i+1).
```

The pd depths in `(p_i,p_(i+1)]` are all at least the
right endpoint's depth. For `a=3,N=7`, the pd advance
from depth 24 to 27 at times 105 and 143 crosses a reset
whose forced block uses precisely the 45 original labels
already used before it, all at positions at most 74.
For `a=10,N=10`, the analogous advance 54 to 57 at
times 493 and 581 reuses 151 labels at positions at
most 304.

A third control makes recycling consecutive on one orbit.
Transplant the first completion's time-16 suffix through
539 exact inverse blocks. The resulting integer has 1608
bits and reaches that suffix at time 1608. Its certified
pd times 1613,1636,1664 have depths 15,18,21. Both crossed
resets have exactly the same set of 687 initial origins,
all at positions at most 1369 and already used before
the suffix began. Its subsequent reset does introduce
20 new original labels; time 1808 is pd of depth zero.
The complete prelude and profile grids, with every
carrier boundary, are retained in
[[theory/g1_tower/L839_finite_pd_record_ancestry_recycling/evidence/_index|L839's exact evidence]].

These are increasing minimum depths on finite intervals.
They are not the minimum-depth records over the entire
future selected under H1. The later pd zero is decisive:
the controls refute the stronger finite-interval freshness
law but do not settle its full-H1 variant. A finite later
pd zero alone does not prove that a completion fails H1
eventually; no H1 property is certified for these completions.

**Post-mortem of the live-origin resource.** The finite set
of initial labels exists, but its elements are not consumed.
Multiplication copies them, positive addition routes them
to live outputs, and the quotient cut removes only zero
outputs. The forced block is collected into the next unit
bit, allowing reuse. Assigning a label the word spent does
not remove its descendants. Freshness at every finite floor
advance also fails on the exact controls. A retry must change
the arithmetic origin rule or prove a new whole-H1 freshness
theorem; changing how the same label sets are counted does
not repair either failure.

## Replacement by exact input sensitivity

The live-wire convention omits dependencies through zero
outputs. In the smaller completion, initial core bit 94
is one but absent from all early forced-block label sets.
Deleting it subtracts `2^109` from the seed and changes
the first actual parity at time 109, between the marked
pd times. This is a direct reason to replace the convention,
not evidence against all ordered ancestry rules.

An exact replacement tracks sensitivity to every input
bit, including zeros. Two positive seeds differing by
`2^b` have the same first `b` parities and different
parities at time `b`: along a common prefix of length
`k<=b`, their state difference is
`2^(b-k)3^(O_k)`. This provides a precise semantic
first-query convention: bit `b` is first queried at
clock time `b`. It does not provide a finite set of
possible query positions. A positive integer has
infinitely many zero digits, and earlier bits can
continue to affect later computations.

The proposed finite resource charges an increasing
pd-depth floor to a nonzero first-query digit whose
clock position lies between its two marked records.
This interval restriction is part of the tested law.
The
[[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/_index|existing coprime suffix-transplantation construction]]
and the endpoint method yield a stronger countertest.
For every finite word `v` beginning with one, L840
constructs `n,s` with

```text
bitlength(n)<=s<=28|v|+28,
```

such that its orbit realizes `v` starting at `s`, and
all pd decisions through the end of `v` are certified
against the whole future. Every digit of the initial
integer at and after position `s` is zero. Choosing
the staircase words gives arbitrarily many finite
increasing floors above any prescribed threshold,
all after the initial support. The proof uses bounded
inverse exponents, not an uncontrolled search or a
fixed-width carry approximation.

**Post-mortem of the sensitivity resource.** Sensitivity
repairs the failure to see zero-output dependence.
Its input positions are unbounded, so it is not itself
a finite resource. Restricting the charge to nonzero
first-query positions restores finiteness but loses
the stated interval-supported consumption, by L840.
This does not refute charging an earlier unspent
nonzero bit by some different rule. Every
constructed profile has a later pd zero and may have
a low-depth prelude. No one seed is proved to satisfy
H1, and the construction does not settle a law about
minimum records over the whole future. Retrying this
route requires a new nonlocal consequence of H1,
not a longer finite diagnostic or a later entry time.

## Replacement by conservative origin mass

Give a bit at position `j` numerical mass `2^j`,
colored by its origin. A multiplication row makes
an unshifted copy of each color and a doubled shifted
copy. Route every color conservatively through every
addition cell; proportional routing is one exact
choice. The carrier has fresh colors at its actual
one positions. Finally divide all masses by `2^(D+g)`
at the exact zero cut.

The full ordered grid then gives, for each old color,

```text
mu'=(3^d/2^(D+g))*mu.
```

This holds for every nonnegative color-conserving
cell routing with those multiplication copies.
If `A_i` is the product of these multipliers through
reset `i-1`, an original color has constant `mu_i/A_i`.
The total `m_i/A_i` increases by the fresh carrier
contributions. Thus the normalization has no loss.
The positions of the colored mass may change; this
identity makes no claim about all functions of that
distribution.

Odd-integer outputs do not make individual shares
integral. An original unit color already has mass
`3^d/2^(D+g)` after its first reset, a noninteger.
On the actual unit cycle its share is `(3/4)^k`
after `k` resets, arbitrarily small and positive,
while the core remains one. This low-depth cycle
is not an H1 counterexample; it refutes the proposed
integer quantum without additional hypotheses.

**Post-mortem of conservative mass.** The grid supplies
an exact originwise flow, but no sink: all cut digits
are zero and local conservation preserves every color.
After division by the cumulative reset multipliers the
original mass is invariant. Before a reset's quotient
rescaling, each old color's mass has grown by `3^d`.
Requiring integer shares contradicts the first reset.
This rules out this conserved-mass budget, not every
function of the ordered distribution. A repair needs
a nonconservative arithmetic cost forced by the full
H1 chain; another division of the same conserved mass
cannot create it.

## Rational control, remaining discrimination and standing

L825's terminal completion supplies a second control with a
fully known convergent tail. L826 supplies a different control:
its rational H1 model has the same affine reset, but its first
new core is `5/4`: the proposed cut divides ten by eight.
It cannot undergo this exact odd-integer normalization.
The complete integer grid therefore uses a property missing
from that model. The resulting preservation laws nevertheless
give no descent. Merely projecting the grid to its numerical
total recovers the affine account already known to be
insufficient; the word integer does not repair that projection.

There is a precise trap in weakening per-record freshness
to eventual freshness. On every natural orbit, the
cumulative set of original labels reaching forced blocks
is an increasing sequence of subsets of one finite set.
It therefore stabilizes, independently of H1. A proposed
lemma saying only that this stabilization is incompatible
with H1 would restate the desired natural H1 exclusion.
It needs an additional arithmetic description of the
stabilized grids and a proof that their pd depths cannot
tend to infinity. No such description follows from union
labels or conservative mass. Counting the fresh carrier
labels instead removes finiteness: every reset injects
new ones.

The next useful discrimination is an explicit ordered
quantity with a proved finite initial capacity and a
strict cost under the whole-future minimum-record
hypothesis. The source of that cost must be specified:
neither disappearance of live labels, a nonzero tape
digit in every finite high-floor interval, nor loss of
conservative mass provides it. No further qualifying
construction of that cost is supplied here. These
are scoped failures of three constructions, not a
general impossibility theorem for ordered carry laws.

The arguments and diagnostic designs here are author-recorded by
Plasma AI. The exact finite evidence and universal preservation
and completion proofs are retained at tier 0. The H1 exclusion
link remains open; no G1-K solution is claimed.

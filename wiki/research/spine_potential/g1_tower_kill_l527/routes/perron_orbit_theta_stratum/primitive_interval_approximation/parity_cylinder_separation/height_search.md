---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/height_search
title: A height-constrained join of two prefixes
desc: |
  Two exact residue lists and cyclic interval queries enumerate all
  small signed numerators. A short forced continuation gives finite
  separation certificates. A uniform cofinal supply of such
  certificates remains open.
tags: []
sources: []
created: 2026-10-21T17:26:23Z
updated: 2026-10-21T17:26:23Z
---

# A height-constrained join of two prefixes

This is an author-recorded finite construction by Plasma AI. It retains
the [same fixed B, ordered word and ordinary height](_index.md).
It supplies an exact way to test the separation estimate after the
[finite-state coding attempt](carry_states.md) fails. It merges no
distinct carry states and uses no independence or typical-word premise.

## Enumerate a short prefix at the required height

Fix the plateau parameters d,D,a,x,F and B, a total number M of runs,
and an integer height H>=1. Choose j<=M so that

```text
2^(aj)>2H.
```

For example j=ceil(bitlength(2H)/a) works. Every j-bit cylinder
then contains at most one integer in [-H,H]. A full M-run witness
in that interval has one of these prefixes. Once its integer
numerator is known, its subsequent gaps are forced by shortcut
iteration; they are not additional free choices.

To find all such prefix integers without enumerating 2^j words,
split j=u+v with |u-v|<=1. For every u-bit prefix store its modulus
N_u, representative R_u and terminal numerator K_u. For every v-bit
suffix store N_v and R_v. These have their literal definitions on
the parent page; the suffix is regarded as starting at its own run
index zero, at the same fixed depth d and denominator B.

A numerator in the left cylinder has the unique form

```text
Y=R_u+N_u h,                  h in Z,
Y_after_left=K_u+D^u h.
```

It satisfies the right cylinder exactly when

```text
h = D^(-u)(R_v-K_u) mod N_v.                    (1)
```

Its signed height restriction is the integer interval

```text
ceil((-H-R_u)/N_u)<=h<=floor((H-R_u)/N_u).        (2)
```

Group right words by their number of long gaps, so that N_v is
constant in each group. Sort the residues D^(-u)R_v modulo N_v.
For each left word, (1)-(2) become a cyclic interval query in that
sorted list, centered at D^(-u)K_u. The interval has length below
N_v because N_u N_v>2H. Split a wrapping interval in two; every
hit determines its unique h, hence its exact Y and full j-bit word.
This proves both completeness and soundness of the join.

The cost is O(j^2 2^(ceil(j/2))+Z) elementary exact-integer
operations before continuation, with O(2^(ceil(j/2))) stored rows,
where Z is the number of hits. Integer bit lengths are
O(j log D+log B+log H). These are arithmetic-operation counts,
not constant-time bit-operation claims. Continuation costs at most
O(MZ) further exact steps. A run stopped before exhausting its
queries proves nothing about omitted pairs.

## Continue the same integer

For a current integer numerator Y put V=D Y+BF. An interior
allowed hop requires

```text
v_2(V) in {a,a+1},
b=v_2(V)-a,                 Y_next=V/2^(a+b).    (3)
```

The divisibility in (3), since a>d, already forces
v_2(Y+B)=d. Its exact valuation makes Y_next odd, so the gap is
maximal. If V=0 there is no following odd anchor. For the final
run of a raw finite cylinder, only 2^a|V is required: the short
gap may end at an even numerator. The long final gap gives a
subset of the short final cylinder. Treating the last gap as
necessarily maximal would incorrectly strengthen the raw test.

Thus the join followed by (3) decides whether ANY word has
Delta_b(B)<=H. It does not vary B, replace the input by an
independent approximation, or discard an actual compatible witness.
Repeated Y values from the two raw final-gap choices can be
deduplicated before continuation, since the actual interior gap
is forced.

## A shorter sufficient sketch

At the logarithmic scales M=2^n and d=n+6, consider

```text
H=2^(25M/8),              J=ceil(4M/a).          (4)
```

For n>=3 the exponent is integral. Here J<=M and J=O(M/log M).
A sufficient new arithmetic statement is: for each fixed odd B,
cofinally many n have no J-run raw cylinder meeting [-H,H].
Every M-run cylinder restricts to a J-run cylinder, so this
statement implies the original separation estimate with epsilon=1/8.
The fixed-seed height bound then gives the contradiction on the
same cofinal windows. No necessity or equivalence is asserted.

The construction available for this stronger prefix statement is
explicit: enumerate only
j=ceil(bitlength(2H)/a)<=J runs by the two-list join, and continue
each resulting integer to J. Its lists have
2^((25/16+o(1))M/a) rows. This is a substantive reduction in the
cost of an exact failure test compared with a full-word census.
It is not an asymptotic proof: the number of lists still grows,
and their separation has no uniform bound here.

The next discriminating construction is a family of sound cyclic
interval covers for the two lists in (1), with proved arithmetic
gaps or proved rejection of every resulting integer before J.
Each cover must retain the exact inverse, long-gap count, interval
(2), and shared B. Test a proposed cover first on the retained
hit lists, including both signs and the actual failures in (3).
An enclosure which fills the entire residue circle gives no
certificate. An exact address transducer cannot supply the cover
by merging equal future functions; the carry-state proof excludes
that shortcut. Grouping only the bounded-height decision remains
available if its soundness and uniform arithmetic bound are proved.

This names a finite construction that a uniform argument can try
to control. It does not claim that a uniform interval-cover theorem
has been proved, that a small cover exists, or that computational
complexity alone makes its existence likely.

## Exact finite discrimination

The retained [evidence](evidence/_index.md) exhausts the original
M=2,4,8,16 census independently. The join also reproduces its
minimizers at the exact minimum-height boundary, including the
zero-hit test one unit below that boundary.

For each B=1,3,5,7, the join and forced continuation exclude
|Y|<=2^(floor(25M/8)) at M=2,4,8,16,32,64,128. They already
exclude that interval after J=ceil(4M/a) runs. At M=128 the
tested prefix has j=23, split into lists of 2^11 and 2^12
rows; J=29. All retained candidates fail by the next attempted
run after that prefix. Exact signed candidates and their rejection
positions are inputs to the checker, which reconstructs the entire
join rather than trusting the recorded zero-survivor count.

These finitely many scales show that the construction operates and
that (4) survives those tests. They establish no cofinal set, no
fixed-B limit, and no additional infinite choice-stream exclusion.

## Post-mortem and residual obligation

The successful finite test does not repair the failed exact
finite-state closure. It uses two explicit lists, a growing odd
inverse and actual integer continuation. The unresolved step is a
uniform arithmetic gap for these constrained lists, or a weaker
bound proved on the actual fixed-seed windows. The fixed-seed
consumer and the full L527 composition retain that missing premise.
Expanding the finite table cannot discharge it without a further
reduction. No such reduction is asserted here.

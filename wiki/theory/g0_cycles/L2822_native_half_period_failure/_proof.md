---
name: theory/g0_cycles/L2822_native_half_period_failure/_proof
desc: "A size-compatible native half source at forcing 251 has no nonconstant target below period 40; its unique smaller-period target changes the even-step budget."
tags: []
sources: []
created: 2026-10-28T23:34:10Z
updated: 2026-10-28T23:34:10Z
---

# theory/g0_cycles/L2822_native_half_period_failure/_proof

***

## Exact forcing-251 classification

At forcing 251 take these distinct 25-letter halves of clock 40:

    u=(1,1,1,1,1,1,2,5,3,1,3,3,2,1,1,1,1,3,1,1,1,2,1,1,1)
    v=(4,2,1,3,1,1,1,1,1,1,3,2,2,1,1,1,1,1,1,3,2,1,1,1,3).

The complete primitive source has (K,A)=(50,80), native conductor
251, minimum 1445/251>5, and maximum 319051/251. The displayed
cut phases at forcing 251 are 27781 and 29287; hence

    (C(u)-C(v))/(2^40+3^25)=6.

There is **no positive nonconstant cycle of period at most 25 at
forcing 251, at any clock**. In fact the complete classification of
nonconstant cycles of primitive period below 50 consists of one cycle,
with counts (40,74), normalized minimum 91/251, and maximum 15787/251.
One word for it is

    (2,2,1,3,1,2,2,2,1,4,1,1,2,1,1,2,1,1,1,1,
     1,1,2,3,3,1,1,1,5,3,2,1,3,3,2,1,1,1,2,5).

Here is the exact finite completeness argument, with no conjectured
cycle census. For each 1<=k<=49 let a=bit_length(3^k). A positive
cycle has clock at least a. With B=299214, the 49 exact comparisons

    (3B+251)^k < 2^a B^k

all hold, so every such cycle has its minimum below B. The largest
individual minimum bound occurs at k=41. the shared evidence's `util/period_budget.py` checks
all 149607 odd starts below B, up to 49 steps. A second replay uses
no minimum early exit and certifies exactly one period-one return
phase and forty period-forty return phases, all in the displayed cycle.

Consequences for proposed repairs:

- Allowing arbitrary target clock while keeping period <=K/2 is false.
- Allowing any smaller period but requiring normalized target minimum
  at least 1 is false on this native source.
- Deleting exponent letters, even with arbitrary reordering of what
  remains, cannot supply a smaller nonconstant target. The only target
  has 40 letters of clock 74, while retaining 40 of the source's 50
  positive letters can have clock at most 80-10=70.
- More generally, a period-reducing native operation that never
  increases A-K fails: the source has A-K=30 and the only smaller
  target has A'-K'=34. In shortcut notation, four additional even
  steps are necessary, despite the decrease in total length from
  80 to 74.

The sole smaller target remains a valid native period decrease. These
obstructions do not rule out a clock-flexible supplier with arbitrary
period below the original K and no extra normalized-height guard.


## Warrant and controls

The statement is a finite native-cycle classification, with an exact
reduction covering every positive integer minimum and every clock in the
specified period range. It is not a classification of all forcing-251
cycles. Full input words are retained in
`wiki/research/g0_cycles/nonaffine_words/source_constraints/evidence/assets/half251.json`.
The checker reconstructs all phases and both full conductor formulas.

This strengthens the native failure of
[[theory/g0_cycles/L2821_size_conductor_supplier/_index|L2821]]: neither an
arbitrary half-period clock nor deletion/reordering repairs all native
sources. The ordinary forcing-1 instance is not refuted. Negative unit
and positive 3x-1 cycles fail the positive determinant hypotheses;
5x+1 uses different carries. The existence of the period-40 target leaves
the completely flexible smaller-period question open.

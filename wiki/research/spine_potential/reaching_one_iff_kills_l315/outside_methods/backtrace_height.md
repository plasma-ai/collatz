---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/backtrace_height
desc: |
  A primary back-tracing theorem gives residue access with bounded
  inverse odd depth. The positive-anchor bound shows why this does
  not give the smaller merger required by the G1-K sketch.
tags: []
sources: []
created: 2026-10-20T15:26:00Z
updated: 2026-10-20T15:26:00Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/backtrace_height

## Exact source interface

The source is Monks, Monks, Monks and Monks, *Strongly sufficient
sets and the distribution of arithmetic sequences in the 3x+1
graph*, arXiv:1204.3904v1, Section 4, pp. 7–9.
Its inverse maps are `T_0^(-1)(x)=2x` and
`T_1^(-1)(x)=(2x-1)/3`. Its length `l(s)` counts inverse odd
steps; its norm counts all steps. [Primary manuscript](https://arxiv.org/pdf/1204.3904v1).

Theorem 4.4 assumes a prime `p>3`, a positive exponent `r`,
that `2` is primitive modulo `p^r`, a target class prime to `p`,
and a positive starting value prime to `3`. It gives an admissible
predecessor in that class, still prime to `3`, with `l(s)<=1`.
Theorem 4.1 gives a corresponding bounded-odd-depth result for
general arithmetic progressions. Neither statement bounds the
predecessor's ordinary height. The definitions, both statements,
Theorem 4.4's proof and the Section 4 proof mechanism were
inspected; this is not a whole-paper verification.

The earlier
[[../library/monks_2006_ap_sufficiency/_index|arithmetic-progression sufficiency card]]
provides context. No external theorem is a premise of the
arithmetic bound below.

## Concrete G1 consumer and failed transfer

The consumer is the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/prefix_mergers|smaller-merger alternative to the G1-K rank]].
Its companion operation joins `n` and `2n+1` when the first
even gap of the positive odd seed is one. A positive predecessor
`z<n` of that companion would preserve the entire H1 tail and
contradict minimality of a hypothetical least H1 seed.

For a concrete source application, take `p=5`, `r=1`, target
class `1 mod 5`, and `x=2n+1` with `3|n`.
The powers `1,2,4,3` check the primitive-root condition;
the target is a unit modulo five and `x=1 mod 3`.
Thus all the displayed source hypotheses hold.

But every admissible predecessor supplied with at most one odd
step is at least `2n+1`. Indeed
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_index|L827]]
applies to any inverse word with one-count `a<=1`, since
`3^a|n`, and gives `z>=2n+1>n`.
This covers arbitrarily many inverse even steps. The source's
residue conclusion is compatible with this growth; its hypotheses
do not license adding a smaller-height conclusion.

For `n=1 mod 3`, even the source's starting-value hypothesis
fails at `x=2n+1`: this endpoint is divisible by three and
has only even inverse branches. The merger account instead
records `T^3(4n+1)=T(n)` for odd `n`. A least H1 seed cannot
be `2 mod 3`, since it would have a smaller odd predecessor;
thus `4n+1` is a ternary unit on the remaining least-seed
candidates. This repairs the source domain, not its missing
height conclusion. L827 also applies to this companion.

Thus the `3|n` example is a valid residue-access application
whose transfer to the G1 consumer's required height decrease
fails. The separate `n=1 mod 3` class needs a different endpoint
before that source theorem can even apply.

## What a useful extension must supply

The actual operation

```text
n=60 mod 81,   m=(64n-33)/81<n
```

uses four inverse odd steps from `2n+1`. Under the first-gap
guard it gives a smaller merger, for example
`492783 -> 389359`. Its inverse odd depth exceeds `v_3(492783)`.
It is derived directly in the linked merger account, not from
the source's residue theorem.

L827 requires the odd depth of any smaller inverse through this
companion to exceed `v_3(n)`. This is only a necessary condition.
[[theory/g1_tower/L828_single_run_companion_cover_bound/_index|L828's single-block bound]]
also shows that allowing arbitrarily large inverse odd depth in
one block leaves most seeds in every finite binary cylinder
uncovered. A useful new source construction must control ordinary
height and its availability on the full natural H1 tail, with
actual integral branches. Residue access alone supplies neither.

This source screen and its composition are author-recorded by
Plasma AI. No source standing is promoted and no G1 kill is
asserted. The next discrimination is a height-controlled,
H1-dependent inverse construction, not a broader residue search.

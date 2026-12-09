---
name: theory/g0_cycles/L2301_pair_norm_gap_supplier
desc: "A literal rational cycle refutes selecting a strict odd-pair value or two distinct odd-pair norms less than two apart."
tags: []
sources: []
id: "L2301"
statement: "For every primitive positive literal rational 3x+1 odd cycle with minimum above one, the family of all ordinary odd-state pair differences contains either a nonzero value of two-prime norm below one, or two nonzero values whose distinct two-prime norms differ by less than two. All periods and positive literal exponents are included, without assuming a proper rational denominator."
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T03:35:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2301_pair_norm_gap_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2301_pair_norm_gap_supplier/_refutation|_refutation]]: Exact reconstruction of the pair-gap counterexample and the scope of the surviving larger-family selectors.

[[theory/g0_cycles/L2301_pair_norm_gap_supplier/evidence/_index|evidence/]]: Exact full-pair gap refutation, aligned-unit block obstruction, cyclic boundary identities and literal integer controls.

***

The assertion is false. The held exponent word P defines a primitive
positive literal rational cycle with period 306, exponent total 485,
minimum state in $(1735,1736)$ and a 476-bit reduced denominator. Every
ordinary pair difference is nonzero. Its smallest two-prime norm lies
in $(6.438,6.439)$, and the smallest gap between distinct pair norms lies
in $(2.739,2.740)$. Thus neither alternative holds.

The complete finite refutation is in [_refutation.md](_refutation.md).
This is author-recorded, tier 0. It refutes a rational supplier, not
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the integer-cycle target]].

The distinction from
[[theory/g0_cycles/L2300_distinct_small_norm_supplier/_index|L2300]] is
essential: the present family contains only odd-state pair differences,
and tests a difference of norms rather than a sum. The broader close-gap
supplier that also admits canonical annular triangles remains open on
the [[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|whole-target sketch]].
The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/cyclic_blocks|cyclic-block analysis]]
explains why neither adjacent increments nor all ordinary pairs can silently
replace that larger family.

## Why the proposed supplier would have sufficed

For $z\ne0$ set $N(z)=|z||z|_2|z|_3$. Write two actual pair values as
$v/d,w/d$, where $d$ is prime to six. Put
$A=\operatorname{strip}_{2,3}(v)$, $B=\operatorname{strip}_{2,3}(w)$,
$u=|v|/A$, $f=|w|/B$. The signed integer-coefficient combination

$$
\operatorname{sgn}(v)f(v/d)-\operatorname{sgn}(w)u(w/d)
=uf(A-B)/d
$$

is nonzero when $A\ne B$. Both $A$ and $B$ are odd, so its norm is at
most $|A-B|/(2d)$. A strict gap below two would therefore produce an
actual nonzero value of norm below one. That is impossible if all source
states are ordinary integers. This explains the sufficient implication;
it does not supply the false uniform premise.

## Verification

Run the default exact replay, including the cyclic-block tests and four
integer controls:

```
uv run --no-sync python -O wiki/theory/g0_cycles/L2301_pair_norm_gap_supplier/evidence/main.py
```

Zero is never counted as a certificate. No finite search bound is used
to infer a statement about all integer cycles.

## Roadmap

The stated refutation of the odd-pair norm-gap supplier is closed at author standing (tier 0; no independent review or Lean formalization). Resolving the broader close-gap supplier admitting canonical annular triangles in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|the whole-target unit-selection sketch]] remains open.

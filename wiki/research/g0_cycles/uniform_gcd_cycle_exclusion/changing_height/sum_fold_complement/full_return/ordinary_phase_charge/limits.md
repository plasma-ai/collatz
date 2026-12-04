---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/limits
desc: "Exact limits of symmetry, return balance and proposed retirement of complete ordinary transport."
tags: []
sources: []
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:35:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/limits

***

## Tested symmetries do not retain both conductor cancellations

The exact rational-source identity tests retain three counterexamples in
`evidence/assets/identity_failures.json`. For H=3,
alpha=(2,5,1,6,7,7,7), flags={1,3,4,5,6}, reversing both word and flags
loses unsigned factor 29: the actual sum denominator changes from
1184818489 to 34359736181. Here D=34359736181 and M=34359740555,
and both signed cancellations are one. Rotation or a half-swap cannot
restore the lost reduced denominator.

The retained reflected-flag example loses signed factor 11 and gains
factor 5; the height/flag example loses factor 13. The evidence recomputes
the original and proposed full unsigned and signed numerators. An optional
deterministic sample tests 5931 reversals, 141 eligible reflections and
2534 height/flag changes among 5982 sources. These are bounded observations, not an exhaustive
inventory of all complete-source replacements.

Negation also changes the forcing sign:

$$W'=\varepsilon(3W-c)/2^\alpha\quad\Longrightarrow\quad
(-W)'=\varepsilon(3(-W)+c)/2^\alpha.$$

A constant translation Wtilde=k-W restores the original rule only if
2c=(3-epsilon*2^alpha)k at every step. It fails when the signed powers
vary. A state-dependent construction with its costs remains undecided.

## Why global word transport is not retired

A successful complete forcing-one replacement is another positive ordinary
cycle. That is the descent's intended output, not an obstruction to its
existence. A universally descending rule on every nonempty changed-forcing
class is impossible if it preserves the class and nontriviality: its least
member could not descend. This only rules out that universal extension.
It does not rule out a forcing-one argument using an integer gap, as the
normal-run and actual-maximum deductions demonstrate at their stated scope.

Counting candidate words and dividing by the conductor modulus gives an
expected-count heuristic. It is not an upper bound on admissible words and
does not imply that only an identity can realize a selector. Fixed-window
rigidity constrains only its stated clocks, complement and parity. Neither
argument proves that a global completion is equivalent to the uniform
valuation bound or the primitive sum high-letter bound.

The simultaneous full-word construction therefore remains open. Its exact
remaining input is a source-conditioned forcing-one residue path with both
complete numerators, all original ordinary phases, and smaller original rank.
A unit commutator, small fixed residue model, free lattice solution or local
integer grid alone does not supply that path. Their precise retained failures
continue to apply, without being promoted to a universal impossibility.

## Scope of the ordinary-charge repair

The discrete phase and pair-maximum estimates recover information lost by
raw gain balance, but do not erase the terminal correction. On a repeated
sum, every actual pair has a complete expanding group or a positive flagged
provisional mean. Local forcing-one controls realize both at actual height.
The missing input is an inequality coupling their net gain to the same full
unsigned and signed conductors, or a complete ordinary replacement.

On a primitive sum, no second actual row exists. Taking two rational copies
cannot create the positive ordinary phase spacing needed by L2375. Primitive
Gap A remains separate. Neither a finite census nor a sum identity restated
as a charge resolves it. The uniform valuation and high-letter alternatives
remain open and are not claimed to be strictly weaker than E_min.

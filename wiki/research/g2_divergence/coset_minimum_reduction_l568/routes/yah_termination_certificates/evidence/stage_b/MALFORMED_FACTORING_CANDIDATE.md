---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/MALFORMED_FACTORING_CANDIDATE
title: Candidate all-string factorization lemma for the 223-rule system
desc: |
  The arbitrary-string factorization argument (candidate) — controller
  uniqueness and delimiter preservation reduce malformed strings to
  audited intervals; interval isolation is named the unaudited weakest
  step.
tags: []
sources: []
created: 2026-07-31T11:31:03Z
updated: 2026-07-31T11:31:03Z
---

# Candidate all-string factorization lemma for the 223-rule system

***

**Status: candidate proof awaiting independent adversarial audit.** This is a lead artifact, not a result of record.

Let R be the exact rule list in `compact_typed_rules.json`. Let A be the generalized round system whose states are

    (d, w, c),

where `d in {1,2}`, `w` is any finite ternary word (leading zeros and the empty word allowed), and `c` is the nonnegative integer represented by a finite little-endian binary word padded to the fixed head width (at least eleven bits). A delta-branch appends `1` or `01` according to d, performs the unique canonical division by `2^(1+delta)`, continues only when the quotient is odd, and applies the exact `+581`/conditional `-1419` capital update.

## Claim

R is terminating on all finite strings if and only if A has no infinite path. In particular, an all-string SRS termination certificate for R cannot be defeated by a malformed-string infinite rewrite that has no arithmetic meaning.

## Reverse implication

An infinite A-path chooses delta and the unique accepting carry at each round. Expanding each macro by the finite local rules gives an infinite R-rewrite from the corresponding boundary string. This direction is immediate from the macro-step lemma and the typed handoff smoke.

## Forward implication

Every R-rule contains exactly one controller symbol on each side. Thus the number of controllers in a finite starting string is invariant and finite. The marker counts for `L,R,C,E` are separately invariant. These facts hold rule-by-rule, not heuristically (`static_rule_audit.json`, 223/223 rules).

Controllers cannot cross: every movement rule swaps a controller with one data/marker symbol, never another controller. Their left-to-right order is invariant. Ignoring the round edge `S_d -> B(d,delta)`, every controller phase has a finite measure:

- B moves strictly right through a finite ternary block;
- K and BACK move strictly left;
- H moves strictly right;
- fixed-constant add/sub heads increase their position index;
- residual carry/borrow heads move strictly right through a finite counter word.

No phase duplicates data without simultaneously advancing a finite index or reaching the end marker; one addition may extend the counter by one bit, then turns to BACK. Therefore, if an R-rewrite is infinite, round choices occur infinitely often. By finiteness of the controller set, some one controller performs infinitely many round choices.

For that controller to return from one `S_d` choice to the next, the literal rule contexts force the intervening substring shape. The choice requires `L S_d`. B can reach its append rule only across a word in `{0,1,2}*` followed by R. K can reach its initialization rule only by traversing that same word back to L. H then consumes exactly the appended ternary word and can pass R only at remainder zero. An odd accept can proceed only when C is immediately to its right. The capital head can return as BACK only after an exact successful add/subtract; BACK can recreate S only after crossing a binary counter word, C, R, and the emitted ternary word back to L. Any alien marker, digit kind, or other controller in this interval blocks the phase. Hence every completed round of this infinitely active controller is an exact A-transition.

Extra context outside the forced interval is inert for this projection. An absent/end-short counter can only remove a transition by blocking; it cannot create one. A zero/empty ternary input is harmless: after the plus deposit its first successful quotient is positive and lies below the new `3^D` modulus. Leading zeros on either tape do not change the represented integers. Other controllers cannot mutate the active interval without entering it, which would block the active controller and contradict infinitely many completed rounds.

Thus the selected controller projects to an infinite A-path, proving the forward implication.

## Refutation attempts

1. **Two-controller interference.** Impossible without a controller-controller rule; none exists, and order is invariant.
2. **Auxiliary-only infinite rewrite.** Each phase has the directional/index measure above; a finite string has finitely many controllers.
3. **Wrong-carry loop.** Nonzero remainder has no R-rule. All 11,752 registered wrong branches stopped in literal execution.
4. **Counter underflow loop.** Borrow at E has no rule. Underflow mutates low bits and then stops; it never returns BACK.
5. **Marker fabrication.** Marker multiplicities are invariant in all 223 rules.
6. **Zero/empty input.** It enters the positive canonical cone after one successful plus round, so it enlarges initial states but not transition semantics.

## Residual risk

The interval-isolation paragraph is the highest-risk logical step and has not had an independent reader. A hostile audit should try to exhibit a finite string with two controllers whose rewrites alternately modify one forced interval without crossing, or a phase cycle avoiding `S_d`; either witness refutes the claim. The syntactic audit rules out the obvious forms but is not a formal termination proof of the auxiliary union.

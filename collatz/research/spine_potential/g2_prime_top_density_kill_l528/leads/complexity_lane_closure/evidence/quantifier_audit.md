---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/complexity_lane_closure/evidence/quantifier_audit
title: "P5 F1 quantifier audit"
desc: |
  Quantifier-level audit of the complexity-cap / stratum-kill equivalence
  (tier-0 lead, no promotion): both directions written with explicit
  quantifiers against the filed firing condition and the live ledger rows.
tags: []
sources: []
created: 2026-07-31T02:39:05Z
updated: 2026-09-17T15:18:18Z
---

# P5 F1 quantifier audit

***

This is an audit of a tier-0 lead, not a tier promotion.

Recorded wall interval from frozen `PRECOMMIT.md` through verdict write:
145.744 seconds, below the 60-minute dispatch bound.

## Verdict

**PASS on the stated equivalence.**  No occurrence of “some K” is changed to
“infinitely many K” or “for all K.”  The equivalence is a direct
vacuous-or-contradiction identity once the filed firing condition is written
with explicit quantifiers.

Two notation/scope qualifications should travel with any filing:

1. state the cap as the direct strict inequality
   `Phi(p_w(K)) < 2^K+2`, or define the discrete generalized inverse;
2. quantify a fixed envelope `Phi` (or quantify the actual envelope together
   with each realization), rather than an unspecified “envelope class.”

Neither qualification changes the quantifier strength.  The wider rhetoric
that this “permanently” rules out every complexity proof is a route-pricing
judgment, not a theorem: a structural complexity theorem about all words in a
stratum may be strictly stronger than the kill and still be a possible proof.

## Exact quantified propositions

Fix a word stratum `S` and a nondecreasing function
`Phi : N_0 -> R`.  Let `R_Phi(w)` mean:

> there exists a positive integer whose shortcut-`T` orbit has parity word
> `w`, has pairwise distinct values, and satisfies
> `x_n+1 <= Phi(n)` for every `n`.

The **stratum kill** is

```
KILL(S,Phi) :  forall w in S, not R_Phi(w).
```

The F1 **realized-word cap** is

```
CAP(S,Phi) :
  forall w in S,
    R_Phi(w) ->
      exists K >= 1, Phi(p_w(K)) < 2^K+2.
```

The filed firing condition is

```
FIRE(S,Phi) :
  forall w in S,
    R_Phi(w) ->
      forall K >= 1, 2^K+2 <= Phi(p_w(K)).
```

Thus, under `FIRE(S,Phi)`,

```
CAP(S,Phi) <-> KILL(S,Phi).
```

This is the exact proposition F1's prose abbreviates.

If an envelope family `E` is intended instead, the clean uniform statement is
obtained by replacing `R_Phi(w)` with a predicate on pairs `(w,Phi)` and
quantifying `Phi in E` in all three displays.  It remains the same logic.
What is not valid without further choices is to use an existential envelope
in one display and a universal envelope in another.

## Both directions

### Kill implies cap

Assume `KILL(S,Phi)`.  For each `w in S`, the antecedent `R_Phi(w)` in
`CAP(S,Phi)` is false.  Hence its implication is true.  No K is selected:
the existential lies inside a false-antecedent implication.  This is the
vacuity direction.

### Cap implies kill

Assume `CAP(S,Phi)` and suppose for contradiction that `R_Phi(w)` holds for
some `w in S`.  CAP supplies **one** integer `K>=1` with

```
Phi(p_w(K)) < 2^K+2.
```

FIRE applies to the same realization and the same K, giving

```
2^K+2 <= Phi(p_w(K)).
```

Contradiction.  This direction uses one K only.  There is no cofinality,
monotonicity in K, or infinitely-many-K step.

## Inverse notation

For a nondecreasing discrete `Phi`, define

```
T_Phi(y) = min {n in N_0 : Phi(n) >= y},
```

with `T_Phi(y)=infinity` if the set is empty.  Then for integer `p`,

```
p < T_Phi(y)  iff  Phi(p) < y.
```

Consequently F1's displayed
`p_w(K) < Phi^{-1}(2^K+2)` is correct under this convention.  Using an
unannounced analytic inverse for a merely nondecreasing function is
unnecessary ambiguity; the direct inequality is safer.

## Imported rows and hypothesis check

- **L260(T1), proved tier 0:** length-K parity words correspond bijectively
  to residues modulo `2^K`.  In the firing proof, two equal length-K factors
  at positions `i<j` therefore give `2^K | x_j-x_i`.
- **L29(i), proved, tier 0 as read by this audit:** an unbounded positive
  charter-map orbit tends to infinity and has pairwise distinct values.  On
  the divergent residual class, the elementary charter-to-shortcut
  subsequence bridge transfers distinctness to the shortcut orbit.  Outside
  that class, pairwise distinctness must remain an explicit hypothesis of
  `R_Phi`.  The live tier is read at the card.

No stronger clause of either row is used.  In particular, L260's periodic
sign theorem and L29's omega-limit claims do not enter.

## Scope of what passed

The audit verifies only the logical pricing identity for a fixed stratum and
its actual envelope(s).  It does not verify that a proposed structural
complexity bound holds, that every residual word shares one envelope, or that
the pricing identity itself closes the G2-prime door.

---
name: theory/g0_cycles/shifted_gcd/L2771_three_class_crossing_closure/_refutation
title: "Three-class guarded first-crossing closure is false"
desc: "Author-recorded refutation of L2771."
tags: []
sources: []
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# Three-class guarded first-crossing closure is false

***

The five witnesses in `guarded_crossing_returns.json` retain full ordinary
input cylinders, physical words and endpoints. Four start in residual
cylinder 23 at S(5,8048) and have new first crossings:

| Rows | First crossing |
|---|---|
| 100 | S(6,92583) |
| 102 | S(6,89738) |
| 102 | S(6,89658) |
| 102 | S(7,745018) |

The fifth witness recovers the known 67-row crossing at S(5,11176).
The separate replay verifies the original 90-bit input domain, every exact
ordinary numerator row, equal clocks, every intermediate canonical signature,
and absence of every stated guard. None of the four new targets belongs to R.
All four witnesses strictly decrease the physical maximum over their entire
input cylinders, so they refute closure of the class set, not the guarded
maximum inequality.

The two stronger ordinary inputs retained in `predecessor_witnesses.json`
are respectively

    6206785033584030972535708559816802576738055358701560074971324634539142,
    549719309843340929233022732714132556957262886917119501294020107258733702.

They use the same two 102-row domains and words leading to S(6,89658)
and S(7,745018). Every value on both paths lies in {0,2,3,8} modulo
nine and is coprime to five. By the direct predecessor construction of
L2773, each starting value admits an infinite positive ordinary past.
These additional conditions therefore do not repair the finite-path claim.
This strengthening is separate from the basic counterexample and does not
assert a common bounded cyclic history.

L2772 excludes S(6,92583) and S(6,89738), so those two new targets can
be absorbed. The other two targets have complete forced reductions

    (6,89658) -> (7,789847) -> (7,803456),
    (7,745018) -> (7,1117527) -> (6,209536).

Their heads are unresolved. The failed claim does not rule out a return rank
on the entire first return to an original root, allowing intermediate new
classes. That is the precise remaining supplier.

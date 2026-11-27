---
name: theory/g0_cycles/L2634_free_closing_window/_proof
desc: "A proper source window with a free closing exponent has an exact finite source-valued return criterion, without a density restriction. Argument and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2634_free_closing_window/_proof

***

A word's carry uses all prefix sums preceding its letters, and therefore
does not use its last exponent. Its rational fixed point is b*r/Delta'.
Since b and r are positive, positivity is equivalent to Delta'>0. Initial
integrality is equivalent to Delta' dividing b*r. The rotated carry formulas
and dyadic recurrence propagate that integrality, make every phase odd,
and establish the exact exponent word. The integer initial state is at
least one, so Delta'<=b*r and the bound on k follows. A return after t
literal steps has primitive period at most t, proving the rank decrease.

The actual source arc gives

```text
b*r = 2^(S+e_(j+t-1))*x_(j+t)-3^t*x_j.
```

Subtracting Delta'*x_j and cancelling the unit 2^S modulo the odd Delta'
gives the source-valued criterion in the statement. This neither presumes
target integrality nor proves that some nonfixed target is admitted.

A literal success with coprime source counts uses b=5 and

```text
e=(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5),
x=(187,283,427,643,967,1453,1091,1639,2461,
   1847,2773,2081,781,587,883,1327,1993).
```

The counts are (17,27). Keeping the first two ones and closing with three
gives (19,31,49), whose word is (1,1,3). All rows have forcing five, the
period decreases to three, and the density changes from 27/17 to 5/3.
Both normalized minima exceed three. This proves that the operation can
escape the formal fixed-density obstruction. It supplies no ordinary
force-one existence theorem. The least changed-forcing controls have no
nonfixed admitted window.

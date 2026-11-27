---
name: theory/g0_cycles/L2498_rational_fixed_count_descent/_refutation
desc: >-
  Argument and scope for L2498.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# theory/g0_cycles/L2498_rational_fixed_count_descent/_refutation

***

Take the word

```text
(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5).
```

Its unit source has minimum 187/5 and maximum 2773/5, and
D=5077565. Every positive literal source of reduced denominator five
has values a_i/5 with odd positive a_i coprime to five. Its next
numerator is uniquely

```text
a_next=(3*a+5)/2^v_2(3*a+5).
```

A strictly smaller maximum would put every numerator at most 2772.
The retained checker enumerates all 1109 odd a in [1,2772] coprime
to five, follows this deterministic map for seventeen steps, and
finds no primitive return of exponent sum 27 in that height window.
It rejects an earlier repeat and an excursion above the window.
Every qualifying cycle would have supplied a starting numerator in
this list; hence the finite exhaustion proves the asserted absence.

As an additional exact domain check, the window [1,3397] has 1359
admissible starts and exactly two such cycles up to rotation, with
numerator ranges [187,2773] and [347,3397]. Their unit sources are
the literal return pair retained with L2499. The physical offset-five
cycles remain valid integer controls. All of this is author-checked
finite computation, not an independent verification tier.

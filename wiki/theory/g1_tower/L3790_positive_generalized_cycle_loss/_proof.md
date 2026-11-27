---
name: theory/g1_tower/L3790_positive_generalized_cycle_loss/_proof
desc: A positive seven-edge generalized integer cycle based at one forces separated loss slopes above 8.8.
tags: []
sources: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T17:48:59Z
---

# theory/g1_tower/L3790_positive_generalized_cycle_loss/_proof

***

Take the following ordered edges, defining C=2^K n-3^D m.

| m | n | D | K |
| ---: | ---: | ---: | ---: |
| 1 | 173 | 11 | 10 |
| 173 | 475 | 76 | 119 |
| 475 | 119 | 53 | 86 |
| 119 | 53 | 51 | 82 |
| 53 | 17 | 16 | 27 |
| 17 | 7 | 32 | 52 |
| 7 | 1 | 67 | 109 |

Each C is positive, odd and not divisible by three; the exact values are
retained in the linked evidence. Write P for their product. Direct integer
arithmetic gives sum K=485, sum D=306 and

```text
2^(99*485)>P^100 2^(880*7).                          (1)
```

Taking logarithms of (1) and dividing by 700 proves the mean exceeds
44/5. Composition of the exact integer edges gives a row with final value
2^485, source one, decreasing ternary phases with gaps D and increasing
binary phases with gaps K. Odd joining banks give every exact binary
prefix valuation. After r repetitions the clock is 485r, term count 7r,
coefficient product P^r, and endpoint one. Divide any proposed bound
R<=A(7r)+B(1) by 7r and let r tend to infinity to obtain A>44/5.

The checker recomputes C from the table, verifies (1) as integers and
reconstructs repeated whole rows. No floating logarithm is needed for
the assertion. No complete Collatz stretches have been assigned to the
generalized edges, so no orbit-cycle assertion follows. The calculation
and its repetition argument have author standing only.

---
name: theory/g0_cycles/L8664_short_boundary_sign/_refutation
desc: A complete capped word has two genuine integer boundary paths at 41 but a rational fixed point above 5361.
created: 2026-10-28T05:01:44Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L8664_short_boundary_sign/_refutation

***

For [[theory/g0_cycles/L8664_short_boundary_sign/_index|L8664]], take
the word P, then 118 ones, then 139 twos, then T, where

```text
P=(2,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,
   2,1,2,1,1,1,1,1,3,1,1,1,4,2,2,4,3,1,1),
T=(5,2,3,3,2,2,3,2,2,2,3).
```

It has K=306 and E=485. Exact substitution gives every ceiling cap,
all rational phase values greater than one,
143790<B<143791 and 5361<xi<5362. Thus b=29 and h=11. Exact modular
inversion gives

$$
\xi\equiv41\pmod{2^{29}},\qquad
\xi\equiv41\pmod{3^{11}}.
$$

The least nonnegative simultaneous representative is 41, below xi.
These strict rational inequalities and congruences are directly
reconstructed from the word by the owner's
[[research/g0_cycles/shared_integer_values/literal_matching/evidence/_index|evidence entry point]].

P is the first 38 exponents of the actual odd orbit from 41. Starting
at the endpoint 41 and applying the reversed T predecessors gives
positive odd integers prime to three at every row. Thus both ends are
actual integer paths with the same anchor. They do not supply the
proposed middle: the actual forward orbit first differs from the word
at exponent 39.

The least residue at the full precision 2^486 is greater than xi.
The first binary precision at which the residue exceeds xi is 62.
Consequently this example refutes the short observation, not the full
word sign. Companion constructions at seeds 41 and 71 in cells
(306,485) and (971,1539) give the same distinction; their complete
constructors are retained with the evidence.

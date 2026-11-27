---
name: theory/g0_cycles/L2688_least_source_rounded_u_relaxation/_refutation
desc: "A globally least forcing-14753 cycle satisfies the ordinary-S and rounded crossing-size relaxations but has an empty half cell."
tags: []
sources: []
created: 2026-10-27T15:35:48Z
updated: 2026-10-27T15:35:48Z
---

# theory/g0_cycles/L2688_least_source_rounded_u_relaxation/_refutation

***

## Exact source

Take prime forcing f=14753 and the word

```text
e=(1,1,1,1,1,1,1,1,1,2,4,1,2,2,3,3).
```

Starting at X_0=37471 gives the ordinary positive phases

```text
(37471,63583,102751,161503,249631,381823,580111,877543,
 1323691,1992913,1498373,281867,430177,326321,248429,95005).
```

Each equation 3X_i+14753=2^e_i X_(i+1) holds with odd X_(i+1),
including the seam. All sixteen phases differ and are coprime to f.
Here (t,a)=(8,13), D=1631 and M=14753. The unit-normalized data are

```text
h=(-5,-5,-4,-1,-1,0,1,3), alpha=(1,2,4,1,2,1,1,1),
S=(171,273,213,41,63,48,73,111),
f*U=(-124619,41743,145643,41139,69085,55502,83253,117503).
```

Thus min x=37471/14753>1 and min abs(U)=41139/14753>1.
At H=0 the absolute U is 55502/14753>2. The only half crossing is
phase zero, with H=5 and abs(U)=124619/14753<9=b(5).
The second half repeats these absolute quantities. Nevertheless every
U_i has denominator 14753: the full ordinary-U premise is missing.

## Leastness among all non-fixed ordinary cycles

For a forcing-coprime positive cycle with K odd steps and total A,
its reduced unit denominator is f, so f divides 2^A-3^K. Positivity
and X_i>=1 also imply

```text
3^K < 2^A = product_i(3+f/X_i) <= (3+f)^K.
```

The finite integer check over 1<=K<=15 and all A in that interval
contains no cell with f dividing 2^A-3^K. This is an exhaustive cell
check, not a search over selected source words.

The number 14753 is prime, as trial division through its integer square
root verifies. Forcing-coprimality is preserved along a closed cycle,
since gcd(f,6)=1. A cycle not coprime to f therefore consists entirely
of multiples of f and scales to an ordinary unit cycle. For every
K<=15 let A_min be the least integer with 2^A_min>3^K. The exact
minimum-phase inequality

```text
(3B+1)^K < 2^A_min * B^K
```

holds for a suitable power of two B<=32. Hence any such unit cycle
has an odd minimum below 32. Iterating each possible minimum for at
most fifteen odd steps, stopping on a smaller value or its first return,
finds only the fixed point 1. Thus no non-fixed ordinary forcing-14753
cycle has smaller primitive odd period than sixteen. No least-rank
claim is made.

## Empty half cell

The checker enumerates all binomial(12,7)=792 positive words v of
length eight and total thirteen. None has 1631 dividing
14753*rho(v). Independently it enumerates all 389 legal strip words
q; none has D dividing f*N(q). The two checks use different finite
domains and exact integer arithmetic.

All the proposed hypotheses hold and the conclusion fails. This does
not refute the ordinary-unit implication: the source forcing is 14753
and its normalized U is nonordinary. It does refute replacing the
complete U lattice by these size and rounded-crossing consequences,
even after imposing genuine global period leastness.

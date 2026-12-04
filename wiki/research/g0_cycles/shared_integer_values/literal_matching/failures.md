---
name: research/g0_cycles/shared_integer_values/literal_matching/failures
desc: Exact failure witnesses for local congruence, stopping-time ranks, periodic shifts, block compensation and greedy remainder deletion.
created: 2026-10-28T05:01:44Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/shared_integer_values/literal_matching/failures

***

The live graph uses odd integers n>=5 prime to three and edges
3n+1=2^e m+R with 0<=R<2^e and R divisible by nine. Its complete
matching is retained in
[[theory/g0_cycles/L8666_mod_nine_floor_cycles/_index|N9]]. The
following failures limit specified suppliers; none refutes N9.

## A single ternary digit is insufficient

Requiring only R divisible by three admits the closed path

```text
(31,47,71,107,161,121,91,137,103,155,233,175,263,395,593,445,167)
```

with exponents

```text
(1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,4).
```

It has positive gap and every cap. All values are odd and prime to
three. Its only nonzero remainder is six at
3*167+1=16*31+6. This actual connected integer matching motivates
testing the stronger remainder condition modulo nine.

Six concrete one-jump returns have sixteen ordinary rows followed by
the displayed closing row. Each has K=17, E=27 and a rotation satisfying
all caps. The table is a collection of exact witnesses, not an
exhaustive classification.

| source | last literal value | closing exponent | closing remainder |
| --- | --- | --- | --- |
| 31 | 167 | 4 | 6 |
| 41 | 445 | 5 | 24 |
| 47 | 251 | 4 | 2 |
| 55 | 593 | 5 | 20 |
| 83 | 445 | 4 | 8 |
| 125 | 167 | 2 | 2 |

All six fail the mod-nine condition. Their actual integer trajectories
and every closing remainder are reconstructed from these inputs.

## Ordinary stopping time is not a rank

The allowed mod-nine edge 443 to 41 has e=5 and R=18. The ordinary
odd stopping times to one are 17 and 40, respectively. A larger graph
therefore cannot inherit a decreasing rank merely from convergence
of its vertices in the ordinary map.

Every nonliteral mod-nine edge has e>=5, since its positive remainder
is a multiple of 18. Such an edge necessarily has n>5 and drops by a
factor greater than ten: m<=(3n+1)/32<n/10. That estimate alone does
not compensate the preceding ordinary stretch.

## Fixed-period shifts do not supply the gap inequality

[[theory/g0_cycles/L8663_periodic_shift_obstruction/_index|L8663]]
excludes H(n)=log_2(n+alpha_(n mod M)) for every fixed M when it is
required to satisfy e-log_2(3)<=H(n)-H(m) on every literal edge.
The obstruction already uses arbitrarily large actual positive
integer edges prime to three.

A shift depending on the whole word has the exact choice alpha_i=-xi_i:
2^e_i(m-xi_(i+1))=3(n-xi_i). Its positive logarithmic domain requires
n>xi_i, the very source sign being sought. At an integer cycle the
logarithm is singular. Thus this choice does not repair the missing
inequality.

## Positive block offsets survive a nonliteral jump

An ordinary block ending at a single nonliteral edge has
m_next=a m+beta with a=3^K/2^E and
beta=(C-R 2^S_(K-1))/2^E. The proposed bound beta<=0 is false even
when the block has positive gap and every cap. Starting from 131071,
take sixteen literal exponent-one steps to 86093441, then use

$$
3\cdot86093441+1=2048\cdot126113+900.
$$

The word is 1^16,11, its gap is D=5077565, and
beta=70026691/134217728>0. All values are odd and prime to three,
and 900=18*50<2048. Its endpoint is below its source, so it is not
a counterexample to capped descent.

For several blocks, closure would require m=A m+B, with A the product
of the block multipliers and B their ordered weighted offset sum.
When A<1, a positive source needs B>0. Excluding that sign using
complete cyclic structure remains open; the failed blockwise bound
does not supply it. Even a proof for cycles with a nonzero remainder
would leave the all-zero branch.

## Greedy deletion breaks the backward matching

The exact allowed path is

```text
1573 --e=4,R=0--> 295 --e=1,R=0--> 443 --e=5,R=18--> 41.
```

Setting its last remainder to zero replaces 443 by 437. The preceding
exponent-one predecessor then becomes 291, divisible by three and
without any ordinary predecessor. The entire literal backward word
from 41 would start at 4655/3, not an integer.

For a fixed target m, allowed predecessors have the form
(2^e m-1)/3+6t, subject to the finite remainder box and primality to
three. Minimizing t at one row need not preserve the preceding rows.
Changing several remainders, the target or an exponent is still a
possible operation, but requires its own proof of closure and of a
decrease in one fixed maximum rank. No such literal recurrent-component
supplier is constructed here.

The
[[research/g0_cycles/shared_integer_values/literal_matching/transport|global bounded-cost recurrence]]
is the tested repair: it retains every intermediate integer instead
of performing a greedy deletion. All displayed witnesses are rebuilt
by the
[[research/g0_cycles/shared_integer_values/literal_matching/evidence/_index|evidence entry point]].

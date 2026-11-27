---
name: theory/g0_cycles/L2442_one_defect_two_run_exclusion/_proof
desc: "A common-source terminal modulus, a maximum-to-minimum comparison, and seven exact residual exponent pairs."
tags: []
sources: []
created: 2026-10-27T13:56:00Z
updated: 2026-10-27T13:56:00Z
---

# theory/g0_cycles/L2442_one_defect_two_run_exclusion/_proof

***

Suppose such a source exists. Its presented totals are

    K=2r+3s,     A=3r+5s,     Lambda=A log2-K log3>0.

It is nontrivial, since its word contains an exponent one. The local
evidence directly iterates every odd integer from 3 through 65535
until it drops below its start. Thus its minimum m is at least 65537.
If the presentation repeats, its primitive period is at most K, so
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|the
all-cycle minimum bound]] still gives

    m<(2^18433/3) K^(17/3).                         (1)

Take x_0 just after the final Q and before the P run. All P and P'
block endpoints increase. Within P the only intermediate state exceeds
its start; within P' that state is (3x+1)/4>3x/4. Within Q the first
two states exceed its start, and its endpoint (27x+23)/32 is smaller
than its start for x>23/5. Every Q endpoint decreases toward x_0.
Consequently

    m>3x_0/4.                                     (2)

The exact Q identity is

    5Q(x)-23=(27/32)(5x-23).

Applying it through the terminal Q^s run, with both endpoints ordinary,
gives 27^s dividing 5x_0-23. This is a positive integer. Combining
(1) and (2),

    27^s<=5x_0-23<(20/3)m<2^18435 K^(17/3).        (3)

Put a=9/8 and b=27/32. The conductor condition is a^r b^s<1.
The exact comparison 9^3 27^2>8^3 32^2 implies r<3s/2, hence K<6s.
As 3^2>2^3, the left side of (3) exceeds 2^(3K/4).
For K>=32768,

    (3/4)K>18435+(17/3)log_2 K.

It holds at 32768 because its sides are 24576 and 18520; its
difference is increasing thereafter, using log2>2/3. This contradicts
(3). Therefore K<32768.

## The finite remainder

In the coordinate u=x+5 the three block maps are

    P:u->a u,     P':u->a u+1/4,     Q:u->b u+3/2.

Thus at the original boundary, writing d=1-a^r b^s=1-exp(-Lambda),

    x_0+5=[(1/4)a^(r-i-1)b^s+(48/5)(1-b^s)]/d
          <197/(20d).                             (4)

The strict inequality uses a^(r-i-1)b^s<a^r b^s<1.
Since x_0>=65537 and 197*6600<20*65542, (4) implies
d<1/6600 and

    0<Lambda=-log(1-d)<d/(1-d)<1/6599<1/6500.       (5)

In particular A=ceil(K log_2 3). Exact rational intervals for log2
and log3 enumerate every 1<=K<32768 satisfying (5). They leave:

| K | A | r=5K-3A | s=2A-3K | upper integer bound on 5x_0-23 |
| --- | --- | --- | --- | --- |
| 13606 | 21565 | 3335 | 2312 | 330239 |
| 14271 | 22619 | 3498 | 2425 | 466862 |
| 14936 | 23673 | 3661 | 2538 | 796348 |
| 15601 | 24727 | 3824 | 2651 | 2706899 |
| 29872 | 47346 | 7322 | 5076 | 398199 |
| 30537 | 48400 | 7485 | 5189 | 615342 |
| 31202 | 49454 | 7648 | 5302 | 1353474 |

For a certified positive lower bound L on Lambda, the inequality
1-exp(-Lambda)>Lambda/(1+Lambda) and (4) give

    5x_0-23 <197(1+L)/(4L).

The table rounds this last upper bound upward. In every row it is
strictly smaller than 27^s, contradicting the same integer congruence.
The evidence certifies all floors, both sides of every threshold test,
and all seven comparisons, not just the displayed candidates.
It uses 120 positive terms of

    log((q+1)/(q-1))=2 sum_(j>=0) 1/((2j+1)q^(2j+1))

at q=3,2; the positive tail is bounded by
2q^2/((241)q^241(q^2-1)). No floating-point rounding enters the scan.
This completes every r,s,i.

## Controls and scope

The four positive comparison cycles for 3x-1 and 5x+1 are checked in
the evidence. They remain cycles. The minimum census, the center 23/5
of Q, and the consumed minimum inequality are specifically for 3x+1.
For example the minus cycle through five defeats the analogous minimum
census. Rational sources do not imply that 27^s divides the positive
ordinary integer 5x_0-23. All endpoints used in that divisibility belong
to the one closed source. H19 nesting, normalized aliases, and arbitrary
finite unclosed continuations are not restricted by this argument.

---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/witnesses
title: Exact original-pair witnesses and control boundaries
desc: Finite ordinary-prefix examples distinguish terminal availability, joint content compatibility, local collapse, and longer reselection.
tags: []
sources: []
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T04:45:00Z
---

# Exact original-pair witnesses and control boundaries

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/evidence/_index|evidence entry point]]
reconstructs all rows from ordinary positive sources, with exact arithmetic.
These are finite histories, not divergent-orbit certificates or cofinal suppliers.

## Free weights and terminal selection

These maxima search all pairs of full-pd cuts of depth at most three,
before the original's first strict descent. Each pair searches every weight
of quality at least one using L10273. The terminal comparison restricts to
eligible positive clearing rows and their balanced terminal phases.

| Original $n$ | Best free $Q$ | Best terminal-phase $Q$ |
| --- | --- | --- |
| 27 | $8192/313$ | $8192/313$ |
| 31 | $1125899906842624/42235291202585$ | $134217728/9329093$ |
| 111 | $268435456/5372161$ | $2097152/52307$ |
| 2815 | $16777216/24067$ | no eligible clearing pair |
| 1109431399 | $64$ | $262144/78421$ |
| 228422086992862187335987 | $256/3$ | no eligible clearing pair |
| 4591 | $4503599627370496/8388995928065$ | $18446744073709551616/2277826986160708537$ |
| 6811 | $2199023255552/411980477$ | $2199023255552/411980477$ |

There are $1501$ eligible pairs, $120158$ searched weights and $9006$
explicit tail checks, in addition to the universal tail proof.
Of these pairs, $369$ have at least one cut outside the positive-clearing bank.

At $n=2815$, cuts $19,24$ have $X=(2855,7229)$,
$s=(12,16)$, and full-pd depths $(3,1)$. Weight $d=5$
gives primitive row $(-11907,-36227)$, precision $25$, and full gcd
$2187$. There is no positive clearing row at any eligible shallow-pd cut.
There is a positive clearing row at cut $12$, landing at one, but that
cut fails the eligibility mask. Thus the assertion is not that the
unrestricted clearing bank is empty.
At $n=1109431399$, cuts $5,9$, weight $5$, give
$(5,-3)$, precision $9$, and gcd $81$.

At $n=4591$, cuts $11,54$, weight $42$, give
$$
(a,b)=(9808108558137,6969883297993),\qquad \nu=53,\qquad g=3725.
$$
This content is prime to six. At $n=27$, cuts $21,53$, weight $24$,
give
$$
(a,b)=(-1201370741631,-2747362064795),\quad
\nu=45,\quad g=124335.
$$
Its quality exceeds eight, while weights $34,35,36$ around
dyadic alignment $35$ all have quality below one. A short alignment
neighborhood fails to optimize this supplied pair.
The old row $(-1,-1)$ can recur: at $n=2815$, cuts $5,14$,
weight $3$, it has quality $128$. Repetition is not an unbounded rate.

## Joint phase and content transport

These are exact specializations of L10275:

| Original and cuts | Required content | Joint weight class | Complete $Q\ge1$ interval |
| --- | --- | --- | --- |
| $27;\ 5,7$ | $r=3,g=5$ | $d=14\bmod36$ | $[-4,9]$ |
| $27;\ 21,53$ | $r=5,g=1535$ | $d=1860\bmod5508$ | $[-24,90]$ |
| $2815;\ 19,24$ | $r=8,g=1$ | $d=1463\bmod4374$ | $[-18,30]$ |

Each class misses its entire interval. The useful weights in the
last two cases have ternary depths four and seven, respectively.
At $n=4591$, cuts $11,54$, keeping $g=3725$ requires
$d=42\bmod740$, hence even $d$; even one ternary digit requires odd $d$.
These two gains cannot occur together on that pair.

L10276 does not assert permanent nonreturn: at $n=27$, left cut $4$
and right cuts $19,36$, weight five at each pair gives common content
five, dividing the intervening deposit $1657705$.
At $n=27$, cuts $1,3$, weight one, simultaneous advancement raises
quality from $2$ to $128/11$. The transport result is not a global
quality monotonicity rule.

## Local reset and fixed-window scope

For L10277's family, the finite panel is $m=6,22,\ldots,246$.
It checks $4224$ weights and the exact full future labels of the four
named cuts, using the proved finite horizon. At $m=22$, all four cuts
are full pd. At $m=230$, their full $D$ values are $4,12,6,14$ at
current depths $1,2,0,1$: uniform full pd over this family is false.

For L10278 the constructed windows are:

| $H$ | Base $m_0$ | $K$ | Raw precision offset $V$ | $C_H$ | Checked exponents |
| --- | --- | --- | --- | --- | --- |
| 5 | 22 | 9 | 10 | $47667200$ | $22,534$ |
| 8 | 38 | 11 | 12 | $3334180413440$ | $38,2086$ |

The complete fresh-maximum threshold searches examine $211917$ weights.
Each window retains four weights giving only the old row. The check tests
the raw valuation bound as well as primitive quality. These finite tests
support the construction's arithmetic; the proof gives the infinite progression.

## Farther pairs remain available

After the failed local advance, choose up to sixteen full-pd cuts of depth
at most three, within time $m+128$, before first descent of $n=2^m-1$.
The panels $m=6,22,38,54$ contain $440$ pairs and $52604$ weights.

At $n=63$, cuts $17,21$ give a new row
$(32805,30437)$, precision $21$, and
$Q=1048576/31621>32$, exceeding the old row's quality.
At $n=4194303$, all fourteen eligible later cuts before first descent
at $54$ are included; cuts $38,45$ give
$$
(a,b)=(85576149553743,85900088234575),\quad
\nu=52,\quad Q=2251799813685248/85738118894159>1.
$$
This is still far below the old quality $2097152$.
The $m=38,54$ panels have no fresh $Q\ge1$, but they are truncated.
No assertion about all later pairs follows.

## Price observation and native controls

The clearing-price scan covers odd $3\le n\le10001$ through repetition
of paired states: $325328$ cuts and $110001$ positive nonintegral centers.
Every first integer is below the original; the largest observed ratio is
$8/9$, at $n=27,t=20$. This proves no universal original price and
supplies no growing forward iterates of the landing.

The generic dyadic palette check covers $B=0,\ldots,6$, with $33$
admissible budgets and $8008$ collisions. Native $3x-1$ and $5x+1$
pair identities, content ceilings and integer consumers are checked at
$6036$ nonzero rows; $144$ source-zero cycle rows are retained as such.
The signed source five has the cycle row $(-1,5)$.

For native $5x+1$, use $n=(2^m-1)/3$ at $m=6,22,38,54$.
The old row is $(-3,-1)$, of quality $2^{m-2}$. After simultaneous
advancement the deposit is eight, and no weight has prime-to-ten odd content.
All $296$ weights in the complete $Q\ge1$ intervals fail that threshold,
with sixteen explicit tail checks. No tested quinary orbit is claimed
divergent. Local quality collapse is an algebraic constraint, not a ternary
divergence exclusion.

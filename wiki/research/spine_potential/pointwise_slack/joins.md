---
name: research/spine_potential/pointwise_slack/joins
desc: |
  Repeated-block source divisibility, complete nonperiodic joining prices, a local height counterfamily, and the unpaid history bound.
tags: []
sources: []
created: 2026-10-28T15:26:19Z
updated: 2026-10-28T20:02:16Z
---

# research/spine_potential/pointwise_slack/joins

***

Use the [[research/spine_potential/pointwise_slack/_index|positive integer
path model]], with all logs base two. The purpose is to replace a
dimension-dependent arithmetic constant by an actual source payment.
For a complete block write A=3^D, B=2^K, T for its positive unit toll,
and Bm_next=Am+T. A compressed T need not satisfy an original edge's
floor; the original tolls and every cut bank remain part of the data.

## One repeated block has one integer source obligation

[[theory/g1_tower/pointwise_slack/L8867_repeated_block_source_divisibility/_index|L8867]]
proves that j repetitions of the same block force

```text
B^j divides U=(A-B)M+T.
```

If U is nonzero, jK<=log|U|. If U=0 the source is a positive fixed
bank; all three retained floor-cycle controls have exactly U=0.
For an equal-clock block, 0<U<2*3^K*M, yielding
jK<log M+aK+1. Hence when j>=1/delta the repeated word satisfies
Lambda_j-delta log X_j<1, regardless of its period length.

For periods of at most L edges, the remaining j<1/delta involve
only boundedly many lengths. Combining them with the
[[theory/g1_tower/pointwise_slack/L8863_fixed_length_clock_threshold/_index|fixed-length
threshold]] gives a uniform threshold within that bounded-period
equal-clock class. No uniformity in L, periodic coverage theorem,
or bound on the general fixed-bank cycle ladder has been proved.
Exact C=1 tests use (K,j)=(3,3),(12,10),(40,4),(40,101), with
each ordinary source and the quotient U/B^j reconstructed.

## Every change of block introduces a coefficient

For successive blocks put q_i=A_i-B_i, U_i=q_i m_i+T_i and
J_i=q_i T_(i+1)-q_(i+1)T_i. Direct substitution gives

```text
B_i q_i U_(i+1)=A_i q_(i+1)U_i+B_i J_i.              (1)
```

The signed q factors and full J are essential. If the blocks repeat,
J=0; for changing blocks there is no pure two/three multiplier with
a positive floor toll to which the original supplier applies for free.

Exchanging adjacent edges does not normalize these costs on integer
paths. For (a_i,b_i,c_i)=(3^D_i,2^K_i,C_i), the two orders' complete
numerators differ by

```text
J_swap=c_0(a_1-b_1)-c_1(a_0-b_0).
```

Both orders being integral from the same source would imply
b_0 b_1 divides J_swap, and |J_swap|<b_0 b_1 would then force zero.
But none of the 255 reversed first edges on the exact 256-edge path
is integral from its actual bank. The first pair is
(31,21,38357),(2,25,33485) from one: reversal begins with
9+33485=33494, not divisible by 2^25. There are 32 pairs with the
small-J inequality, still with no second integer order.
The literal sum log out(|J_swap|) is about 30811.272 bits, exceeding
the available Lambda-.01 log X, about 2468.733 bits, before other
costs. The decisive comparison is an exact integer-product test.

## Fully reduced first-difference accounting

Put Delta_i=m_(i+1)-m_i and s_i=T_i/q_i. Since q_i is a nonzero
unit modulo six,

```text
q_i m_i+T_i=B_i Delta_i,
gcd(q_i,Delta_i)=gcd(q_i,T_i),
q_i B_(i+1)Delta_(i+1)=A_i q_(i+1)Delta_i+J_i,        (2)
s_(i+1)-s_i=J_i/(q_i q_(i+1)).                     (3)
```

These identities keep the signs and all common factors. If Delta or
J vanishes, treat that branch separately; no division by zero or
nondegenerate-sum theorem is allowed. The cycle branch remains open.

For a nonzero triple put u=q_i B_(i+1)Delta_(i+1),
v=A_i q_(i+1)Delta_i, g=gcd(|u|,|v|,|J_i|), and
(z_0,z_1,z_2)=(u,-v,-J_i)/g. It is a primitive signed zero sum.
Omit a coordinate of greatest dyadic valuation, minimizing the outside
product among ties. Let H_i be the maximum absolute value of the
other two coordinates, Q_i their outside-part product, and
sigma_i=max v2(z_l)-min v2(z_l).

The two retained coordinates are coprime and have a nonzero sum.
The rational specialization of [[../library/evertse_1984_sums_of_s_units/_index|Evertse's
Theorem 2, display (14)]], with S={infinity,2,3}, T={2}, gives

```text
sigma_i<=log Q_i+delta log H_i+c_2(delta).            (4)
```

For clarity, primitivity makes the minimum dyadic valuation zero;
the other two coordinates are odd when the omitted one has positive
valuation. Their coordinate norm product over S is Q_i, and their
sum has norm 2^(-sigma_i). No nonempty subsum vanishes. This is a
fixed two-coordinate source theorem, not uniformity in dimension.
The triple (1,3,-4) shows c_2(.01)>=2-.01 log3>0, so its universal
constant cannot be a negative rebate.

The telescoping quantity retains its full nonnegative credit:

```text
t_i=K_(i+1)+v2(Delta_(i+1))-v2(Delta_i)<=sigma_i,
sum t_i=N-K_0+v2(Delta_last)-v2(Delta_0).
```

Keep S_C=sum log C over the ORIGINAL edges, also inside compressed
blocks. Then the complete certificate from (4) is

```text
Lambda<=P_der+(number of joins)c_2(delta),
P_der=Lambda+sum_i(log Q_i+delta log H_i-sigma_i),
Lambda=N-log M-S_C.                                 (5)
```

Equivalently begin with the exact source boundary
K_0+v2(Delta_0)-v2(Delta_last)-log M-S_C, add each local price,
and subtract every sigma_i-t_i. This retains every bank, full gcd,
span credit and original toll. Keeping unselected joins exact gives
the optimal selective saving for this particular rule, before its
positive c_2 charges:

```text
G_der=sum_i max(sigma_i-log Q_i-delta log H_i,0).       (6)
```

## First tests of complete and selective prices

The [[theory/g1_tower/pointwise_slack/evidence/_index|shared exact evidence]]
reconstructs all quantities in (1)--(6), using integer comparisons
2^(100 sigma_i)>Q_i^100 H_i at delta=.01. On the 256-edge path:

```text
sum log Q_i                 about 782867.5502 bits,
sum log H_i                 about 769338.7014 bits,
sum sigma_i=sum t_i         exactly 10750,
G_der                       exactly 0,
P_der-.01 log X             about 782279.6698 bits,
Lambda-.01 log X            about   2468.7326 bits.
```

Thus full primitive cancellation does not make a single join profitable,
even when c_2 is artificially zero. The three complete cycles also
have zero selective gain. This is a finite failure of the specified
certificate, not a refutation of an inequality with unspecified constants.

Changing scale gives the following eight constructions. A shifted cut
is the first j after t with B_j+42>=R(B_t+42). Only completed blocks
are used; equal-count constructions cover all 256 edges.

| Construction | Cut indices | Original edges used | G_der |
| --- | --- | ---: | ---: |
| shifted R=2 | 0,2,6,13,26,50,95,178 | 178 | 0 |
| shifted R=3 | 0,4,14,40,109 | 109 | 0 |
| shifted R=4 | 0,5,21,75 | 75 | 0 |
| shifted R=8 | 0,11,77 | 77 | 0 |
| 2 equal blocks | 0,128,256 | 256 | 0 |
| 4 equal blocks | multiples of 64 | 256 | 0 |
| 8 equal blocks | multiples of 32 | 256 | 0 |
| 16 equal blocks | multiples of 16 | 256 | 0 |

Every cut bank is checked against the original path, and the original
source/toll product is used in (5). Compressed toll floor failures are
recorded instead of assuming the floor is inherited. Two equal blocks
cost about 25839.1021 bits in P_der-.01 log X against 2468.7326;
the 77-edge R=8 prefix gives about 6955.2774 against 728.9342.
No missing suffix or boundary payment is hidden. These eight rules
do not search all partitions or certify a global optimum.

## A cheaper local price is false; a source price remains open

Full rational reduction of (3) on the 256-edge path gives about
30460.2614 bits in outside joining numerators, while .01 times the
sum of their rational heights is about 369.6887 bits. Replacing the
first by the second would be attractive, but
[[theory/g1_tower/pointwise_slack/L8866_local_joining_height_bound/_index|L8866
refutes that local replacement]] even with arbitrary logarithmic clock
allowance. Its actual two-edge C=1 family at clocks k,k+1 has coprime
fixed-point denominators q_k=3^k-2^k and q_(k+1), with outside
joining numerator 3^k-2^(k-1). Its log is asymptotically ak, versus
height log a(2k+1). Every fixed delta<1/2 and logarithmic allowance
fails. The source varies with k and can pay a global term, so this
does not refute a history-sensitive supplier.

There is a genuine source constraint for a full equal-clock prefix.
Let A=3^N, B=2^N, T its complete toll, q=A-B, g=gcd(q,T),
q'=q/g and p'=T/g. The finite-tail estimate in L8867 gives

```text
0<p'/q'=T/q<4/5,
U'=q'M+p' is a positive multiple of 2^N,
q'>2^N/(M+4/5).                                    (7)
```

Indeed qM+T=B(m_end-M); g is odd, so division by g preserves
divisibility by B. The bound follows from
2^N<=q'M+p'<q'(M+4/5). Exact tests use the clock words [12,13],
[40,40,40,40] and [40,41,42,43], retaining q',p',g and U'/B.
This information survives normalization and is specific to one ordinary
source. Yet it is compatible with q'<=3^N-2^N, leaving the full
positive exponent gap a-1 and controlling no original toll product.
Unlike a repeated block, each longer prefix has a different U' and q'.

## Post-mortem and remaining input

Repetition yields a source-paid integer operation; free exchange is
false, direct J payment fails, and full reduction plus selective use
still gives zero saving on the required paths at eight scales. The
height-only local repair is false at every cutoff. Equation (7) keeps
nontrivial source information but has not bounded the accumulated
nonperiodic joining price.

The [[research/spine_potential/pointwise_slack/history|joint-history
analysis]] retains the actual U', signed denominators, full gcds,
tied levels, zero branches and original-toll recovery. Its specified
two-prefix, long-span and three-prefix price rules fail their complete
tests. The [[research/spine_potential/pointwise_slack/pivots|two-pivot
repair]] also retains every original toll, but its accumulated source
price fails both a finite test and a scoped fixed-cycle asymptotic.
No source payment for the general history follows. A successful proof
still needs to control the factors in (2)--(6), or replace the operation
with one whose complete price is proved. No explicit unrefuted
construction is supplied here. This does not classify every
source-sensitive method.

All results retain author standing. Native minus uses its actual signed
toll; 2^3=3^2-1 has Delta=0. Native five uses 5^D and units modulo
ten; 2^7=5^3+3 also has Delta=0. Neither is divided out, and neither
is excluded by the positive expanding equal-clock branch. The general
positive-three cycle obligation, FSS, UCT and the target remain open.
No generalized finite path is asserted to be one Collatz orbit.

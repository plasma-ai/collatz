---
name: research/spine_potential/pointwise_slack/thresholds
desc: |
  Fixed-length clock thresholds, their unresolved uniformity, exact cycle scope, and corrected carry and real-tail consumers.
tags: []
sources: []
created: 2026-10-28T15:26:19Z
updated: 2026-10-28T15:26:19Z
---

# research/spine_potential/pointwise_slack/thresholds

***

Use the [[research/spine_potential/pointwise_slack/_index|positive integer
path model]], with a=log2(3), theta=a-1, rho=.049. Logs are base two.
For a finite window let M be its actual source, N=sum K, E=sum D,
X=2^N m_end and Lambda=N-log M-sum log C. The floor gives
Lambda>=rho N-log M. The problem is an arithmetic upper bound with
constants independent of the number of edges.

The [[theory/g1_tower/pointwise_slack/L8863_fixed_length_clock_threshold/_index|fixed-length
threshold]] proves, conditional on the stated published Subspace Theorem,

```text
min K>=k(r,delta) ==> Lambda<delta log X+log(r+1).
```

It uses actual intermediate integer banks: every nonzero integer relation
among the positive affine terms has coefficient height at least
2^(min K-1), and also at least 3^(min D). Finitely many exceptional
subspaces at fixed r therefore disappear once min K exceeds their
equation heights. Neither their heights nor k(r,delta) are controlled
as r varies. Counting subspaces does not fill this gap.

## The proposed uniform supplier and its exact strength

[[theory/g1_tower/pointwise_slack/L8864_uniform_clock_threshold/_index|UCT]]
asks for h,k_star,B0 independent of source and length, with the same
inequality at delta=.01 plus B0 on all finite floor paths satisfying
D,K>=h and min K>=k_star. It has no real-envelope or source/span
condition. It remains open.

Its [[theory/g1_tower/pointwise_slack/L8865_uniform_threshold_consumers/_index|conditional
consumer]] excludes the target path by applying UCT to one fixed tail,
using its actual source m_t and the original envelope

```text
log X_tail<=a(B_u-B_t)+log M+theta B_t+c.
```

The positive coefficient rho-a delta defeats the logarithmic allowance.
The same proof works for any uniform coefficient 0<delta<rho/a.
At delta<=.01, UCT implies the finite small-source supplier FSS by
enlarging the cutoff, taking A=1, epsilon=0, lambda0=1, and using
log(r+1)<=r<=sum(1+log(D_i+K_i)). No converse is established. Thus UCT
at the working slack is a stronger sufficient statement, not a proved
narrower arithmetic gap or an incomparable reformulation.

UCT with delta<rho would exclude every floor cycle at its joint cutoffs,
uniformly in the starting bank. Repeating a cycle gives a positive
linear excess (rho-delta)jN0 against log(jr0+1)+O_b(1). This is
stronger than the still unpaid
[[theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_index|per-fixed-bank
minimum-clock obligation]]. The retained cycles give exactly:

| Length | min D | min K | Necessary UCT threshold |
| --- | ---: | ---: | --- |
| 7 | 99 | 183 | k_star>=184 when h<=99 |
| 94 | 5 | 235 | k_star>=236 when h<=5 |
| 91 | 4 | 241 | k_star>=242 when h<=4 |

No assertion at larger h follows; concatenating the last two controls
also requires h<=4. A repeated bounded-clock cycle is outside the
growing-clock target. These finite controls are not an unbounded ladder.

## Why diagonal threshold selection does not pay the source

One possible repair chooses r_t increasing so slowly that
k(r_t,delta) lies below the clocks on a tail window. But a window used
with the envelope must also pay a source height comparable with B_t.
On slow clocks that requires r_t comparable with t. Eventual domination
of each fixed threshold does not give domination at this moving scale.

Even the hypothetical favorable bound k(r,delta)<=ceil(log(r+1))
does not make this particular scalar inference work. As a test of only
those scalar consequences, put

```text
K_i=h+ceil(log(log(i+4))), B_t=sum_(i<t)K_i,
H_t=H0+theta B_t, toll_log_i=(1-rho)K_i.
```

Eligibility restricts r=O(log t), so its span is
O(log t log log t)=o(B_t). Thus all sufficiently late eligible windows
satisfy

```text
(rho-a delta)span < (1+delta)H_t+log(r+1).
```

One finite H0 handles earlier starts, each with finitely many eligible
lengths. This scalar control is not an integer path. It isolates the
missing relation between exceptional coefficient heights and the
source scale; it refutes no integer-path supplier.

## Exact finite threshold witnesses

The [[theory/g1_tower/pointwise_slack/evidence/_index|shared evidence]]
retains the exact source and tolls of three continued-fraction one-edge
witnesses and three lattice-selected two-edge witnesses. It replays
them independently of either discovery search. A positive excess means
Lambda-delta log X-log(r+1)>0, decided by integer powers.

| Edges | Clock K | All original floors | Positive excess at delta |
| ---: | ---: | --- | --- |
| 1 | 196 | yes | .02, .01, .005 |
| 1 | 589 | no | .01, .005 |
| 1 | 1061 | no | .005 |
| 2 | 160 | yes | .01, .005 |
| 2 | 272 | yes | .01, .005 |
| 2 | 384 | no | .005 |

Two-edge rows have D_i=K_i=K. Unfloored rows constrain only the
unfloored fixed-length threshold. No ordering of optimal thresholds
between dimensions follows, and these finite excesses with B0=0
give no lower bound on k_star when UCT's B0 is unspecified.

The bit-length test for a toll is only necessary. For K=D=200,
C=2^191-1, choose an ordinary unit source from
3^200 M+C=2^200 modulo 2^201. This actual edge passes the surrogate
and fails C^1000<=2^(951K). The replay uses exact floors throughout.
A three-edge C=1 ordinary path at clocks 3,4,5 also tests all 2400
nonzero coefficient vectors in [-3,3]^4; none is a relation. The
general coefficient obstruction is proved in prose, not by enumeration.

## Carry terms that cannot be removed

Put z_i=C_i/(2^K_i m_(i+1)) and
R_(t,u)=sum_(t<=i<u)-log(1-z_i). Then exactly

```text
log m_u-log m_t=a(E_u-E_t)-(B_u-B_t)+R_(t,u),
0<R_(t,u)<=sum_(t<=i<u)-log(1-2^(-rho K_i)).
```

Positivity and the real envelope do give E_j<=B_j+c/a. But for
sigma_t=B_t-E_t+c/a the correct upper bound is

```text
sigma_t<=[theta B_t+log M+c+R_(0,t)]/a.
```

Omitting R is false on the floor loop 2^4=3^2+7, with M=1,c=0.
The seven-edge retained cycle has N-aE about .0014118 and supplies a
higher-cutoff example. Repetition makes the missing carry unbounded.
These controls do not have growing clocks. With K_i tending to
infinity, the displayed bound gives o(number of edges); it does not
prove a uniform O(1) remainder. The direct fixed-tail envelope above
avoids any need for that stronger assertion.

For general unequal clocks, log X>=N and log X>aE+log M, but
log X>=aN is false on returning cycles. A possible UCT violation
only gives E<N/(a delta), a cumulative budget, not a per-edge
restriction D_i=O(K_i). A count that discards that distinction is not
a pointwise bound. Moreover a source residue class has at most
H/2^N+1 representatives in an interval of length H; when H<2^N,
the +1 retains the whole possible ordinary source. A Haar first
moment does not remove it.

## Equal-clock tubes retain the future tail

For an infinite equal-clock path the real representation has
eta=M+r_0, m_j=floor(eta(3/2)^B_j), and 0<r_j<4/5. Its exact floor
condition is

```text
0<3^K_j r_j-2^K_j r_(j+1)<=2^((1-rho)K_j).
```

Conversely an eta>0 and clocks K_j>=2 with positive unit integer
parts and fractional parts satisfying this condition give the exact
integer floor path. Substitution identifies the middle expression
with 2^K_j m_(j+1)-3^K_j m_j; the unit conditions follow modulo two
and three. Iterating the contraction, with bounded fractional parts,
gives r_j<4/5. This is a coupled-tube description, not an independent
approximation theorem. Its interval is centered at the future tail:

```text
(2/3)^K_j r_(j+1)<r_j
 <=(2/3)^K_j r_(j+1)+2^(-(theta+rho)K_j).
```

Dropping the center requires an additional clock condition. For two
C=1 equal-clock edges at K,k with finite terminal tail zero,
r_0=3^(-K)+2^K/3^(K+k); its ratio to the proposed zero-centered
bound is at least 2^(rho K)/3^k. The exact pairs (1000,2) and
(2000,40) have ordinary unit sources, all floors, and violate that
bound. Any positive continuation increases the tail; no such infinite
continuation is asserted. The
[[research/spine_potential/pointwise_slack/tails|analytic stopping results]]
retain the future-clock hypotheses needed for stronger estimates.

## Remaining link

The fixed-length theorem has a complete conditional proof, but uniform
exceptional coefficient heights or a source-specific replacement remain
open. The [[research/spine_potential/pointwise_slack/joins|repeated-block
and joining analysis]] tests such a replacement through actual source
divisibility. Its nonperiodic costs are unpaid. UCT, FSS and the target
remain open; no K classification follows from these reformulations.

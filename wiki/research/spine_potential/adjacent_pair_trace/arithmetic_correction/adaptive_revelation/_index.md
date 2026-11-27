---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation
desc: "Quarter-horizon revelation preserves reference decay, but stopping leaves a selected signed supplier equivalent to convergence."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:43:06Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/evidence/_index|evidence/]]: Exact asynchronous telescopes, adaptive reference enclosures, complete census replay, and two cycle controls.

***

The quarter-horizon adaptive rule passes the decay test. Its reference
mass tends to zero exponentially at each fixed original time, despite
the largest allowed revealed heights. It does not supply the remaining
signed estimate: bounded stopping leaves an explicit selected parity
sum, and the proposed uniform bound on that sum is equivalent to
convergence of every positive integer. These are author-recorded
results, not an independent audit or a solution of the conjecture.

## Rule and exact accounting

Keep the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|literal comparison's original starts, thresholds and reference]]:
N=2^k>=2, I_N={N+1,...,2N}, h_N=k+2,
x_u(m)=T^u(m), tau_m=min{u>=1:x_u(m)<m}, and
S_N(u)=#{m in I_N:tau_m>u}. The shortcut map has branches
x/2 and (3x+1)/2. On rational states,

```text
p_0(x,m)=1_(x>=m),
p_(l+1)(x,m)=1_(x>=m)*(p_l(x/2,m)+p_l((3x+1)/2,m))/2.
```

For H>t>=h_N set L=H-t and J=floor(L/4). For each start alive at t,
take its first j in {1,...,J} with x_(t+j)<=x_t, or j=J if no such
return occurs. When J=0 take j=0. Write q_m=t+j_m. Kill the start at
its actual first descent below its original m, including a descent at
the cut. A descent during revelation is necessarily a return below
x_t, so it is itself the cut unless a cut has already occurred.

```text
mu_A=sum_(m alive at t, tau_m>q_m) p_(H-q_m)(x_(q_m)(m),m),
defect_A=S_N(H)-mu_A.
```

These formulas and the numerical tables use counts. Original annular
weights are s_N=S_N/N, a_A=mu_A/N and d_A=defect_A/N. A count bound
defect_A<=kappa_N*sqrt(mu_A) means exactly
d_A<=(kappa_N/sqrt(N))*sqrt(a_A). Surviving starts are never
renormalized. The
[[research/spine_potential/integer_flux/affine_correction|physical-mass warning]]
does not justify dropping any of these weights or killed contributions.

Put

```text
D_(u,H)(m)=p_(H-u-1)((3*x_u(m)+1)/2,m)-p_(H-u-1)(x_u(m)/2,m).
```

The branch advantage is between zero and one.
[[theory/models_computation/pair_trace/L7001_adaptive_signed_supplier_equivalence/_index|L7001 gives the complete asynchronous telescope]]:

```text
mu_A-mu_N(t,L)
 =sum_(u=t)^(H-1) sum_(m alive at u, u<q_m)
       (1_(x_u(m) odd)-1/2)*D_(u,H)(m),

defect_A
 =sum_(u=t)^(H-1) sum_(m alive at u, q_m<=u)
       (1_(x_u(m) odd)-1/2)*D_(u,H)(m).                [GAP A]
```

The proof also writes the entry boundary term when a new cut class
joins the second sum. Each killed cut has value zero; later returns
above m do not resurrect it. The masks retain both the path-dependent
selection and the terminal horizon. They are not a fixed row shift.

## The decay link survives

[[theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay/_index|L7000 proves a stronger bounded-prefix estimate]]:
for fixed N,t there are C_(N,t)<infinity and rho_N<1 such that
mu_A<=C_(N,t)*rho_N^L for every choice of cuts j_m<=floor(L/4).
Stopping-time structure is not needed for this estimate.

The proof uses the actual bound
x_(t+j)+1<=(x_t+1)*(3/2)^j. In the fair reference it reserves the
first floor(8L/11) steps for hitting height at most K=max(64,2N),
and at least L/44 further steps for killing from bounded height.
The high-height moment margin is certified by
3^11*193^16<2^139. Fixed-height killing then uses 3+1/m<4.
This retains the additive +1 and every original threshold. Directly
using the smallest-threshold multiplier for the whole high excursion
would lose this margin. The estimate is uniform in cuts and horizon,
with N,t fixed; its prefactor is not claimed uniform in t.

## What stopping does not supply

Under fair branch probabilities the killed future-survival process
is a martingale. At a fair cut of depth j, its leaf has prefix weight
2^(-j). The empirical rule selects a single actual prefix per original
integer with weight 1/N. It uses neither those prefix probabilities
nor a fair conditional law after the cut.

This distinction is measurable already at N=16,t=6,H=22. The two
cuts are (m,j,x_(t+j))=(27,4,182),(31,2,91), and exact recursion gives

```text
fair stopped mean = original mean = 6841/16384,
actual selected mean = 5199/8192,
selected prefix increment = 3557/16384,
remaining signed defect = 11185/8192 > 0.
```

Thus stopping is not zero-mean cancellation for these actual paths.
The precise open arithmetic input is

```text
For every N there exists finite kappa_N>=0 such that
the selected sum [GAP A] <= kappa_N*sqrt(mu_A)
for every H>t>=h_N.                                  [GAP AS]
```

L7001 proves AS equivalent to convergence. The forward direction
uses decay at t=h_N and integrality of S_N(H) to force extinction.
Conversely convergence gives a finite maximum first-descent time on
each original interval; only finitely many pairs with S_N(H)>0 need
bounding, and each has positive reference mass. The identity and
decay do not establish AS.

## The named windows

At N=16,t=6,H=55, J=12. Both original survivors are retained:

| Start m | Height x_t | Cut j | Cut height | Remaining reference steps | First descent |
| --- | --- | --- | --- | --- | --- |
| 27 | 107 | 5 | 91 | 44 | 59 |
| 31 | 121 | 2 | 91 | 47 | 56 |

The exact prefix-word enclosures give

```text
3119424725415/70368744177664 <= mu_A
                          <= 3604559451585/70368744177664 = U.
S_16(55)=2,  (2-U)^2 > (17/2)^2*U,  2>U.
```

Therefore every count constant at most 17/2 still fails after adaptive
revelation. In original weight 1/16, the excluded constants are at
most 17/8. This extends the same finite test used by
[[theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/_index|L6005 for the uncut reference]];
it does not exclude larger constants depending on N. The displayed
enclosure is not claimed to be the exact rational reference mass.

For N=2^27,t=231,H=259, J=7, the complete retained 115/57 census
has the following cut classes:

| Cut j | Starts cut here | Retained | Killed at the cut |
| --- | --- | --- | --- |
| 1 | 52 | 47 | 5 |
| 2 | 28 | 24 | 4 |
| 4 | 9 | 9 | 0 |
| 5 | 4 | 4 | 0 |
| 7 | 22 | 22 | 0 |

The lower and upper reference enclosures coincide separately on every
retained state, proving

```text
mu_A=6906937107/134217728,
defect_A=743473389/134217728,
S_N(259)=57 <= mu_A+3*sqrt(mu_A).
```

Here revelation increases the reference from 1645913899/33554432
and removes 9 original starts. This is a successful finite test, not
a bound uniform over time or intervals. The inherited guarded census
is rerun in full mode; quick mode establishes only the retained-row
replay and reference calculations.

## Controls

For the shortcut 3x-1 map, take N=4,t=h_N=4. Only m=5 is alive:
its cycle is 5,7,10. For H>=12 the adaptive cut is j=2, at height 5.
Thus mu_A=p^-_(H-6)(5,5) while S_4(H)=1. The reference is bounded
by R_3(s)^(H-6) for small s>0, because the negative additive term
only reduces height. Hence mu_A tends to zero and defect_A tends to
one. Every finite uniform square-root constant fails. The identity
and the decay link survive; the supplier is the failed implication.
This control is not a counterexample to the 3x+1 supplier itself.

For shortcut 5x+1, the cycle through 13 is

```text
13 -> 33 -> 83 -> 208 -> 104 -> 52 -> 26 -> 13.
```

In I_8 at t=h_8=5, its cut is j=1 at height 26 whenever H>=9.
The fair reference has a strictly positive infinite-survival mass
from that height. Here is a direct proof, with no assumption about
other 5x+1 trajectories. For a fair positive state y and s=1/4,

```text
E[Y_next^(-s) | Y=y]
 <= y^(-s)*(2^s+(2/5)^s)/2 < y^(-s).
```

The last strict inequality follows from 2^(1/4)<6/5 and
(2/5)^(1/4)<4/5, verified by fourth powers. Stop this nonnegative
supermartingale at first descent below m. Induction at every bounded
stopping time gives Pr(descent by n)<=(m/y)^s. Taking increasing
n proves

```text
p^5_n(26,13) >= 1-2^(-1/4)>0    for every n>=0.
```

Consequently mu_A>=1-2^(-1/4) in count normalization for this window
at all H>=9. Decay itself fails, even though this cut has fixed depth.
No claim that the signed supplier must fail for multiplier five is
needed or established. In original weights the lower bound is divided
by 8.

## Consequence and remaining decision

The complete conditional sketch is: exact cut identity; uniform
reference decay; AS; integer extinction; induction to convergence.
All links except AS are held at author standing. The dependence on
one positive integer enters through the literal parities, the retained
original interval and the unchanged threshold m; it is exactly these
selected parity data that AS must estimate. Formal words are used
only in the reference and its rigorous enclosures.

The attempted repair succeeds in preserving decay and fails to turn
bounded stopping into a new signed arithmetic estimate. Refining the
cut accounting has no remaining omitted boundary term to exploit.
A further attempt needs a new integer-specific estimate for the
selected sum, with a reason it can separate the positive +1 problem
from the 3x-1 cycle. No such estimate is supplied here. These results
do not rule out other adaptive constructions or an independent proof
of AS.

The evidence owner below keeps the new checks separate from the
inherited census and its existing entry points.

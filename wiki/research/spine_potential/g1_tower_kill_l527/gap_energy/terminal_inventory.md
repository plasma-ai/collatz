---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/terminal_inventory
desc: Exact terminal optimizer transport, direct source recovery, finite all-rank bounds, and the remaining whole-H1 arithmetic gap.
tags: []
sources: []
created: 2026-10-27T03:47:12Z
updated: 2026-10-27T03:47:12Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/terminal_inventory

***

The whole-L527 proof sketch has a finite source and a paid reset, but
its cofinal signed upper bound is open. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/completion_and_depth|complete
remainder calculation]] gives, on one fixed hypothetical H1 orbit,

```text
0 <= X_j <= X_0-delta*N+(s+1)*j+sum_(i<j)R_i,
delta=1-(3/5)*log2(3)-1/100>199/5100,
R_i=X_(i+1)-d_(i+1)/100-J_i,
N=e_j-e_0, j=o(N), X_0<infinity.
```

An independent estimate liminf sum R_i/N<delta would prove L527.
No estimate of that strength is established below. All results have
author standing, and finite optimizers are explicitly restricted.

## Exact terminal witnesses and their complete prices

Use weights (1,1/2,0,...) to select an exact finite terminal optimizer.
The all-subinterval algorithm in
[[theory/g1_tower/L3606_ranked_spatial_packing/evidence/_index|L3606's
evidence]] admits witness reconstruction: at each spatial cut retain
the phase and left endpoint of the preceding interval that attains the
stored largest excess. The reconstructed one- or two-interval packing
has exactly the computed objective. Exhaustive subinterval pair
enumeration checks the reconstruction on small cases.

For a complete j-stretch window put
N_j=sum k_i and O_j=sum(o_i+d_(i+1)). A terminal cap C has matched
original cap C+O_j. Every selected interval retains its own phase,
spatial support and ancestry tag. The source reward is evaluated with
all geometric ranks, including every retained birth; it need not be
the two-rank source objective.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/evidence/terminal/_index|finite
evidence]] checks terminal caps 0,32,128,512 at six prefix lengths
1,2,3,6,12,19 of the deep fixture, and at both prefix lengths of the
CRT fixture. These are 32 exact terminal profiles. Each is transported
by phase-specific suffixes and by keeping all actual one-fragments.
Every original odd exponent is charged.

On the first deep stretch, caps 0 and 32 give original value 59663/100;
cap 128 gives 59769/100; cap 512 gives only 14897/25. The cap-128
source witness is

```text
(phase,left,right) = (0,1,513), (512,812,1026), (556,5657,5678).
```

The larger terminal objective can therefore select an inferior
transported witness. At cap 512 the exact terminal two-rank optimum
is 14897/25, larger than its cap-128 value 25203/50, while its source
construction has lost the third profitable interval. This is a finite
statement about the stated two-rank terminal selection rule, not about
an infinite optimizer or every choice among possible full-rank optima.

At every tested deep prefix of length at least two, all four terminal
caps return original value 14897/25. On the first CRT stretch the values
are 3543/25, 14251/100, 25047/50, 25047/50; on its full two-stretch
window all four give 25047/50. These figures preserve the additional
CRT terminal inventory found by the phase-zero construction.

## Direct recovery and source-aware selection

Repeated deletion might discard a bit which later subtraction restores.
The direct repair tests the final original bits, without requiring a
piece to survive intermediate banks. A birth in stretch i has original
phase O_i+o_i and support [N_i+v_i,N_(i+1)), where
v_i=bit_length(A_i). Read every actual original one-fragment in this
support. The stronger version reads the enlarged region
[N_i+1,N_(i+1)). These regions are disjoint and their phases are
nondecreasing. A terminal interval [l,K) at phase a has support
[N_j+l,N_j+K) at original phase O_j+a. Direct bit checking therefore
gives a valid simultaneous source packing with one endpoint price.

Both direct constructions give exactly the same best priced values as
the two recursive constructions on all 32 terminal profiles. This
does not assert equality of their fragments. It shows that repeatedly
cutting the chosen witnesses is not responsible for these finite
payoff failures.

A separate repair chooses the terminal pieces to maximize their
original-source reward. At each terminal phase a their allowed bits
are the intersection

```text
(3^a*B_j-1) AND ((3^(O_j+a)*B_0-1) shifted right by N_j).
```

This permits all subintervals shared by the target and source. Retain
all compatible original birth fragments and optimize over at most two
terminal intervals with the full geometric rank objective. For two
overlapping maximal candidate intervals, the only relevant cuts are
the overlap's endpoints: the sorted weighted reward is convex as a
function of the two trimmed lengths, and each length is affine in
the cut. A zero-reward interval is covered by the single-interval case.
Thus exact pair enumeration needs no scan over every cut. A separate
small exhaustive subinterval calculation tests this reduction with
and without fixed births.

This source-aware selection retains 59769/100 on the first deep stretch
even when the terminal cap is 512. It removes the nonmonotonicity of
the terminal-first rule. It leaves every tested longer deep prefix at
14897/25 and all CRT values as stated above. The restriction to two
terminal intervals is explicit; it is not a full geometric optimizer.

## An upper certificate for every number of terminal intervals

The longer deep controls admit a stronger finite statement. Let b_r
be the positive birth excesses, sorted decreasingly. At terminal
endpoint a, let t_a be the largest excess of any original source
run at a phase between O_j and O_j+a. This relaxes the terminal
support completely: maximal completion and arbitrary new source
intervals at these phases are allowed. Every such interval has excess
at most t_a. If h birth excesses exceed t_a, replacing all remaining
rank positions by infinitely many copies of t_a gives the upper bound

```text
V <= sum_(r=1..h) 2^(1-r)*b_r + 2^(1-h)*t_a.          (1)
```

The original endpoint costs (O_j+a)/100. This bounds any number of
terminal intervals, any subinterval selection and any compatibility
pattern; relaxing compatibility only enlarges the bound. The empty
terminal case is optimized separately over birth prefixes.

On the deep prefixes below, the two birth excesses are 500 and 202,
and their best priced value is 14897/25. Exact evaluation of (1) for
every terminal endpoint 0<=a<=512 gives:

| Stretches | Largest upper bound with a terminal endpoint | Endpoint attaining it |
| --- | --- | --- |
| 2 | 11869/20 | 131 |
| 3 | 14764/25 | 108 |
| 6 | 2295/4 | 52 |
| 12 | 54443/100 | 55 |
| 19 | 50609/100 | 189 |

Every entry is strictly below 14897/25. Consequently no terminal
packing with cap at most 512 improves this direct birth construction
on these windows, even with arbitrarily many ranks, source completion
or arbitrary additional intervals at the charged late phases. This is an exact
finite exclusion. The CRT fixture does not pass this upper test, and
its retained terminal improvement remains valid. No exponent beyond
the stated cap is covered by these numerical bounds.

## What source coercivity decides at all exponents

[[theory/g1_tower/L3613_late_phase_inventory/_index|L3613]] uses the
source estimate of L3606 at half price to give

```text
V(Q)-p*A <= C(B_0)-(p/2)*A.
```

Thus some finite, ineffective H(B_0) makes every packing with endpoint
at least H negative. Every terminal piece has original phase at least
O_j. Once O_j>=H, no nonnegative original packing contains a terminal
piece, even when it is subsidized by arbitrary compatible early
intervals. The result covers all terminal optimizers, all caps and
source-aware selection. For fixed direct birth supports the same
argument gives exact eventual stabilization on a finite prefix of
birth collections. Enlarging a scan does not overcome this fact.

This is a statement about literal source packings. It neither prohibits
an H1-specific arithmetic contradiction nor supplies an upper bound
on the moving-bank remainder. In particular it must not be used to
claim that the cofinal supplier is false. A construction which changes
original phases or starts at a different bank needs its own price and
transport law and lies outside this stabilization statement.

There is also a finite ceiling on improvements of the existing reset.
For fixed X_i and g_i, any larger valid high term satisfies
J_i<=X_i-g_i. Therefore its increase over the current J_i is at most
sigma_i=X_i-g_i-J_i. On the complete matched two-rank deep control,
sum sigma_i=19/2 and sum R_i=93461/10. Even replacing every high term
by this absolute ceiling leaves sum R_i=46683/5 over N=9771. This
uses the same finite resource on both sides. It is not an evaluation
of the full geometric envelope or an asymptotic lower obstruction.

## Exact remaining gap

Maximizing terminal inventory, direct recovery and source-aware
selection are now tested constructions. They do not supply the
missing implication from actual H1 arithmetic to subcritical
accumulated R_i. Literal late inventory cannot keep adding profitable
capacity at one fixed source, by L3613. The held complete reset and
conditional contradiction remain valid, and their cofinal arithmetic
upper estimate remains open.

A new source assignment would have to prove its paid phase changes,
or a moving-bank argument would have to prove its accumulated cost.
Neither ingredient is obtained by the tests above. The original
unweighted envelope would instead require its unresolved low-price
digit estimate. These are missing inputs, not newly established
mechanisms or claims of a universal barrier to binary methods.

Every infinite-source assertion keeps the original positive integer
fixed. The terminating deep and CRT orbits are finite controls, not
H1 realizers. Positive tolls are used by the paid reset; the negative
toll control does not inherit that law. The multiplier-five mass
coefficient retains the wrong sign and its state congruence is not
dropped. No argument here excludes seed seven.

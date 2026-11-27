---
name: research/g0_cycles/ordinary_cycle_surgery/dual_returns
desc: "Complete affine-center slices, the exact dual budget bridge and open integer guards that fail to force closure."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:08:36Z
---

# research/g0_cycles/ordinary_cycle_surgery/dual_returns

***

Use the word numerator and defect from the [[research/g0_cycles/ordinary_cycle_surgery/_index|minimum-cycle
sketch]]. The held
[[theory/g0_cycles/L2936_ternary_return_descent/_index|ternary return
identities]] supply complete H=(x+2)/3 returns, arbitrary Q=(1,2,2)
dwell and G=(9x-11)/8 recovery insertions. Their full identities
3rho_target=rho_source+2Delta and
8rho_target=9rho_source-11Delta transfer ordinary divisibility on
their stated languages. They do not select those languages on every source.

For C_(lambda,alpha)(x)=lambda(x+5)-alpha, a source segment s
with k odd steps and a divisions has native rational 3x-1 seed

    z=alpha+lambda*(rho_s+5Delta_s)/3^k.

A native word t ending at beta gives

    C_(mu,beta) F_s=F_t C_(lambda,alpha),
    mu=lambda*3^(K_t-k)*2^(a-A_t).

A nonconstant formal affine chart closing around a whole source
forces equal separate counts: comparing slopes gives
3^K/2^A=3^K_t/2^A_t, and unique factorization gives K_t=K,A_t=A.
This does not restrict an equality only at the actual source value,
or a proper-window construction with a different seam.

## Complete finite slices and rational repairs

At a source cut x=rho/Delta and fixed positive slope lambda, a
positive odd integer center giving 0<y<m lies in exactly

    max(0,lambda*(x+5)-m)<alpha<lambda*(x+5),
    N=lambda*(rho+5Delta)-alpha*Delta.

For an odd positive candidate N, its same-count decoder is unique.
Set r=-N*(3^K)^(-1) modulo 2^A and read its first A shortcut parity
bits. Require K odd bits, starting with an odd bit; their gaps give
the word. Recompute its whole integer numerator and require equality
with N. A congruence match alone would accept modular aliases.

The six source words are q59=(1,2,1,2,1,3),
affine9=(3,2,1,1,1,1,4,1,1), module8=(1,1,1,1,2,3,1,3),
and the following paired words, with label s expanded as R_s=(1^s,2,2).

    S1=(1,0,2,1,1,1,2,1,2,2,1,2,2,1,2,2,1),
    S2=(0,1,0,2,1,2,1,2,2,2,2,2,1,2,2,1,1),
    V7=(1,1,1,2,2,0,1,1,2,2,1,1,2,2,1,2,2).

The complete lambda=1/3 integer-center tests on every cut give
(centers, integral N, smaller closed hits) respectively
(10,4,1), (12,2,0), (20,3,0), (4008,2128,0), (3636,2011,0),
and (4035,2102,0). Among the 169 positive P^r Q^s fixtures with
P=(1,2), 1<=r,s<=16, there are 38 successful words. These are
finite rational scopes, not ordinary-source refutations.

Allowing odd rational alpha with power-of-three denominator gives,
for lambda=p/q with q a power of three, the full progression

    N=p*q^(-1)*rho modulo Delta,    N odd,
    0<N<min(m*Delta,lambda*(rho+5Delta)).

The congruence ensures q*alpha is an integer; integer N alone would
not ensure that. Candidates have spacing 2Delta. Slopes
1,1/3,1/9,1/27,7/9,17/9,29/9,17/3,17/27 give nineteen retained
closed targets, with no target on affine9 or module8 in these slices.
The complete accepted words are mathematical inputs in the evidence.

Three representative repairs, all with counts (58,92), are
S1 at cut 9 with (lambda,alpha)=(7/9,227/3),
S2 at cut 7 with (7/9,11/3), and V7 at cut 6 with (1,199).
They have 21,20,24 blocks versus the source's 34. Put
D7=34518779985039466382127601 and D2=99230961571191723127.
Their target minima are respectively

    1608368296936604355989395951/D7,
    10826289570485800316729/D2,
    3153209726169581633440058575/D7,

below source minima

    6387837085004047873208237527/D7,
    15234940056089100658945/D2,
    6560937629413540667099215063/D7.

The full source gcds 7,2435041,7 are preserved. V7's map is x-194;
the same target at cut 45 comes from (x-356)/3, alpha=361/3.
S2's map (7x+2)/9 is the existing C14 repair, not a new uniform map.

On an ordinary source rho=Delta*x, the displayed progression has
N divisible by Delta. Conversely lambda=1 already represents every
odd integer 3<=y<m, by N=Delta*y and alpha=x+5-y. Thus the full-lap
center problem normalizes to the unknown smaller ordinary closed
points with the specified K,A. More centers alone do not construct one.

## Exact endpoint elimination

[[theory/g0_cycles/L2938_exact_ternary_dual_budget/_index|L2938]] proves
that y closes with K,A precisely when the native rational dual from
(2^A alpha+Delta*y)/3^K has those counts and ends at alpha. Some
positive odd alpha, every such alpha, and alpha=1 are equivalent here.
For a correct-budget open path its endpoint is alpha+y-y_K.
Changing alpha can fix positivity but cannot erase y-y_K. It also
cannot repair the count: before a first budget overshoot the shared
valuation identity fixes the common prefix, and at overshoot both
numerators have valuation greater than the remaining budget. An
under-budget path cannot become a correct-budget dual path either.

At a nontrivial source minimum the final exponent is at least two:
a last exponent one would increase a positive odd predecessor already
at least m. Backward maps R_e(t)=(2^e*t+1)/3 preserve [1,infinity),
and that final exponent sends1 strictly above1. Thus the canonical
dual constructed backwards has every earlier phase above one. A
proper suffix returning from x_j>=m to m also has
2^(A-B_j)>3^(K-j), by its positive affine forcing. Both facts
already hold for positive rational sources at their minimum; they
cannot supply the missing ordinary divisibility.

With alpha=1 a positive endpoint beta yields y_K=y+1-beta<=y;
closure still requires beta=1. All three following ordinary open
paths have y>=33, 3/2<A/K<8/5, every proper prefix above y, and
every dual phase above one.

| y | K | A | y_K | beta | Next K-step budget | Next endpoint |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 63 | 34 | 54 | 61 | 3 | 72 | 1 |
| 71 | 32 | 51 | 61 | 11 | 68 | 1 |
| 795 | 17 | 27 | 767 | 29 | 33 | 13 |

The last path is

    795,1193,895,1343,2015,3023,4535,6803,10205,
    3827,5741,2153,1615,2423,3635,5453,2045,767,

with word (1,2,1,1,1,1,1,1,3,1,3,2,1,1,1,3,3) and dual
start 4170881903/129140163. These are not countercycles. They refute
replacing full closure by the stated local guards.

## Crossings and the finite invariant-set repair

Two positive cycles with equal K,A have equal products of 3+1/x_i.
If one aligned sequence is everywhere below the other with a strict
inequality somewhere, its product is strictly larger, a contradiction.
A smaller same-count target must cross the source. For example
(23,37,29)/5 with word122 and (19,31,49)/5 with word113 cross at
phase two. The native 5x+1 cycles (17,43,27) and (13,33,83) do too.

A safe crossing-permitting envelope is
y_j+1<=(3/2)^j(y+1)<=(3/2)^j(m-1) for odd 3<=y<m.
It gives finite bounds at a fixed source, not an admitted target.

Let S be a nonempty subset of odd integers in [3,m-2], every member
having a positive canonical dual of correct budget K,A, and suppose
F(y)=O^K(y)=y+1-beta(y) belongs to S. At min S, forward invariance
and F(y)<=y force equality. This supplies a smaller closed cycle.
Conversely a singleton smaller same-count cycle point supplies S.
The source-to-S assertion is therefore still the selector.

Below the open guards 63 and 71 there are no correct-budget contracting
candidates. Below 795 there are sixteen, but successor pruning empties
them in two rounds. Full ordinary cyclic closure, absent from those
tests, must supply nonemptiness if this repair is to work.

For the native 5x+1 minimum13 cycle, no smaller odd y satisfies the
exact bridge at K=3,A=7; y=11 reaches dual endpoint1 with budget6.
At alpha=3, candidates3 and5 end on opposite sides of alpha but have
budgets8 and3, so discrete interpolation fails. The minimum17 source
does admit y=13. For 3x-1, the minimum5 source has Delta=-1 and
opposite-sign start1/3; the minimum17 source has Delta=-139 and
canonical start-35/243, with alpha=3 instead positive. Negation gives
the negative 3x+1 controls. Sign and the complete budget remain essential.

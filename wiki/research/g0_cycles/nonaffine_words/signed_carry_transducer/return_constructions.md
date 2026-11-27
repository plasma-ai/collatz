---
name: research/g0_cycles/nonaffine_words/signed_carry_transducer/return_constructions
desc: "Literal nonlinear returns, cancelled quadratic differences, and their exact rank and coverage failures."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/signed_carry_transducer/return_constructions

***

## Quadratic seed and native denominator

For odd unit-forcing rational phases x,y put F(x,y)=3xy+x+y. Then
3F+1=(3x+1)(3y+1), and its next accelerated odd iterate is T(x)T(y),
with exponent equal to the sum of the two source exponents. If both source
phases have exact odd denominator q prime to 3, then F has denominator
exactly q^2: modulo each prime dividing q its numerator is 3XY, a unit.
Actual iteration preserves that denominator. At q=1 the entire actual
trajectory is integral; neither return nor nontrivial rank descent follows.

For S=(1,1,2,4,3), conductor 19 and native phases (5,17,35,31,7), take
x=y=7/19. Then F=413/361. At forcing 361 the literal trajectory is

    413,25,109,43,245,137,193,235,533,245.

After four transient steps it reaches a primitive five-cycle whose maximum
533/361 is smaller than 35/19. A decorated inverse reverses the recorded
valuations and uses x=(sqrt(1+3F)-1)/3. This is a genuine quadratic native
example; the source has A/K>2 and does not meet the ordinary source guards.

On the balanced conductor-13 control, all 15 direct quadratic seeds close
at conductor 169 with periods 9 or 23, both larger than 5. On each of the
two conductor-29 sources of counts (41,65), the 861 direct quadratic seeds
close at conductor 841 with counts (129,253), minimum 31 and maximum
383261 at that forcing. Their smaller maxima do not pay the original
period-first rank. The 120 direct seeds from the conductor-13*186793 source
remain unclassified at 4000 steps or 1000 numerator bits; this is no
nonreturn theorem. The replay states and enforces those finite caps.

## Quadratic differences and actual returns

The repair z=oddpart(abs(F(x_i,x_j)-F(x_k,x_l))) is integral on an ordinary
source. On natives one can require full target denominator dividing q,
not merely cancellation modulo a prime. Three exact decorated witnesses
are retained, including their complete source words and transient valuations:

| Source conductor | Primitive source counts | Seed | Transient | Target period | Target native maximum |
| --- | --- | --- | --- | --- | --- |
| 29, source minimum 3811 | (41,65) | 15/29 | 18 | 9 | 121 |
| 29, source minimum 7055 | (41,65) | 19/29 | 15 | 9 | 121 |
| 2428309 | (15,24) | 2061/2428309 | 876 | 15 | 335727089 |

The first two targets have native phases (11,31,61,53,47,85,71,121,49).
Using F_q(X,Y)=3XY+q(X+Y), the first seed comes from
F_q(X_1,X_1)-F_q(X_0,X_2)=55680; remove 2^7 and divide by q^2.
The second comes from F_q(X_7,X_30)-F_q(X_6,X_31)=17632; remove 2^5
and divide by 29^2. All sources are anchored at their least native phase.
The retained inputs and replay reconstruct every intermediate edge and the
actual first return. A smaller seed alone is not being counted as descent.

The successful differences need not use genuinely quadratic information.
For consecutive exponent-one edges x_1=(3x+1)/2, x_2=(9x+5)/4,

    F(x_1,x_1)-F(x,x_2)=(x+1)/2.

For two exponent-one edges a to a' and b to b',
F(a',b)-F(a,b')=b-a. The first conductor-29 and the displayed large-prime
witness reduce to oddpart(x+1); the second is a phase difference.
The normalized shift preserves exact denominator q, since gcd(X+q,q)=1.
It cannot remove 186793 from the specified source. The
[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|denominator-period bound]]
then prevents a smaller period while that prime is retained. This is a
statement about this shift and this native domain, not all quadratic rules.

## Short mixed-power repair

The further seed rule is oddpart(abs(3^s x_i +/- 2^r x_j)), for
0<=s<=15, 0<=r<=24, with positive seed below the source maximum. On
S=(1^12,2,3,7) and q=13*186793 there are exactly 76 such representations
that remove 186793; all remove 13 as well. The distinct integer seeds are

    1,5,7,11,19,23,53,65,73,131,133,211,227,347,649,665,697.

Every one actually reaches 1. Full cancellation succeeds here, while
nontriviality fails. At p=186793, ord_p(2)=46698 and 3=2^6228.
Writing P_i for source prefixes, a minus seed can cancel only if

    6228(s+i-j)+(P_j-P_i-r)=0 modulo 46698.

The rectangle -14<=s+i-j<=29, -41<=P_j-P_i-r<=17 has only solutions
(0,0),(15,-24). It has no solution equal to 23349 modulo 46698, the
plus-sign condition. Both solutions satisfy 4(s+i-j)+(P_j-P_i-r)=0
modulo 12, forcing cancellation of 13 too. The replay checks the order,
the entire rectangle and the exact representations. No claim about larger
mixed exponent ranges is made.

## Half averages and the exact ordinary gap

For an actual equal-count half, Y_j=oddpart(X_j+X_(j+t)) need not give
consecutive actual target phases. For S=(1,1,2,2,1,1,3,3), q=11 the
half-average list is (21,37,61,33), but the actual map sends 61 to 97 and
33 to 55. If h_j=v2(X_j+X_(j+t)), its row is

    3Y_j+d = [2^e_j X_(j+1)+2^e_(j+t) X_(j+t+1)
              +d(2^h_j-2)]/2^h_j.

Neither differing exponents nor the extra forcing term disappears from
the internal rows merely because the halves have equal counts. Both full
ordinary half cancellations are still needed, and no proof makes them
supply all these internal rows.

The [[theory/g0_cycles/L11665_local_run_carry_obstruction/_index|local run obstruction]]
and the nonlocal decoder identify the repair that leads to the
[[theory/g0_cycles/L11662_signed_carry_language_descent/_index|signed carry language]].
Its literal closure and rank theorem are held. The missing input is a
source-dependent accepted path or an exclusion from D|C on one least
ordinary source. Native returns and finite search failures do not decide
that coverage statement. The original rank is unchanged throughout.

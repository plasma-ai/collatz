---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/bridge_estimate
desc: "A quantitative special case of the held ordinary zero-height return theorem, with its exact failure of unrestricted extension."
tags: []
sources: []
created: 2026-10-28T02:55:36Z
updated: 2026-10-28T02:55:36Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/bridge_estimate

***

This elementary calculation is a quantitative special case of
[[theory/g0_cycles/L2106_integer_zero_height_return/_index|the held ordinary return theorem]].
It gives no new coverage; that theorem also allows varying nonnegative
intermediate heights and weaker size hypotheses. The calculation
retains the actual S reset and gives an explicit slope bound.

Assume a paired unit segment has h=H>0 at n successive input
phases, h=0 at the next r>=1 input phases, and h=-H at the
endpoint. Let B=2^H, C=B-1, U_0=u>0 and U_end=-s<0, with
integers 0<3u<C and 0<3s<C. All phases of U are integers;
U is odd off height zero and even there. Retain positive physical
exponents, the actual S recurrence and ordinary endpoint values.
Write the normal word as a, the zero word as w, and

    A=sum(a), c=sum(w), v=-U_n,
    mu=3^(n+r)/2^(A+c).

The last normal edge enters zero, so its normalized exponent
exceeds H. Its output -v is a nonzero even integer. This forces
n>=3: for n=1 its numerator has magnitude less than C<B; for
n=2 the first negative magnitude is less than C/2, so the next
numerator has magnitude less than 5C/2<5B/2. Either is smaller
than 2^(H+1)*2=4B, the required size of that even output.

Exact difference transport gives

    C rho(a)=3^n u+2^A v,
    2^c s=3^r v,
    C rho(a)/3^n=u+s/mu.                                (P5)

Every positive n-word has rho(a)>=3^n-2^n. Therefore

    C rho(a)/3^n-u > C(19/27-1/3)=10C/27,
    mu < (C/3)/(10C/27)=9/10.                           (P6)

Here 3^r divides s, because it is coprime to 2^c. In particular
s>=3, C>9 and B>=16. The zero numerator obeys

    rho(w)/2^c <= (3/2)^r-1,
    rho(w)/(B 2^c) < 1/(3*2^r) <= 1/6.                 (P7)

The last strict bound uses 3^r<=s<C/3<B/3. Define the actual
light physical coordinates at the endpoints by

    Y=(S_0-u)/(2B),    Y'=(S_end-s)/(2B).

Unrolling S and using (P5), including both terms of its zero reset,
gives the exact identity

    Y'=mu Y+(mu u+s/B)/C+rho(w)/(B 2^c).                (P8)

It follows from (P6)--(P7) that

    Y' < mu(Y+1/3)+3/16
       < (9/10)Y+39/80 < Y             whenever Y>=5.  (P9)

Every ordinary positive nonfixed source satisfies this lower bound:
its odd values 1 and 3 cannot lie on a nonfixed cycle, since their
literal trajectories enter the fixed point 1. No global bound on
all source values has been assumed. No 3-primary divisor beyond
integer U is needed for (P5)--(P9).

For the height-seven amplitude-increase example, n=20, r=2,
u=7 and s=9. Directly,

    mu=31381059609/8796093022208,
    Y'=mu Y+92498894801/8796093022208,
    Y=52864351323015,    Y'=188599569817.

Thus its failure of |U| descent does not refute physical light
descent on this restricted bridge. A second exact path from
(7,31) to (-7,-9), with n=17 and r=2, has

    mu=1162261467/34359738368,
    offset=638268923/34359738368.

Both substitutions satisfy the entire calculation. They do not
prove arbitrary-source coverage.

The coefficient-three estimate is quantitative. Repeating its
minimal-numerator calculation with multiplier five yields 25/14
instead of 9/10, and hence no contraction. Positive 3x-1 changes
the seed orientation and the forcing sign in (P5); negative
3x+1 fails positive Y. These are limits of this conditional proof.
The retained primitive comparison cycles have no
even-even antecedent; that separate absence is not credited as
multiplier or sign separation of the unresolved global supplier.


## Failure past earlier negative heights

The exact ordinary seed pair (8Y+1,Y) at Y=45089471 has a
consecutive-crossing return with light endpoint
(3^12 Y+607537)/2^17=182818559>4Y. Its physical words are
(2,1,2,1,2,3,1,3,1,1,2,1) and
(1,1,1,1,1,2,2,1,1,1,1,1). The input heights are
(3,2,2,1,1,0,-1,0,-2,-2,-2,-3), ending at -3. The complete
S reset is +2203665408. The following physical exponents (1,2)
are also realized, giving the next actual U crossing.

Both zero resets are retained in the evidence: words (2) and (1)
take U from -4 to -3 and -2 to -3. The intervening negative
heights prevent using the nonnegative-interior theorem. This is
an ordinary local pair, not a closed source; its expansion does
not refute a compensation theorem using global ordinary S closure.
The [[research/g0_cycles/coupled_height_excursions/seed_returns|seed-return analysis]]
records the same missing global input and another local failure.

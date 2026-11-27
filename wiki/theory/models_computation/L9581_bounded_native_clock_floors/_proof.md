---
name: theory/models_computation/L9581_bounded_native_clock_floors/_proof
desc: "A positive lower bound on all intermediate inverse slopes and a bounded native block length bound every endpoint-ancestry floor."
tags: []
sources: []
created: 2026-10-28T22:56:33Z
updated: 2026-10-28T22:56:33Z
---

# theory/models_computation/L9581_bounded_native_clock_floors/_proof

***

For a native word w of length n and H odd inputs write
T_w(Y)=(3^H Y+B_w)/2^n. Its offset is nonnegative. Moving an odd
step right across an even step increases the offset, so

    B_w <= 2^(n-H)(3^H-2^H).

For H>=1, 2^(-H)-3^(-H)<=1/6. Therefore
B_w/3^H<=2^n/6; for H=0 the offset is zero.

Set z_j=c_j/a_j. Direct composition, preserving the intermediate
endpoint, gives

    a_(j+1)=a_j(p/q)2^n/3^H,
    z_(j+1)=(q/p)z_j+D_e/p-B_w/(3^H a_(j+1)).

Starting from z_0=0 and using a_(j+1)>=eta and n<=N yields

    z_j >= -2^N/[6 eta(1-q/p)].

For any terminal certificate integral on the original cylinder,
positivity of its native endpoint forces its integer predecessor
F_j(A g+C) to be at least 1. Its exact floor is

    g >= [1/a_j-z_j-C]/A.

Since a_j>=eta, this is bounded above by the stated constant.
Only a lower bound on intermediate slopes is needed; positive
excursions may be arbitrarily large. Thus unbounded floors require
arbitrarily small intermediate slopes or unbounded native block
lengths. A fixed bounded clock rectangle cannot prove their growth.

## Equal-length E_9 certificates

For three-step blocks, let s_j=2j minus the number of native odd
steps consumed backwards. Then a_j=3^s_j. Substituting eta=3^(-K),
N=3, A=2, C=-5 and q/p=8/9 gives (13*3^K+5)/2.

For the sharper assertion suppose s_j>=0 at every boundary. A
whole-cylinder certificate has an integer native path at any of its
integer source representatives. Its partial map is 3^s Y+c with
c integral: evaluating at that integer intermediate comparison
endpoint proves this integrality. With H odd steps and offset B in
the next three-step word, its new state is

    s'=s+2-H,
    c'=(3^s(5+2e)+8c-B)/3^H.

Initially (s,c)=(0,0). If c=0 at this state, an admissible H=2
block has c'=0; all other admissible blocks have c'>=1.
Indeed the three two-odd offsets are 5,7,10 and the one-odd
offsets are 1,2,4. Once c>=1, if s=0 then H<=2 and the numerator
is at least 5+8-10>0. If s>=1, H<=3 and it is at least
15+8-19>0. Integrality gives c'>=1. Induction proves a>=1,c>=0,
so F(1)>=1, and the positivity floor for Y=2g-5 is at most 3.

Temporary negative s is not covered. Such a state borrows native
odd steps from earlier input blocks, and a later state can repay
them. The explicit E_9 pumping construction does this and exceeds
the floor 3. The three-step boundary hypothesis is essential.

The argument concerns a certificate class, not the existence of an
integer orbit. It uses nonnegative 3x+1 offsets and D_e>=0; control
cycles are not removed. Full native compilers that never merge at
the selected comparison endpoint are outside its hypotheses.

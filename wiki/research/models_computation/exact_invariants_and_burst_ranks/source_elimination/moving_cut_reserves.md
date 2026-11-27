---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/moving_cut_reserves
title: "Moving cuts and their full inverse reserves"
desc: "The new incoming branches of an actual OOE block acquire growing ordinary-anchor reserves that bounded extra inverse work cannot cross."
tags: []
sources: []
created: 2026-10-28T23:15:00Z
updated: 2026-10-28T23:15:00Z
---

# Moving cuts and their full inverse reserves

***

This author-recorded analysis bounds early new branches in the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_selected_words|complete original-price supplier]].
It does not exclude all later incoming words. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_donor_payments|late guarded certificates]]
show why that distinction matters.

## Complete branch partition

At shifted H=x+1 the inverse letters are E:H->2H-1 and
O:H->2H/3, the latter only when 3 divides H. If the source moves
H->H', prepending the inverse of that actual letter to an old
incoming word preserves its donor and price, adding one to both
meeting clocks. Every other nonempty word starts with the other
legal inverse letter; check the empty word separately. This partitions
words, not endpoint values. Endpoint collisions do not justify pruning.

Use D=3^23, C0=452462283127,
N=181549864782+188286357654*j, n=(2^(N+36)-C0)/D and R=n+1.
Put z=9^h*2^(N-3h), 0<=h<N/3. At source clock 34+3h the value
is 4z-5, and the shifted OOE block is

    4z-4 -> 6z-6 -> 9z-9 -> (9z-8)/2.

The two new inverse-E roots are J1=12z-13 at clock35+3h and
J2=18z-19 at clock36+3h. The even cut is2 mod3 and has no
alternative O. A continuation V with inverse coefficients(u,b,d)
at row(a,delta)=(12,13) or(18,19), with X=2^(N-3h), gives

    Q=(a*u*9^h*X-delta*u-b)/d,
    D*d*(R-Q)=[d*2^(36+3h)-D*a*u*9^h]*X
              +d*(D-C0)+D*(delta*u+b).

Its forward head word is reverse(V) E, length|V|+1, once the
completed Q is checked positive, even and3-free. This keeps every
partial odd run and the whole signed carry.

## Ordinary reference anchors

Let U(c)=c/2 for even c and(3c-1)/2 for odd c. Root heads are
a*z-c0 with the following parameters.

| Root | a | c0 | Minimum reference ancestor m | nu |
| --- | ---: | ---: | ---: | ---: |
| J1 | 12 | 14 | 9 | 1 |
| J2 | 18 | 20 | 20 | 2 |

Every positive U-predecessor of14 is at least9; every positive
U-predecessor of20 is at least20. Completing all U-orbits from
1 through8 excludes14, and those from1 through19 exclude20.
Also U^4(9)=14. The shared evidence regenerates these full paths
and cycles; no statement about other U-orbits is needed.

At inverse length ell, with o odd and e even letters, through
o<=L=2h+nu the leading term stays integral. The shadow is therefore
-c for a positive ordinary U-predecessor of c0. Its inverse rules
are c->2c and c->(2c+1)/3, and the actual head is

    x=G-c, G=a*2^ell*z/3^o.

Hence c>=m and c<=c0*2^e. On the forward reference path,
3^(r mod2)*r<=lambda*U(r) with lambda1=27/13 and
lambda2=63/31. Even r has ratio2; the odd minima are9 and21.
Multiplication gives

    m*3^o <= c0*lambda^ell, 2<lambda, lambda^3<9.

Cubing and using integer exponents gives 3o-2ell<=1 for J1
and <=0 for J2. Consequently, while o<=L,

    G>=8*2^N, c/G<=7/32     for J1,
    G>=16*2^N, c/G<=5/16   for J2.

To see the first bound, square G/2^N and use
2ell>=3o-delta0, delta0=1 or0. Its minimum occurs at
o=2h+nu and is(a^2/2^delta0)*(8/9)^nu, namely8^2 or16^2.
For the second, c/G<=(c0/a)*3^o/(2^o*z), at most
(c0/a)*(3/2)^nu/8 since N-3h>=3.

Thus the head is at least(25/4)*2^N for J1 or11*2^N for J2,
above the original n. Any intervening inverse E increases it.
One more inverse O, x->(2x-1)/3, still leaves it above n.
A payer needs at least2h+3 odd letters on J1 or2h+4 on J2.

At o=L a necessary condition is

    m*3^(2h+nu) <= c0*lambda^(e+2h+nu).

For fixed B, the budget e<=h+B fails for every sufficiently large
h because lambda^3<9. The exact replay gives thresholds for
B=0,4,12,18,26. This is reserve-crossing cost, not an exclusion
of all words beyond the reserve or of all later source cuts.

## Other constants and the remaining step

The GE7 fixed centers -287/115 and -251/115 cannot give a
fixed formal-shadow merger with a dyadic source shadow. Their
odd conductor115, coprime to6, survives every O and E: no prime
dividing the reduced denominator can divide the updated numerator
3a+b or a. This excludes that fixed formal-center mechanism only;
source-dependent coefficients and numerical meetings are outside it.

The reflected cycles are used for a finite predecessor bound, never
as a claim that3x-1 terminates. Actual3x+1 integrality forces an
ordinary reference shadow only through the stated reserve. Extending
that conclusion past it would be invalid. A supplier must pay that
reserve, move to a later actual cut or construct another originally
affordable word. Fixed extra inverse work cannot supply it.

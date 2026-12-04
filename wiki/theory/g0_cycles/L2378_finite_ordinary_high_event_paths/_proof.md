---
name: theory/g0_cycles/L2378_finite_ordinary_high_event_paths/_proof
desc: "Exact argument and limitations for L2378."
tags: []
sources: []
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:35:00Z
---

# theory/g0_cycles/L2378_finite_ordinary_high_event_paths/_proof

***

## Adjacent reversed high letters

Set B=2^40, d=(B-1)/3=366503875925 and g=3. The following
three pairs (l,sigma) are positive odd integers:

| Phase | l | sigma |
| --- | ---: | ---: |
| 0 | 6695370645443280859781023063256421717 | 5910304007004853743007971 |
| 1 | 8865456010507280614511957 | 8307421187651 |
| 2 | 12461131781477 | 11 |

Writing W=l-B*sigma=g*z gives

    z0=65640888683452938157840830167806407,
    z1=-89550060715900515094073,
    z2=122167958647.

For j=0,1, direct integer substitution gives

    2^41*z_(j+1)=-(3*z_j-d),
    (3*l_j+1)/2^81=sigma_(j+1),
    (3*sigma_j+1)/2=l_(j+1).

All quotients are odd, so the valuations are exact. The inverse cone
sigma<l<B^2*sigma holds, gcd(z_j,d)=1 at every phase, and3*z2>=d.
Thus d is the actual reduced denominator of W/(B-1). The construction
does not place its first point in a crossing-seed orbit or close its sum.
The evidence also reconstructs analogous local witnesses at H3,5,8,21.

## A seed-reachable family with unbounded sum

Set H=7, B=128, c=127, C=129. There are no reversals in the following
finite word, written as a prefix p followed by a loop q:

    p=(1,1,1,1,2,1,3,1,1,1,2,3,2,1,1,3,10),
    q=(1,1,1,1,1,1,3,3,1,1,1,2,3,2,1,1,3,10).

Start W0=31 and use 2^alpha W'=3W-127. The initial crossing is valid
because0<3*31<127; its first negative value is-17, so the positive
excursion magnitude starts at the seed17. Exact valuation division along
p reaches W=-1, and q returns-1 to-1. Before each final letter10 the
input is-299. The two outputs are separated by q's18 letters of total37.
Their magnitudes1 are not eligible for the condition3s>=127.

For any integer j>=0 choose

    sigma0=27441783183919670611871 + j*129*2^73,
    l0=128*sigma0+31,  S0=256*sigma0+31.

The total word has35 letters and weight72. If P is its unsigned
numerator, the base sigma0 satisfies

    3^35*sigma0+P == 2^72 (mod 2^73).

Forward division gives positive odd phases at every letter, and each
literal3x+1 valuation is exactly the displayed exponent. These statements
are checked by direct integer arithmetic for j=0. For arbitrary j, at a
prefix with n letters and weight A the increase in sigma is

    j*129*2^(73-A)*3^n,

an even nonnegative integer. The increase in l is128 times as large.
Thus parity, exact valuations, positivity and the strict inverse cone
persist at every prefix. The initial sum is divisible by3 and not43;
this persists under2^alpha S'=3S+129. Therefore den(S/129)=43 at
every phase. Also gcd(W,127)=1 is preserved, so den(W/127)=127.
The corresponding height orders are ord_43(2)=14 and ord_127(2)=7.

Put Dq=2^37-3^18, Mq=2^37+3^18 and theta=127*Dq/(129*Mq).
At j=0 direct rational comparisons give |W_i|<theta*S_i at every
finite phase and2^37<theta*S_17. Increasing j increases every sum,
so these inequalities persist. S_17 is unbounded although the
inter-high weight stays37. Theta is a test parameter from q, not a
claimed full-source band parameter for a closed ordinary source.

The unsigned affine map of q instead has its unique fixed sum

    S*=129*P(q)/(2^37-3^18)=129/127.

At W=-1 this reconstructs l=sigma=1/127, which is not ordinary.
Thus the finite family cannot supply the missing complete source.
This proves the stated countercontrols at their exact scopes.

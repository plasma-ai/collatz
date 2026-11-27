---
name: theory/models_computation/source_elimination/L5501_complementary_phase_macro/_proof
desc: "Original guards, a decreasing odd-run valuation, exact original-rank comparisons, and the unpaid outward interface."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:00:00Z
---

# theory/models_computation/source_elimination/L5501_complementary_phase_macro/_proof

***

This proves [L5501](_index.md). Write T(x)=x/2 for even x and
T(x)=(3x+1)/2 for odd x. E and O always assert those native parities.
For positive x, let y be its odd part and put

    rho(x)=(2/3)^v3(y+1)*(y+1).

The original n, thresholdR and original atom remain fixed throughout.

## The original guard and companion

Solving 3^32*K+117065=0 modulo2^19 and K=2 modulo3 gives

    K=805175+1572864*j, j>=0,
    X=2845774708859980+3^33*j.

Thus n is positive, odd and divisible by three, and rho(n)=n+1=R.
The word W=(OOE)^12 EOEO O^6 EOEOEOEEO has length55 and sends n
to81X-19. Direct composition verifies the affine identity and all native
letters at j=0. Increasing j changes n by3*2^55, so the first55 letters
are identical at every lift. Every intermediate is positive.

The condition p+1=2^h*w is equivalent to

    243X-47=2^(h+4)*w.

For h>=3 this gives X=85 modulo128, in particular X=5 modulo16.
Consequently the next source word EOEO is native and gives

    T^59(n)=(729X-157)/16=3p+2,
    p=(243X-63)/16>0.

Here p is odd. Since p+1=(243X-47)/16 is not divisible by three,
rho(p)=p+1. Substitution of the original equation gives

    p+1=(3^37*K+3805259)/2^23.

The inequality p+1<R follows from

    (2^59-3^37)*K > 4*2^23+3805259,
    2^59-3^37=126176846412426125,
    4*2^23+3805259=37359691.

It holds for every positiveK, with no small-parameter exception. The
companion is selected as an original positive integer, not as a new
source whose current rank replacesR.

## Finite odd-run macro and terminal guard

At the paired entry (3p+2,p), both entries are odd as long as p is odd.
One O on each side preserves that relation. Writing p+1=2^h*w shows
that each such step lowers the positive valuation h by one. After
exactly h steps the pair is

    (3Q+2,Q),       Q=3^h*w-1 even.

The terminal guard 3^(h+1)*w=5 modulo8 gives Q=6 modulo8. Source
EE and companion EO therefore meet at the positive odd integer

    Y=(3^(h+1)*w-1)/4.

The clocks from the original labels are61+h and h+2. This is an
unbounded word family proved by its exact valuation, not a finite
increase in a search depth.

Every h>=3 has infinitely many actual original lifts. Explicitly, let

    M=2^(h+7),       c=5*3^(-h-1) modulo8,
    x_h=(2^(h+4)*c+47)*243^(-1) moduloM.

Because3^33 is odd, there is exactly one j moduloM with
2845774708859980+3^33*j=x_h moduloM. Its nonnegative lifts supply
positiveK and the exact odd w guard. These are varying original
integers; the argument does not identify an infinite adic branch with
one of them.

## No forward source rank payment

The finite prefix through clock58 has rank at leastR on the whole
guard X=85 modulo128. Here is a finite exact certificate and its
universal extension, retained in executable form with the proof.
Take the least nonnegative j0 solving
2845774708859980+3^33*j0=85 modulo128. At j=j0+128l the original
has the form n=a*l+b with a=3*2^62. Compose the native word
W EOEO OOO. At each odd value a_t*l+b_t before its endpoint set
s_t=v3(b_t+1). Direct integer arithmetic verifies

    s_t<v3(a_t),
    (2/3)^s_t*a_t >= a,
    (2/3)^s_t*(b_t+1) >= b+1.

There are41 such checks. Thus each rank is the displayed affine
function for all l>=0 and is at least the same originalR. Every even
prefix value reaches an odd value in this checked prefix and has the
same canonical rank as it. This certificate covers every h>=3 guard,
not just the terminal residue for h=3.

During the remaining common odd run the source has rank2(p+1), since
its plus-one coordinate is three times the companion's. This exceedsR:
in the originalK coordinate the numerator of2(p+1)-R is

    (2*3^37-2^59)*K+2*3805259+4*2^23 > 0.

The last two source letters are E,E and end at the oddY. All three
values have rank

    rho(Y)=(3^h*w+1)/2
           =(3/2)^h*(243X-47)/32+1/2.

For h>=3 this is at least(6561X-1141)/256. Meanwhile

    R=(2^55/3^32)*X-(2^36*117065/3^32)-4.

Both the slope and constant of the difference between that lower
bound andR are positive: their common denominator is
474373168346071296 and their numerators are2934293422202152993
and1842625897193893643. Thus the merger occurs before any source
rank belowR, including its endpoint. No exceptional positiveK is omitted.

## Complete even exit and an actual unpaid complement

Without the terminal guard, put e=v2(Q)>=1 and u=Q/2^e odd.
After the companion word E^e, source word
(EO)^floor(e/2) followed by E when e is odd gives

    e=2d:   (3^(d+1)*u+2,u),
    e=2d+1: (3^(d+1)*u+1,u).

For e=1 the next source E and companion O merge; the preceding
odd-endpoint guard is the part for which the stated no-payment proof
is supplied. For e>=2 this table does not assert a merger or a return
to the original entry. The clocks at the table's endpoint are59+h+e
and h+e. Any actual source rank payment along it is retained.

The h=3,e=2 guard exposes why the decreasing h is only a local rank.
For any H>=4 impose u=-1 modulo2^H. This is the binary condition

    w=-1/9 modulo2^(H+2),
    X=(128w+47)/243 modulo2^(H+9),

and the same odd coefficient3^33 supplies infinitely many actual
originals. At source/companion clocks64/5 the pair is(9u+2,u).
Write u+1=2^H*v. For r=floor((H-1)/3), the source follows(OEO)^r;
at its block endpoints it is

    9^(i+1)*2^(H-3i)*v-7,       0<=i<=r.

The intermediate negative offsets are-7,-10,-5, but every actual
value is positive. Odd source ranks in these blocks are at least6u+2.
The same bound holds through the entry's last two letters. The original
equations give

    X=(512u+1397)/6561,
    R=(2^64*u-D)/3^40,
    D=117065*2^36*3^8+4*3^40-1397*2^55 > 0.

Since2^64<2*3^40, R<2u. The finite original prefix and common odd
run already have rank at leastR, so these arbitrarily long later source
phases are unpaid too. The immediate replacement q=(9u+2-2)/3=3u
has rho(q)=3u+1>R and is ineligible. The oldp is still eligible.
This refutes that particular automatic reset, not every changed
companion or later meeting. It does not close the outward guard.

## A variable-clock repair of the long unpaid phase

The failure of the immediate reset has an explicit repair on an
unbounded subguard. Let the actual H=v2(u+1) be3r, r>=14. Write
u+1=2^H*v with v odd and set A=2r+2, Y=3^A*v. Assume the further
binary guard Y=155 modulo256. The original equation above gives

    3^8*X=2^(H+9)*v+885.

Because885=3*295, this forces v3(v)=1. At the earlier checkpoint
source9u+2=9*2^H*v-7, the full native word(OEO)^r gives Y-7.
Its actual source clock is64+H. The final even value need not share
the rank of the preceding odd value; it is checked separately below.

Select the new original companion

    m=2*3^(A-1)*v-1=(2/3)*Y-1,
    rho(m)=2^(A+1)*v/3.

This positive integer can exceed n in ordinary size; its canonical
rank is what the induction uses. Source EEOEEEO from Y-7 and
companion OEOEEOEE from m meet at(9Y+13)/128. The stated
Y class makes every letter native and the endpoint odd. The clocks
from the original labels are71+H and8.

Eligibility uses the original equation, not the current source scale:

    R=(2^(H+64)*v-2^64-D)/3^40.

Thus rho(m)<R follows from

    (2^(H+64)-2^(A+1)*3^39)*v > 2^64+D.

At r=14 the coefficient alone exceeds the right side. When r increases
by one its first term multiplies by8 and its second by4, so the positive
coefficient increases by more than a factor4. This proves eligibility
for every r>=14 and positivev, with no finite exception.

The source stays unpaid. Before the final even endpoint of(OEO)^r,
the previous block calculation gives ranks at least6u+2>R. In the
last seven-letter suffix, the odd ranks are

    (Y-3)/6,       (3Y+47)/64,

and the even values have the ranks of their following odd values.
Both exceed3Y/64 for the present positiveY. Also

    3Y/64 > 2^(H+1)*v > R,

because3^(2r+3)>2^(3r+7). At r=14 this is
617673396283947>562949953421312, and its ratio multiplies by9/8
at each increment. This includes the rank of Y-7 and the meeting.

For every r>=14 the subguard has infinitely many actual originals.
Let v_c=155*3^(-A) modulo256 and M=2^(H+17). The unique j moduloM
solving

    3^41*j = 2^(H+9)*v_c-3^8*2845774708859980+885 moduloM

gives v=v_c modulo256 through the original equation. Its nonnegative
lifts have positivev, exact valuationH, h=3 and e=2. This is a
finite original congruence for each parameter, not a substituted adic
orbit. The successful changed meeting lies beyond the long unpaid
phase; no increasing cap at its initial endpoint is being assumed.

The source/companion occupation boundary for this repair is
delta_n-delta_m, with cost at mostH+79 times the same original atom.
The other H phases, the other terminal Y classes and the other even
exits remain unresolved by this rule.

## Original mass, controls and scope

Under H(R), the eligible positivep terminates, and its literal meeting
proves termination of n. For the terminal guard define the signed
occupation difference using the61+h source steps and h+2 companion
steps. Its boundary is delta_n-delta_p and its cost is at most63+2h
times the unchanged original atom. No reassignment removes mass;
terminal flux is charged only at actual absorption.

For the first terminal macro, v2(n+1)=2 and v3(n+1)=0, so the canonical original atom is
4/R^2. Since2^h<=p+1<R, the sum of these original atoms over h>=H
is at most4*sum_(R>2^H)R^(-2)<=4*2^(-H). Also h<log2(R), so
the total displayed occupation bound is summable over these originals.
This is a tail for one macro's actual originals, not a tail for the
number of successive unresolved exits of a fixed original.

The original begins with native OO at n=3 modulo4. Both3x-1 and
5x+1 send such an n first to an even integer and fail the second O.
The complete control cycles through5 and17 for3x-1 and through13
and17 for5x+1 therefore retain positive mass. The construction uses
the same original binary and ternary coordinates throughout.

The terminal macro and the outward table are proved only at author
standing. The generalized earlier-phase selector and fixed-original
exhaustion remain open.

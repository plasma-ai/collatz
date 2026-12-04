---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge
desc: "Exact native run-rank charge, unblocking without descent, complete short-clock banks, and a fixed original's subsequent affordable merger."
tags: []
sources: []
created: "2026-10-28T21:45:00Z"
updated: 2026-10-29T12:21:15Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge/evidence/_index|evidence/]]: Exact fixed-original unblocking and payment witnesses, complete finite banks, run-rank identities and native control checks.

***

The calculations here retain one positive original and its original price.
They give an exact run-charge identity, a finite counterexample to
descent-before-unblocking, and an affordable merger after that same
original's actual failed departure. They do not establish payment for every
original. All proofs and computations are author-recorded, without an
independent examination.

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/_index|The pointwise payment obligation]]
is the consumer. [[theory/models_computation/source_elimination/L10005_unblocking_without_descent/_index|L10005 already disproves mandatory descent before unblocking]];
the example below also follows its actual continuation into a native merger.
The short-clock proof uses the small-carry divisibility mechanism of
[[theory/models_computation/source_elimination/L5513_odd_companion_window/_index|L5513's short-window completeness argument]],
here stated for the power-donor family with an explicit bound and both
clocks retained.

## Original, clocks and price

Use the native shortcut T(x)=(3x+1)/2 for odd x and x/2 for even x.
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the integral original and its entry clock]]:

    A=121033243190+125524238436*j, j>=0,
    N=3(A-2)/2,
    n=(2^36*2^N+17*2^30)/3^23-5,
    R=n+1, 2^(N-1)<R<2^N,
    T^(N+36)(n)=x_0=3^A-10.

For 1<=B<N-1, the donor head 2^B-1 is positive, has original price
2^B<R, and reaches z_(B,0)=3^B-1 after B steps. Every source clock below
is measured from x_0; every donor clock is measured from its own terminal.
H(R) denotes the strong-induction premise that smaller positive canonical
heads terminate. It pays an actual meeting with one of these donors, but
does not supply that meeting.

For any positive x, let y be its odd part and define
rho(x)=(y+1)*(2/3)^v3(y+1). Comparisons of rho(x_t) always use the
unchanged R. Large x_t alone does not certify large rho(x_t).

Write the exact native affine identities

    2^t*x_t=3^(A+o_t)+C_t, C_0=-10,
    K_t=C_t+2^t, mu_t=3^o_t/2^t,
    S_t=sum_(s<t, step s even) 2^s/3^o_s.

An odd step sends K to 3K; an even step adds 2^t to K. Consequently

    K_t=3^o_t*(S_t-9),
    x_t+1=mu_t*(3^A-9+S_t).

Unblocking means the first U with K_U>=0. If an even-step endpoint
has mu<=1/18, its E-sum contribution is at least 9, so unblocking has
occurred. Conversely U finite implies only that some even s<U has
mu_s<=U/9: at least one of at most U terms in S_U is >=9/U.
This growing threshold is not a descent bound. Universal unblocking
and payment after unblocking are different open inputs.

## A fixed source unblocks above its original rank

Take

    j=326211293769454532,
    A=40947424219633052009462035142,
    N=61421136329449578014193052710.

Its first 63 native bits, with 1 meaning odd, are

    P=111100110101101101011011011010110110101101101101011011010110110.

Exact replay gives U=63, K_63=3112045752492430087,
mu_63=12157665459056928801/9223372036854775808 and
min_(0<=t<=63) mu_t=1. Thus x_t>=x_0 through U by the E-sum identity.

The finite word is reproducible without assuming a future of an infinite
survivor. Start with the forced OOOO prefix, thereafter choose E when
mu>=2 and O when mu<2, and stop at the first crossing. After the first
two E steps, 1<=mu<3; each later even contribution is >1/3, so the
construction terminates. If D is the nonnegative affine constant of this
word and o its odd count, its initial residue is -D*3^(-o) modulo 2^63.
Adding 10 and binary-lifting the progression gives the displayed least j
modulo 2^59. Freeze this j before replaying any later steps. The isometry
v2(3^(A0+DA*j)-3^(A0+DA*j'))=4+v2(j-j') supplies this lift; it follows
from the even-exponent lifting formula and v2(DA)=2.

For the rank check set q_t=v2(x_t) and J_t=C_t+2^(t+q_t). The native
replay gives q_t<=2, J_t nonzero, and r_t=v3(J_t)<=5. Since

    2^(t+q_t)*(oddpart(x_t)+1)=3^(A+o_t)+J_t

and r_t<A+o_t, the actual ternary valuation is exactly r_t. Therefore

    rho(x_t)>3^(A-1-r_t)/2^q_t>2^N>R.

The second inequality is certified by 3^12>2^19 and
19*floor((A-1-r_t)/12)-q_t>=N for each t<=63. In addition C_t<-1
through this prefix. Every power donor's native affine constant is odd
and >=-1: its first step is even, and an odd step at s>=1 sends c>=-1
to 3c+2^s>=-1. Hence there is no formal power-donor merger by U.
This rules out neither other cheaper heads nor arbitrarily late donor
visits. The actual subsequent power-donor merger is described below.

## Complete short-clock bank and literal rigidity

A formal merger at clock s with B=A+d means equality of both affine
coefficients and constants. It requires d=o_s-o_(B,s). For s<=T,
monotonicity of o_s and s-o_s gives the complete interval

    o_T-T<=d<=o_T.

Thus only T+1 offsets can matter through T, even though the affordable
bank has order A donors. Every offset in the following six tests is
originally affordable. The full first-merging offset lists are retained
in the evidence assets.

| Fixed j | Complete interval through T | First formal clock T |
|---|---|---:|
| 0 | [-116,110] | 226 |
| 37 | [-54,75] | 129 |
| 68 | [-1259,1277] | 2536 |
| 199 | [-1448,1564] | 3012 |
| 314 | [-1713,1710] | 3423 |
| 187 | [-3140,3025] | 6165 |

These are finite facts about the full power-donor bank, not asymptotic tail estimates
or refutations of a universal polylogarithmic allowance. Enlarging a
restricted bank cannot improve these particular early records.

**Short-clock rigidity.** If A>=3T+3 and B>=1, a literal meeting of
3^A-10 and 3^B-1 at native clocks t,s<=T forces t=s and a formal
merger. To prove this, write the two affine expressions as above, with
donor odd count p and constant D. A word of length l has nonnegative
additive constant at most 3^l-2^l, by induction. Hence
|C|<=10*3^t and |D|<=3^s. Positivity gives
x_t>=3^(A-1)/2^T and z_s<(3/2)^T*3^B, so a meeting implies
B>=A-T. At that meeting,

    2^s*3^(A+o)-2^t*3^(B+p)=2^t*D-2^s*C.

The right side has absolute value <=11*6^T. The left side is divisible
by 3^m with m>=A-T>=2T+3, and 3^(2T+3)>11*6^T. Both sides must
vanish. Unique factorization gives t=s and A+o=B+p, then C=D.
The six records therefore also exclude an earlier literal meeting with
any power donor when both elapsed clocks are smaller than the listed T.
The proof does not extend to unrestricted donor clocks or arbitrary heads.
Outside its scale hypothesis, source 71 (A=4) meets donor 2 (B=1) at
source clock 64 and donor clock 0.

## Exact rank charge at a native run exit

For positive odd x write x+1=2^k*v with v odd and r=v3(v).
Its next k odd steps give z=3^k*v-1. Let q=v2(z)>=1, y=z/2^q,
and r'=v3(y+1); these are actual run lengths and an actual next odd
source. Put s=v3(2^q-1). Elementary lifting gives

    s=0 if q is odd; s=1+v3(q/2) if q is even.

Since 2^q*(y+1)=3^k*v+(2^q-1),

    r'=min(k+r,s) if k+r!=s;
    r'>=s if k+r=s.                                    (RV)

Equality of the two valuations does not force an increase: x=13 has
k=1,v=7,r=0,q=2,y=5 and s=r'=1. For x=45, the same k,r,q instead
give y=17 and r'=2. Ternary units need not cancel. Resonance s=k+r
requires q=2*3^(k+r-1)*m with 3 not dividing m.

Direct division of the two canonical ranks gives

    rho(y)/rho(x)=(3/2)^(k+r-r')*2^(-q)
                 *(1+(2^q-1)/(3^k*v)).                 (RC)

The final factor lies strictly between 1 and 2. Thus r'>=k+r forces
even q>=2 and gives a local rank drop by a factor <2^(1-q)<=1/2.
This may still leave the rank above the original R.

At successive odd-run boundaries, the ternary terms telescope:

    log2(rho(x_m)/rho(x_0))
      =sum_i [k_i*log2(3/2)-q_i]
       +(r_0-r_m)*log2(3/2)
       +sum_i log2(1+(2^q_i-1)/(3^k_i*v_i)).             (TC)

The first sum is o_t*log2(3)-t; the last sum is positive. Counting every
favorable r_(i+1) as a fresh independent credit double-counts its cost at
the next boundary. This attempted aggregate charge still needs a pointwise
odd/even balance or a sufficiently large actual endpoint cancellation.
The exact formula alone supplies neither. The evidence checks (RV)/(RC)
for all 50,000 odd x<100001, including 5510 equal-valuation cases and
5774 high-credit local drops.

## Compact native donor departures

For every j in the guard j=326211293769454532 modulo 2^59, the source
prefix P fixes the donor B=A+13 prefix too. Separate native affine replay
gives at clock 63

    z=3x+2, relative state (e,c)=(1,2).

Here the general relative state means u*z=v*x+c with
u=3^max(-e,0), v=3^max(e,0). The donor is positive and originally
affordable because A+13<N-1. The relation is exact, not merely a residue
match: the first 63 source bits fix Y modulo 2^63, which fixes the
donor 3^13*Y-1 modulo 2^63 and both affine word constants.

Native substitution gives

    (1,2) --O--> (1,2),
    (1,2) --E--> (1,1) --O--> (0,0),
                         --E--> (2,2).                 (EX+)

Thus any suffix O^m E O pays this same donor. The O phase has finite
length for a positive integer because it is v2(x+1). No bound on the
number of later failed departures follows. The reverse relation
3z=x-2, state (-1,-2), similarly gives

    (-1,-2) --O--> (-1,-2),
    (-1,-2) --E--> (-1,-1) --E--> (0,0),
                           --O--> (-2,-2).             (EX-)

Simultaneous positive originally affordable donors of both types would
pay at the first E and the next bit. This is a conditional local
certificate, not a supplier of those two donors.

Appending 24 repetitions of each following suffix to P, then freezing
its least nonnegative lift j, gives the finite tests below. Each source
retains rho(x_t)>R throughout its tested prefix, but each nevertheless
pays a cheaper donor. Their exact j values and words are retained.

| Suffix | Endpoint | First formal payment (clock,d) |
|---|---:|---|
| 110 | 135 | (67,13) |
| 101 | 135 | (66,13) |
| 110101 | 207 | (67,13) |
| 1101110 | 231 | (67,13) |
| 1110110 | 231 | (68,13) |
| 11110111000 | 327 | (69,13) |
| 11110110100 | 327 | (69,13) |

The attempted unpaid expanding-run obstruction therefore fails these
tests. In fact (EX+) pays every concatenation of 110/101 after P by
clock 67, every concatenation of 1101110/1110110 by 68, and every
concatenation of the two long blocks by 69: the first E is followed by O,
inside the first block or at the start of the next. This is a payment
certificate for this guard. It does not place arbitrary block starts in
the guard or settle L10012, L10019 or L10020. Finite lifts remain different
positive originals, not an infinite survivor.

## Continue the frozen original without choosing another lift

The fixed original that first unblocks at 63 takes a failed EE departure:

| Clock | d=13 state (e,c) | Next source bit |
|---:|---|---:|
| 63 | (1,2) | 1 |
| 64 | (1,2) | 0 |
| 65 | (1,1) | 0 |
| 66 | (2,2) | 0 |
| 67 | (2,1) | 1 |
| 68 | (1,-1) | 0 |
| 69 | (2,-1) | 1 |
| 70 | (1,-2) | 0 |

Its first full power-donor-bank formal payment is at clock 121, including d=5 and
d=13. The complete offset interval is [-52,69], all affordable. The
source rank stays above R through 121; q_t<=6 and r_t<=5. Here the
rank lower bound uses x_t>=3^(A-1)/2^t and the exact inequality
19*floor((A-1-r_t)/12)-(t+q_t)>=N. Payment is by a native donor merger,
not by rank descent. The source head clock is N+157; the donor head
clocks are A+126 and A+134. Short-clock rigidity rules out an earlier
unequal-clock power-donor meeting with both clocks <=120. No claim
about other heads or longer donor clocks is implied by this bank calculation.
In fact, [[theory/models_computation/source_elimination/L10031_early_full_carry_payment/_index|L10031's full-carry entrance]]
already pays this same original at source clock 4 and canonical donor clock
54. The compact departure and re-entry here remain exact pairwise facts;
they are not an interval of nonpayment by the entire cheaper-head bank.

The proposed mandatory simultaneous compact-pair supplier also fails its
first test. To search both e=1 and e=-1 through T, the complete offset
interval is [o_T-T-1,o_T+1]. All its donors are affordable in these tests.

| j | Clocks with (1,2) before payment | Clocks with (-1,-2) before payment | Simultaneous |
|---|---|---|---|
| 0 | 150,151,186,187 | 157,158,159,221,222,223,224 | none |
| 37 | none | 126,127 | none |
| 326211293769454532 | 63,64,107,108,109,119 | 113 | none |

Alternating appearances cannot be treated as simultaneous: the actual
departures change the other donor's relation. The false premise is
simultaneous availability before the first formal payment, not the
conditional two-donor certificate. A one-sided re-entry estimate remains
possible and unproved.

## Controls, remaining input and evidence

The compact rules use the multiplier and sign. For 5x+1, z=3x+2
fails to remain fixed under common odd steps, already at x=1,z=5.
With coefficient 5 the fixed carry would be 4/3, not an integral carry.
For 3x-1 the sign-reflected relation has carry -2, but positive source 1
can stay all-odd forever. The evidence additionally replays the positive
3x-1 cycles through 5 and 17 and the positive 5x+1 cycles through
1,13,17. These controls rule out any map-independent global payment
inference from the transport algebra. The native original, actual carry
and unchanged head price are essential throughout.

After an affordable finite bank settles in {1,2} under H(R),
F=(2u-c)/v=x+(u/v)*(2-z)>=x and x<=2u+|c|<=3H. These already retained
[[theory/models_computation/source_elimination/L10010_relative_bank_coverage/_index|relative-bank consumers]]
explain why a late bank bound still needs information about the source.
They do not preclude an early return mechanism, where cancellation of
large native values can carry real information. Under H(R), payment by
an originally cheaper meeting or actual rank descent is equivalent to
termination of this family member: one direction uses induction, and
termination supplies rank 2<R. No strictly weaker keystone follows.

The missing input is a pointwise originally affordable re-entry or
aggregate-charge estimate across all actual failed compact-pair exits,
retaining the exact power 3^A. The run-rank formula exposes its cost;
the compact rule supplies a favorable local event. Neither forces its
required occurrence or bounds the intervening cost for every prescribed
j. General entry, universal unblocking, cumulative exits and the three
positive block exclusions remain separate gaps. No finite tail fit or
short-period center scan refutes every possible charge.

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge/evidence/_index|The executable evidence]]
reconstructs all fixed inputs, carries, exact finite first times and
scope controls. Its finite checks accompany the proofs above; they do
not replace the missing universal estimate.

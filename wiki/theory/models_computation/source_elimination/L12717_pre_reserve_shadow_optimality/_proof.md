---
name: theory/models_computation/source_elimination/L12717_pre_reserve_shadow_optimality/_proof
title: "Pre-reserve control-shadow optimality: proof"
desc: "The positive 3x-1 shadow proves a sharp minimum over every native odd-predecessor path before the ternary reserve is exhausted."
tags: []
sources: []
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:23:09Z
---

# Pre-reserve control-shadow optimality: proof

***

Let A>=4 be even, N=3A/2-3, and y=3^A-10. An odd predecessor step is
U_s(x)=(2^s x-1)/3, s>=1, whenever integral. Any positive odd ancestor
whose forward path has r odd steps to y is obtained by r such choices.
For r<=A its value has the exact form

    x_r=2^S_r*3^(A-r)-c_r,
    c_0=10, S_0=0,
    c_(r+1)=(2^s c_r+1)/3, S_(r+1)=S_r+s.

At every step up to r=A, the leading power of3 before division is still
divisible by3. Thus native integrality of U_s is exactly integrality of
the displayed positive c recurrence. After the first step c is odd.
Every such c is an ordinary ancestor of the known positive 3x-1 cycle
5,7,10. This is a finite literal implication, not a conjecture about other
3x-1 orbits.

The least admissible s gives the unique sequence

    c_0=10, c_1=7, c_2=5, c_3=7, c_4=5,...,
    S_g(0)=0,
    S_g(r)=(3r-1)/2 for r odd,
    S_g(r)=3r/2-1 for positive even r.                (1)

In fact every admissible inverse path satisfies S_r>=S_g(r), with equality
only on this greedy path. The greedy choice is not being assumed optimal.

Proof. At a first nongreedy choice from10,5 or7, the new c leaves the
cycle. It can never return to5 or7, because its forward accelerated
3x-1 path is deterministic. The positive odd integers below9 outside
5,7 are1 and3, whose forward orbits reach1. Hence every c after this
departure is at least9. The first departure has 2^s c>=18 as well:
s>=3 from10 or7, s>=4 from5. Every subsequent step also has2^s c>=18.
Consequently throughout the excursion

    c_next/(2^s c)=(1+1/(2^s c))/3 <=19/54.

For q steps since departure from c=a in{10,5,7}, this gives

    2^(S_exc) >= (54/19)^q * 9/a.                    (2)

Now (54/19)^2>8. For even q, the corresponding greedy factor is8^(q/2)
from5 or7, or (1/2)*8^(q/2) from initial10. The bound (2) is strictly
larger in each case. For odd q, the greedy factor is4*8^((q-1)/2) from5
and2*8^((q-1)/2) from7 or10. The three exact inequalities

    (54/19)*(9/5)>4,
    (54/19)*(9/7)>2,
    (54/19)*(9/10)>2

again prove strict excess. Adding the common prefix proves (1)'s optimality.
The argument covers arbitrarily large nonminimal s, not a capped search.

There is also a normalized offset comparison. Put z_r=c_r/2^S_r. Then

    z_(r+1)=z_r/3+1/(3*2^S_(r+1)).

The count bound holds at every prefix, so induction gives
z_r<=c_g(r)/2^S_g(r). It follows that

    x_r >= 2^(S_r-S_g(r)) * x_g(r) >= x_g(r).         (3)

The greedy physical ancestors are

    r=2s>=2: x_g=2^(3s-1)3^(A-2s)-5,
    r=2s+1:  x_g=2^(3s+1)3^(A-2s-1)-7.

Their minimum over0<=r<=A is x_g(A)=2^(N+2)-5. For the even indices
this follows from3/sqrt8>1. The odd minimum is at A-1 and equals
3*2^(N+1)-7, which is larger. The r=0 comparison follows directly for
A>=4. Every nongreedy ancestor is larger still by (3).

Therefore, for any original price R<2^N, a canonical head Q-1 with Q<R
cannot reach y using at most A odd steps, regardless of its number of
even steps. It would be an odd ancestor x_r>=2^(N+2)-5>R-1. A paying
donor at this particular exit must consume strictly more than A odd
divisions in reverse. Canonical normalization is included: it adds odd
predecessor steps and must be charged to the same r. It may cross r=A;
the theorem gives no exclusion after that crossing.

This excludes pre-reserve non-greedy recovery at this exit.
At r>A the coefficient 3^(A-r) is no longer an integer divisible by3,
so the positive control-shadow recurrence need not be integral. That is
the exact point at which this proof stops. It does not exclude the known
L12433 common future, donors reaching later actual source cuts, or the
R320/Q112 example, whose original price exceeds2^N at A=6.

Controls: the proof deliberately uses the known 3x-1 cycle as a cost
comparison, not as a termination theorem for that control. The integral
shadow exists because this one source is3^A-10 and r<=A. A formal word,
2-adic continuation, or a varying family supplies no positive ordinary
source beyond these hypotheses.



## The minimal continuation after the reserve

For the ordinary arithmetic family of L12433, put

    D=3^23, C0=452462283127,
    N=N0+P*j, N0=181549864782, P=188286357654, j>=0,
    R=(2^(N+36)-C0)/D+1.

Then x_A=2^(N+2)-5.
The canonical normalization at the last two pre-reserve odd ancestors
gives Q0=(64/81)(2^N-1), and

    81*D*(Q0-R)=458885829312*2^N+22998684003372>0.

Four further minimal inverse odd steps have s=1 and reach Q0-1.
Their canonical normalizations all give the same unpaid rank Q0:
the valuation of x+1 decreases successively from four to zero.
The next minimal step has s=2 and gives

    x_(A+5)=(256*2^N-661)/243,
    Q5=x_(A+5)+1=(256*2^N-418)/243.

This is again unpaid, since

    243*D*(R-Q5)=-7401820932864*2^N-47719693595214<0.

The exact residues 2^N0=649 modulo729 and 2^P=1 modulo729,
where N=N0+P*j, imply 3 divides x_(A+5) for every j. Hence this
minimal odd-predecessor path stops. These are ordinary integer native
steps, checked modulo sufficient powers of3 without constructing 2^N.
Nonminimal choices after r=A and different source cuts remain open.

For the distinguished parameter, the retained L11641/L11642 argument
already treats a larger cut/excess range. The uniform lower-count result
here does not extend that fixed-input exclusion. Its proof explains
exactly why pre-reserve shadow optimality does not control the rational
shadow after the reserve is exhausted.

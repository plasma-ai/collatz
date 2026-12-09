---
name: theory/models_computation/source_elimination/L10053_native_pair_haar_coalescence/_proof
desc: Conditional Haar cylinders, a weighted exponent-walk occupation bound, return-chain drift and the infinite-mean obstruction.
tags: []
sources: []
created: 2026-10-28T17:30:31Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L10053_native_pair_haar_coalescence/_proof

Use the integral pair decoder of
[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_index|L10050]].
Its future source bits are independent fair bits. This is also the
parity process of a Haar source x in Z_2: a length-t native word
specifies x0=r+2^t*u, and its current coordinate is 3^o*u plus an
integer. Conditional on that word, u and hence the current coordinate
are Haar. A finite stopping time partitions into these cylinders, so
the same conditional statement holds there. Conditioning on a pair
state obtained from the prefix reveals no additional future source bit.

## Embedded walk and holding times

The exponent moves exactly when c is odd. At such a time it increases
by one if the next source bit is 0 and decreases by one if it is 1.
That bit is conditionally fair. At exponent move times the exponent is
therefore a simple symmetric random walk.

Two 2-adic integers share their first k parity bits exactly when they
are congruent modulo 2^k. Along any common prefix their difference is
multiplied by an odd unit and divided by 2^k. The first differing bit
therefore has zero-based index v2(z-x). (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) For e!=0 set
v(e)=v2(3^e-1); elementary factorization gives v(e)=1 for odd e and
v(e)=2+v2(|e|) for even e. With w=v2(c), interpreted as infinity when
c=0, the holding time H including the next exponent move satisfies

\[
H=w+1\quad(w<v(e));\qquad
H=v(e)+1+G\quad(w\ge v(e)),
\]

where P(G=k)=2^(-k-1) for k>=0. Indeed z-x is an odd-unit multiple
of (3^e-1)x plus the carry, whose valuation is fixed in the first case
and has a fresh Haar factor in the second. Thus, uniformly in c,

\[
\mathbb E(H\mid\text{current state})\le v(e)+2\le |e|+4.
\]

At e=0,c!=0 the wait is deterministically v2(c)+1. All holds are
finite almost surely. The embedded symmetric walk reaches zero from
every finite exponent, and every excursion away from zero returns
almost surely. This alone does not control the returning carry.

## Weighted carry excursions

Put r=c/3^|e|. Direct substitution in the decoder gives
r'=M*r+eta, with |eta|<=1/2, and the following multipliers:

| case | M |
| --- | --- |
| c even, source bit b | 3^b/2 |
| c odd, e!=0, move away from zero | 1/2 |
| c odd, e!=0, move toward zero | 3/2 |
| c odd, e=0 | 1/2, with absolute noise 1/6 |

Let a=19/20, f(e)=a^|e| and V=f(e)*sqrt(|r|). At even c the mean
multiplier on sqrt(|r|) is lambda=(1+sqrt(3))/(2*sqrt(2))<1.
At odd c and nonzero e the weighted mean multiplier is

\[
\frac12\left(\frac a{\sqrt2}+\frac{\sqrt{3/2}}a\right)<1.
\]

For an exact check, sqrt(3)<7/4, sqrt(2)>7/5, and
a+(7/4)/a=1061/380<14/5. Subadditivity of the square root and
f(e')<=f(e)/a give, while e!=0,

\[
\mathbb E(V_{t+1}\mid\mathcal F_t)\le V_t+f(e_t)/a.\tag{1}
\]

Start at exponent 1 or -1 and stop on the next visit to zero. The
embedded symmetric walk has expected visit count 2 at every absolute
level h>=1. This follows by killing also at a finite upper boundary,
using the gambler's-ruin Green function, and increasing that boundary.
The conditional holding-time bound can be applied at each visit;
independence of different holds is unnecessary. Therefore

\[
\mathbb E\sum_{t<\text{return}}f(e_t)
\le 2\sum_{h\ge1}a^h(h+4)
=2\left(\frac a{(1-a)^2}+\frac{4a}{1-a}\right)=912.
\]

Apply (1) up to bounded stopping times and then Fatou's lemma.
At return, e=0 and V=sqrt(|c|). The excursion increases its expected
value by at most 912/a=960 beyond the initial V. The finite weighted
occupation is essential; the unweighted expected excursion length is
infinite.

## Return-chain drift and absorption

At e=0,c!=0 let k=v2(c). During the k matching steps the carry is
multiplied by 3^b/2, so the expected square root is multiplied by
lambda^k. The departing mismatch has |e|=1 and
|r'|<=|c|/2+1/6. Combining with the excursion estimate proves, at
successive zero-exponent returns,

\[
\mathbb E\sqrt{|c_{\rm next}|}
\le\frac a{\sqrt2}\lambda^k\sqrt{|c|}+\frac a{\sqrt6}+960
\le\frac7{10}\sqrt{|c|}+961.\tag{2}
\]

Outside |c|<=16000000, the nonnegative function sqrt(|c|) decreases
by at least 1 in conditional expectation. Summing the stopped drift
inequality proves a finite expected number of return-chain steps to
that finite set. Repeat the argument after any later departure.
Every physical excursion between those returns is almost surely finite.

At e=0 an explicit controller reaches (0,0). For even nonzero c use E,
which gives c/2. For c=1 modulo 4 use OE, giving (3c+1)/4; for
c=3 modulo 4 use EO, giving (3c-1)/4. At c=1 use the terminal word
EEO; at c=-1 use OEE. Each rule returns to exponent zero and strictly
decreases |c|. For |c|>=2 its factor is at most 5/6. Four rules,
each of at most two letters, halve the magnitude since (5/6)^4<1/2.
Thus 8*bitlength(|c|)+3 letters suffice. On the stated finite set this
is at most 195 letters.

Each such prescribed word occurs with conditional probability at least
2^-195. Following a failed bounded trial, first return to exponent zero
and then to the finite carry set; both happen almost surely by the
arguments above. Choose the next trial then, so trials do not overlap.
Conditional failure probabilities multiply to at most
(1-2^-195)^k for the first k trials. This tends to zero and proves
almost-sure formal absorption. Reaching exponent zero first handles
an arbitrary initial e; initial (0,0) needs no argument.

A finite prescribed prefix merely produces another fixed integral
state, with fair future bits. Countable intersections of the resulting
full-measure sets prove the countable-family assertion.

## Infinite mean for the prescribed pair

Starting at (3,269), four source O letters give (1,140). Let tau be
the further physical formal absorption time and sigma the number of
embedded exponent moves until its first visit to zero. Then tau>=sigma.
For a symmetric walk started at 1, the reflection/ballot count gives

\[
\Pr(\sigma>2k)=\frac{\binom{2k}{k}}{4^k}\ge\frac1{2\sqrt k},
\qquad k\ge1.
\]

The lower inequality follows by induction: the ratio of consecutive
central-binomial probabilities is (2k+1)/(2k+2), at least
sqrt(k/(k+1)). Summing this lower tail proves E(tau)=infinity.
The finite evidence counts surviving prefixes through 24 further bits;
it does not prove a matching upper rate.

## Pointwise and control limitations

The positive pair 5,1 is an exceptional input: its values meet but its
state never formally absorbs, as L10050 shows. A full-Haar-measure
statement does not force the actual bits of any prescribed ordinary
integer to follow a controller word. Binary-cylinder measure is not a
pointwise exhaustion or an original-priced atomic estimate.

Under x -> -x the 3x+1 and 3x-1 parity processes agree, and c -> -c
conjugates their integral decoders. The same Haar argument is therefore
compatible with the 3x-1 positive cycles. For 5x+1 the even-c
square-root multiplier becomes (1+sqrt(5))/(2*sqrt(2))>1, invalidating
the contraction estimate. Neither control is erroneously excluded.

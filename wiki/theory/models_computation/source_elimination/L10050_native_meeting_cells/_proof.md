---
name: theory/models_computation/source_elimination/L10050_native_meeting_cells/_proof
desc: Exact affine classification, exponent-carry decoding, canonical rank and the limits of finite numerical roots.
tags: []
sources: []
created: 2026-10-28T17:30:31Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L10050_native_meeting_cells/_proof

Write E for x/2, O for (3x+1)/2, and encode them by 0 and 1. A word is
native when each letter agrees with the parity of its current integer.
For a word of length t and odd count o, direct composition gives

\[
T_w(X)=\frac{3^oX+\kappa_w}{2^t}.
\]

Starting at kappa=0, an E leaves the constant numerator unchanged and an
O at zero-based position i replaces it by 3*kappa+2^i. Every length-t
word specifies exactly one source residue modulo 2^t: its affine numerator
is divisible by 2^t precisely on that residue, and integrality of the
final numerator forces integrality at every preceding step. At an odd
letter, integral (3x+1)/2 forces x odd; at an even letter, integral x/2
forces x even. This also proves nativeness from the residue. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

Multiplying the proposed endpoint equality by 2^(t+q) gives exactly
L*X+B=0 in the statement. Solving this linear equation gives the three
cases. The original integrality and native-domain conditions remain
attached to each case. In particular, a numerical root is one source,
not an entire residue class. The argument permits independent t and q.

## Exact exponent and carry

For synchronized entries retain integer e,c with

\[
3^s z=3^r x+c,\qquad r=\max(e,0),\quad s=\max(-e,0).
\]

If the source bit is b, parity of this equality forces the donor bit
a=(b+c) mod 2. Set D=c/3^s. One step gives

\[
e'=e+a-b,\qquad
D'=\frac{3^aD+a-3^{e'}b}{2},\qquad
c'=3^{\max(-e',0)}D'.
\]

Substitution proves that c' is an integer. Explicitly, for even c its
value is c/2 if b=0, and if b=1 it is (3c+1-3^e)/2 for e>=0 or
(3c+3^(-e)-1)/2 for e<0. For odd c and b=1 it is
(c-3^(e-1))/2 for e>=1, and (3c-1)/2 otherwise. For odd c and b=0 it
is (3c+1)/2 for e>=0, and (c+3^(-e-1))/2 otherwise.

The only first entrances into (e,c)=(0,0) come from
(e,c,b)=(1,1,1) and (-1,-1,0). If c is even, e cannot change and a
nonzero c cannot become zero with e=0. If c is odd, e changes by one;
substitution at e=1 and e=-1 gives the two listed gates.

This is an exact countable-state decoder. It is not a finite-state
classification of infinite paths. For power entries x=3^A-10 and
z=3^(A+d)-1 its initial state is (d,10*3^d-1) for d>=0 and
(d,10-3^(-d)) for d<0. All integer offsets are permitted when A+d>=1.

Formal absorption implies a numerical meeting, but the converse fails.
Starting x=5,z=1,e=0,c=-4, three native steps give x=z=2,e=1,c=-4.
The equal pair subsequently cycles through 2 and 1 while e stays 1.
The exact numerical diagonal is instead

\[
c=(3^s-3^r)x.
\]

If x_t=(3^oY+C)/2^t and e!=0, this is equivalent to

\[
Y=\frac{2^t c-(3^s-3^r)C}{(3^s-3^r)3^o}.
\]

For a prescribed Y=3^A, reduce this rational value and test whether it
is a positive integral power of 3 of exactly exponent A. This avoids
expanding the prescribed enormous power. For e=0 the condition is c=0.
Neither test permits replacing the prescribed source by a favorable root.

## Original rank and physical clocks

For a positive integer n, let u be its odd part and write
u+1=2^a*3^b*w, with a>=1 and gcd(w,6)=1. Define

\[
\rho(n)=(u+1)(2/3)^b=2^{a+b}w.
\]

This is a positive integer. The canonical head n_star=rho(n)-1 has
b initial native O letters and T^b(n_star)=u. The original n reaches u
after its initial even letters. Termination of the canonical head
therefore proves termination of n. This is a same-rank reduction, not
an induction payment.

The minimum rank is 2; its originals are exactly the powers of 2 and
already reach 1. This supplies the base case for strong induction.

Fix an original n and R=rho(n). Under the strong-induction hypothesis
that every positive original of rank below R reaches 1, any literal
meeting with such an original proves termination of n. The donor entry
may be a later checkpoint, but its price is that of its original head.
Even aliases 2^h*m have the same rank as m. Thus if
T^t(n)=T^q(m) and t>=q, the alias 2^(t-q)*m synchronizes the clocks
without changing price. If q>t, enter at T^(q-t)(m) and retain its
head clock and original price. These constructions represent an existing
witness; they do not find one.

Every positive neighbor n_star-k of a canonical head has rank at most
n_star-k+1<R. This price assertion fails at general entries: the native
words 100 and 001 give T^3(485)=T^3(484)=182, whereas
rho(485)=64 and rho(484)=122. The odd part of 484 is 121; ignoring
this normalization would wrongly treat the smaller head as eligible.

## Finite numerical cells have finite reach

For every t-letter word with o odd letters,

\[
0\le\kappa_w\le 2^{t-o}(3^o-2^o).
\]

Swapping adjacent OE to EO increases the affine constant while preserving
the counts. Moving all E letters first gives the upper bound, with
equality for that ordering.

For equal-clock neighbors X and X-k, k>0, a nonformal meeting gives

\[
(3^o-3^p)X=\kappa_v-\kappa_w-3^p k.
\]

If o>p, the constant bound and 3^o-3^p>=2*3^p imply
X<=2^(t-p-1). If p>o, rearrangement gives

\[
X\le\frac{3^{p-o}k+2^{t-o}}{3^{p-o}-1}
\le\frac{3k}{2}+2^{t-o-1}.
\]

Consequently every such numerical root obeys X<=3k/2+2^(t-1).
More generally, finitely many fixed word pairs and affine donor formulas
contribute only finitely many nonformal roots. The remaining infinite
source domain needs a supplier of unbounded source-sensitive witnesses
or a well-founded update.

## Controls and scope

For an odd multiplier M and odd increment B, with source bit b and
donor bit a, the same algebra uses D'=(M^a*D+B*a-B*b*M^e')/2.
The retained full 3x-1 cycles
through 5 and 17 and 5x+1 cycles through 13 and 17 remain native
numerical atoms. Arithmetic classification by itself excludes none of
them. Positivity, integrality, the native words, original divisors and
both physical clocks are explicit conditions on a payment.

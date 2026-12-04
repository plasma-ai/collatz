---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/limits
title: "Limits of local recovery and incompatible run maps"
desc: "Exact witnesses delimit forced transient placement, finite residue forcing, independent run scales and fixed recurring-state repairs."
tags: []
sources: []
created: 2026-10-28T22:14:00Z
updated: 2026-10-28T22:14:00Z
---

# Limits of local recovery and incompatible run maps

***

These failures concern specified inputs or constructor classes. None
asserts an ordinary positive nonterminal countercycle. The
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/_index|source-coverage sketch]]
keeps the actual ordinary hypotheses separate from rational word identities.

## The forced offset-minus-one ladder

For $A=12,B=124$, write $x=48w-5$. The maps
$H_{68}=68w-7$ and $K=34w-3$ and their four infinite closed families
are given by
[[theory/models_computation/L9700_transient_state_descent/_index|L9700's exact entry, loop and exit construction]].
The pure-A return is impossible in the classified recurring-state class:
$K(-5)=-3$ follows the native signed path $-3\to-1\to-1$,
never reaching the recurring A values $-5$ or $-7$.

There is also an exact failure for a prescribed placement of K. Suppose
K starts an ordinary A-run of length r, so $8^r\mid w$.
Its target has exponent 3 followed by at least $3r-3$ exponents 1.
After those $3r-2$ steps, with total exponent $3r$,

$$
\frac{y+1}{x_r+5}=\frac{17}{8}3^{r-3}.
$$

Indeed the first step gives $y_1+1=51w/4$, and each following
exponent-one step multiplies $y+1$ by $3/2$; the valuations follow
from $8^r\mid w$. Also $x_r+5=48(9/8)^rw$. If $r\geq3$
and this run ends at the greatest source cut X, the production $3y+1$
already exceeds $(9X+5)/2$, the entire source maximum. A later exit
cannot remove it. This refutes that forced placement, not every selector
using core 17. The separate L9703 constructor avoids this ladder and
covers the whole ordinary A/B alphabet.

An integer fixed point of a source run is not necessary for recurrence.
The retained correction is $H_{70}=70w-5$, which conjugates BB to
712121 and sends $23/101$ to $265/101$. Fixed points must correspond
under the map; they need not be integers. Transient chains and recurring
cycles remain distinct.

## Different successful run scales need not join

For nonzero-slope affine states $H_j(x)=\lambda_jx+\beta_j$, the identity
$F_tH_1=H_2F_s$ forces

$$
\frac{\lambda_2}{\lambda_1}
=\frac{3^{|t|-|s|}}{2^{E(t)-E(s)}}.
$$

All slope valuations at primes other than two and three are invariant
along any finite chain of affine identities. Changed offsets, delays and
extra source laps do not affect this. An equality required only at one
source-dependent value lies outside its hypotheses.

For $P=12122,Q=1212122$, the h=2 expansion splitter has
$\lambda=1055729/1029105$ with $v_5(\lambda)=-1$.
Both h=3 splitters have $v_5(\lambda)=0$, so they cannot be joined
by any finite affine-word transition. The positive-conductor fixture
$Q^3P^4Q^2P^3$, type $(70,111)$, has run gcd one and tests exactly
this proposed patch. It is a parser fixture, not an ordinary cycle.

## A common recurring state has a scoped obstruction

Suppose one increasing state $H(x)=\lambda(x-c)+c$, $c=319/13$,
is neutral on P and conjugates both $Q^2$ and $Q^3$ to positive
words of exact types $(14,22)$ and $(21,33)$. At the formal
Q fixed point $c_Q=-3767/139$, its image y is a common fixed point
of the two target words. Its rational native itinerary is unique, so
its least period divides seven. Period one cannot have exponent average
$11/7$. It therefore has period seven and sum eleven, with

$$
y=-u/139,\qquad \lambda=\frac{44341+13u}{93312}.
$$

A strict neutral-P leading-height bound requires $0<\lambda<256/243$,
so $0<u<4151$, u odd and not divisible by three. Positivity of u
also follows from the negative conductor of type $(7,11)$.
Exactly 60 native seven-step candidates occur in this finite list.
For each, its squared target word has a production whose leading
coefficient exceeds the source $Q^2$ endpoint bound, or ties it with
an intercept at least as large. The identity gives an exact tie.
The evidence enumerates the whole list and checks an offending
coefficient for each candidate.

This rules out the specified common-center recurring-row repair with
a local half-line height certificate. Raising the lower cutoff cannot
fix it. A global source-dependent envelope, transient counts or pointwise
identities are outside its scope. The negative anchor classifies affine
identities; it does not exclude ordinary positive cycles. The corresponding
single-center tests give 76 exact $Q^2$ rows at the P center and six
exact $P^2$ rows at the Q center, with no strict eventual local envelope
in either stated parameter range.

## Separated Q blocks can raise the complete height

The replacement $QP^rQ\mapsto QP^{r+1}A$, keeping neutral P, has
a target first-Q leading coefficient larger than the source second-Q
endpoint coefficient for $1\leq r\leq5$. At $r=1$, the single
closed block $QPQP^2$ gives a cyclic-rotation tie. Concatenating instead
the three source blocks $QPQP^k$ for $k=(2,2,1)$ and corresponding
targets $QP^2AP^k$ gives positive rational words of type $(82,130)$.
Their complete maxima have common denominator

$$
30850002954640544008749537869623167415
$$

and respective numerators

$$
159208112496123429427176971942841862031356,
\qquad160587812213521733092043909692690390550524.
$$

The target is strictly higher. This refutes that uniform rational height
claim, not ordinary sources with additional information.

## Finite ordinary windows do not force the resonant quotient

Use $U=P^2Q,V=PQ$ and the contracting pairing with $\ell=1$.
Put $K=263357891$. At a V-output the additional recovery condition is

$$
K\mid C(x),\qquad C(x)=7153x+1662005.
$$

Incoming V integrality supplies $3^{12}\mid C(x)$, which is
insufficient. The explicit positive integer

$$
x=1732526460116190126840254913383376763
$$

has an incoming native V from
$1709207292477240350708401436900697979$ and an outgoing native
$U^2V$ of type $(46,73)$. Yet $C(x)\equiv1\pmod K$, and H(x)
has reduced denominator K. Every integer intermediate step is checked.
This is a finite path, not a closed source. CRT leaves any coprime
odd-modulus residue free after finite incoming 3-adic and outgoing
2-adic conditions.

Even positive closed rational sources integral at the resonant prime
do not force the missing residue. For $U^{304}V^{601}$ at $p=3607$,
and $U^{36508}V^{73012}$ at $p=73013$, C at the U-run input is
respectively 1947 and 31287 modulo p; its reduced denominator is a
unit at p. Native steps preserve p-integrality for these primes, so every
phase is p-integral. No integrality at all primes is asserted.

In $y=C(x)$ coordinates U is $y\mapsto ay+e$, with
$a=129140163/134217728$, $e=3^{18}/2^{12}$, and V is
$y\mapsto by$, $b=531441/524288$. The closed value is

$$
y=\frac{b^ve(1-a^u)}{(1-a)(1-a^ub^v)}.
$$

Modulo $p^2$, write $a^u=1+pA$, $b^v=1+pB$. The two rows
give $(A,B)=(265,1454)$ and $(58437,15912)$. Both A and A+B
are nonzero modulo p, giving residue $eA/((1-a)(A+B))$.
Modular evaluation and independent exact rational closure agree.
Positivity follows from $ab^2<1$ and $v\leq2u$.

An alternative fixed-center test keeps H at the V center with coefficients
in $\mathbb Z[1/6]$, denominator at most $10^7$, $0<\lambda<1$
and $H(c_U)>319/13$, asking for a $U^2$ row of type $(34,54)$.
The necessary denominator divides $2^{15}3^{18}$. The 1885 tested states
give 104 exact rows; all fail the leading complete-height bound. This
finite box does not classify larger denominators or transient constructions.
The inverse-V state is a time shift and ties the global maximum.

## Controls and remaining input

The rational controls $1469/1319\to697/1319$ have full maxima
$14444/1319\to27980/1319$, whereas $4823/6005\to2707/6005$
has maxima $141728/6005\to107492/6005$. A smaller anchor alone
never certifies the direction of complete height. The signed coefficient-three
cycles with minima 5 and 17, coefficient-five $33\to17$ and the least-17
cycle, and terminal repetitions are retained with exact valuations and
full maxima. The coefficient-three identities fail under coefficient five;
the positive domains exclude signed inputs, and $E<2n$ excludes a
terminal output.

The missing input remains global and ordinary: the actual quotient residue
at every resonant prime, or a compatible constructor avoiding it, together
with coverage of mismatched runs and arbitrary exponent words. No
negative-real periodic-word argument or converse of a Z-number bridge
supplies this input.

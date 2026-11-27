---
name: research/models_computation/source_arithmetic_tools/rigidity/hankel_rows
title: "Carry rows and positive-source escape"
desc: "Forced vanishing, full-space alignment, across-scale recurrences, signed obstructions and the exact failure of shift and entropy bounds."
tags: []
sources: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# Carry rows and positive-source escape

***

Fix coprime p>q>=2, carries c_i in {c0,c0+1}, and
q u_(i+1)=p u_i+c_i. Write lambda=p/q, D=3L,
T[k,i]=c_(k+i) for 0<=k<L,0<=i<=D, and Gamma=ker_Z(T).
Let v0=0, qv_(i+1)=pv_i+c_i. For a formal source s set

    Phi(A)=(A(lambda),sum_i a_i v_i),
    f_s(A)=s A(lambda)+sum_i a_i v_i.

An actual positive integer path has u_i<=eta lambda^i with
eta<=u0+(c0+1)/(p-q).

## Forced vanishing and full-space alignment

The full L-step identity, multiplied by a_i and summed, gives

    q^L sum_i a_i u_(i+L)=p^L sum_i a_i u_i.

Thus q^L divides f_(u0)(A), and |f_(u0)(A)|<=eta ||A||_lambda.
At shift m the bound is eta lambda^m ||A||_lambda. A rational extension
requires a common denominator s prime to q at every endpoint and pays
s eta. A source denominator alone is insufficient: u_i=lambda^i is a
positive rational zero-carry path with growing endpoint denominators.

If the full rational image Phi(Gamma tensor Q) has rank <=1, a nonzero
pair (s,t) makes g_i=s lambda^i+t v_i a row-space vector. Write
g_i=sum_(k<L)mu_k c_(k+i). Applying q shift-p gives the recurrence
polynomial nu=(qX-p)sum_(k<L)mu_k X^k-t. This polynomial is nonzero:
if t!=0 its value at lambda is -t; if t=0 then s!=0, g!=0 and mu!=0.
Its degree is at most L. Therefore the carry prefix of length 3L has
linear complexity <=L. This full-space fact does not bound the span of
short integral rows.

## Across-scale recurrence and the WI consumer

Write l(N) for the shortest recurrence of a length-N prefix, in the
convention that it predicts indices l,...,N-1. If a length-l recurrence
predicts through N-1 but fails at N, any recurrence of length l' valid
through N must satisfy l+l'>N. Otherwise expand its prediction of the
terms in the failed recurrence and exchange the two finite sums. The
old recurrence is valid at each resulting index N-j, and the new one
is valid at each index N-i. This would make the old prediction at N
correct, a contradiction. This is the recurrence jump argument with its
needed finite hypotheses.

If l(3L)<=L for every sufficiently large L, then
l(N)<=ceil(N/3). Once a recurrence for a sufficiently long prefix is
fixed, any later failure forces l(N+1)>=N+1-l(N), contradicting that
upper bound. One recurrence therefore persists. Its finite-alphabet
states give an eventually periodic digit word. Two states with identical
infinite future carries differ by a multiple of q^N for every N. If both
are ordinary integers they are equal, contradicting positive strict growth.

Assume [[theory/models_computation/fixed_source_rigidity/L11281_positive_integer_row_escape/_index|WI]] with theta<log q. At a fixed positive source,
all rows of weight <=exp(theta L) vanish once
eta exp(theta L)<q^L. WI then forces l(3L)<=L for every sufficiently
large L. The preceding argument excludes that hypothetical infinite path.
It retains signed periodic sources and does not supply WI itself.

With explicit WI cutoff L_* and E>=max(1,eta), put

    L0=max(2,L_*,ceil(log E/(log q-theta))+1).

For N available carry digits let J=floor(N/4), H0=3J. If J>=L0,
the jump argument fixes one recurrence of length at most L0 throughout
the first H0 letters. Once H0>=2^L0+L0, two length-L0 digit states
repeat, with j0<j0+P<=2^L0. Their remaining equal tails give

    q^(H0-j0-P) | u_(j0+P)-u_j0,
    0<u_(j0+P)-u_j0<E lambda^(j0+P).

If that many states are not available, H0<2^L0+L0 instead. Combining
these alternatives, and the case J<L0, gives the conservative bound

    N < 4+4L0+(4/3)[2^L0(1+log lambda/log q)+L0+log E/log q].

Its ceiling is an explicit N_bound(E) only when the WI constants are
explicit. It is polynomial in E, not a logarithmic stopping theorem.

## Moving sources and the survivor intersection

For c_i=c0+1_(i=k-1), 0<=i<2k-1, the k-square Hankel matrix is the
anti-identity plus c0 times the all-one matrix. Its determinant is
(-1)^(k(k-1)/2)(1+c0 k). The unique source residue modulo q^(2k-1)
is obtained from the full affine bank. Choosing its least positive lift
gives integral endpoints and the literal ceiling step, because all the
carries lie in [0,q-1]. These witnesses refute a source-uniform finite
rank bound; they have a new source at each horizon. They do not refute
an eventual statement at one hypothetical fixed source.

The inverse branches I_c(v)=(qv-c)/p give exactly 2^N disjoint residue
cylinders modulo q^N. At 9/8 they are I0(v)=8v/9 and I1(v)=(8v-1)/9.
Their Haar measure is (2/q)^N. A fixed positive ordinary source s requires
its canonical residue to equal s eventually, when q^N>s. Neither zero
Haar measure nor an expected count below one excludes that stabilization.
A singleton integer is already a zero-measure set.

## Shift and tail estimates: where they stop

[[theory/models_computation/fixed_source_rigidity/L11279_aligned_shift_denominators/_index|Aligned cheap-row zeros propagate automatically]]; a mismatch
among sampled rows cannot supply an independent equation in the genuine
aligned case. Long coherent chains remove even-denominator forced sources,
but positive integers were already 2-adically integral.

For a binary normalized path qy'=py+(p-q)e, let beta=q/p and
z_b=sum_(i=0)^b a_i y_(b-i). Direct convolution gives

    q^b z_b=y0 p^b A(beta)
      +(p-q) sum_(n<b)q^n p^(b-1-n)(A*e)_n.

For an infinite binary extension, including a zero extension of a finite
word, write xi=lim y_j beta^j and tau_j=xi lambda^j-y_j. Then
0<=tau_j<=1. If (A*e)_n=0 for b<=n<b+L,

    |sum_i a_i tau_(b-i)|<=beta^L ||A||_1.

Consequently y0 lambda^b |A(beta)|>beta^L ||A||_1 is a sufficient
nonzero-value guard. At integral endpoints it implies

    q^L<=|z_b|<=(y0+1)lambda^b|A(beta)|+beta^L||A||_1.

The exact evidence tests 87 rows; 23 nonroot rows on the positive 3/2
control have z_b=0 and fail the guard. Zero extension is a real shadow,
not an assertion of an integral infinite native continuation.

For a forward NR row of norm <=B, a forced positive source obeys the
improved tail bound sigma<=[M/(p-q)]B q^D lambda^(-L). The largest
endpoint allowed by the same forced-vanishing budget is below
q^L/(B lambda^D). Their optimistic ratio is

    p^(L-D)/([M/(p-q)]B^2).

It decays for every fixed D/L>1. At D<L, a general digit matrix can have
full column rank. Thus sharper tails plus the elementary rational-value
lower bound do not close the source-height gap; this does not prohibit a
stronger arithmetic estimate.

## Variable aspect and finite rank tests

In the backward matrix e_(b+k-i), an impulse word beginning 0^M1 has
one row (1,0,...,0) whenever b<=M<=b+L-1. Every kernel row then has
a0=0. At b=N+1,L=floor(3N/4), this is precisely
ceil(4M/7)<=N<=M-1. Variable aspect b=0,L=M allows A=1, but the actual
source pays q^M|y0 and hence y0>=q^M. Nine finite native lifts test this
repair. It gives neither cofinal useful rows nor one original's payment
through the gaps. A continued-fraction characterization was compared
with exact matrix ranks on 236 pairs, with no mismatches; the general
characterization is not used as a proved premise here.

At L=4 and 5, differences of equal pair sums of carry columns, followed
by checked lattice rows, certify rank two on every tested high-complexity
word at budget q^L/2. The counts are:

| L | ratio | pair certificates | additional certificates | unclassified low-complexity words |
| ---: | --- | ---: | ---: | ---: |
| 4 | 9/8 | 65056 | 223 | 257 |
| 4 | 243/128 | 65056 | 234 | 246 |
| 4 | 2187/2048 | 65056 | 223 | 257 |
| 5 | 9/8 | 1045838 | 1583 | 1155 |
| 5 | 243/128 | 1045838 | 1620 | 1118 |
| 5 | 2187/2048 | 1045838 | 1583 | 1155 |

The last column counts only words not already certified, not all words
of low complexity. There are no unresolved high-complexity words in these
two finite domains. These tests neither provide a fixed theta at unbounded
L nor contradict [[theory/models_computation/fixed_source_rigidity/L11280_periodic_defect_rank_obstruction/_index|the large finite circulant obstructions]].

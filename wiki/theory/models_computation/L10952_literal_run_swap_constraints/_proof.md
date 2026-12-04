---
name: theory/models_computation/L10952_literal_run_swap_constraints/_proof
title: "Literal paths and the precise asymptotic hypotheses"
desc: "Exact positive paths, conditional scaling, averaging counterexamples and signed-clock reset proof."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Literal paths and the precise asymptotic hypotheses

***

Let S(n)=oddpart(3n+1), U={n>=1:3 does not divide n}, and let
L_b(n) denote the length of the canonical base-b word. A payer takes natural
values, is zero at 1, and drops by at least one on every odd n>1 in U.
All v_p values below are valuations of nonzero integers. Clock values at the
single halt are irrelevant to the unbounded families.

## Literal paths


**PROVED.** For j,R>=1, choose odd psi>0 with
2^(R+1) psi = 1 mod 3^j, and put

    theta=(2^(R+1)psi-1)/3^j,
    n=2^j theta-1,  y=2^R psi-1.

Then theta is positive and odd, the first j-1 S steps have valuation 1,
the final step has valuation 2, and

    S^i(n)=3^i 2^(j-i) theta-1  (0<=i<j),
    S^j(n)=y.

All intermediate odd sources after the first are units. If the first source
is a unit and n>1, P gives f(n)>=f(y)+j. Otherwise apply P only after its
entry into U; it gives margin j-1, provided that is positive. The exceptional
unhalted identity starting at n=1 is never used for payment.

The words are exactly 1^j followed by w(theta-1), and 1^R followed by
w(psi-1), with the positive high part read canonically. This is an identity
of one ordinary integer's finite orbit, not an orbit of a rational centre.
In these concatenations a zero high part is omitted, rather than encoded
by an additional high zero.

The [exact checker](evidence/_index.md) checks 10,800 literal instances, every valuation
and unit entry. More usefully for asymptotic arguments, let psi0 be the least
positive odd representative and choose

    psi=psi0+2*3^j*t,   t in {1,2,3}.

The resulting theta values cover every residue mod 3. At least two choices
make n a unit. Every such choice is positive, never halts along this path,
and satisfies

    2*3^j < psi < 8*3^j,
    2^(R+2)-1 <= theta-1 < 2^(R+4).

Consequently the two high-word lengths are R+O(1) and (log_2 3)j+O(1),
uniformly in both j and R. The least representative alone does not suffice:
psi0 can equal 1 on full-period families, so its high-word length is not
uniformly (log_2 3)j. The bounded-t guarded version was checked in 480 cases.

## What can actually be concluded from asymptotics

### Correct conditional scaling argument

**PROVED conditional implication; its hypothesis is OPEN.** Put c=log_2 3
and r=sqrt(c)>1. Choose j,R tending to infinity with R/j -> r, and choose the
bounded-t unit sources above. If needed, j and R can be restricted to the
same specified residue class modulo any fixed period while retaining this
ratio.

Suppose the reader on BOTH word families has a common leading homogeneous
form F(a,b), of degree d>0, with nonnegative coefficients and F nonzero:

    f(1^a w)=F(a,|w|)+o(j^d)

on these particular source and image words. Then

    f(n)/j^d -> F(1,r),
    f(y)/j^d -> F(r,c)=r^d F(1,r).

Since F(1,r)>0 and r^d>1, f(n)<f(y) for all sufficiently large instances,
contradicting P. Degree zero instead makes f(n) bounded on a family requiring
margin j. The analogous log-asymptotic hypothesis with a common positive
linear exponent gives the same contradiction.

This proof uses a fixed ratio and avoids extracting smaller coefficients
from an o((j+R)^d) error after sending R/j to infinity. Such coefficient
extractions require extra uniform error estimates. It also explicitly
specifies the non-small high tails and the common asymptotic form. Neither
ordinary fixed-window normality nor finite-state representation proves this
hypothesis. In particular, modifying a bounded prefix does not change any
limiting fixed-window frequency, but a finite reader can remember that
prefix and choose different outputs forever.

Thus the useful result is an incompatibility with this stated common-form
hypothesis. It is not a proved conditional exclusion based merely on
standard normality of powers of 3, and not an unconditional exclusion of
finite readers. No stronger implication from normality through a blanket
averaging premise is claimed.

## Limits of the averaging input


### the blanket AP estimate is false

**FALSE as an unconditional lemma for finite natural readers.** The swap
with j=R=1 has the head progression psi-1=6t. Let
I_K=[6*2^K,6*2^(K+1)). The bounded reader

    h(z)=1 if z is a power of two, otherwise 0

has the canonical LSB language 0*1, an aperiodic finite automaton. Nevertheless

    sum_(2^K<=t<2^(K+1)) h(6t)=0,
    sum_(z in I_K) h(z)=1.

The predicted AP sum, one sixth of the latter, is not asymptotic to zero
in relative error. Removing the forced low zero leaves 3t and the same
failure. This counterexample is already polynomially bounded and aperiodic.

A positive bounded reader demonstrates residue resonance independently:
h(z)=1+[3 divides z]. The corresponding sums are 2*2^K and 8*2^K, so the AP
sum is 3/2 times one sixth of the full sum, for every K. Finite congruence
readers realize h. Restricting the free parameter to the unit-compatible
residue classes does not remove the fact that every head is divisible by 3.
These are counterexamples to the proposed general averaging input, not
examples satisfying P.

**Repair attempted:** restrict to readers compatible with payment, remove
bounded periodic components, and average only the components that contribute
to growth. This is **OPEN**, not refuted by the examples above. One must
derive the relevant common means or spectral data from P, as the additive-cost argument in L9491 does in its own scope, and control the residues after every actual prefix.
The scalar AP-window estimate of L9491 does not by itself give a weighted
matrix-product estimate. Nonzero Fourier phases also do not force a strict
matrix norm contraction: a reader may remember the exact congruence.

### the proposed structure and precision are missing

**OPEN in the form needed for the argument.** A general polynomially bounded
reader can depend on the body word, not only its length or a periodic class
of the ones-run length. For example, digit counts distinguish words of equal
length. A statement about powers of two *fixed* matrices is not a statement
about the changing arithmetic bodies in this swap.

Also, polynomial growth on average does not control exceptional words.
With all-one endpoint vectors and matrices

    M0=diag(1,0),  M1=diag(1,2),

one has f(w)=1+2^|w| [w consists only of ones]. Its uniform mean over all
words of length K is exactly 2, but its all-ones value is 1+2^K. The support
monoid has no nontrivial group; adding aperiodicity is not a complete repair.
This reader fails payment on literal inverse-lift paths; L10954 supplies the periodic-growth comparison that detects it. It shows why a
P-dependent argument is necessary, rather than a general classification
inferred from average growth.

Finally, an estimate (1+o(1)) for means of size K^d is insufficient to compare
the proposed next coefficient, whose signal is of size j*K^(d-1). It needs
error o(j*K^(d-1)) with the relevant j,R,K quantifiers, after component and
residue conditioning. This quantitative requirement remains **OPEN**.
Fixed-window equidistribution of the rational periods is supplied by L10954;
weighted state/moment equidistribution on the selected arithmetic heads is
not proved. These missing inputs do not establish an unrestricted no-reader theorem.


## Signed-valuation reset


**PROVED.** For h>=1 set

    n=2*3^(4h)-1,
    y=S(n)=(3^(4h+1)-1)/2,
    z=S(y)=(3^(4h+2)-1)/8.

These are actual positive odd units. Their ternary clock pairs
(v_3(x+1),v_3(2x+1)) are (4h,0), (0,4h+1), (0,1).
For h=1 mod4 their binary clock pairs (v_2(x+1),v_2(x-1)) are respectively
(1,5), (1,3), (2,1). Endpoint numerical ratios stay bounded above and below,
so differences of binary lengths are bounded.

Therefore no function

    A*L_2(x)+B*v_2(x+1)+C*v_2(x-1)
        -D*v_3(x+1)-E*v_3(2x+1)+constant,

with fixed real A,B,C and D,E>=0, D+E>0, is weakly decreasing on every odd
unit edge: if D>0 its drop from n to z tends to minus infinity; if D=0<E,
use y to z. Halt changes do not affect these large inputs. This refutes
the simplest signed-valuation repair, not arbitrary ternary pattern or
nonlinear readers. Sixty literal instances and the stated binary clock
subfamily are checked in the exact checker.


The infinite-family proof of the displayed reset is direct substitution.
For h=1 modulo 4, reduction modulo powers of two gives the displayed binary
valuations; for example v_2(3^(4h)-1)=4, while
v_2(3^(4h+2)+7)=5. The ternary valuations follow after cancelling their
explicit powers of 3. The ratios n/y and y/z stay between fixed positive
constants, so binary-length differences are bounded. These identities give
the negative unbounded drops stated above for any fixed A,B,C,D,E.

## Finite swaps inside the three block languages

Let p and q have the same length L and k odd digits, and let their formal
shortcut affine maps be B_p(x)=a*x+c_p and B_q(x)=a*x+c_q, where
a=3^k/2^L. Their fixed points r_p=c_p/(1-a) and r_q=c_q/(1-a) have odd
denominator for the three alphabets below. For j,R>=0 put

    N=L(j+R),
    z=r_p+(2^(Lj)/3^(kj))*(r_q-r_p).

Take the least nonnegative residue of z modulo 2^N, using the inverse of
its odd denominator, and add 2^N. This is one ordinary positive integer
whose next N parity digits are p^j q^R. Indeed its first Lj digits agree
with the fixed point r_p, and B_p^j(z)=r_q. Agreement modulo 2^N then
leaves agreement modulo 2^(LR) after that prefix, fixing the remaining
q blocks. The affine parity correspondence follows by induction on each
shortcut digit. The added 2^N ensures n_i>=2^(N-i)>1 at every source
position i<N, so no unhalted step at 1 is used. For N=0 there is no step.
The rational z locates a congruence; it is not used as an integer orbit.

This construction applies to both orders of each pair

    {110,101}, {11110111000,11110110100}, {1101110,1110110}.

There is also a guarded GE form. Set m=128^j*mu, nu=128m+1 and
n=(18nu-269)/115. Choose positive mu with

    mu=-2*243^(-(j+1)) modulo 128^(R+1),
    13m+1=98 modulo 115.

These two constraints are compatible because their moduli are coprime.
The normalized block relation G(128m+s)=243m+s gives j same-sign blocks,
then a flip to sign -1 with

    m'=(243^(j+1)*mu+2)/128,

which is divisible by 128^R; the next R blocks retain that sign. The
residue nu=98 modulo 115 is preserved since 243=128 modulo 115, and
the formula for n then gives an integral source n=13 modulo 18. Direct
composition of the seven shortcut digits gives this normalized relation
on the two specified tapes; the checker replays each tape on the original
n. Choosing a positive representative makes all vertices positive.

The retained tests cover 1014 block words (all j,R=0 through 12, both
orders, all three alphabets) and 625 guarded GE instances with j,R=0
through 24. The constructions prove arbitrarily long finite realizations.
They do not give an infinite survivor from one fixed positive source,
common reader asymptotics on the block heads, or any of the three required
ordinary infinite-survivor exclusions.

## Integrality, controls and scope

All paths are finite paths of the one integer constructed by the congruence,
not independently realized endpoints. They are not infinite survivors.
The native 3x-1 cycles through 5 and 17 and the native 5x+1 cycles through
13 and 17 obstruct any full natural rank by telescoping. The checker replays
every odd and even edge, with required odd margins 2,7,3,3. The run-swap
formula uses the exact 3n+1 identity; it supplies no full rank on a control.

[[theory/models_computation/L10954_payer_periodic_growth/_index|L10954 supplies a payer-conditioned uniform-growth theorem]],
which avoids the false unconditional averaging premise. Its zero-exponent
conclusion is conditional on payment; common leading forms and the sharp
arithmetic-progression error needed here remain open.

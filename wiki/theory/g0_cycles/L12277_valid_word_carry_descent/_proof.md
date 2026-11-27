---
name: theory/g0_cycles/L12277_valid_word_carry_descent/_proof
desc: "Valid-word carries have full support; positive carries give a conditional ordinary coefficient-mass descent."
tags: []
sources: []
created: 2026-10-29T09:30:00Z
updated: 2026-10-29T09:30:00Z
---

# theory/g0_cycles/L12277_valid_word_carry_descent/_proof

***

Write the depth data e_j=K B_j-Aj>=0 at the unique minimum vertex,
 e_0=e_K=0. The power-basis polynomial in beta^K=2 is

    f=sum_i 2^nu_i beta^i,   i=-Aj mod K,
    Theta_i=2^nu_i x_j,   (beta^A-mu)Theta=c f.             (1)

All labels of a closed rational word with c prime to 2mu have odd
denominator and are 2-adic units. In particular
v_2(Theta_i)=nu_i. If Theta_i=Theta'_i at any position, equality
of valuations gives nu_i=nu'_i and then x_j=x'_j. The map on these
rational units is deterministic: the next exponent is exactly
v_2(mu x_j+c). Equality therefore propagates round both closed words,
giving the same exponent sequence and the same chart. Distinct words
have unequal coordinates everywhere. In

    c(f-f')=(beta^A-mu)Q,                                (2)

invertibility over Q gives Q=Theta-Theta'. Thus every coefficient of
Q is nonzero for distinct words. No ordinary integrality was used.
A nonzero monomial has missing coordinates when K>1 and cannot be
such a carry.

One can also see the local obstruction directly. Multiplication by
beta^A moves coordinate i to pi(i)=i+A mod K with wrap factor
 g_i=2^floor((A+i)/K). Dividing out the common forcing, a monomial
carry changes v=f_i,w=f_pi(i)/g_i by

    v'=v+mu t,   w'=w-t.

Word admissibility says v=2^nu,w=v/2^a for some a>=1. The invariant
v+mu w=2^(nu-a)(2^a+mu) has valuation nu-a and odd part 2^a+mu.
These determine nu and a uniquely, forcing t=0.

## Ordinary integrality and a valid decreasing measure

If the source is ordinary and Q integral, (2) makes Theta' integral.
The exact native valuation nu'_i shows its integer coefficient is
divisible by 2^nu'_i; division in (1) gives ordinary target labels.
If the target is positive and all Q_i>0, the positive integer

    M(Theta)=sum_i Theta_i

decreases by sum_i Q_i>=K. The totals, multiplier, forcing and
ordered closed rows are preserved. Coprime totals force primitivity:
a proper repetition factor would divide both A and K. A universal
supplier of such a target on the nontrivial ordinary unit 3x+1
sources in this scope would therefore contradict infinite descent.
That supplier is not established, and noncoprime totals are not covered.

Let P be the matrix of multiplication by beta^A. Its entries are
nonnegative and P^K=2^A I, so

    (P-mu I)^(-1)=G/D,
    G=sum_(l=0)^(K-1) mu^(K-1-l) P^l.                    (3)

The permutation of positions induced by P is one K-cycle. Consequently
G is strictly positive entrywise. If c>0,D>0, f>=f' with a strict
coordinate gives Theta>Theta' at every coordinate. For positive labels
with c,D both negative the same conclusion follows from c/D>0.

Coefficient descent does not imply a smaller orbit minimum. At K=5,
A=8, D=13 the closed words

    w=(4,1,1,1,1),  f=(1,2,4,1,2),
    w'=(2,2,2,1,1), f'=(1,2,1,1,1)

have Q=(36,32,27,24,21), mass 4336/13 decreasing to 2516/13,
but minimum 211/13 increasing to 283/13. Literal c=13 clearing
gives the same failure for ordinary positive 3x+13 cycles. It is a
counterexample on those domains, not a target 3x+1 counterexample.
An unconditional sign law for two ordinary closed sources also fails:
with c=47,mu=3, the words (2,3,1,1) and (3,1,2,1) have
Q=(12,9,-5,8). Thus positivity of all carries must not be assumed.

## Exact selector conditions and paid bounds

At these fixed totals a proposed depth vector nu'_i>=0 with nu'_0=0
recovers a word by

    e'_j=K nu'_{-Aj mod K}+(-Aj mod K),
    a'_j=(e'_(j+1)-e'_j+A)/K,   e'_K=0.                  (4)

Require every a'_j>=1, including the closing row. With uK+vA=1,
put r=2^u mu^v modulo |D|. The order quotient by gamma is Z/D,
so the exact integral-carry condition is

    sum_i (2^nu_i-2^nu'_i) r^i = 0 mod |D|/gcd(D,c).     (5)

Indeed the evaluation is surjective and the norm index is |D|.
Conditions (4)--(5) alone do not ensure positivity of Q. Its necessary
and sufficient extra condition is G c(f-f')/D>0 coordinatewise.

For a positive source and positive-carry target, the diagonal term
of (3) yields a necessary height bound using actual source data:

    (|c| mu^(K-1)/|D|) 2^nu'_i <= Theta'_i < Theta_i,
    2^nu'_i < |D| Theta_i/(|c| mu^(K-1)).                (6)

Thus testing any specified set of altered positions can pay a finite
raising bound. It is not an independent bound on an unknown source.

Compensation is possible. At K=13,A=21,D=502829, the words

    w=(6,2,1,1,1,1,1,1,1,2,1,2,1),
    w'=(2,2,3,1,1,2,1,1,3,1,2,1,1)

have incomparable depth vectors

    f=(1,2,16,1,4,16,1,8,1,2,16,1,4),
    f'=(1,1,4,2,2,1,2,2,1,1,1,1,1)

but Q=(84,89,84,75,78,63,67,66,56,59,51,50,51)>0.
This rational example escapes a downward-coordinate obstruction;
it does not supply a descent for an arbitrary ordinary target.

A constant positive carry Q=t(1,...,1) cannot preserve this chart:
f_0=f'_0=1, whereas the zeroth coefficient of gamma Q is
 t(2^ceil(A/K)-mu), nonzero for t!=0. The global repair must satisfy
the seam, the class condition, and the Green inequalities together.

## Verification scope

This is an author-recorded argument, with no independent grade.
[[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/evidence/_index|The executable evidence reconstructs the declared finite controls and counterexamples]].

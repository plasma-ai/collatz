---
name: research/g0_cycles/primitive_norm_selection
title: Primitive norm selection and exact masking
desc: >-
  An exact finite-overorder criterion, repeated presentations and a uniform
  denominator-five factorization distinguish rational norm repairs from the
  open positive-integer selector.
tags: []
sources: []
created: 2026-10-25T01:29:14Z
updated: 2026-10-25T01:29:41Z
---

# Primitive norm selection and exact masking

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/primitive_norm_selection/evidence/_index|evidence/]]: Exact coefficient, original-order witness and signed-control checks for the scoped primitive-norm argument.

***

This author-recorded research argument makes the repeated-word norm
obstruction exact and tests primitive-word norm selection. It consumes
[[theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_index|L1122's original-order ideal and norm-index identity]]
and [[theory/g0_cycles/L1123_repeated_word_norm_masking/_index|L1123's finite-overorder masking mechanism]].
Both inputs and this extension remain author-recorded. The uniform supplier
needed for [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|positive integer cycle exclusion]]
is open. No independent review or promotion of those claims is asserted.
A primitive word need not have coprime totals.

## 1. Exact consumer and the attempted supplier

For an accelerated positive word e with K letters and total A, write

    D = 2^A - 3^K > 0,
    rho = sum_(j<K) 3^(K-1-j) 2^E_j,
    R = Z[1/2], B = R[z]/(z^K-2^A), beta = z-3,
    P = sum_(j<K) 2^E_j z^(K-1-j),
    G = gcd(D,rho), q = D/G.

L1122 supplies I=(beta,P)=(beta,G) and

    oddpart(|N(y)|) = G [I:yB]

for regular y in I. Full integer closure is q=1, or I=beta B. A regular
element of I of odd norm less than D would contradict that closure. Producing
one uniformly for primitive nontrivial positive words without presupposing
q>1 is exactly the missing supplier.

The rational extension tested here asks whether a nonintegral primitive word
always gives such a representative. Even success for that extension would
not discharge the integer supplier: its hypothesis q>1 is already integer
nonclosure. The extension can test the proposed norm machinery but cannot be
silently substituted for the whole-target premise.

## 2. Exact criterion for the finite-overorder obstruction

Put eta=G/beta in B tensor Q. Then

    eta is integral over R
        iff q divides K and rad(q) divides G.                  (M)

Here rad(1)=1. This sharpens the sufficient prime-denominator case and the
necessary trace condition of L1123 for this specific obstruction mechanism;
it does not characterize every cause of norm minimum D.

Indeed, beta is regular, and substituting beta=G/eta in
(3+beta)^K=2^A gives the monic degree-K characteristic polynomial

    T^K - sum_(j=1)^K binom(K,j) 3^(K-j) D^(j-1)/q^j T^(K-j).

If eta is integral, its trace K*3^(K-1)/q lies in R, hence q divides K.
Its norm is, up to sign, D^(K-1)/q^K. For p|q put
a=v_p(q), d=v_p(D). Since q|D, d>=a. The case d=a makes the norm
valuation (K-1)d-Ka=-a<0, impossible for an integral element. Thus
d>=a+1 for every p|q, which is rad(q)|G.

Conversely assume those two conditions and put k=v_p(K). For the coefficient
indexed by j, the valuation at p|q is

    v_p(binom(K,j)) + (j-1)d - ja
       >= k-v_p(j) + (j-1)d - ja
       = (k-a) + (j-1)(d-a) - v_p(j)
       >= (j-1)-v_p(j) >= 0.

The binomial inequality follows from
binom(K,j)=(K/j)binom(K-1,j-1); it remains valid when its right side is
negative. Other primes introduce no denominators. All coefficients are
integers, so the polynomial proves integrality. This is a symbolic proof,
not an inference from the coefficient census.

Under (M), C=B[eta] is a finite torsion-free R-module of rank K, hence free.
For y=beta*b+G*c in I, y/beta=b+eta*c belongs to C. The determinant of
multiplication by y/beta on C is dyadic. Consequently every regular y in I
has odd norm divisible by D, and beta attains D. The minimum is exactly D.

Failure of (M) only excludes this finite-overorder proof of masking. It does
not prove that the minimum is smaller than D.

## 3. Every rational cycle has a masked repeated presentation

Let e have reduced denominator q>1, totals K,A and conductor D. Repetition
e^t preserves q and gives

    K_t=tK, A_t=tA, D_t=(2^A)^t-(3^K)^t.

For every p|q, the elementary odd-prime lifting identity gives

    v_p(D_t)=v_p(D)+v_p(t).

It follows from (M) that e^t is masked by this mechanism exactly when, for
each p|q,

    v_p(t) >= max(0, v_p(q)-v_p(K), v_p(q)+1-v_p(D)).

Thus the smallest positive repetition multiplier for this mechanism is the
product of those prime powers. In particular t=q always works. No condition
on the word's block count is involved. The lifting identity follows by the
binomial expansion for one p-fold repetition, and by the same expansion with
a multiplier prime to p; successive factorizations give arbitrary t.

This proves that restricting to least period is indispensable for the
rational norm selector. It does not prove masking for any new primitive
word, and absence of masking still would not construct a small norm.

## 4. A primitive denominator-five first test

The literal odd orbit of 3n+5 is

    187,283,427,643,967,1453,1091,1639,2461,1847,2773,2081,
    781,587,883,1327,1993,

with exact exponents

    e=(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5).

The listed values are distinct and the next value is 187, so its odd period
is exactly 17. Dividing the values by five gives a primitive positive
rational 3x+1 cycle with minimum 187/5>3. Its exact data are

    K=17, A=27, D=5077565,
    rho=189900931, G=1015513, q=5.

Since 5 does not divide 17, it is outside (M). Its fivefold presentation is
inside (M). This separates primitive and repeated presentations of the same
rational orbit.

A bounded LLL search supplied a member of I of norm G. Its complete
original-z identity y=hP+beta*g is retained in
`evidence/assets/witnesses.json`. The checker reads these exact coefficients
and verifies the identity and resultant without replaying discovery.
No failure-to-find result is used. The following uniform construction
explains the success independently of the lattice search.

## 5. Uniform coprime-total denominator-five repair

Suppose gcd(K,A)=1, D>0 and 5|D. Choose integers r,s with Ar-Ks=1 and put

    alpha=z^r/2^s, alpha^K=2, z=alpha^A.

Both inclusions show B=R[alpha]. Reduction modulo five gives
A=3K modulo four. Coprimality forces K odd, hence A odd. Set

    pi=alpha^2+1,
    S=sum_(j=0)^(K-1) (-1)^j alpha^(2j).

Then pi*S=1+alpha^(2K)=5. Since squaring permutes the K roots when K is
odd, N(pi)=5. Equivalently take the resultant with alpha^K-2.

In B/(pi), alpha^2=-1 and alpha^K=2. For odd K these give alpha=2 or -2
and 5=0, so the quotient is F_5. Moreover alpha^K=2 and A=3K modulo four
give alpha^A=3. Therefore beta=alpha^A-3 belongs to pi*B. The literal
quotient

    gamma=beta*S/5

belongs to B and has odd norm D/5.

Now gamma*B contains beta*B, whose quotient B/beta*B is the cyclic ring
Z/D. The index [B:gamma*B] is D/5. There is a unique ideal of this index
containing beta*B, namely (beta,D/5). Thus

    gamma*B=(beta,D/5).

For every word in this coprime-total cell with reduced denominator q=5,
I=(beta,D/5), so gamma is an exact norm-minimizing generator and

    mu_B=D/5<D.

This is a uniform rational-class theorem. It presupposes q=5 and excludes no
positive integer cycle. It is not a reproof of the universal one/two-block
integer tests, whose inherited logarithmic qualification remains unchanged.

For the period-17 example, gamma in ascending alpha powers is

    (1,2,-1,-2,1,2,-1,-2,1,2,1,-2,-1,2,1,-2,-1).

Direct multiplication gives (alpha^2+1)*gamma=2*alpha^10-3 modulo
alpha^17-2, and its norm is 1015513. The original-order coordinate change
is alpha=z^12/2^19, so no odd-denominator lift has been assumed.

## 6. The word-uniform quotient extension fails, and its repair

One might try the same gamma for every primitive positive word in the cell.
That implication is false at

    f=(1,2,2,1,2,1,2,1,2,1,2,2,1,2,1,2,2),
    rho(f)=596624255, D=5077565, G(f)=5.

It is primitive, gcd(K,A)=1, and its minimum is
101410243/1015513>3. Every regular element of I(f) has odd norm divisible
by five, whereas N(gamma)=1015513 is not divisible by five. Thus gamma
does not even belong to I(f).

The complementary choice pi repairs this exact example. Both beta and P_f
vanish in B/(pi)=F_5, and I(f) and pi*B both have index five. Therefore
I(f)=pi*B and pi has norm five. This is a genuine repair at the original
order, not a product-order assertion.

The proposed repair still leaves the integer class unchanged. At q=1,
G=D and I=beta*B. Neither pi nor gamma can belong to I: their nonzero odd
norms are 5 and D/5, both less than D in this cell. Their product beta does
belong, with norm exactly D. Selecting a proper factor that belongs to I
there would already contradict full closure. Even a uniform principality
theorem for all these ideals would give mu_B=G; when G=D it supplies no
strictness. Principality cannot substitute for the positive-word input.

## 7. Exact remaining gap and post-mortem

[GAP N] Use the actual primitive positive word, with its +1 forcing and
positive integer rotations, to produce a regular member of (beta,P) of odd
norm strictly below D without assuming G<D. Equivalently for the whole
proof's integer domain, prove that the full-closure class contains no such
nontrivial word. The available concrete tools are exact ideal arithmetic,
cyclotomic factors and the word polynomial, not a uniform construction yet.

The attempt resolved the exact finite-overorder criterion, proved its
presentation dependence, passed a primitive rational first test, found a
uniform q=5 repair, refuted the word-uniform gamma extension and completed
its complementary pi repair. None moves the integer exclusion link: the
remaining positive-word strictness is as hard as before. No primitive
counterexample to all additive selectors was found. No theorem that primitive
words always escape (M) is asserted. No per-m Diophantine reduction is made.

The post-mortem favors retaining these as precise diagnostics rather than
enlarging the same lattice search. They identify the missing input, but do
not produce a credible next uniform integer selector. The distinct full-S/U
carry-selection construction remains a separate open interface. A future norm
attempt must state an actual positive-word rule that operates at G=D; asking
for principality or first assuming a nontrivial reduced denominator does not
meet that requirement.

## 8. Controls and executable scope

The ideal consumer preserves all literal controls through -1,-5,-17 for
3x+1, through 5 and 17 for 3x-1, and through 13 and 17 for 5x+1. Their
signed cycle equations have full integral closure, so the norm bound is not
strict. Neither (M) nor ideal principality supplies the missing sign-sensitive
positive-word input. Rational positivity and x_min>3 do not supply it either.

The checker recomputes the characteristic-polynomial criterion on 1525
specified (K,A,q) cases, the primitive orbit and its numerator, the exact
original-order discovery identity, 41 coprime-total cyclotomic examples, the
failed extension and its repair, and the seven literal controls. The symbolic
proofs above carry the universal quantifiers. The finite domain is 1<=K<=45, K<=A<=2K+4, D>0 and odd
1<=q<100 dividing D for the coefficient check; the cyclotomic check uses
odd 1<=K<=35 and the same A interval, with gcd(K,A)=1 and 5|D.
The retained inputs are the two exact words, the original-order polynomial
coefficients, the cyclotomic coefficients and seven literal control cycles.
Integer and rational arithmetic and python-flint resultants are exact.
From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/primitive_norm_selection/evidence/main.py
```

The default checks the complete declared finite domain and takes a few
seconds. It writes no outputs and remains effective under `python -O`.
This is executable evidence for the displayed finite statements, not for
an unconstructed uniform selector or for L526.

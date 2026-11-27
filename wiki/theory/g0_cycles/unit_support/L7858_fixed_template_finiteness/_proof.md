---
name: theory/g0_cycles/unit_support/L7858_fixed_template_finiteness/_proof
desc: |
  Self-contained author proof, with explicit domain and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/unit_support/L7858_fixed_template_finiteness/_proof

***

Author derivation; no independent review or claim of priority.

Fix a finite positive odd shortcut word a_0,...,a_(l-1), with each a_i>=1.
On its real affine branch write the starting value as X and

    n_i(X) = (3^i X + C_i)/2^A_i = alpha_i (X+b_i),
    A_i = sum_(j<i) a_j,   C_0=0,
    C_(i+1)=3 C_i+2^A_i,   b_i=C_i/3^i.

Then b_0=0, b_(i+1)-b_i=2^A_i/3^(i+1)>0, and v_3(b_i)=-i for i>0.
In particular all b_i are distinct, including in their 3-adic valuations
(v_3(0)=+infinity). The literal row ratio has the especially simple form

    R_i(X) = (3 n_i(X)+1)/(3 n_i(X)) = (X+b_(i+1))/(X+b_i).

For a fixed integer vector h=(h_0,...,h_(l-1)), not all zero, define

    R_h(X)=product R_i(X)^h_i,   T_h(X)=1/(R_h(X)-1).

These are rational functions, and R_h is not identically one: unique
factorization into the distinct linear factors makes its divisor map injective.

## 1. Polynomial completion classification

**Lemma.** Suppose rational numbers b_0,...,b_l have pairwise distinct
p-adic valuations for an odd prime p, allowing one zero. If a nonconstant
rational function R is a product of integer powers of X+b_j, tends to 1
at infinity, and 1/(R-1) is a polynomial over Q, that polynomial has degree 1.

Proof. Put F=1/(R-1). The coprime polynomials F and F+1 have equal degree d
and equal leading coefficient a, and all their roots are among -b_j. They
are coprime because their difference is 1; thus their displayed factorizations
are the reduced numerator and denominator of R. In particular all roots are
real. Degree zero would make R constant, so d>=1.

Let b_M among these roots have the strictly smallest p-adic valuation v
(largest p-adic absolute value). Swap F and F+1 in the following argument if
necessary, so that -b_M is a root of F+1. Evaluating F at -b_M gives -1.
Every root -b_j of F has v_p(b_j)>v, so

    v_p(a)+d*v=0.

If F+1 had any other distinct root -b_r, every difference b_j-b_r between
it and a root of F would have valuation strictly larger than v, by the
ultrametric inequality (including a possible zero b_j). Evaluating F at
-b_r would then have positive valuation, contrary to F(-b_r)=-1. Hence

    F+1 = a (X+b_M)^d.

The other polynomial a(X+b_M)^d-1 has no multiple root, since it and its
derivative have no common zero, and has at most two real roots. Because all
its d roots are real, d<=2. If d=2, its two distinct roots correspond to
b_r,b_s of strictly larger p-adic valuation than b_M, and their sum is
2*b_M. The left side has valuation >v and the right side has valuation v
(p is odd), a contradiction. Therefore d=1. This also covers the case
where the largest-norm root belongs to F, by using F+1 and the constant +1.

Apply the lemma with p=3. When T_h is linear, the divisor of R_h has
exactly one exponent +1 and one exponent -1. With h_-1=h_l=0 its exponent
at X+b_j is h_(j-1)-h_j. Therefore h is +1 on one contiguous interval and
zero elsewhere, or -1 on one interval and zero elsewhere. Conversely such
an interval gives a ratio of two linear factors and a linear T_h.

For a positive ordinary branch, positive interval weight gives R_h>1;
negative interval weight gives R_h<1. These polynomial completions are
exactly the ordinary arc products and their inverse ratios. In particular,
if sum h_i=1, polynomial completion occurs only for h=e_i, an original row.

## 2. Finiteness for every other fixed weight-one template

For sum h_i=1 and h not a coordinate vector, write T_h=P/Q with coprime
integer polynomials P,Q. Section 1 shows Q is nonconstant. Euclid's
algorithm over Q[X], followed by clearing the finitely many coefficient
denominators, gives integer polynomials U,V and a nonzero integer c with

    U*P+V*Q=c.

For an integer N with Q(N)!=0 and T_h(N) integral, Q(N) divides P(N), hence
Q(N) divides c. In particular |Q(N)|<=|c|. A nonconstant polynomial has
only finitely many integer arguments in this bounded range. Thus the
template produces only finitely many integral parameters on the fixed word,
even before positivity, dyadic eligibility, or the word's residue class is
imposed. This is an effective finite reduction, not a height heuristic.

Consequently a finite collection of fixed words and nontrivial fixed
weight-one integer vectors cannot force an eligible completion on every
sufficiently large ordinary starting value in those word classes. This
explains why increasing bounded arity alone is not a uniform local supplier.

The result does NOT bound cycle lengths, coefficients chosen from a whole
cycle, or the word-dependent exceptional starting values. A hypothetical
cycle supplies one exceptional start for its own word, not an arbitrarily
large family within a fixed word. It therefore does not exclude any unknown
positive integer cycle and does not close the source-conditioned generation problem.

## 3. Controls and integrality

For any fixed odd multiplier m with an odd prime p|m, and nonzero offset c
prime to p, the same affine calculation gives v_p(b_i)=v_p(c)-i*v_p(m),
all distinct. Reversing the offset reverses the chosen ratio orientation but
does not alter the polynomial lemma. Hence the finite-template result also
allows the 3x-1 and 5x+1 control cycles at their isolated starting values;
it is not a sign separator. The rational/offset-47 source has the additional
all-product congruence obstruction in [[theory/g0_cycles/unit_support/L7859_ratio_congruence_obstruction/_index|the congruence obstruction]].

Ordinary integrality enters twice: the source branch is evaluated at one
integer N in its actual valuation word, and Q(N)|P(N) is the exact acceptance
condition for the generated unit pair. A rational branch or a cleared
offset-47 pair does not meet the latter unit condition.

## 4. An exact seven-row exception beyond triple closure

The contiguous source word (1,1,2,2,1,1,1) starts at 2375 and has states

    2375,3563,5345,4009,3007,4511,6767,10151.

Use h=(-1,-1,0,0,1,1,1). The ratio of the final three-row arc to the
initial two-row arc is

    R = 2*(10151*2375)/(3*(3007*5345)).

Its unnormalized unit gap is

    2*10151*2375-3*3007*5345 = 5.

This gives T=9643449 and the new literal eligible row

    3*3214483+1 = 2*4821725.

The original seven rows are an exact eligible Xi fixed point; the new row
is outside it. This is a source-specific five-factor escape, not a universal
count supplier. The support is fixed from the seven source rows first.

Parameterizing the same word at N=256*K+1095 gives

    n_0=256K+1095, n_1=384K+1643, n_2=576K+2465,
    n_3=432K+1849, n_4=324K+1387, n_5=486K+2081,
    n_6=729K+3122, n_7=(2187K+9367)/2.

The exact word is N=327 modulo 1024. Therefore K=(N-1095)/256 is always
an integer congruent to 1 modulo 4 on the entire word class. Its raw gap is K,
and the generated input is

    n_new=(324K+1387)(576K+2465)/K.

Thus for positive integral K the generated ordinary input is integral exactly when
K|1387*2465=5*17*19*29*73. Requiring K=1 mod 4 removes the factor 19,
leaving exactly the 16 divisors of 5*17*29*73. All have K prime to 3.
Their source equations and output equations are checked explicitly. Since
positive output requires K>0, these are all positive eligible ordinary outputs
for this template in the whole exact word class, not just a height cutoff.
The smallest source N=327 in the class has K=-3 and gives a negative output.
If the multiplier-3 eligibility requirement is dropped, the parameter
T=3*n_new is also integral for K=3*19*d, d|5*17*29*73. Those 16 extra
unit pairs have 3 not dividing T, and their starting source N is divisible
by 3; they are not eligible outputs from a possible periodic source.

The support of the retained K=5 example is
{2,3,5,7,13,19,31,67,97,101,211,347,509,1069,10151}, fixed before generation.
Its seven-row Xi closure has seven rows and gains the displayed eighth row
by the five-factor product, against the eligible ceiling 2*3^13=3188646.
The output is useful as an escape from finite arity, but not as evidence for
a count close to that ceiling.

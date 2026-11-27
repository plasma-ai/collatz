---
name: theory/g1_tower/L3302_short_source_rational_bank/_proof
desc: |
  A bounded source with nonrational ternary reduction and rational bank has cofinally cheap character rows at its original tail.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# theory/g1_tower/L3302_short_source_rational_bank/_proof

***

## A counterexample to automatic tail closure and rational exclusion

**Standing: proved counterexample to the broad formal-source implication.
It is not a reset source and not a counterexample to the conditional late-tail criterion or to L527.**

Put z0=2/3. Let Gamma(D,L) consist of integral pairs (A,B) of degrees
at most D with B Phi-A=O(z^L). Set m_r=2^(2^r) for r>=0, and

    f(z)=sum_(r>=0) z^m_r/(1-z^(2m_r)),
    Phi(z)=1+(3z-2)f(z).

Set f_0=0. For n>=1 the coefficient f_n equals 1 exactly when v2(n) belongs to
{1,2,4,8,...}, and otherwise equals 0. The supports of the summands
are disjoint. Hence Phi has bounded integral coefficients, converges
at z0 in both R and Q_2, and Phi(z0)=1 at both places.
In fact its later tail values are exactly T_k=3f_(k-1) for k>=1,
so they lie in {0,3}; this is consistent with the conditional tail criterion and shows
why the original cheap-character argument does not cover those tails.

The sequence f_n is not eventually periodic. If T is a proposed period
and e=v2(T), choose a>e. If e is outside {1,2,4,...}, choose a in that
set; if e is in the set, choose a outside it. For arbitrarily large n
of 2-order a, n+T has 2-order e, so f_n differs from f_(n+T).
An eventual finite-order recurrence over a finite field has finitely
many states, hence an eventually periodic coefficient sequence. Thus
Phi mod 3 = 1+f mod 3 is nonrational.

For each r put D=2m_r and

    B_r=1-z^D,
    C_r=B_r sum_(i<=r) z^m_i/(1-z^(2m_i)),
    A_r=B_r+(3z-2)C_r.

Every denominator divides B_r, so C_r is integral and has degree at
most D-2. Thus deg A_r=deg B_r=D, A_D=B_D=-1, and ||B_r||_1=2.
Moreover B_r Phi-A_r has order m_(r+1), which is greater than
floor(tD)+1 for every fixed t<2 and all large r. Therefore the bound
log2||B_r||_1<=(t-log2(3)-epsilon)D holds for any fixed log2(3)<t<2
and 0<epsilon<t-log2(3), while a=b and the
rational bank is exactly 1.

These can also be genuine rank-two cuts, rather than merely arbitrary
character cuts. Over F_3 the reduced denominator of the rational
partial sum has degree q_r>=D-2m_(r-1). Indeed, all roots of 1-z^D
outside the old denominator 1-z^(2m_(r-1)) remain poles of the last
summand; 1-z^D is squarefree in characteristic 3. At L=floor(tD)+1
and large r, q_r>=L-D. The multiples of its reduced pair occupy only
D-q_r+1 dimensions, whereas the bounded approximant space has dimension
at least 2D+2-L, which is strictly larger. The evaluation rank is two
at every nonzero auxiliary point over F_3 or a field extension:
the rank-one implication of [[theory/g1_tower/L3297_cofinal_numerator_character/_proof|L3297's field argument]]
would force every pair to be a multiple of the same reduced rational pair,
contradicting this dimension count. The full constraint rank and
pivot-minor lifting argument in L3297 then show that reduction of the
integral source spans this finite-field source. No reduction of 2/3
modulo three is used. So restricting the short-character condition to cofinal rank-two
cuts does not rescue the overbroad implication.

The exact test r=3 has D=512, L=973, reduced denominator degree 496
modulo 3, A_D=2 modulo 3, ||B||_1=2 and a=b nonzero. The r=2 test
D=32,L=61 has reduced degree 26 and is correctly recorded as rank one;
it is not used for the rank-two assertion.


The implication to rational exclusion requires a size theorem at an
appropriate later tail, not just at the original source. If Phi_2(2/3)
is a rational element of Z_2, its successive coefficient tails eventually lie
in 3 Z_(3). At those tails a unit numerator escapes that rational bank.
Here their values are 0 or 3; the original-bank identity a=b at bank 1
does not supply their required size estimate. Thus there is no conflict
with the conditional tail criterion in the source-scope analysis.


**Verification.** Author-recorded mathematical argument. The shared finite evidence checks the stated examples and controls, without promoting the infinite conclusion.

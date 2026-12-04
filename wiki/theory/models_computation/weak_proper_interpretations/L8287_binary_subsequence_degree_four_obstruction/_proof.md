---
name: theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction/_proof
desc: "Leading long-ones profiles reduce to exact finite covariance and scalar contradictions."
tags: []
sources: []
created: 2026-10-27T20:25:00Z
updated: 2026-10-27T20:25:00Z
---

# theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction/_proof

Write L(n)=floor(log_2 n) and T(n)=(3n+1)/2 on odd n. Let S_w(n) be the
number of scattered subsequences equal to w after removing the actual
leading one, with S_empty(n)=1. Every finite binary word occurs as such a
suffix. The functions S_w for words of length at most r are linearly
independent: evaluate a linear relation first on the empty word, then on
words of successive lengths. At a word of length j, only that same word
among the length-j subsequences has count one, and all longer counts are
zero.

Assume for contradiction that W=L+||z||^2 is weak on every odd edge n>=3.
A change of coordinates reduces any positive definite quadratic norm to
the Euclidean norm.

## 1. Exact suffix expansion

For z(n)=sum_(|w|<=4) c_w S_w(n), partition each subsequence according to
the number of its letters taken from an appended run of ones. This gives

    z(p 1^k)=sum_(j=0)^4 binom(k,j) v_j(p),
    v_j(p)=sum_(|u|<=4-j) c_(u 1^j) S_u(p).

The empty word is allowed. Appending one more one gives

    v_j(p 1)=v_j(p)+v_(j+1)(p),

where v_5=0. Let h be the largest j for which v_j is not identically
zero. If h=0, z(p 1)=z(p); if z is identically zero, the same conclusion
holds. In either case z(2^k-1)=z(1). But, for k>=2, the actual k odd steps
from 2^k-1 end at 3^k-1. Their source value is k-1+||z(1)||^2, whereas
their endpoint value is at least floor(k log_2 3-1). This contradicts
weakness for large k.

It remains to treat h>=1. Put v=v_h. It is a subsequence polynomial of
degree at most 4-h<=3 and satisfies v(p 1)=v(p). Since

    S_(u 1)(p 1)-S_(u 1)(p)=S_u(p),

and counts ending in zero do not change, linear independence shows that
v uses only the constant feature and words ending in zero.

The literal native edge

    p 1^(k+1) -> (3p+2) 1^k

holds for every p>=1 and k>=0. Its length difference is independent of k.
The coefficient of k^(2h) in its weak inequality therefore gives

    ||v(3p+2)||^2 <= ||v(p)||^2.                 (1)

## 2. Positive covariance forces a constant leading profile

For r=1,2,3 let f_r(n) be the vector consisting of 1 and all S_w(n) with
w ending in zero and 1<=|w|<=r, ordered by length and then lexicographically.
There are positive rational weights on finitely many p such that

    sum_p lambda_p [f_r(3p+2) f_r(3p+2)^T-f_r(p) f_r(p)^T]=D_r,          (2)

where D_r is diagonal, has entry one exactly at words of length r, and
has zero entries elsewhere. For r=1 use p=4,5 with weights 1,1/2:
their zero counts are respectively 2->1 and 1->3, giving D_1=diag(0,1).
For r=2 and r=3 the exact retained certificates have eight and twenty-nine
comparisons. Their complete rational sums, including every off-diagonal
entry, are replayed by the evidence entry point. This finite identity,
not the discovery solver's status, is the computational premise.

Write v=B f_3, allowing zero columns. Summing (1) with the r=3 weights
and using (2) gives

    0 >= trace(B^T B D_3)=sum_(|w|=3, w ends in 0) ||B_w||^2.

Thus all degree-three columns vanish. Repeat with r=2, then r=1. It
follows that v(p) is a constant vector v_*, nonzero by the definition of h.
No assertion of positive definiteness on a homogeneous constant coordinate
is used.

## 3. The next coefficient gives an impossible scalar tail

Let q(p)=v_(h-1)(p) and put

    u(p)=<v_*,q(p)>/||v_*||^2.

The suffix recurrence gives u(p 1)=u(p)+1. In the native edge above,
the leading terms of the source and target are

    binom(k,h) v_* + binom(k,h-1) [q(p)+v_*] + O_p(k^(h-2)),
    binom(k,h) v_* + binom(k,h-1) q(3p+2)     + O_p(k^(h-2)).

For h=1 these are exact, with no remainder. The coefficient of k^(2h-1)
in the norm difference must be nonnegative, so

    u(3p+2)<=u(p)+1.                            (3)

The scalar u has subsequence degree at most 5-h<=4. Linear independence,
applied to u(p 1)-u(p)=1, gives the exact form

    u(p)=c+S_1(p)+sum_(w ends in 0, |w|<=4) theta_w S_w(p).             (4)

The scalar certificate in `evidence/assets/certificates.json` contains
sixteen positive rational weights mu_p with

    sum_p mu_p [S_w(3p+2)-S_w(p)]=0
        for every ending-zero word w of length at most four,
    sum_p mu_p [1-S_1(3p+2)+S_1(p)]=-1.                              (5)

All starts are positive integers and every entry is checked exactly.
Substitute (4) into (3), multiply by these weights, and sum. Equations
(5) give 0<=-1, the contradiction. This completes the universal
subsequence-state exclusion.

## 4. Affine consequence

Suppose the homogeneous affine digit maps are B_b=I+N_b and every product
of five N-matrices is zero. Expanding

    B_(b_t)...B_(b_1) y(1)

over the positions where an N is selected groups the terms by their
scattered word w. The coefficient of S_w is
N_(w_last)...N_(w_first) y(1); terms of length five or more vanish.
Projecting to the actual state coordinates gives the form just excluded.
This argument requires joint nilpotency; individual unipotence of the two
maps does not imply it.

## 5. Scope of the finite evidence

The evidence checks (2) and (5) from their retained inputs, by rational
arithmetic, without a solver. It also checks counting by explicit position
subsets on short words, the binomial suffix identity on finite actual
numerals, the literal native suffix edge, and bounded control cycles.
Those finite interface checks do not replace Sections 1, 3 or 4. The proof
uses a family of finite segments and never calls one of them a divergent
orbit. Its standing is author-recorded throughout.

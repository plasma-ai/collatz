---
name: theory/g2_divergence/L887_farey_source_linear_window_escape/_proof
desc: |
  Outside-S divisibility, escape of the four parent coordinates,
  coprimality on every dominant translated subtorus, and dimension
  descent prove a qualitative floor on all fixed linear address boxes.
tags: []
sources: []
created: 2026-10-21T05:17:07Z
updated: 2026-10-21T05:17:07Z
---

# theory/g2_divergence/L887_farey_source_linear_window_escape/_proof

This is Plasma AI's author-recorded proof. The logarithms in the
Diophantine argument are natural logarithms. Heights are absolute
logarithmic heights; for a positive rational a/b in lowest terms,
h(a/b)=log max(a,b).

## Parent coordinates and their exceptional sets

Write alpha=log_2 3 and use the parents of the statement. Their
Farey interval has width 1/(K_u K_v). If K=K_u+K_v tends to
infinity, both K_u and K_v tend to infinity: a bounded subsequence
of either endpoint would have a constant rational endpoint, while
the other endpoint and alpha converge to it, a contradiction. In
particular

\[
 e_u=A_u-\alpha K_u\longrightarrow0,\qquad
 e_v=A_v-\alpha K_v\longrightarrow0,
 \quad |e_u|<1/K_v,\quad |e_v|<1/K_u.                 \tag{1}
\]

The four-tuples

\[
 B=(U,V,P,Q)=(2^{A_u},3^{K_u},2^{A_v},3^{K_v})       \tag{2}
\]

eventually avoid each fixed translate of a proper algebraic
subgroup of G_m^4. Such a translate satisfies a nontrivial character
equation U^a V^b P^c Q^d=gamma with integer exponents. If it
contains a tuple (2), then gamma=2^m 3^n for fixed integers m,n.
Unique factorization gives

\[
 aA_u+cA_v=m,\qquad bK_u+dK_v=n.                    \tag{3}
\]

Suppose (3) holds along an unbounded-K sequence. By (1), the
integer aK_u+cK_v converges to m/alpha, so it is eventually a
constant E. Taking limits gives m=alpha E. Irrationality forces
m=E=0, and the determinant -1 then forces a=c=0. Similarly the
integer bA_u+dA_v converges to alpha n, is eventually constant F,
and F=alpha n forces F=n=0 and b=d=0. This contradicts the
nontrivial character. A finite union of fixed translates is also
eventually avoided. This is a pointwise escape statement for this
family, not a density argument.

The mediant has |A-alpha K|<1/K_u+1/K_v<=2. The measure in
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
|A-alpha K|>1/(360 K^(133/10)). Since the derivative of 2^t
on [-2,2] is greater than 1/8,

\[
 D>{3^K\over2880K^{133/10}},\qquad
 \log D>K\log3-\tfrac{133}{10}\log K-\log2880.       \tag{4}
\]

Every conductor is coprime to 6. Also p is coprime to D.
Indeed a prime dividing p and delta would also divide
2^(A_v)-3^(K_v). Combining the two congruences with the
determinant -1 would give 2=1 modulo that prime. Thus the
representatives in the statement are well-defined and nonzero.

## The imported gcd estimate

Use [[../library/levin_2019_gcd_vojta_blowups/_index|Levin's
Theorem 3.2]], for Q and S={infinity,2,3}. For fixed coprime
polynomials f,g and every epsilon>0, it bounds

\[
 G_S(f(X),g(X))
 =-\sum_{\ell\ne2,3}\log^-
       \max\{|f(X)|_\ell,|g(X)|_\ell\}
 <\epsilon\max_i h(X_i)                            \tag{5}
\]

at S-unit tuples outside a finite union of proper translated
algebraic subgroups. Here log^- t=min(0,log t), and
|ell|_ell=1/ell. The same assertion holds for coprime Laurent
polynomials: clear negative exponents by monomials and remove
monomial factors; all such factors are units outside S. Theorem
3.2 has no condition at the origin. The all-place Theorem 3.1,
which does require that f and g not both vanish there, is not used.

Fix a signed integer y!=0. In six independent coordinates put

\[
 f=UP-VQ,\qquad g=3yW(U-V)-VZ,\qquad
 \pi(U,V,P,Q,W,Z)=(U,V,P,Q).                         \tag{6}
\]

We need (5) even on exceptional translates whose projections
under pi fill G_m^4. Simply declaring the six-tuples generic
would be false; j=A, for instance, gives W=UP at every rung.

## Coprimality on every translate with full parent projection

Let H be a translate of a connected subtorus of G_m^6 with
pi(H)=G_m^4. The restrictions of f and g to H are coprime in
its Laurent coordinate ring.

Here is a direct divisor argument, including finite-cover cases.
In G_m^4 the divisor

\[
 F=\{UP=VQ\}
\]

is a connected subtorus: the character (1,-1,1,-1) is primitive.
If dim H=d, every irreducible component E of H intersect
pi^(-1)(F) is a translated subtorus of dimension d-1. The
kernel of pi on the underlying torus of H has dimension d-4,
and its identity component lies in the underlying torus of E.
Hence pi(E) has dimension 3. It is a closed translate of a
subtorus contained in the connected three-dimensional F, so
pi(E)=F. In particular E has a point over (1,1,1,1).
At every such point g=-Z!=0. Thus g vanishes identically on
no component of f=0 in H. The Laurent coordinate ring of H
is a unique factorization ring, so f and g have no common
nonunit factor. Neither restriction is identically zero.

The argument applies to each connected component of a translated
algebraic subgroup. The surjective projection, rather than a
choice of coordinates or a presumed multiplicative independence
of all six entries, is what makes it work.

## Dimension descent through the exceptional translates

For the fixed y and every eta>0, there is a finite union Z_0
of translated subgroups of G_m^4, all proper, such that

\[
 G_S(f(X),g(X))<\eta H(X),\qquad H(X)=\max_i h(X_i), \tag{7}
\]

for all sufficiently large-height S-unit tuples X with
pi(X) outside Z_0. Only tuples with f(X)!=0 are needed.

To prove this, first apply (5) in G_m^6. Split its finite
exceptional set into connected translated subtori. A translate
whose projection is proper contributes that image to Z_0.
On every remaining translate H, the preceding argument gives
coprime Laurent restrictions, so apply (5) again in torus
coordinates on H. Translates containing no S-unit point can
be discarded. Otherwise choose one S-unit point a on H and
write H=aH_0. A connected subtorus of a split torus has an
integral monomial parametrization with a monomial inverse on
H_0. Indeed, its lattice of character relations is saturated
in Z^6; extend a basis of that lattice to an integral basis
of Z^6. The remaining characters give coordinates on H_0,
with integer monomials for the inverse map. Thus the parameter coordinates t_i are
monomials in X/a and are S-units. For constants depending
only on H and the chosen coordinates,

\[
 \max_i h(t_i)\le c_H H(X)+d_H.                     \tag{8}
\]

Choose the new epsilon small enough, for example
eta/(2 max(1,c_H)); (5) and (8) then imply (7) off the new
exceptional set once H(X) is sufficiently large. Monomials
used to clear Laurent exponents do not alter G_S. The
translations have S-unit coordinates, so no extra places are
discarded. Coefficients of the restricted polynomials are
allowed by Theorem 3.2 and do not require an origin condition.

Each new exception is a proper translated subtorus of H and
therefore has strictly smaller dimension. Repeat this operation
only on exceptions whose projection is still all of G_m^4.
There are finitely many at every stage, and dimension decreases
from six; none of dimension less than four can have full
projection. The recursion terminates after finitely many steps.
All height thresholds can be maximized. This proves (7) with
a finite Z_0. It asserts existence, not an effective computation
of the exceptional sets or the thresholds.

This descent is needed. The first gcd application by itself does
not exclude an actual tuple lying on W=UP or Z=V, and the
four-coordinate escape proof does not exclude such translates.

## The signed residue gives an incompatible gcd

Suppose a representative z(s,j,kappa) is at most C, and put
y=s z. In the localization Z[1/6] the defining congruence gives

\[
 \delta\mid 3y2^j p-3^{K_u+\kappa}.                 \tag{9}
\]

Negative j or kappa are allowed: their denominators are powers
of 2 and 3, which are units modulo D. Evaluate (6) at

\[
 X=(2^{A_u},3^{K_u},2^{A_v},3^{K_v},2^j,3^\kappa).
\]

Then f(X)=delta, and (9) implies

\[
 G_S(f(X),g(X))\ge\log D,                           \tag{10}
\]

because D is coprime to 6. For |j|,|kappa|<=M K,

\[
 H(X)\le c_M K,\qquad
 c_M=\max\{2\log2,\log3,M\log2,M\log3\}.            \tag{11}
\]

Choose eta=(log 3)/(4 c_M). The parent escape argument removes
the finite exceptional set Z_0 of (7) as K tends to infinity;
H(X) also tends to infinity. Equations (7), (10), and (11)
would give log D<(K log 3)/4, whereas (4) gives
log D>(K log 3)/2 for all sufficiently large K. This is a
contradiction. There are only finitely many signed integers
y with 1<=|y|<=C, so the corresponding thresholds have a
common maximum. This proves the uniform statement for both
signs and every address and shift in the stated boxes.

## Actual rotated mechanical events and interior windows

Let c=S(w). The elementary transport in
[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_proof|L884's
proof, "The same sign, three-shift and physical address"]] gives

\[
 cp\equiv-2^{A-1}3^{K_u-1}\pmod D.                 \tag{12}
\]

If the removed prefix has length a, weight k_a and carry c_a,
affine conjugacy gives the exact rotation identity

\[
 2^a S(w_a)=3^{k_a}c+\delta c_a.                   \tag{13}
\]

For an actual prefix w_a^r, y=(delta x-S(w_a))/2^(rA)
is an integer. Combining (12)--(13) with this identity gives

\[
 yp\equiv3^{K_u-1+k_a}
              2^{-((r-1)A+1+a)}\pmod D.           \tag{14}
\]

Thus, for s=sign(y) and 0<|y|<D, its absolute value is the
representative z(s,j,k_a) with j=(r-1)A+1+a. This formula
uses its actual sign and phase. It does not replace them by
choices that improve a bound.

For 1<=r<=R and 0<=a<A the three indices j-1,j,j+1
are nonnegative and at most R A+1<=(2R+1)K. Also
0<=k_a<=K. The theorem with M=2R+1 therefore supplies a
minimum tending to infinity on this very three-point window.
Its center is strictly interior. The right-parent identity in
L884 multiplies the phase-shifted anchor by 2^(A_u) and
adds A_u to every inverse address; represented values and
strict interior are unchanged. No modular-order reduction is
made. Finally (4) ensures D>C eventually, so every bounded
nonzero actual lift is covered. This proves the consequence.

## Source boundary and limits

The published version used is Aaron Levin, *Greatest common
divisors and Vojta's conjecture for blowups of algebraic tori*,
Inventiones Mathematicae 215 (2019), 493--533,
doi:10.1007/s00222-018-0831-z. Theorem 3.2 on printed page 513
was checked against the primary page image. Its complete proof
on pages 514--517 and the subgroup, S-unit and height definitions
in Sections 2.2--2.3 were read in the held transcription. The
source card is claims-checked; neither this use nor the finite
controls independently verify the published proof or its
Subspace Theorem and Laurent inputs. Those external proofs
are not reconstructed here. The restriction and dimension
descent above are the present author argument.

The fixed linear box is essential to this proof. Allowing j/K
to grow without bound makes H(X)/K unbounded, while (10)
still supplies only a quantity of order K. Choosing epsilon
after the point would change the exceptional sets and gives
no uniform conclusion. Accordingly this proof supplies no
all-address minimum, no unbounded-repetition exclusion, and
no dynamical construction of the events it consumes.

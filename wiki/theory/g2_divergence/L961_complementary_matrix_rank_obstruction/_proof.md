---
name: theory/g2_divergence/L961_complementary_matrix_rank_obstruction/_proof
desc: |
  A common quadratic norm, with an alternating-bit change for the
  second sign, gives strict loss on two input words. Exact carry loops
  attain a largest component's rate on output and defeat finite mixtures.
tags: []
sources: []
created: 2026-10-21T14:04:39Z
updated: 2026-10-21T14:04:39Z
---

# theory/g2_divergence/L961_complementary_matrix_rank_obstruction/_proof

This proves the [[theory/g2_divergence/L961_complementary_matrix_rank_obstruction/_index|stated
rank obstruction]]. Products use ordinary arithmetic, not max-plus
arithmetic. Norms and eigenvalues in the proof are real; the proposed
rank coefficients remain rational.

## Two preferred words and a strict common bound

Remove the positive digit scalars and write

\[
 C_0=\begin{pmatrix}a&c\\d&b\end{pmatrix},\qquad
 C_1=JC_0J,\qquad
 \kappa=(a-b)^2-(c-d)^2.                         \tag{1}
\]

Suppose kappa is positive. The symmetric matrix

\[
 G=\begin{pmatrix}1&z\\z&1\end{pmatrix},\qquad
 z=\frac{c-d}{a-b}                              \tag{2}
\]

is positive definite. Direct multiplication gives
`GC_i=C_i^T G` and `J^T GJ=G`. Both digits are self-adjoint in
the same G inner product. They have common eigenvalues
`lambda>|mu|`, with `lambda>0`: the larger eigenvalue is
`(a+b+sqrt((a-b)^2+4cd))/2`, its eigenvector is positive, and
the positive trace makes its absolute value larger than the other's.
Their operator norms are lambda.

Their leading eigenspaces differ. Otherwise J preserves the positive
leading line, making its vector proportional to `(1,1)`. Equal row
sums would give `a-b=d-c`, contrary to kappa>0. A product containing
both digits consequently has norm strictly below `lambda^L`, where
L is its length. Equality would require every factor to attain its
norm; a change of digit then requires a vector in both leading lines.
Compactness of the unit circle makes the inequality strict for that
fixed word. Its spectral radius is also below `lambda^L`, whereas
a constant word attains that value.

If kappa is negative, put

\[
 B_0=C_0J,\qquad B_1=JC_0=JB_0J.                \tag{3}
\]

Their kappa is `-kappa>0`, so the same argument applies. Call this
pair's leading eigenvalue lambda. For every even-length bit word,
cancelling the J factors gives

\[
 C_{w_0}\cdots C_{w_{L-1}}
 =B_{w_0}B_{w_1\mathbin{\mathrm{xor}}1}
   B_{w_2}\cdots B_{w_{L-1}\mathbin{\mathrm{xor}}1}. \tag{4}
\]

Thus an alternating original word attains `lambda^L`. Any even
word that is not alternating has strictly smaller spectral radius.

For shears a positive diagonal similarity changes both off-diagonal
parameters to `sqrt(hk)`, preserving spectral radii and positivity
of boundaries. In that form (3) is

\[
 B_0=\begin{pmatrix}\sqrt{hk}&1\\1&0\end{pmatrix},
 \qquad B_1=\begin{pmatrix}0&1\\1&\sqrt{hk}\end{pmatrix}. \tag{5}
\]

These symmetric matrices have a common positive leading eigenvalue
of strictly larger modulus than the other eigenvalue and different
leading lines. The same Euclidean norm proof and (4) apply. The
zero entries cause no failure of that argument. Any product containing
both original shear digits is strictly positive.

For component j let lambda_j be this preferred rate: the constant
rate for positive kappa, the alternating rate for negative kappa
or shears.

## Exact multiplier loops

A length-L multiplication-by-nine loop with input value W, output
value Z and carry k satisfies

\[
 9W+k=Z+2^L k.                                  \tag{6}
\]

Two choices suffice:

| L | k | W | Z | Output bits, low first |
| --- | --- | --- | --- | --- |
| 6 | 1 | 7 | 0 | `000000` |
| 18 | 0 | 9709 | 87381 | `10` repeated nine times |

These are `9*7+1=64` and `9*9709=87381`. Complementing both
words changes the carry to `8-k`. Each input and its complement
contains both bits and is not alternating. For L=18 check the
18-bit word of `9709=(2^18-1)/27`. Both inputs therefore have
strictly submaximal rate for EVERY component class, independently
of which output type is selected.

Choose `S>=max(s+3,8)`. The actual positive shortcut segment

\[
 n=2^S A-5\longmapsto T^3(n)=9\,2^{S-3}A-5       \tag{7}
\]

has parities `110` and input depths two, one and zero. Its fixed
low words represent `2^S-5` and `2^(S-3)-5`; the continuation
has incoming carry eight. Insert t copies of the selected loop
and t copies of its complement, with fixed connectors. Four zeros
clear any carry to zero. From zero `100`, `111` and `1111` reach
carries one, seven and eight; zero needs no connector. End by
clearing and reading `1111`. The last input bit is one; the final
carry is eight, with complete flush `0001`. These are canonical
positive words, the output has one more bit, and both endpoints
are `-5 modulo 2^s`. They satisfy (7) literally for all t>=0 and
grow without bound. No different segments are joined into one orbit.

## One family defeats the finite mixture

Restore the digit factors and set

\[
 q_j=\sqrt{x_jy_j}\,\lambda_j,
 \qquad q=\max_j q_j.                            \tag{8}
\]

Choose a component attaining q. Use the period-six loop when its
preferred word is constant and the period-eighteen loop when
alternating. Write L for that period. Every paired repetition has
L zeros and L ones on each side; its scalar factor for component j
is `(x_j y_j)^L`. Complementary input cores are conjugate, hence
have the same spectral radius rho_j. The strict common bounds give

\[
 (x_jy_j)^L\rho_j^2
 <q_j^{2L}\le q^{2L}                             \tag{9}
\]

for every component, including ones with the other preferred word.
The chosen output component attains rate `q^(2L)`.

All fixed contexts are nonnegative and nonzero; all boundary vectors
are positive. Input cores and the chosen output cores are strictly
positive. For a positive two-by-two matrix P, the explicit eigenvalues
give positive left and right leading eigenvectors, a simple leading
root rho and a second root of smaller modulus. Therefore
`P^t/rho^t` tends to a positive rank-one matrix. Two repeated cores
separated by a fixed nonnegative nonzero context have a positive
asymptotic constant times the product of their roots to power t.
The positive diagonal similarity for shears preserves this conclusion.
Residue boundary selectors stay fixed with t and agree between endpoints.

If q>1, the chosen output eventually exceeds the sum of all input
components and the input length, by the finite strict gaps (9).
This contradicts weak decrease for either sum or maximum, with
or without length.

If q<=1, every input component tends to zero by (9). Without length,
the rank is not coercive. With length, the input maximum is eventually
its length and the input sum is its length plus a vanishing term.
The output has one more bit and nonnegative other components, so
it is strictly larger for sufficiently large t.

Weak decrease on all guarded single steps would imply weak decrease
on (7), a contradiction. These same segments are allowed at every
larger cap. This proves the rank-class claim, without constructing
an infinite positive orbit or excluding bounded-depth divergence.

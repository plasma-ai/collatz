---
name: theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_proof
desc: |
  The inverse path weights telescope to root-to-ancestor ratios with a
  positivity product that is only polynomial along distinct values.
  Hence strict rates and exponential growth of least ancestors control
  each other, at the cycle consumer's threshold and in both
  normalizations.
tags: []
sources: []
created: 2026-10-21T11:35:38Z
updated: 2026-10-21T11:35:38Z
---

# theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_proof

***

Use the notation of
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933]].
Write `R_a(n)=(2^a n-1)/3` for an admissible exponent, that is one
with `3` dividing `2^a n-1`; then `R_a(n)` is a positive odd integer
and `U(R_a(n))=n`, with `v_2(3R_a(n)+1)=a`. Conversely, if
`U(z)=n` then `z=R_a(n)` with `a=v_2(3z+1)`. Thus `T_u` sums over
the actual children of `n` in the inverse tree of `U`.

## (a) The path identity and the positivity product

Expanding `T_u^m 1(n)` gives a sum over admissible exponent words
`(a_1,...,a_m)`, read from the root, of
`prod_j (3/2^(a_j))^u`. Each word determines its endpoint `z`, and
`U^m(z)=n` along the literal forward path `z_i=U^i(z)`, `z_m=n`,
whose exponents are the word read backwards. Conversely `z` with
`U^m(z)=n` determines its forward path and so its word. Hence the
words of length `m` correspond bijectively to `Pred_m(n)`. Along the
path, `2^(a)z_(i+1)=3z_i+1` with `a=v_2(3z_i+1)`, so

\[
 \frac{3}{2^{a}}=\frac{z_{i+1}}{z_i}\cdot\frac{3z_i}{3z_i+1}.
\]

Multiplying over `i<m` telescopes the ratios to `n/z` and gives

\[
 T_u^m1(n)=\sum_{z\in{\rm Pred}_m(n)}\left(\frac nz\right)^u
     \prod_{i<m}\left(1+\frac1{3z_i}\right)^{-u}.            \tag{1}
\]

This is the identity of
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]],
reproved here because the argument needs its exact form.
Every factor of the product is at most one. Suppose now that `n` is
not `U`-periodic. If `z_i=z_j` for some `0<=i<j<=m`, the forward orbit
of `z_i` would be periodic and would contain `z_m=n`, so `n` would be
periodic. Hence `z_0,...,z_(m-1)` are `m` distinct positive odd
integers, and the sum of their reciprocals is at most that of the `m`
least positive odd integers. For `m>=1`,

\[
 \sum_{i<m}\frac1{z_i}\le\sum_{j=0}^{m-1}\frac1{2j+1}
   \le1+\int_0^{m-1}\frac{dx}{2x+1}=1+\tfrac12\ln(2m-1),
\]

since `1/(2j+1)` is at most the integral of `1/(2x+1)` over
`[j-1,j]`. Using `ln(1+x)<=x`,

\[
 \prod_{i<m}\left(1+\frac1{3z_i}\right)\le
 \exp\left(\tfrac13+\tfrac16\ln(2m-1)\right)
 \le e^{1/3}(2m+1)^{1/6},                                   \tag{2}
\]

and the last bound also holds for the empty product at `m=0`. This
proves (a). The bound fails at a periodic root: at `n=1` the
self-loop has product `(4/3)^m`, which is exponential in `m`.

## (b) A strict rate forces growth of the least ancestor

Let `n` be nonperiodic and `T_u^m1(n)<=Ce^(-dm)` for every `m`. Each
summand in (1) is at most the whole sum, so by (2), for every
`z in Pred_m(n)`,

\[
 \left(\frac nz\right)^u e^{-u/3}(2m+1)^{-u/6}\le Ce^{-dm}.
\]

Solving for `z` gives
`z>=n C^(-1/u) e^(-1/3)(2m+1)^(-1/6) e^(dm/u)`, which is (b); an
empty `Pred_m(n)` satisfies it trivially.

## (c) Growth of the least ancestor gives a rate

Let `u>1`. Distinct words give distinct endpoints, and every factor
of the product in (1) is at most one, so

\[
 T_u^m1(n)\le n^u\sum_{z\in{\rm Pred}_m(n)}z^{-u}
   \le n^u\sum_{z\ge\omega\atop z\ {\rm odd}}z^{-u},
   \qquad \omega=\omega_n(m).
\]

For odd `z>=omega+2`, `z^(-u)` is at most half the integral of
`x^(-u)` over `[z-2,z]`, so the last sum is at most

\[
 \omega^{-u}+\frac{\omega^{1-u}}{2(u-1)}
   \le\left(1+\frac1{2(u-1)}\right)\omega^{1-u},
\]

using `omega>=1`. If `omega>=ce^(eta m)` then
`omega^(1-u)<=c^(1-u)e^(-(u-1)eta m)`, which is (c). The bound is
zero when `Pred_m(n)` is empty. Periodicity of `n` is not used.

## (d) The full-cycle link is an ancestor law

First, a rate at a root on a cycle cannot exceed the cycle's own
rate. Let `n` be a positive odd `U`-periodic integer outside `F`,
with least odd period `K` and exponent sum `A`, and let `x` run over
its cycle. Every member of `F` reaches one under `U` by (f), so it
cannot lie on a cycle other than `{1}`; since `n` is not one, every
`x` is at least `200001`. Multiplying `2^(a(x))U(x)=3x+1` over the
cycle and cancelling the product of the cycle elements gives

\[
 2^A=\prod_x\left(3+\frac1x\right),\qquad
 0<A\ln2-K\ln3=\sum_x\ln\left(1+\frac1{3x}\right)
   \le\frac K{600003}<\frac K{600000}.                        \tag{3}
\]

The word of `j` repetitions of the cycle is admissible at `n`, so
`T_u^(jK)1(n)>=(3^K/2^A)^(uj)>e^(-ujK/600000)` for every `j`.

Assume (i). If some `n` outside `F` were periodic, (3) and
`T_u^(jK)1(n)<=C(n)e^(-djK)` would give
`e^(-ujK/600000)<C(n)e^(-djK)` for every `j`, impossible since
`d>u/600000`. So every `n` outside `F` is nonperiodic. Choose
`eta_0` with `1/600000<eta_0<d/u`. The function
`(2m+1)^(-1/6)e^((d/u-eta_0)m)` of `m>=0` tends to infinity, so it
has a positive minimum `c_1`. By (b),
`omega_n(m)>=n C(n)^(-1/u)e^(-1/3)c_1 e^(eta_0 m)`, which is (ii).

Assume (ii). Choose `u>eta_0/(eta_0-1/600000)`, so `u>1`, and put
`d=(u-1)eta_0`. Then `d-u/600000=u(eta_0-1/600000)-eta_0>0`. By
(c), with `c=c(n)`,
`T_u^m1(n)<=(1+1/(2(u-1)))n^u c(n)^(1-u)e^(-dm)`, which is (i).

## (e) The fixed-geometric normalization

Put `b=1-p_*`, so `b=2^(-sigma_*)`, and
`Lambda_*=3p_*(2/3)^(sigma_*)`. For every exponent,

\[
 3p_*b^{a-1}=3p_*2^{\sigma_*}2^{-\sigma_* a}
 =3p_*\left(\tfrac23\right)^{\sigma_*}\left(\frac3{2^a}\right)^{\sigma_*},
\]

so `P=Lambda_* T_(sigma_*)` and `f_m=Lambda_*^m T_(sigma_*)^m 1`.
Since `p_*>1/2`, `b<1/2` and `sigma_*>1`. Put
`beta_*=log_3 Lambda_*=1+log_3 p_*+sigma_* log_3(2/3)`. Writing the
entropy term of `alpha_*` with `ln b=-sigma_* ln 2`,

\[
 \beta_*-\alpha_*
 =\sigma_*\left(\log_32-1\right)+\frac{(1-p_*)\sigma_*\ln2}{p_*\ln3}
 =\sigma_*\left(\frac{\ln2}{p_*\ln3}-1\right)
 =\frac{\sigma_*}{600000\ln3},                              \tag{4}
\]

because `ln 2/p_*=ln 3+1/600000`.

If `epsilon<alpha_*` and `f_m(n)<=C(n)3^(epsilon m)`, then
`T_(sigma_*)^m1(n)<=C(n)e^(-dm)` with `d=(beta_*-epsilon)ln3`, and
`d>(beta_*-alpha_*)ln3=sigma_*/600000` by (4). This is (i) with
`u=sigma_*`, hence (ii). Conversely, if (ii) holds with
`eta_0>sigma_*/((sigma_*-1)600000)`, part (c) at `u=sigma_*>1` gives
`T_(sigma_*)^m1(n)<=C(n)e^(-dm)` with `d=(sigma_*-1)eta_0>sigma_*/600000`.
Put `epsilon=beta_*-d/ln3`. By (4), `epsilon<alpha_*`, and
`f_m(n)=Lambda_*^m T_(sigma_*)^m1(n)<=C(n)3^(epsilon m)`.

## (f) The rate-free form is L526

The local evidence follows every odd start at most `199999` under `U`
to one, failing on a repeated value or its step cap; the even
integers at most `200000` reach a smaller odd integer by halving.

Suppose L526 fails, and let `x` be a positive `T`-periodic point
outside `{1,2}`. Its cycle has an odd element, since halving alone
strictly decreases. The odd elements of a `T`-cycle are consecutive
`U`-images of one another, so an odd element `n` of the cycle is
`U`-periodic. If `n<=200000`, its `U`-orbit reaches one and stays
there, so periodicity forces `n=1`, and then the `T`-cycle is
`{1,2}`. Hence `n` lies outside `F`, and with `K` its least
`U`-period, `n in Pred_(jK)(n)` gives `omega_n(jK)<=n` for every `j`.
So `omega_n(m)` does not tend to infinity.

Conversely, suppose L526 holds and `n` is outside `F`. A `U`-cycle
through `n` would be the odd part of a `T`-cycle through `n>2`, so
`n` is not `U`-periodic. If one positive odd `z` lay in
`Pred_m(n)` and `Pred_(m')(n)` with `m<m'`, then
`U^(m'-m)(n)=n`. Hence each of the finitely many odd `z` at most a
given `X` lies in at most one `Pred_m(n)`, and `omega_n(m)>X` for all
but finitely many `m`.

Finally, (ii) gives `omega_n(m)>=c(n)e^(eta_0 m)`, which tends to
infinity, so (ii) implies L526.

## Remarks on the consumer and its suppliers

The exact occupation identity of the inverse sketch,
`T_u^m1(n)=W(n)E_n[prod_(i<m)theta(X_i)/W(X_m)]`, is an identity, so
an occupation estimate with rate `d` at every root is statement (i)
itself. Any amortized credit estimate for it is therefore a proof
of the ancestor law (ii). The branch-fraction criterion of that
sketch implies (i) through its finite-exception lemma, and hence
also implies (ii). The rate threshold `1/600000` in (ii) comes only
from the verified bound `200000`; by (f), an exponential rate
`eta_0>0` already implies L526.

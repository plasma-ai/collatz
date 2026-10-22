---
name: theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/_proof
desc: |
  The last value outside the verified set is a nonperiodic root whose
  depth-m weight from the start is at least a power of the start's
  reciprocal, so polynomial root constants bound the depth by a
  logarithm. Conversely a stopping-time bound makes every ancestor grow.
tags: []
sources: []
created: 2026-10-21T14:32:41Z
updated: 2026-10-21T14:32:41Z
---

# theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/_proof

***

Use the notation of
[[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/_index|L939]]
and of
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933]]:
`Pred_m(n)` is the set of positive odd `z` with `U^m(z)=n`, and
`omega_n(m)` is its least element, or infinity when it is empty. Call
the set of positive odd integers whose `U`-orbit reaches one the basin.
By L933(f) every member of `F` lies in the basin, so

\[
 \tau_F=\max\{\tau(x):x\in F\}
\]

is finite. (The local evidence computes `tau_F=141`, attained at
`156159`; only its finiteness is used.)

## (a) Polynomial root constants bound stopping times

Let `z` be in the basin. If `z` lies in `F`, then `tau(z)<=tau_F`.
Otherwise the set of `j>=0` with `U^j(z)` outside `F` contains zero.
It is finite, because `U^j(z)=1` lies in `F` for every
`j>=tau(z)`. Let `m` be its largest element and put `n=U^m(z)`.
Then `n` lies outside `F` and in the basin, and `U(n)=U^(m+1)(z)`
lies in `F`. Since `n` is not one,

\[
 \tau(z)=m+\tau(n)=m+1+\tau(U(n))\le m+1+\tau_F.              \tag{1}
\]

The root `n` is not `U`-periodic: its orbit reaches the fixed point
one, and `n` is not one. Since `z` lies in `Pred_m(n)`, its term in
the path identity of L933(a), with the product bound stated there for
nonperiodic roots, gives

\[
 T_u^m1(n)\ge\left(\frac nz\right)^u\prod_{i<m}
   \left(1+\frac1{3U^i(z)}\right)^{-u}
 \ge\left(\frac nz\right)^u e^{-u/3}(2m+1)^{-u/6}.
\]

The hypothesis of (a) applies at `n`. Since `n>=1` and `h<=u`,
`n^h<=n^u`, and the factor `n^u` cancels:

\[
 e^{dm}\le Ce^{u/3}(2m+1)^{u/6}z^u.                            \tag{2}
\]

Let `K>u/d` and put `lambda=Kd/u>1`. The function
`(u/6)ln(2m+1)-(1-1/lambda)dm` of `m>=0` tends to minus infinity,
so it is bounded above, say by `B_1`. Taking logarithms in (2),

\[
 \frac{dm}\lambda\le u\ln z+\ln C+\frac u3+B_1,
 \qquad
 m\le K\ln z+\frac\lambda d\left(\ln C+\frac u3+B_1\right),
\]

because `lambda u/d=K`. With (1), `tau(z)<=K ln z+B_2` for every
`z` outside `F`, where `B_2=(lambda/d)(ln C+u/3+B_1)+1+tau_F`.
Put `B=max(B_2,tau_F)`. Since `ln z>=0`, this also covers the
members of `F`.

## (b) A stopping-time bound makes every ancestor grow

Let `n` be in the basin, `n` not one, and let `z` lie in
`Pred_m(n)`. If `U^j(z)=1` for some `j<=m`, then `U^m(z)=1`, because
one is fixed; this contradicts `U^m(z)=n`. So the orbit of `z` reaches
one after it reaches `n`, `z` lies in the basin, and
`tau(z)=m+tau(n)>=m`. The hypothesis gives `m<=K ln z+B`, so

\[
 \omega_n(m)\ge e^{-B/K}e^{m/K}\qquad(m\ge0),
\]

which also holds when `Pred_m(n)` is empty. Part (c) of L933, with
`c=e^(-B/K)` and `eta=1/K`, gives for every `u>1`

\[
 T_u^m1(n)\le\left(1+\frac1{2(u-1)}\right)n^u e^{(u-1)B/K}
   e^{-(u-1)m/K}.
\]

## (c) The equivalence

Assume (i). Then `u/d<600000`. Choose `K` strictly between `u/d` and
`600000`; part (a) with `h=u` gives (ii).

Assume (ii); replacing `B` by `max(B,0)` keeps it true. Choose
`u>600000/(600000-K)`. Then `u>1`, and `d=(u-1)/K` satisfies

\[
 d-\frac u{600000}=u\left(\frac1K-\frac1{600000}\right)-\frac1K>0.
\]

Part (b) gives the bound of (i), with
`C=(1+1/(2(u-1)))e^((u-1)B/K)`, at every root other than one in the
basin. Every root of the basin outside `F` is such a root, since one
lies in `F`.

## (d) The fixed-geometric normalization

As in the proof of L933(e), `3p_*(1-p_*)^(a-1)` equals
`Lambda_*(3/2^a)^(sigma_*)` for every exponent `a`, with
`Lambda_*=3p_*(2/3)^(sigma_*)`, so `f_m=Lambda_*^m T_(sigma_*)^m 1`.
Put `beta_*=log_3 Lambda_*`; display (4) of that proof gives

\[
 \beta_*-\alpha_*=\frac{\sigma_*}{600000\ln3}.
\]

If `f_m(n)<=C n^h 3^(epsilon m)` with `epsilon<alpha_*`, then

\[
 T_{\sigma_*}^m1(n)\le Cn^h3^{(\epsilon-\beta_*)m}=Cn^he^{-dm},
 \qquad d=(\beta_*-\epsilon)\ln3>(\beta_*-\alpha_*)\ln3
   =\frac{\sigma_*}{600000}.
\]

Part (a) with `u=sigma_*` and `h<=sigma_*` gives a stopping-time
bound for every `K>sigma_*/d`. Since `sigma_*/d<600000`, some such
`K` is below `600000`, which is (ii).

## Remarks

The decomposition (1) evaluates the hypothesis only at the last value
of each orbit outside `F`, so the roots outside the basin, including
any root on a nontrivial cycle or a divergent orbit, play no part in
(a). This is why the hypothesis of (a) is weaker than the
all-roots premise of L934(d), whose conclusion includes L526 as
well. The inequality (2) uses the hypothesis at one root `n` for one
source `z`. A root constant `C(n)` in place of `C n^h` would leave
the term `ln C(n)-u ln n` in (2), and without a polynomial bound on
`C(n)` nothing controls it by `ln z`: the last value `n` outside `F`
can be much larger than `z`. Part (b) shows that, on the basin,
(ii) gives a polynomially controlled rate for the parameters
constructed there. It does not control least root constants at
arbitrarily prescribed parameters.

Nothing in (a) depends on the size of the verified set beyond the
finiteness of `tau_F`. With a larger set of odd integers known to
reach one, the same argument applies at its last exit, and the
cycle consumer's threshold `1/600000` is replaced by a smaller one.
Enlarging the verified set therefore only admits a larger constant
`K` in the stopping-time bound; it does not remove that bound from
the polynomially controlled rate.

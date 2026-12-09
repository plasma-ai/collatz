---
name: theory/spine_potential/paid_excursion/L9031_ordinary_density_moment_countermodel/_proof
desc: "Author proof of L9031 with its precise domain and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/paid_excursion/L9031_ordinary_density_moment_countermodel/_proof

***

The profile is computed using only L(n) native steps, even if the
untruncated sigma(n) is infinite. Both L(n) and ceil(n^(1/10))
are at most n, proving1<=s(n)<=n. Its native failure at8 follows
from the even first input, which makes sigma(8)=1, while the cube
modification gives s(8)=2.

## Every fixed density is preserved

For fixed integer t>=0 and n>=2^(t+1), the indicators g(n)>t and sigma(n)>t
coincide. The modification at cubes changes a zero-density set.
Thus {s(n)>t} has the same natural density as {sigma(n)>t}.
The latter is exactly the number of live parity words of length t
divided by2^t, by the parity-residue bijection. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Inside every fixed
arithmetic progression, the finite initial exception and the cubes
still have zero relative density, so the conditional densities also
agree. The conclusion concerns fixed t, not a growing horizon.

## The same finite-precision upper bound

The native finite count is

    X^(-1)#{n<X:sigma(n)>t}<=(1+2^t/X)a^t.

For t>=1, the terminal condition3^h>2^t bounds the number of live
words by

    sum_(3^h>2^t) binom(t,h)
      <=((sqrt3+1)/sqrt2)^t<(2a)^t.

Each word has one source residue modulo2^t, with at most X/2^t+1
positive representatives below X. The strict rational comparison is
certified by108289^2>3*62500^2. No independent random parities are
assumed at actual integer sources.

Write T=floor(log2 X) and epsilon=log(500/483)/log2. For
1<=t<=T-1, g<=sigma and there are at most X^(1/3) cubes below X,
so

    X^(-1)#{n<X:s(n)>t}
      <=(1+2^t/X)a^t+X^(-2/3)
      <=(3/2)a^t+X^(-2/3)<=2a^t.

For the last inequality, a^3>1/4 gives epsilon<2/3. At X=4,
X^(epsilon-2/3)<=1/2 follows from a^6>1/2, and this power
decreases thereafter. Also a^t>=X^(-epsilon) in the indicated
range. At t=T, every g(n)<=T, so only cubes can contribute;
their fraction is at most X^(-2/3)<=a^T. The case t=0 is
immediate, and X=2,3 have no changed cube. This proves the bound
for every X, not only for the finite test interval.

## The diverging capped eighth mean

For X=2^(66r) and Y=X^(1/11)=2^(6r), precisely2^(22r-1)
cubes n=k^3 have

    2^(22r-1)<=k<2^(22r),       X/8<=n<X.

Each such n is at least2^(66r-3)>=Y^10 for r>=1. Thus s(n)>=Y
and

    X^(-1)sum_(n<X)min(s(n),X^(1/11))^8
      >=2^(22r-1)2^(48r)/2^(66r)=2^(4r-1).

This proves the stated divergence. For the pressure-test parameters
kappa=2log(8/5)/(3log3), delta=kappa/3, the exact inequality
(8/5)^22>3^9 gives delta>1/11. Therefore the mean also diverges
at cutoff d X^delta for every fixed d>0. The upper-half cubes
eventually supply more than X^kappa/(2C) distinct originals with
s(n)>dX^delta for every fixed C,d, since kappa<1/3 and
delta<1/10, certified by(8/5)^2<3 and(8/5)^20<3^9.

## Exact scope

The model preserves the numerical conclusions just proved, all fixed
stopping densities, and even a linear pointwise upper bound. These
properties alone cannot establish the required capped eighth moment.
It violates native parity and supplies no actual paths from the
exceptional originals to one common endpoint. The genuine native
moment remains open, as does the mixed supplier. This obstruction
does not rule out methods using that omitted incidence information.

The finite check covers every integer X from2 through8192 and all
times through its binary precision, the native failure at8, and four
exact power scales of the last display. The proof, not an enumeration
of astronomical intervals, supplies arbitrary r.

---
name: theory/g2_divergence/L786_local_row_storage_rigidity/_proof
desc: |
  On inputs with a long low zero block the two-row energy is a
  one-row bit-window energy; exact odd-run segments, residues of
  repunits modulo powers of 3 and maximal cyclic means make its slope
  weight a coboundary and its linear growth rate nonpositive, which
  bounds every admissible local energy.
tags: []
sources: []
created: 2026-10-21T00:45:00Z
updated: 2026-10-21T00:46:17Z
---

# theory/g2_divergence/L786_local_row_storage_rigidity/_proof

[[theory/g2_divergence/L786_local_row_storage_rigidity/_index|L786]]
is an author-recorded statement about all high finite positive integer
segments. The proof never assumes that such a segment extends to a
divergent orbit. It applies the hypotheses only to explicit finite
segments of two shapes: a run of halvings, and a run of halvings
followed by a run of odd steps.

## The exact class

Write `h(x)=floor(log_2 x)+1`, `y=T(x)`, and let `b_i(z)` be the
binary bits of a positive integer `z`, zero at negative indices and
above its support. For odd `z`, define the carries of `z+2z+1` by

\[
 c_0(z)=1,\qquad
 c_{i+1}(z)=\left\lfloor
       \frac{b_i(z)+b_{i-1}(z)+c_i(z)}2\right\rfloor
 \quad(i\geq0).
\]

For even `z` all its carries are defined to be zero. Carries at negative
indices are zero. Fix a nonnegative integer radius `r`. At column `i`
let `P_i(x)` record the parities of `x,y` and, for every
`i-r<=j<=i+r`, the four bits
`b_j(x),b_j(y),c_j(x),c_j(y)` and the three indicators
`j=0`, `j=h(x)`, `j=h(y)`. These are the only observations. In
particular, a marker obtained by an orbit search or by a global scan
of the input is not allowed. Let `a,b` be arbitrary real functions
on this finite pattern alphabet, and put

\[
 E(x)=\sum_{i=0}^{h(x)+r+3}
             \bigl(a(P_i(x))+i\,b(P_i(x))\bigr).                 \tag{1}
\]

The upper cutoff contains both finite rows and all observed carries.
Internal zero columns may carry nonzero coefficients. Coefficients
need not be nonnegative; only the whole energy is bounded below.
A fixed additive constant can be included by the bottom marker.

We prove the claim with the notation

\[
 E(T^M x)-E(x)\leq B+C\sum_{\substack{0\leq j<M\\T^j x\ \mathrm{odd}}}
       \frac1{T^j x},                                      \tag{2}
\]

for `M>=1` and positive `x` with `T^j x>=X` for `0<=j<=M`, and
`E(x)>=-D` for `x>=X`.

## Reduction to one row

Put `l=k=2r+2`: `l` is a window length and `k` a number of
halvings. For a bit sequence `f` and `n>=0` let
`omega_n(f)` be the window `(f_n,...,f_(n+l-1))` of length `l`; for an
integer `z` it is the window of its bits.

Let `z` be positive with `2^(2r+1) | z`, and let `x=2z`. Both `x` and
`y=T(x)=z` are even, so all carries in both rows vanish,
`b_j(x)=b_(j-1)(z)`, `b_j(y)=b_j(z)`, and `h(x)=h(z)+1>=2r+3`. The
pattern `P_i(x)` is therefore determined by the bits `b_(j-1)(z)` and
`b_j(z)` for `|j-i|<=r` and by the markers `j=0`, `j=h(z)+1`,
`j=h(z)`. Split the columns of (1) into three ranges.

* Bottom, `0<=i<=r`. Every observed bit has index at most `2r` and is
  zero, and no top marker is met. The pattern depends on `i` alone,
  so these columns contribute a constant `E_bot`.
* Interior, `i=r+1+n` with `0<=n<=h(z)-l`. The observed bits of `z`
  form exactly the window `omega_n(z)`, and no marker is met. The
  column contributes `alpha(omega_n(z))+n*beta(omega_n(z))` for fixed
  functions `alpha,beta` on windows (`beta` is `b` read on the
  interior pattern, and `alpha` absorbs `(r+1)*beta`).
* Top, `i=h(z)-r+d` with `0<=d<=2r+4`. Every observed bit has index at
  least `h(z)-l` and is read from the top window
  `tau(z)=omega_(h(z)-l)(z)`, since the bits from `h(z)` upward are
  zero. The markers depend on `d` alone, and the column index is
  `h(z)+(d-r)`. These columns contribute `theta(tau(z))+h(z)*eta(tau(z))`
  for fixed functions `theta,eta`.

Hence, writing

\[
 F(z)=\sum_{n=0}^{h(z)-l}\bigl(\alpha(\omega_n(z))+n\,\beta(\omega_n(z))\bigr)
      +\theta(\tau(z))+h(z)\,\eta(\tau(z))                    \tag{3}
\]

for every `z` with `h(z)>=l`, we have for every positive integer `y`

\[
 E(2^k y)=E_{\mathrm{bot}}+F(2^{k-1}y).                      \tag{4}
\]

## Two segments

**Halving.** For `x>=X` the segment from `2^k x` to `x` consists of
`k` halvings, stays at least `x`, and has no odd terms. By (2) and (4),

\[
 E(x)\leq E_{\mathrm{bot}}+F(2^{k-1}x)+B.                     \tag{5}
\]

The lower bound and (4) give `F(2^(k-1)y)>=-D-E_bot` for `y>=X`.

**Odd run.** Let `t>=0`, `W>=1` and `Y>=1` satisfy
`9^t W=2^k Y+1`, and put `x'=4^t W-1`. Assume `x'>=X+k+2t`. Starting
from `2^k x'`, `k` halvings reach `x'`. For `0<=j<=2t` one checks by
induction that `T^j x'=3^j 2^(2t-j) W-1`, since `T(2A-1)=3A-1`. The
endpoint is `9^t W-1=2^k Y`. The segment has `M=k+2t` steps, every
iterate is at least `x'`, and so its odd reciprocal sum is at most
`M/x'<=1`. By (2) and (4),

\[
 F(2^{k-1}Y)\leq F(2^{k-1}x')+B+C.                            \tag{6}
\]

Moreover `2^t(x'+1)=8^t W<=9^t W<=2^(k+h(Y))`, hence

\[
 h(x')+t\leq h(Y)+k+1.                                        \tag{7}
\]

## Cyclic means

For a function `phi` on windows and a bit sequence `u` of period `P`,
let `S_phi(u)=sum_(0<=n<P) phi(omega_n(u))` be its cyclic sum, and let
`|phi|=sum_v |phi(v)|`.

The maximal cyclic mean `m(phi)` of `S_phi(u)/P` over all periodic `u`
exists and is attained. If `P>2^l`, two positions `i<j<P` have equal
windows. Cutting the cycle there writes `S_phi(u)` as the sum of the
cyclic sums of two periodic sequences of periods `j-i` and `P-(j-i)`,
so the mean of `u` is at most the larger of their means. By induction
the supremum is a maximum over the finitely many words of period at
most `2^l`.

Closing a finite stretch of length `L>=l` periodically gives, for any
bit sequence `f`,

\[
 \sum_{n=0}^{L-l}\phi(\omega_{a+n}(f))\leq m(\phi)\,L+(l-1)|\phi|. \tag{8}
\]

For a sequence `u` of period `P` and any start `a`, a sum of `L`
consecutive windows equals `L*S_phi(u)/P` up to `2P|phi|`.

**Families.** For `c>=1`, a `P`-bit word `U`, `J<2^s` and `n>=0`, let

\[
 \mathrm{fam}(c,s,J,U,n)=2^s\bigl(2^{nP}c+U\,R_n\bigr)+J,
 \qquad R_n=\sum_{i<n}2^{iP}.
\]

Its bits are `J` in the lowest `s` places, then `n` copies of `U`, then
`c`, and its length is `s+nP+h(c)`. Windows lying inside the copies of
`U` are windows of the periodic sequence repeating `U`. Hence, for
every start `a`, the sum of `phi` over the windows of this number from
`a` to its top window differs from its number of terms times the mean
of `U` by at most `2P|phi|+2|phi|(s+h(c)+l)`, uniformly in `n` and `a`.
Multiplying by `2^(k-1)` only adds `k-1` low zeros to `s`.

## Hitting residues modulo powers of three

Write `R_n(Q)=sum_(i<n) Q^i`. If `Q>1` and `Q=1 mod 3`, then
`v_3(R_d(Q))=v_3(d)` for `d>=1`, by lifting the exponent:
`(Q-1)R_d(Q)=Q^d-1` and `v_3(Q^d-1)=v_3(Q-1)+v_3(d)`. For
`0<=i<j<3^M`, `R_j(Q)-R_i(Q)=Q^i R_(j-i)(Q)` is not divisible by `3^M`.
So `R_0(Q),...,R_(3^M-1)(Q)` are all residues modulo `3^M`, and since
`3^M | R_(3^M m)(Q)`, every residue is taken by `R_n(Q)` with `n`
arbitrarily large.

**Lemma.** For `c>=1`, a `P`-bit word `U` with `P>=1`, and `k`, there
are `s` and `J<2^s` such that for all `M` and `n_0` some `n>=n_0`
satisfies `3^M | 2^k fam(c,s,J,U,n)+1`.

*Proof.* Put `q=2^P` and `Q=q^2=1 mod 3`. The geometric identity gives
`q^(2n) c+U R_(2n)(q)=c+R_(2n)(q) Delta` with `Delta=c(q-1)+U`, and
`R_(2n)(q)=(1+q)R_n(Q)`. Let `w=(1+q)Delta=3^f w_1` with `3` not
dividing `w_1`. Take `s=2f`, so `3^f<=2^s`, and take `J<3^f` with
`J=-2^(-k)-2^s c mod 3^f`. Then `2^k(2^s c+J)+1=3^f V` for an integer
`V`, and

\[
 2^k\,\mathrm{fam}(c,s,J,U,2n)+1=3^f\bigl(V+2^{k+s}w_1R_n(Q)\bigr).
\]

Since `2^(k+s) w_1` is a unit modulo `3^M`, a large `n` with
`R_n(Q)=-V(2^(k+s)w_1)^(-1) mod 3^M` makes the right side divisible by
`3^M`. Use the family index `2n`.

**Expansion.** Combine the lemma with the odd run. Given `t`, take
`M=2t` and `n` large, put `Y=fam(c,s,J,U,n)` and `9^t W=2^k Y+1`, and
`x'=4^t W-1`. Since `Y>n`, `W` is large, so `x'>=X+k+2t`. Then (6)
holds, and (7) makes `x'` at least `t-k-1` bits shorter than `Y`.

## The slope weight is a coboundary

**Nonnegative cycles.** Suppose `S_beta(u)<0` for some `u` of period
`P`, with mean `m<0`, and let `U` be the word of one period. Take
`z=2^(k-1)fam(1,0,0,U,n)` with `n>=X`, and `N=h(z)-l`. By summation by
parts,

\[
 \sum_{n=0}^{N}n\,\beta(\omega_n(z))
  =\sum_{t=0}^{N-1}\sum_{n=t+1}^{N}\beta(\omega_n(z)),        \tag{9}
\]

and each inner sum is `m(N-t)+O(1)` by the family estimate. So
`F(z)=m N^2/2+O(N)`, since the `alpha`, `theta` and `h*eta` terms are
`O(N)`. This tends to minus infinity as `n` grows, contradicting the
lower bound on `F`.

**Nonpositive maximum.** Let `mu=m(beta)`, attained by a word `U_1`
of period `P_1`, and suppose `mu>0`. For any `z` with `h(z)>=l`,
(8) applied to the inner sums in (9) gives

\[
 F(z)\leq\mu\,\frac{N(N+1)}2+A N+A_0,\qquad N=h(z)-l,
\]

with constants `A,A_0` depending only on the weights. Apply the
expansion with `c=1`, `U=U_1` and `t=delta+k+1`. For
`z_Y=2^(k-1)Y` the family estimate gives
`F(z_Y)>=mu N(N+1)/2-A' N-A'_0` with `N=h(z_Y)-l`. The constants
`A',A'_0` depend on neither `n` nor `delta`, since `s` and `J` depend
only on `U_1` and `k`. The upper bound at
`z'=2^(k-1)x'` has `N'=h(z')-l<=N-delta` by (7). Then (6) gives

\[
 \mu\frac{N(N+1)}2\leq\mu\frac{(N-\delta)(N-\delta+1)}2
   +(A+A')N+A_0+A'_0+B+C,
\]

so `(mu*delta-A-A')N` is bounded. Choosing `delta` with
`mu*delta>A+A'+1` and letting `n` grow makes `N` unbounded, a
contradiction. Hence `0<=S_beta(u)<=mu P<=0`: every cyclic sum of
`beta` vanishes.

**Potentials.** For windows `v,w` let `J(v,w)` be the sum of `beta`
over the first `l` windows of the concatenation `vw`, and put
`kappa(v)=J(v,0)` with `0` the zero window. For a bit sequence `f`
and `s<=e`, close the stretch from `s` to `e+l` periodically with
period `e-s+l`. Its cyclic sum is zero, so

\[
 \sum_{n=s}^{e-1}\beta(\omega_n(f))=-J(\omega_e(f),\omega_s(f)).
\]

Applied to the sequences `w0` and `w0v`, this gives
`J(w,0)=-J(0,w)` and `J(v,w)=J(0,w)+J(v,0)`, so
`J(v,w)=kappa(v)-kappa(w)`. Every stretch sum of `beta` therefore
depends only on its end windows.

Insert this into (9) with `N=h(z)-l`. The window
`omega_(N+1)(z)` is the shift `sigma(tau(z))` of the top window,
whose top bit is zero, and the inner sums are
`kappa(omega_(t+1)(z))-kappa(sigma(tau(z)))`. Hence

\[
 F(z)=\sum_{n=0}^{N}\alpha'(\omega_n(z))-\kappa(\omega_0(z))
      +h(z)\,\gamma(\tau(z))+\theta'(\tau(z)),                \tag{10}
\]

with `alpha'=alpha+kappa`, `gamma(v)=eta(v)-kappa(sigma(v))` and
`theta'(v)=theta(v)+l*kappa(sigma(v))`.

## The linear round

Let `nu=m(alpha')`, attained by a word `U_2` of period `P_2`, and let
`gamma*` be the maximum of `gamma(v)` over windows `v` whose top bit
is one, attained at `v*`. The top window of every `z` with
`h(z)>=l` has top bit one. By (8) and (10),

\[
 F(z)\leq(\nu+\gamma^*)\,h(z)+C_2                             \tag{11}
\]

for all such `z`, with `C_2` depending only on the weights.

Suppose `nu+gamma*>0`. Let `c` be the integer whose `l` bits are
`v*`, so `h(c)=l`. Apply the expansion with this `c`, `U=U_2` and
`t=delta+k+1`. For `z_Y=2^(k-1)Y` the top window is `v*`, and the
family estimate bounds the `alpha'` sum in (10) below by
`nu(h(z_Y)-l+1)` minus a constant independent of `n`. Hence
`F(z_Y)>=(nu+gamma*)h(z_Y)-C_3`. By (7),
`h(2^(k-1)x')+delta<=h(z_Y)`, and (11) bounds `F(2^(k-1)x')`. Then
(6) gives `(nu+gamma*)delta<=C_2+C_3+B+C`. The constant `C_3`
depends on neither `n` nor `delta`, since `s` and `J` depend only on
`c`, `U_2` and `k`. A large `delta` gives a contradiction, so
`nu+gamma*<=0`, and (11) gives

\[
 F(2^{k-1}y)\leq C_2\qquad(y\geq1).                             \tag{12}
\]

## Boundedness

For `x>=X`, (5) and (12) give `E(x)<=E_bot+C_2+B`, and the hypothesis
gives `E(x)>=-D`. The finitely many `1<=x<X` have bounded energy.
Hence `E` is uniformly bounded on all positive integers.

Only the values of `E` at inputs `2^k y`, where every carry
vanishes, enter the estimates, so the carry observations play no role.
A global top label or
pending-certificate register is not a function of the bit windows in
(3) and cannot be inserted into (10) under this proof.

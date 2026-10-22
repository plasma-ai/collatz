---
name: theory/g0_cycles/L894_length_twisted_renewal_contraction/_proof
desc: |
  Resolvent dissipation and an affine commutator give a quantitative
  two-step estimate. A low-frequency monomial packet proves the
  matching logarithmic order of the worst-input norm defect.
tags: []
sources: []
created: 2026-10-21T02:37:57Z
updated: 2026-10-21T02:37:57Z
---

# theory/g0_cycles/L894_length_twisted_renewal_contraction/_proof

***

This is Plasma AI's author-recorded proof of
[[theory/g0_cycles/L894_length_twisted_renewal_contraction/_index|L894]].
All operators act on functions, not on probability columns. All norms
below are counting `L2` norms. Both `B` and `C` are unitary permutations
because `D` is coprime to six. They preserve the mean-zero subspace.

Write `q=1-p`, `R=p z B(I-q z B)^(-1)` and `P=C R`. The inverse
exists by its norm-convergent geometric series. On an eigenvector of
`B`, put `omega=z lambda`, so `|omega|=1`. The multiplier of `R` is
`r=p omega/(1-q omega)`, and

\[
 1-|r|^2=\frac{q|1-\omega|^2}{p^2+q|1-\omega|^2}.
\]

Since `4/7<=p<=2/3`, the spectral theorem for the permutation `B`
therefore gives, for every function `g`,

\[
 \tfrac18\|(I-zB)g\|_2^2
 \le\|g\|_2^2-\|Rg\|_2^2
 \le2\|(I-zB)g\|_2^2,\qquad
 \|(R-I)g\|_2\le p^{-1}\|(I-zB)g\|_2.               \tag{1}
\]

Indeed `q/(1+q)^2>=1/8` and `q/p^2<=21/16<2` in this range.
The last inequality follows from
`R-I=(zB-I)(I-q zB)^(-1)`. In particular `P` is a contraction.

## A translation detected by two steps

Take `f` of norm one and put `Delta=1-||P^2 f||2^2`. Splitting the
two losses in (1), define

\[
 a=\|(I-zB)f\|_2,\qquad b=\|(I-zB)CRf\|_2.
\]

Then `a,b<=sqrt(8 Delta)`. Also

\[
 \|(I-zB)Cf\|_2\le b+(2/p)a.
\]

For `T_h f(x)=f(x+h)` and `h=2^(-1) mod D`, direct substitution
gives

\[
                 B^{-1}C^{-1}BC=T_h.                 \tag{2}
\]

The two approximate `B` eigenrelations have the same phase, so their
phase cancels in (2). Thus

\[
 \delta:=\|(T_h-I)f\|_2
 \le a+\|(I-zB)Cf\|_2
 \le b+(1+2/p)a
 \le\tfrac{11}{2}\sqrt{8\Delta}.
                                                               \tag{3}
\]

In particular `a^2<=8 Delta` and `delta^2<=242 Delta`. This step
retains the affine `+1` in `C`; deleting it would destroy (2).

## A finite dyadic Poincare bound

Let `L=ceil(log_2 D)` and suppose `f` has mean zero. In the unitary
Fourier basis `D^(-1/2) exp(2 pi i k x/D)`, write its coefficients
as `v_k`. Then `v_0=0` and

\[
 a^2=\sum_k|v_k-zv_{2k}|^2,\qquad
 \delta^2=\sum_k|e_D(kh)-1|^2|v_k|^2.
\]

Call a nonzero frequency good when its symmetric representative of
`kh` has absolute value at least `D/4`. At a good frequency the
second multiplier has squared modulus at least two. Every nonzero
frequency reaches a good one after fewer than `L` doublings: starting
with the nonzero symmetric integer `x=kh`, double its absolute value
until it first reaches `D/4`. Before that time it has not wrapped,
and at that time it is at most `D/2`.

Choose for each frequency its first such time `j<L`. Telescoping
`v_k` along these doublings, with the powers of `z` retained, gives

\[
 |v_k|^2\le2|v_{2^jk}|^2+
           2L\sum_{i<j}|v_{2^ik}-zv_{2^{i+1}k}|^2.
\]

Each terminal good frequency has at most `L` preimages in this sum.
Each edge is used at most `L` times as well, since doubling is a
permutation. Summing proves

\[
                   \|f\|_2^2\le L\delta^2+2L^2a^2.    \tag{4}
\]

Equations (3)-(4) yield
`1<=(242L+16L^2)Delta<=258L^2 Delta`. The weaker constant
`Delta>=1/(512L^2)` proves the stated uniform upper norm bound.
All powers and products of `P` preserve mean zero, since each summand
in its geometric series does.

## A packet preventing a constant two-step gain

Assume `D>=6^4` and put `T=floor((log_6 D)/2)>=2`.
For `1<=i<=T`, let `w_i=min(i,T+1-i)`, and set
`w_0=w_(T+1)=0`, `W=sum_(i=1)^T w_i^2`. Elementary sums give

\[
 W\ge T^3/12,\qquad
 E:=\sum_{i=0}^T(w_{i+1}-w_i)^2\le T+1,
                 \qquad E/W\le18/T^2.               \tag{5}
\]

For example, at `T=2n`, `W=n(n+1)(2n+1)/3` and `E=2n`;
at `T=2n-1`, `W=(2n^3+n)/3` and `E=2n`. These formulas also
prove (5) at the two boundary parities.

Define the mean-zero unit vector

\[
 f_T(x)=\frac1W\sum_{i,j=1}^T
       w_iw_j D^{-1/2}e_D(2^i3^j x).                 \tag{6}
\]

All displayed frequencies are distinct integers between one and
`6^T<D`; unique factorization and Fourier orthogonality give its norm
and mean. There is no modular collision. Multiplication by `B` shifts
`i` down by one, so

\[
                         \|(B-I)f_T\|_2<5/T.          \tag{7}
\]

The operator `C` shifts `j` up by one and multiplies that term by
`e_D(2^i3^j)`. The shifted frequencies are still distinct and less
than `D`, since `3*6^T<6^(2T)<=D`. If these phases were one,
the shift error would again be `sqrt(E/W)<5/T`. Their actual
additional error is at most

\[
 2\pi 6^T/D<8/6^T\le1/T,
                 \qquad\|(C-I)f_T\|_2<6/T.          \tag{8}
\]

Now take `z=1`. By (1), (7)-(8),

\[
 \|(P-I)f_T\|_2<15/T,\qquad
 \|(I-B)Pf_T\|_2<35/T.
\]

Applying the upper estimate in (1) to `f_T` and to `Pf_T` proves

\[
 1-\|P^2f_T\|_2^2
 \le2\|(I-B)f_T\|_2^2+2\|(I-B)Pf_T\|_2^2
 <2500/T^2.                                          \tag{9}
\]

This proves the lower bound in the statement. It holds at every fixed
`p` in the allowed range as `D` grows, including actual positive deep
conductors. It prevents replacing the two-step constant by a number
bounded away from one uniformly in `D`.

The packet is a worst-input norm witness. It is not the closing test
vector and does not create an actual closing word. The proof says
nothing against cancellations in a specific length coefficient or
against a direct estimate for a longer power that does not merely
iterate a uniform two-step norm bound.

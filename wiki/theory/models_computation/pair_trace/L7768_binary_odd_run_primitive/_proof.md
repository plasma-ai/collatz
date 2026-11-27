---
name: theory/models_computation/pair_trace/L7768_binary_odd_run_primitive/_proof
desc: "Centered binary evaluations under multiplication by three have a bounded exact primitive through radius one half; actual even resets remain unpaid."
tags: []
sources: []
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:02:00Z
---

# theory/models_computation/pair_trace/L7768_binary_odd_run_primitive/_proof

***

The residues of an odd integer under multiplication by three alternate
within either $\{1,3\}$ or $\{5,7\}$ modulo eight. Thus bit zero is
one, bit two is the invariant $\epsilon$, and bit one is balanced.

## Finite primitives

For $t\ge1$, induction by squaring gives
$v_2(3^{2^t}-1)=t+2$: the base is $3^2-1=8$, and each next
factor $3^{2^t}+1$ has valuation one. Therefore, for $d\ge3$,
the powers of three modulo $Q=2^{d+1}$ have order
$L_d=2^{d-1}=Q/4$. They form exactly the odd residues congruent to
one or three modulo eight. Its two cosets partition the odd residues.
Adding $2^d$ preserves either coset and exchanges the values of bit
$d$, so the bit is balanced on each orbit.

For $d=1$ put $L_1=2$. For $d=1$ or $d\ge3$ define

$$
f_d(n)=b_d(n)-\tfrac12,\qquad
A_d(n)=L_d^{-1}\sum_{j=0}^{L_d-1}j f_d(3^j n).
$$

Shifting this finite sum and using its zero mean proves
$A_d(3n)-A_d(n)=f_d(n)$. The primitive has zero mean on its
cycle. Among balanced values $\pm1/2$, the largest weighted sum
puts all positive values last, giving $|A_d(n)|\le L_d/8$.
For $0<r<1/2$ the series

$$
V_r(n)=rA_1(n)+\sum_{d\ge3}r^d A_d(n)
$$

therefore converges uniformly, with
$\|V_r\|_\infty\le r/4+r^3/[2(1-2r)]$.
Its tail after bit $D\ge3$ is at most
$(2r)^{D+1}/[16(1-2r)]$. Termwise subtraction yields the
coboundary and mean. At $r=1/3$ the run discrepancy is at most $5/18$.

## Spectral improvement

For $d\ge3$ consider $f(a)=b_d(a)-1/2$ on all $Q$ residues.
Its normalized additive Fourier coefficients vanish at even frequencies
and zero. At odd $\ell$ their magnitudes equal

$$
\frac1{Q|\sin(\pi\ell/Q)|}
\le\frac1{2\min(\ell,Q-\ell)}.
$$

Sum the two half-period geometric series for the equality; concavity
of sine on $[0,\pi/2]$ gives the bound. The total absolute sum is at
most $1+\log(Q/2)$.

Let $\chi$ be any multiplicative character of the odd units modulo
$Q$, and $\ell$ odd. Expanding the square of
$G_\chi(\ell)=\sum_{a\ {\rm odd}}\chi(a)e(\ell a/Q)$ and
substituting $a=cb$ gives

$$
|G_\chi(\ell)|^2
=\sum_{c\ {\rm odd}}\chi(c)\sum_{b\ {\rm odd}}e(\ell b(c-1)/Q)
=\frac Q2\bigl(1-\chi(1+Q/2)\bigr)\in\{0,Q\}.
$$

The inner sum is zero unless $c=1$ or $1+Q/2$, where its values
are $Q/2$ and $-Q/2$. The latter character value is $\pm1$,
since its argument is an involution. This includes imprimitive characters.

Every character on $\langle3\rangle$ extends in two ways to the
unit group: choose either square root of its value at
$5^2\in\langle3\rangle$ as the value at the other coset's representative
5. A twisted additive sum on either coset is half the sum or difference
of the two extended Gauss sums, so its modulus is at most $\sqrt Q$.
Expanding $f$ additively bounds every unnormalized cyclic Fourier
coefficient of $f_d(3^j n)$ by $\sqrt Q(1+\log(Q/2))$.

The zero cyclic frequency vanishes. Inverting the finite difference
operator divides the others by $e(b/L_d)-1$. Pairing $b$ and
$L_d-b$ and applying the sine bound gives

$$
\frac1{L_d}\sum_{b=1}^{L_d-1}\frac1{|e(b/L_d)-1|}
\le\frac12\bigl(1+\log(L_d/2)\bigr).
$$

The zero-mean inverse is the $A_d$ already constructed, whence

$$
|A_d(n)|\le\min\left\{2^{d-4},\,
2^{(d-1)/2}(1+d\log2)(1+(d-2)\log2)\right\}.
$$

The series for $V_r$ now converges uniformly for $r<1/\sqrt2$,
justifying the identity in the full range. At $r=1/2$ use the first
bound through $d=32$ and the second above it. Since $\log2<1$ and
$1/\sqrt2<3/4$,

$$
\|V_{1/2}\|_\infty
\le\frac18+\frac{30}{16}+\sum_{d>32}(d^2-1)(3/4)^d
=\frac{44159180307907171793}{18446744073709551616}<\frac52.
$$

The tail sum follows by differentiating the geometric series twice.
Its rational comparison is replayed by the evidence.

## Ordered and weighted sums

The bit-two invariant is constant along $3^j n$. Summing the
coboundary leaves $V_r(3^K n)-V_r(n)$, of modulus at most
$2\|V_r\|_\infty$. Multiplying each difference by $w_j$ before
summation gives the weighted identity. Its absolute bound is

$$
\|V_r\|_\infty\left(|w_0|+|w_{K-1}|
+\sum_{j=1}^{K-1}|w_j-w_{j-1}|\right).
$$

There is no bound here on arbitrary weights' variation or on the reset
terms when a Collatz orbit changes its multiplication run.

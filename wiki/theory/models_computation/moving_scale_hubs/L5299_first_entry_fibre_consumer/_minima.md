---
name: theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_minima
title: "Atom minima and one-sided upper laws"
desc: "The boxed floor restricts a relative-power bootstrap; a scalar countermodel separates an upper atom law from a claimed safe-prefix equivalence."
created: 2026-10-27T22:21:40Z
updated: 2026-10-27T22:21:40Z
---

# Atom minima and one-sided upper laws

These are author-recorded consequences and limitations of the
[[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|first-entry consumer]].
They supply no upper estimate and no classification of a gap as a strictly
weaker keystone.

## A floor relative to the atom minimum

Let \(m\) be the least member of one first-exit atom at height \(A\),
and suppose \(m\le A/256\). Remove powers of two from \(m\); if the
result is divisible by three, take its odd step and remove powers of two
again. This gives a fertile odd \(b\le2m\), with intervening height at
most \((3m+1)/2<A\), on the same orbit before its first exit. The
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|boxed floor]]
at \(X=A/2\ge64b\) supplies distinct sources reaching \(b\) below
\(A\), all in that atom. With \(\theta=21/32\) and
\(c_0=2^{-46-\theta}\),

\[
 |\operatorname{Atom}_A(e)|\ge c_0(A/b)^\theta
       \ge c_0 2^{-\theta}(A/m)^\theta.                 \tag{1}
\]

This is a lower count on actual integer sources. No lower barrier on their
predecessor paths is assumed.

Let \(k\) be least with \(3^k-1\ge A\), and put \(z=2^k-1\).
Then

\[
 T^jz=3^j2^{k-j}-1\quad(0\le j\le k).
\]

All the required first \(k\) parities are odd. Since \(A\) is an integer,
minimality gives \(3^{k-1}\le A\), so \(z<2A^{\log_3 2}\).
For sufficiently large \(A\), \(z\le A/256\). Applying (1) to its atom
gives

\[
 \Phi(A)\ge c_0 4^{-\theta}
        A^{\theta(1-\log_3 2)}.                         \tag{2}
\]

For example \(A\ge3^{16}\) suffices for this use of (1), because
\((3/2)^{16}>512\). Thus a cofinal uniform power ceiling with exponent
strictly below \(\theta(1-\log_3 2)\) is impossible. This does not exclude
the endpoint with a suitable constant.

If a fixed-constant relative upper law
\(|\operatorname{Atom}|\le C(A/m)^{\rho_u}\) holds on all relevant
small-minimum atoms at unbounded scales, (1) and (2) force
\(\rho_u\ge\theta\). More precisely,

\[
 (\theta-\rho_u)\log(A/m)\le\log(C2^\theta/c_0).
\]

If the relative law also controls all other atoms, the scalar bootstrap from
a safe-prefix exponent \(\delta\) returns
\(\delta'=1-(\rho_u/\theta)(1-\delta)\le\delta\).
This blocks that fixed-constant scalar bootstrap. It does not preclude a joint
multiscale counting estimate, and a small-minimum-only upper law does not
itself bound every atom.

## Upper laws do not give a converse

Write \(m(A)\) for the least escaping source, and consider the open upper
atom law

\[
 |\operatorname{Atom}_A(e)|\le
 C\frac{A}{\min\operatorname{Atom}_A(e)}(\log A)^p,
 \qquad p\ge0.                                         \tag{3}
\]

It gives only \(\Phi(A)\le CA(\log A)^p/m(A)\).
Consequently \(m(A)/(A^{1-\theta}(\log A)^p)\to\infty\) is sufficient
for \(\Phi(A)=o(A^\theta)\) along the same scales. A constant-size
safe prefix \(m(A)\ge\eta A^{1-\theta}\) is not this sufficient
little-o condition. No lower bound for \(\Phi\) follows from (3).

A scalar countermodel to the purported converse from (1) and (3) is

\[
 A_k=2^{1024k},\qquad m_k=2^{32k},\qquad \Phi_k=2^{651k}.
\]

Here \(\Phi_k=(A_k/m_k)^\theta\), \(\Phi_k\le A_k/m_k\), and
\(\Phi_k/A_k^\theta=2^{-21k}\to0\), whereas
\(m_k/A_k^{11/32}=2^{-320k}\to0\). These values also satisfy the weaker
floor (2). They can be realized by abstract finite partitions with one atom of
that minimum and cardinality. They are not asserted to be Collatz partitions.
They refute the inference from the stated size inequalities, not a new theorem
about actual Collatz orbits. An actual equivalence remains unproved here.

Even a two-sided law \(\Phi\asymp A/m\) would require
\(m/A^{1-\theta}\to\infty\) for the little-o conclusion, not merely a
fixed positive lower bound. Sparse cofinal safe heights give no global
polynomial peak bound without a spacing hypothesis.

## Qualitative and quantitative consequences

Boundedness of every fixed positive integer orbit is equivalent to
\(m(A)\to\infty\). One direction bounds the finitely many orbits starting
below any fixed \(N\); the other excludes a fixed escaping source at
arbitrarily large heights. Monotonicity of \(m\) makes a cofinal subsequence
enough for this qualitative implication. No positive power rate for \(m\)
has been derived from boundedness alone.

The [[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_clocked|long-clock consumer]]
has a logarithmic loss in the corresponding prefix bound. If
\(Q(A)\le CA^{2\rho}\), \(\rho<\theta\), then every sufficiently
small climber \(z\) satisfies

\[
 z\ge (c_*)^{1/\theta}C^{-1/(2\theta)}
        \frac{A^{1-\rho/\theta}}{L(A)^{1/\theta}},
 \quad c_*=2^{-47-2\theta},\quad
 L(A)=\lfloor(9/4)\log_2 A+77\rfloor+1.
\]

Indeed the fast boxed floor and arrival-clock pigeonholing give
\(Q(A)\ge c_*^2(A/z)^{2\theta}/L(A)^2\). This supplies the displayed
weakened endpoint, or any strictly smaller prefix exponent. A short-clock
candidate does not inherit this conclusion before the required clock or speed
gap is closed.

Conditionally, if every fertile fixed root had a genuinely boxed positive
lower-density predecessor floor, one unbounded orbit would give a positive
lower-density set of unbounded sources. This linear floor is not supplied
here. Under it, cofinal \(\Phi=o(A)\) implies boundedness. Conversely,
boundedness and (3) with \(p=0\) give \(\Phi/A\le C/m(A)\to0\);
when \(p>0\), an additional rate is needed. A sublinear lower floor alone
does not show that the actual atoms have density tending to zero.

The [[research/models_computation/moving_scale_hubs/exit_returns|complete scale-return construction]]
retains these quantifiers while attempting a joint quadratic upper bound.

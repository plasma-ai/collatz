---
name: research/spine_potential/integer_flux/one_zero
desc: |
  An exact valuation formula controls the complete zero-or-one-zero pole contribution, without an arbitrary-zero bound.
tags: []
sources: []
created: 2026-10-26T06:20:00Z
updated: 2026-10-26T06:20:00Z
---

# research/spine_potential/integer_flux/one_zero

***

Author-recorded auxiliary argument, without independent verification. Here F0(x)=x/2 and F1(x)=(3x+1)/2.

Let

\[
a=\frac9{25},\qquad b=\frac{63}{100},\qquad
c=\frac{59}{20},\qquad \alpha=\log_3 c\in(0,1),
\]

and, for integers \(n\ge1\), set

\[
S(n)=a\sum_{k\ge0}b^k c^{v_3(n-\rho_k)},\qquad
\rho_k=-1+\frac{3^k}{2^{k+1}}.
\]

Then \(S(n)\) is finite at every positive integer,

\[
\frac{S(n)}{n c^{v_3(n+1)}}\longrightarrow0,
\qquad
\sum_{n\ge1}n^{-3/2}S(n)<\infty.
\]

Both assertions also hold for the contribution from all finite words containing
at most one occurrence of \(F_0\), with arbitrary occurrences of \(F_1\).

## Exact valuation and pointwise bound

Write \(n+1=3^t u\), where \(t\ge0\), \(u\ge1\), and \(3\nmid u\), and put

\[
d=v_3(2^{t+1}u-1).
\]

The dyadic denominator is a 3-adic unit. Consequently

\[
v_3(n-\rho_k)
=v_3\bigl(2^{k+1}(n+1)-3^k\bigr)
=\begin{cases}
k,&k<t,\\
t+d,&k=t,\\
t,&k>t.
\end{cases}
\tag{1}
\]

For unequal \(k,t\), the two terms in the numerator have different
valuations, so their difference has the smaller valuation. For \(k=t\),
factor out \(3^t\). Only one index can have an extra valuation.

Since \(bc=3717/2000>1\) and \(b<1\), summing (1) gives the exact formula

\[
S(n)=a c^t\left[
\frac{b^t-c^{-t}}{bc-1}+b^t c^d+\frac{b^{t+1}}{1-b}
\right].
\tag{2}
\]

At the exceptional index, \(M=2^{t+1}u-1\) is a positive integer. Therefore
\(3^d\le M<2^{t+1}u\), and

\[
b^t c^d
\le b^t M^\alpha
<2^\alpha(n+1)^\alpha
\left[b\left(\frac23\right)^\alpha\right]^t
\le 2^\alpha(n+1)^\alpha.
\tag{3}
\]

The positivity used here concerns the exceptional numerator only; the
numerator for a general \(k\) need not be positive.

Define

\[
K=\frac1{bc-1}+\frac b{1-b}
=\frac{182171}{63529},\qquad
\varepsilon=1-\alpha=\log_3\frac{60}{59}>0.
\]

Equations (2) and (3), using \(b^t\le1\), give the explicit uniform bound

\[
0<\frac{S(n)}{n c^t}
\le\frac{aK}{n}
+\frac{a2^\alpha(n+1)^\alpha}{n}
\le\frac{aK}{n}+a4^\alpha n^{-\varepsilon}.
\tag{4}
\]

Thus this entire infinite family is paid with a fixed positive power of
decay. No LTE estimate or bound on the exceptional valuation by \(t\) is
needed.

The decay exponent is sharp for this family. For
\(n_j=(3^j-1)/2\), \(j\ge1\), one has \(t=0\), \(d=j\), and
\(S(n_j)=a(c^j+b/(1-b))\). Hence

\[
n_j^{\varepsilon}\frac{S(n_j)}{n_j}
\longrightarrow a2^\alpha>0.
\]

In particular, no larger uniform power of decay can replace
\(\varepsilon\) in (4).

## Summability at exponent \(3/2\)

The pointwise estimate (4) alone is too weak to imply physical summability.
The following residue estimate supplies it. For \(s>1\), \(1<c<3^s\),
integer \(D\ge2\) with \(3\nmid D\), and \(\alpha=\log_3 c\),

\[
\sum_{u\ge1}u^{-s}c^{v_3(Du-1)}
\le B_{s,c}D^\alpha,
\qquad
B_{s,c}=\frac{s}{s-1}
\left(1+\frac{c-1}{1-c/3^s}\right).
\tag{5}
\]

Indeed, let \(r_j\) be the least positive solution of
\(Du\equiv1\pmod{3^j}\). Since \(Dr_j-1\) is a positive multiple of
\(3^j\), \(r_j>3^j/D\). The integral bound on the decreasing function
\(x^{-s}\) gives

\[
\sum_{u:\,Du\equiv1\ (3^j)}u^{-s}
\le r_j^{-s}+\frac{r_j^{1-s}}{(s-1)3^j}
\le\frac{s}{s-1}\left(\frac D{3^j}\right)^s.
\]

The same sum is at most \(\sum_{u\ge1}u^{-s}\le s/(s-1)\). Use the smaller
bound in the nonnegative layer decomposition

\[
c^v=1+(c-1)\sum_{j=1}^{v}c^{j-1}.
\]

Splitting the resulting geometric sum at \(J=\lfloor\log_3D\rfloor\)
gives (5): the part through \(J\), including the initial 1, is at most
\(D^\alpha\); the remaining part is at most
\((c-1)D^\alpha/(1-c/3^s)\), before multiplication by \(s/(s-1)\).

Now (2) implies

\[
S(n)\le a(bc)^t(K+c^d).
\]

For \(n+1=3^tu\ge2\), \(n\ge3^tu/2\). Sum over \(t\ge0\) and over
the eligible \(u\); enlarging the latter to all \(u\ge1\) and applying
(5) with \(D=2^{t+1}\) gives

\[
\sum_{n\ge1}n^{-s}S(n)
\le a2^s\left[
\frac{K\,s/(s-1)}{1-bc/3^s}
+\frac{B_{s,c}2^\alpha}{1-bc2^\alpha/3^s}
\right],
\tag{6}
\]

provided the two displayed ratios are below 1. At \(s=3/2\), this follows
using exact inequalities only:

\[
bc2^\alpha<2bc=\frac{3717}{1000}<4<3\sqrt3=3^{3/2},
\]

where the last strict inequality follows from \(16<27\).

## Scope

Since \(F_1(-1)=-1\), initial occurrences of \(F_1\) before the unique
\(F_0\) multiply the total contribution by \(\sum_{j\ge0}b^j=1/(1-b)\).
Thus all words with exactly one \(F_0\) contribute \(S(n)/(1-b)\).
The words with no \(F_0\), including the empty word, contribute
\(c^t/(1-b)\). Their normalized value is \(1/((1-b)n)\), and their
physical sum is finite since \(c<3^{3/2}\).

The conclusion is therefore valid for the entire zero-or-one-zero part of
the pole expansion. It gives no bound on the words containing two or more
occurrences of \(F_0\); controlling that remainder, or summing estimates
uniformly in the number of zeros, remains necessary for the full potential.

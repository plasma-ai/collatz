---
name: theory/g1_tower/L3516_controlled_correction_lift/_proof
title: Controlled correction lifts — proof
desc: Exact rational-base digit choices control each coefficient fiber, and the constant specialization kernel supplies the remaining correction at a stated cost.
tags: []
sources: []
created: 2026-10-27T14:37:41Z
updated: 2026-10-27T14:37:41Z
---

# Controlled correction lifts — proof

***

## Nonconstant coefficients

For any integer $a$ and $n\ge0$, construct
$U(x)=\sum_{i=0}^nu_ix^i$ with $p^nU(q)=a$ as follows.
Start with $N_0=a$. For $i<n$, choose $u_i\equiv N_i\pmod2$
nearest to $N_i/p^{n-i}$ and set

$$N_{i+1}=(N_i-u_ip^{n-i})/2.$$

The admissible digits are spaced by two. Hence
$|N_{i+1}|\le p^{n-i}/2$, and all the later normalized
remainders have magnitude at most $p/2$. Set $u_n=N_n$.
Telescoping proves the required evaluation, and

$$|u_i|\le |a|/p^n+c_p,\qquad c_p=(p+3)/2.$$

This bound also holds for $n=0$. It implies

$$\|U\|_q:=\sum_i|u_i|q^i
\le\frac{|a|/p^n+c_p}{1-q}.$$

Apply this construction to $a=w_k/2^J$, $n=L-J$, and put
$A_k=x^JU$. Then $p^LA_k(q)=w_k$ and

$$\|A_k\|_q\le
\frac{|w_k|/p^L+c_pq^J}{1-q}.$$

The correction norm $E_b$ of these preliminary polynomials is at
most $B$. Let $u_0$ be their constant image coefficient.
Their numerator truncations give $|u_0|/p^L\le B$.

## Constant coefficient

By L3515, $K=w_0-u_0$ is a multiple of $2^{L+1}h$.
The source with

$$A_1^*=(px-2)\sum_d\beta_dx^{L-d},\qquad A_k^*=0\ (k>1)$$

has constant image $2^{L+1}h$. Its correction norm is at most

$$4q^L\sum_d|\beta_d|q^{-d}(b+F_d).$$

Multiply this source by $K/(2^{L+1}h)$. Its added correction
norm is at most $C|K|/p^L$. The resulting lift therefore has

$$E_b\le B+C|K|/p^L
\le(1+C)B+C|w_0|/p^L.$$

Triangle inequalities for the complete numerator truncation give the
literal norm bound $W\le p^LE_b$. Adding the base source
$z-[f]_{\le L}$ gives
$W\le p^L(b+F_L+E_b)$. At a bank $z=-Z$, the base source is
$-Z-F_L$, whose magnitude is at least $1+F_L$.
The correction is at most $E_b$ in absolute value. This proves
the sign guard. No real infinite value of $f$ has been used.

## Asymptotic consequence and precise supplier gap

The positive odd gcds $\gcd(f_1,\ldots,f_n)$ stabilize once the
first odd nonzero coefficient has appeared. Fix a Bezout relation from
a finite prefix attaining the final gcd. It remains valid for all
larger $n$, so $C$ is independent of $L$ for the fixed word and $b$.
Critical growth gives
$H_k(L)\le(L+1)^k2^{k o(L)}=2^{o(L)}$ for fixed $k$.
Under the stated image bound, both $B$ and $|w_0|/p^L$ are at
most $q^J2^{o(L)}$. Thus $E_b=o(1)$ and the full norm is at
most $p^L2^{o(L)}$.

If the certified dyadic order is $\nu$ with
$\liminf\nu/L>\log_2p$, the divisor $2^\nu$ eventually
exceeds this norm. Full image content can only improve the paid gain
through its odd part; it is not discarded or credited twice. The sign
guard excludes a zero bank value, so the original integer ceiling
contradicts a negative integer realization in the fixed interval.

This proves a source-lifting implication. It does not provide a short
image in the required inhomogeneous congruence class. Homogeneous
volume counting does not provide that inhomogeneous assertion. The
digit-bank control retains exactly this distinction.

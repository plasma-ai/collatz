---
name: theory/g2_divergence/L14107_moments_of_inverse_prices
desc: |
  The inverse price has a sharp moment cutoff for the minus
  sign. For plus, the critical layers are summable. Bounded
  layers at some fixed order above the critical order are
  equivalent to the open uniform linear floor on even steps.
tags: []
sources: []
id: L14107
statement: |
  Take independent gaps g_i with Pr(g_i=k)=2/3^k for k>=1.
  Put s=log_2 3, C=3^s/2 and alpha=1/s. For sign sigma=+1 or -1,
  let A_n be the unique odd representative in (0,2*3^n) of
  sigma times sum_{i=1}^n 3^(i-1) 2^(-g_1-...-g_i) modulo 3^n.
  Let W=sum_{n>=0} C^n/A_n and B_n(p)=E[(C^n/A_n)^p].
  For p>0, E[W^p] for minus is finite iff p<1/(1+s).
  For plus, sum_n B_n(alpha) is finite, so E[W^alpha] is finite.
  For plus the following are equivalent. (1) Some c>0,D>=0
  satisfy E_t(x)>=ct-D(1+b(x)) for all positive integers x and
  all t>=0, with b the binary length and E_t the number of even
  inputs in t shortcut steps from x. (2) The limsup of the nth
  roots of B_n(alpha) is less than one. (3) E[W^p] is finite
  for some p>alpha. (4) sup_n B_n(p) is finite for some p>alpha.
  [map: T(x)=x/2 for even x and (3x+sigma)/2 for odd x]
status: proved
tier: 0
depends_on: []
created: 2026-12-19T03:25:12Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14107_moments_of_inverse_prices

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14107_moments_of_inverse_prices/_proof|_proof]]: Split at the last jump of the odd representative.
For the converse a single word witnesses slow decay.

***

Use binary logarithms. Put $s=\log 3$, $\alpha=1/s$,
$\delta=1/(1+s)$ and $C=3^s/2=2^{s^2-1}$. Thus $1<C<3$
since $3/2<s<8/5$. Take independent gaps with
$\Pr(g_i=k)=2/3^k$ for integers $k\ge1$. For $\sigma=\pm1$ let
$A_n^\sigma$ be the unique odd integer in $(0,2\cdot3^n)$ congruent to
$$
\sigma\sum_{i=1}^n3^{i-1}2^{-(g_1+\cdots+g_i)}\pmod{3^n}.
$$
Write $Z_n^\sigma=C^n/A_n^\sigma$, $W_\sigma=\sum_{n\ge0}Z_n^\sigma$
and $B_n^\sigma(p)=\mathbb E[(Z_n^\sigma)^p]$. Thus $A_0^\pm=1$.

**Theorem.** For $p>0$, $\mathbb E W_-^p$ is finite exactly for
$p<\delta$. On the plus side $\sum_n B_n^+(\alpha)<\infty$, hence
$\mathbb E W_+^\alpha<\infty$. In particular the square-root moment
is finite only for plus.

Let $T_\sigma$ send even $u$ to $u/2$ and odd $u$ to $(3u+\sigma)/2$.
Let $E_t(x)$ count even inputs in the first $t$ steps of $T_+$ and
$b(x)=1+\lfloor\log x\rfloor$. The following are equivalent.

1. Some $c>0$ and $D\ge0$ satisfy $E_t(x)\ge ct-D(1+b(x))$ for
   every integer $x\ge1$ and every integer $t\ge0$.
2. $\limsup_n B_n^+(\alpha)^{1/n}<1$.
3. $\mathbb E W_+^p<\infty$ for some $p>\alpha$.
4. $\sup_n B_n^+(p)<\infty$ for some $p>\alpha$.

### Relation to the forward tests

Statement 1 is (LF) in
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535]].
There (a) identifies the uniform height saving (HS), (c) and (d)
the forward mixed moment (CM), (e) the two counting tests (EC)
and (SE), and (f) the valuation bound (SV) as equivalent to (LF).
In (CM) the shortcut duration is fixed by the input range. Here
the depth counts odd returns, and the gap law weights each word
by its total duration. The proof of the four-way equivalence
above is elementary and independent of the forward tests.

## Roadmap

The linear floor and finiteness of the positive first moment
remain open. The equivalence only requires some increase
in order above $\alpha$.

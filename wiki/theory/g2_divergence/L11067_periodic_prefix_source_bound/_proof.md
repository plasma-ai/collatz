---
name: theory/g2_divergence/L11067_periodic_prefix_source_bound/_proof
desc: "Complete author proof with full content, source and scope qualifications."
tags: []
sources: []
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# theory/g2_divergence/L11067_periodic_prefix_source_bound/_proof

***

This proves [[theory/g2_divergence/L11067_periodic_prefix_source_bound/_index|the stated conditional result]].

Put $x=b/a$, $c=M/(a-b)$ and
$G(X)=\sum_{n\geq0}(UV^\infty)_nX^n=P(X)/(1-X^v)$.
Here $P\in\mathbb Z[X]$ has degree at most $u+v-1$.
Repeated application of the actual integer recurrence shows that
$a y_0+M\sum_{j<L}e_jx^j$ is divisible by $b^L$ in the two-adic
integers. All denominators are odd. Since the two words agree for
$L$ positions and $1-x^v$ is a two-adic unit,

$$
N=a^{u+v-1}\{a y_0(1-x^v)+MP(x)\}
$$

is an ordinary integer divisible by $b^L$. This also follows directly
by multiplying the finite path identity by the indicated odd
powers of $a$; no assertion about a rational shadow as an orbit is used.
The integrality of the $y_0$ term follows because its largest possible
denominator is $a^v$ and $u+v\geq v$.
In the real embedding,

$$
0<N=a^{u+v-1}(1-x^v)(ay_0+MG(x))
<a^{u+v}(y_0+c),
$$

because $0\leq G(x)\leq(1-x)^{-1}$ and $0<1-x^v<1$.
The nonzero integer multiple of $b^L$ therefore proves the claim.
Starting at a later state gives the identical proof with that actual
source. Positivity is the nonvanishing input here.

For the Fibonacci consequence let $f_0=0$, $f_1=01$ and
$f_{k+1}=f_kf_{k-1}$. Induction shows that $f_kf_{k-1}$ and
$f_{k-1}f_k$ differ only in their last two letters. Indeed both
concatenations begin with $f_{k-1}$, after which the preceding
commutation assertion applies. The base case is immediate.
The limit begins with $f_{k+2}=f_kf_{k-1}f_k$. Compare this with
$f_kf_k$: after the first $f_k$, the needed prefix of
$f_{k-1}f_k$ agrees with the corresponding prefix of
$f_kf_{k-1}$, because $|f_{k-1}|\geq2$ for $k\geq2$.
It follows that the limit begins with $f_k^2$. Setting $u=0$,
$v=|f_k|$, $L\geq2v$ gives $y_0+c>(b^2/a)^v$. The right side
is unbounded if $b^2>a$, a contradiction.

For the Thue-Morse word $t_n$ (binary digit-sum parity), let
$W_k=t_0\cdots t_{2^k-1}$. The digit identities give
$W_{k+1}=W_k\overline{W_k}$ and the first $3\cdot2^k$ letters
are $W_k\overline{W_k}\overline{W_k}$. Thus $u=v=2^k$ and
$L=3v$, so $y_0+c>(b^3/a^2)^v$. This contradicts $b^3>a^2$.
No step asserts that an arbitrary ordinary code has either pattern.

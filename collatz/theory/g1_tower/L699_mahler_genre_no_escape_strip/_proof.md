---
name: theory/g1_tower/L699_mahler_genre_no_escape_strip/_proof
desc: |
  Proof of L699: Pade existence by dimension count, exact Mahler
  denominator clearing, two-place integer bounds, and the limiting
  ratio 2>log2(3).
tags: []
sources: []
created: 2026-07-31T23:25:09Z
updated: 2026-07-31T23:25:09Z
---

# theory/g1_tower/L699_mahler_genre_no_escape_strip/_proof

[[theory/g1_tower/L699_mahler_genre_no_escape_strip/_index|..]]

***

Let `p=deg P`. For an integer `L>=0`, put

\[
M=L+\lfloor p/s\rfloor,
\]

so `Ms<=Ls+p`. The conditions

```text
deg B <= L,
deg A <= M,
BH-A vanishes in degrees 0,...,L+M
```

are `L+M+1` homogeneous linear equations over `Q` in `L+M+2`
unknown coefficients. Hence they have a nonzero solution; clearing
denominators gives `B,A in Z[x]`. Put `R=BH-A`.

Nonrationality of `H` gives `R!=0`: otherwise `H=A/B`. Also `B!=0`.
Indeed, if `B=0`, then `R=-A` has degree at most `M`, but the equations
make it vanish through degree `L+M`; hence `A=0`, contradicting the
choice of a nonzero solution. Let

\[
\omega=\operatorname{ord}R\ge L+M+1
\]

and let `r` be the leading coefficient of `R`.

Suppose, for contradiction, that `H(q)=a/b` in `Q_2`, with integers
`a,b` and `b!=0`. Iterating the functional equation gives

\[
H(q)=U_n+c^nH(q_n),\qquad q_n=q^{s^n},
\]

where

\[
U_n=\sum_{j<n}c^jP(q^{s^j}).
\]

The largest `q`-exponent in `U_n` is `p s^(n-1)`. Rearranging gives

\[
c^nR(q_n)=B(q_n)H(q)-\{B(q_n)U_n+c^nA(q_n)\}.       \tag{1}
\]

The `q`-exponents on the right are at most `Ls^n` in `B(q_n)`, at
most `Ms^n` in `A(q_n)`, and at most `Ls^n+p s^(n-1)` in
`B(q_n)U_n`. Since `Ms<=Ls+p`, for `n>=1` multiplication by the
displayed common odd-denominator clearing power with exponent

\[
E_n=s^{n-1}(Ls+p)
\]

produces the integer

\[
\begin{aligned}
N_n&:=3^{DE_n}\{aB(q_n)-bB(q_n)U_n-bc^nA(q_n)\}\\
   &=b\,3^{DE_n}c^nR(q_n).                           \tag{2}
\end{aligned}
\]

For all sufficiently large `n`, the leading term of `R(q_n)` is uniquely
of least 2-adic valuation. In fact, if `Ds^n>v_2(r)`, then every later
integer coefficient `r_j` satisfies

\[
v_2(r_jq_n^j)\ge jDs^n
 >v_2(r)+\omega Ds^n.
\]

Thus `N_n!=0` and

\[
v_2(N_n)=v_2(b)+n v_2(c)+v_2(r)+\omega D s^n.        \tag{3}
\]

The threshold `Ds^n>v_2(r)` is needed only to dominate later coefficients
of unknown 2-adic size. If the remainder is 2-adically primitive at its
leading coefficient — `v_2(r_j)>=v_2(r)` for every `j>omega` — then for
every `n>=1`

\[
v_2(r_jq_n^j)\ge v_2(r)+jDs^n
 >v_2(r)+\omega Ds^n,
\]

so the leading term is uniquely minimal, `N_n!=0`, and (3) holds with no
threshold. The statement's primitivity clause consumes exactly this
remark; the closing argument below uses only the threshold form.

At the ordinary real place, `0<q_n<1`, so `|B(q_n)|` and `|A(q_n)|`
are bounded by their coefficient sums. The finite sums `U_n` are bounded
in absolute value by the convergent real series

\[
\sum_{m\ge0}|c|^m|P|(q^{s^m}).
\]

Consequently a constant `C=C(a,b,D,P,c,s,L)>0`, independent of `n`, satisfies

\[
|N_n|\le C|c|^n3^{DE_n}.                             \tag{4}
\]

Only finite rational expressions and the integers `a,b` are bounded at
the real place; no 2-adic series value is identified with a real sum.

Using `v_2(N)<=log_2|N|` for nonzero integers, (3)--(4) give

\[
s^{n-1}D\{\omega s-(Ls+p)\log_2 3\}
 \le O(1)+n(\log_2|c|-v_2(c)).                       \tag{5}
\]

The right side is `O(n)`. The left side tends exponentially to infinity
as soon as

\[
\omega s>(Ls+p)\log_2 3.                            \tag{6}
\]

Since `omega>=2L+1+floor(p/s)`,

\[
\frac{\omega s}{Ls+p}
 \ge
\frac{(2L+1+\lfloor p/s\rfloor)s}{Ls+p},
\qquad
\frac{(2L+1+\lfloor p/s\rfloor)s}{Ls+p}\longrightarrow2.
\]

Because `2>log_2 3`, the displayed lower bound exceeds `log_2 3` for
some finite `L`; then (6) holds and contradicts (5).
Therefore `H((2/3)^D)` is irrational.

The proof shows why no margin escape strip exists once a finite grammar is
available: increasing the auxiliary degree drives the guaranteed ratio lower
bound to `2`, strictly past `log_2 3`. It does not prove that a given external
schedule supplies such a grammar; that separate collapse certificate is the
entry condition stated on the claim card.

For the Collatz transfer the `+1` must enter before this abstract argument:
schedule algebra carries it into the nonzero inhomogeneous polynomial `P`.
Deleting the odd-branch `+1` must rebuild `P=0`; for the selected formal
solution `H=sum_(m>=0)c^mP(x^(s^m))` this gives `H=0`, so both the
nonrationality hypothesis and the nonzero Pade remainder fail. The theorem
therefore cannot be consumed by a sign-blind collapse assertion.

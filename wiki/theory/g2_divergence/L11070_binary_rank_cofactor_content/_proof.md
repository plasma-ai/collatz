---
name: theory/g2_divergence/L11070_binary_rank_cofactor_content/_proof
desc: "Complete author proof with full content, source and scope qualifications."
tags: []
sources: []
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# theory/g2_divergence/L11070_binary_rank_cofactor_content/_proof

***

This proves [[theory/g2_divergence/L11070_binary_rank_cofactor_content/_index|the stated conditional result]].

Choose at most $m$ binary row-basis vectors $u_i$ and pad with zeros.
A row corresponding to an XOR of the subset $I$ has the ordinary
integer expansion, coordinate by coordinate,

$$
\bigoplus_{i\in I}u_i
=\sum_{\varnothing\ne J\subseteq I}(-2)^{|J|-1}\prod_{j\in J}u_j.
$$

This follows by expanding $1-\prod_{i\in I}(1-2u_i)$ and dividing
by two. Consequently the matrix factors over the integers as
$A\operatorname{diag}((-2)^{|J|-1})W$, indexed by the $2^m-1$
nonempty subsets. Cauchy-Binet expands each $k$-minor into integers
times products of $k$ distinct diagonal factors. Every product is
divisible by $2^{w_m(k)}$. For larger $k$ the factorization has
insufficient intermediate dimension, so every minor vanishes.

Expand an $h$-minor of $D_0+E$ by multilinearity in its columns,
and then expand along the chosen columns from $E$. Each term is a
signed product of a $j$-minor of $E$ and an $(h-j)$-minor of $D_0$.
Terms with $j>t$ vanish. All remaining terms are divisible by
$2^{w_m(h-t)}$, since $w_m$ is nondecreasing; terms beyond the rank
of $D_0$ are zero. Full row rank forces $h-t\leq2^m-1$.
The claimed divisor therefore divides every maximal minor and their
complete gcd $g$.

For a binary $h$-square matrix $A$, adjoin a top row and first column
of ones and put $1-2A$ in the remaining square. Subtracting the top
row from every other row shows that the new determinant is
$(-2)^h\det A$. Every row has Euclidean norm $\sqrt{h+1}$, so
Gram-Schmidt bounds its determinant by $(h+1)^{(h+1)/2}$.
Dividing by $2^h$ and then by the actual complete gcd $g$ gives

$$
\max_i|\beta_i|\leq C_h(m,t)
=\frac{(h+1)^{(h+1)/2}}{2^h2^{w_m(h-t)}}.
$$

Additional two-adic or odd content only strengthens this bound. The
primitive vector is divided by $g$, not merely by the known divisor.

Now fix one ordinary positive path and unbounded orders selected by
[[theory/g2_divergence/L4797_prime_certified_auxiliaries/_index|L4797's odd-prime certificate]].
At such an order the principal determinant is a unit modulo an odd
prime $p\mid a$, the numerator coefficient $A_h$ is a unit modulo $p$,
and the integer evaluation reduces to $MA_hb^h\ne0$ modulo $p$.
Here $\gcd(a,M)=1$ ensures $M$ is a unit. The contact matrix has full
row rank and actual contact $\ell\geq2h+1$. Let $K=\ell-h-1\geq h$.
The fixed source constant obeys $\xi\leq y_0+c$.
Using [[theory/g2_divergence/L11065_complete_weighted_source_price/_index|L11065's complete price]],
$|B(x)|\leq C_h/(1-x)$ and $Q\leq(h+1)C_h$ yield

$$
\mathcal P_\xi(B)\leq
\frac{(y_0+c)(a/b)}{1-x}C_h(a/b^2)^h
+c(h+1)C_h/a^h.
$$

If $\limsup h^{-1}\log_2 C_h<\log_2(b^2/a)$, choose a strictly
intermediate exponential rate. Both terms tend to zero; the second
also does because $\log_2(b^2/a)<\log_2a$ when $a>b$.
Eventually the nonzero integer source pairing has price less than one,
a contradiction. Extra contact is retained and can only improve this
bound. Singular smaller principal minors have not been divided through.

Some useful explicit rates follow. Put $S=2^m$, $h=S-1-d$.
The sum of all weights is $(m-2)S/2+1$. Omitting $d$ largest weights
loses at most $(m-1)d$. Substituting this and $\log_2(S-d)\leq m$
shows

$$
\log_2 C_h(m,0)\leq md/2.
$$

At $h=S-2$, the one omitted weight is $m-1$, and direct substitution
gives $C_h(m,0)<\sqrt{h+1}$. Omitting another $t$ weights loses at
most $(m-1)t$, so

$$
\log_2 C_h(m,t)\leq m/2+(m-1)t.
$$

Thus at these orders a perturbation rank $t=o(h/\log h)$ suffices
for the conditional exclusion whenever $b^2>a$, provided odd-prime
selection and that decomposition occur together on the same source.
Changing the last $t$ used digits of a trace contact prefix changes
only the last $t$ contact rows, so it is an explicit perturbation of
rank at most $t$; prime selection must still be checked separately.

Conversely any hypothetical path at such a selected index must satisfy

$$
\log_2 C_h\geq h\log_2(b^2/a)
-\log_2\left[\frac{(y_0+c)(a/b)}{1-x}+c(h+1)x^{2h}\right].
$$

This follows from $1\leq\mathcal P_\xi$ and the preceding upper bound.
It is a quantitative constraint on decompositions, not a selection theorem.
If $\operatorname{rank}_{\mathbb F_2}D=r$, any allowed decomposition
has $m+t\geq r$, since reduction modulo two cannot increase the
rational rank of an integer matrix. In particular when $r=h$,
$h-t\leq m$ and $w_m(h-t)=0$. This content mechanism then forces
no power of two. It leaves odd content and weighted cancellation open.

---
name: theory/g1_tower/L3226_sparse_convex_cramer_values/_proof
desc: "Unique extreme matchings give actual valuations; the complete prefix gives a negative quadratic height bound."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:20:00Z
---

# theory/g1_tower/L3226_sparse_convex_cramer_values/_proof

***

Use the hypotheses of [the statement](_index.md). Strict convexity means
that, for increasing row and column indices, the equally ordered
matching uniquely minimizes the sum of the exponents $e_{r-i}$;
the reverse matching uniquely maximizes it. An exchange of an inverted
pair proves both assertions. All indices used here are nonnegative.

The contact determinant on columns $i_1,\ldots,i_c$ therefore has
two-valuation $\sum_{r=1}^c e_{N+r-i_r}$ and is nonzero. It determines
the normalized polynomial uniquely. Replacing a column by column zero
strictly increases the least exponent sum, so every $b_{i_r}$ with
$r>0$ is two-integral and even. Consequently $B(z)$ and
$[BF]_{\le N}(z)$ are odd two-adic units.

For the remainder coefficient at $k=N+c+1$, the bordered determinant
has least exponent sum

$$
e_{N+1}+\sum_{r=1}^c e_{N+r+1-i_r}.
$$

Subtract the contact determinant's valuation and add $k(D+1)$ from
$z^k$. This gives the displayed two-valuation. Increasing $k$ strictly
increases the bordered minimum, as well as the power of $z$, so this
first remainder term is uniquely least in the convergent two-adic
tail. Clearing denominators and dividing the full pair gcd changes
neither that valuation nor the oddness of the pair.

At three, use the reverse matching instead. The three-valuations of
the Cramer coefficients strictly decrease as their supported indices
increase. In $B(z)$ the uniquely dominant term is $b_Jz^J$.
In the truncated numerator it is $b_Jf_{N-J}z^N$.
For the latter assertion, border the contact matrix with a row
$k\le N$: the reverse matching assigns its smallest row to its largest
column. At $k=N$ this is column $J$. Increasing $k$ increases its
exponent and also the triadic denominator of $z^k$; the maximum at
$N$ is strict. Hence

$$
\nu_3(B(z))-\nu_3([BF]_{\le N}(z))=D(N-J)+e_{N-J}.
$$

After full primitive division at least one entry is a three-adic
unit. The nonnegative difference proves the two claimed triadic
valuations, including $J=N$. No estimate of other odd factors is used.

For the original-prefix assertion, write the shortcut prefix as
$x_a=(a_0M+b_0)/2^t$, where $a_0=3^O$,
$O=\sum_{i<a}d_i$, $t=O+a$, and $D=d_a$. The exact local source is
$\alpha=-3^D(x_a+1)/2^D=F(z)$, with
$e_k=\sum_{r=1}^k d_{a+r}-kD$. To see the source equality directly,
one block of $d_i$ odd shortcut steps followed by one even step gives
$2x_{i+1}+1=(3/2)^{d_i}(x_i+1)$. Thus the unit sources
$\alpha_i=-3^{d_i}(x_i+1)/2^{d_i}$ obey
$\alpha_i=1+2(2/3)^{d_{i+1}}\alpha_{i+1}$.
Iteration converges two-adically to the stated series; the tail's
multiplier has valuation tending to infinity. The literal original pair is

$$
A=-3^Da_0U,\qquad B_{\rm orig}=-3^D(b_0+2^t)U+2^{t+D}V.
$$

It is already primitive. The pullback determinant has only primes two
and three; $A$ is odd and $B_{\rm orig}$ is a three-adic unit.
Thus its actual valuation increases by exactly $t+D$, while
$\nu_3(A)=O+D+D(N-J)+e_{N-J}$.

For $i_r=r$, put $\beta=\log_2 3$ and

$$
K=t+D+(N+c+1)(D+1)+(c+1)e_{N+1}-ce_N,
\qquad L=O+D+D(N-c)+e_{N-c}.
$$

The surplus is at most $K-\beta L$, since $|A|\ge3^L$.
Writing $m=a+N-c$, we have $L=\sum_{i=0}^m d_i$ and therefore

$$
L\ge\frac{m^2}{2}+(d_0+\tfrac12)m+d_0.
$$

Also, with $\delta_r=e_r-e_{r-1}$,

$$
K-L=a+(2c+1)D+N+c+1+
\sum_{r=N-c+1}^{N}\delta_r+(c+1)\delta_{N+1}.
$$

Using $D\le d_0+ha$ and $\delta_r\le hr$ gives

$$
K-L\le(1+h(2c+1))(a+N)+(2c+1)d_0+(h+1)(c+1).
$$

For fixed $c$ the negative quadratic term in
$K-\beta L=(K-L)-(\beta-1)L$ dominates this linear bound uniformly
in the anchor. For the Thue–Morse tape, $d_0=4,h=2$, a weaker convenient
bound is
$-(\beta-1)(a+N-c)^2/2+(4c+3)(a+N)+11c+7$.
This argument does not bound growing-degree directions or arbitrary
combinations of contact columns.

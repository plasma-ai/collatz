---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/selection
desc: "Exact pattern occurrence fails for positional H1; modular recurrence has a content denominator."
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:40:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/selection

***

## A positional H1 word with no repeated exact pattern

Take $d_n=4+n(n+1)/2$, $g_n=1$ and $c_{n+1}=c_n+d_n+1$.
The anchor scores $B_n=3d_n-2c_n$ obey
$B_{n+1}-B_n=-(n^2-2n+7)<0$.
Along odd run $n$ the score falls by five per step. Since the next
anchor is the largest future anchor, a present-dominated time in this
run has depth at least

$$
d_n-\frac{n^2-2n+7}{5}>\frac35d_n\longrightarrow\infty.
$$

The even exit is not present-dominated: the next anchor is higher by
$3d_{n+1}-2$. Hence this is a positional H1 word. Its formal multiplier
tends to infinity, since the odd count is cubic and the even count is
linear. This is not an integer orbit or a refutation of L527.

For boundary patterns $E_i(s)=S_{s-i}-S_s+i d_s$, however,
$E_2(s)=d_s-d_{s-1}=s$. No two boundaries share the exact pattern
when $m\ge2$. Positional H1 alone therefore does not supply the exact
pattern recurrence needed by the Vandermonde specialization.

## Modular replacement and its precise limitation

For any fixed $m,N$ and any integer depth sequence, the full signature
$(S_s,S_{s-1},\ldots,S_{s-m})\bmod N$ has only finitely many values.
At least one recurs infinitely often. Put $Q_N=3^N-2^N$.
Since $(2/3)^N=1\pmod{Q_N}$, the normalized rows
$2^{-s}(a_{s-i})_{i=1}^m$ at matching boundaries agree modulo $Q_N$
in $\mathbb Z[1/6]$. Subtracting the first row from the others proves

$$
Q_N^{m-1}\mid D_0.
$$

Here $D_0$ is the nonzero boundary determinant. Strictly increasing
depths guarantee its dyadic unique matching. Mere modular recurrence
does not guarantee this rank for arbitrary H1, give a return-span bound,
or control the mixed-minor denominator $\Gamma$.

[[theory/g1_tower/L3963_modular_signature_dividend/_index|The full-kernel counterexample]]
has $m=2,N=6$, boundaries $(3,39)$ and
$D_0=3^{738}-2^{738}$, $\delta=\Gamma=133$. Its maximum primitive
content is $D_0/133$, whose gcd with $665$ is only five.
This failure is not repaired by another direction in the same kernel.

For $m=2$ there is an exact conditional repair. Writing
$C=(c_0,c_1,c_2)$, the mixed minors generate
$(c_0,c_1-c_0,c_2-c_1)=(c_0,c_1,c_2)$, because the intervening
moment is a unit away from six. Thus $\Gamma=\delta$ and $s_1=1$.
Any selected modulus coprime to the complete contact-row content
survives in $s_2$. In the displayed counterexample that first test
succeeds for five and fails for seven and nineteen.

The missing input is a cofinally useful selection of such moduli,
complete intervals and directions with sufficient paid height after
the original prefix. The arbitrary-H1 case must also retain shallow
tolls and cannot borrow the convexity of these formal examples.
The [finite two-direction tests](_index.md) show that useful finite
pairs can survive the failed free dividend; they prove no selection rate.

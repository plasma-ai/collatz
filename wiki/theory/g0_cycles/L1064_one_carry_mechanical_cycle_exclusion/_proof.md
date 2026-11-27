---
name: theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_proof
desc: "Admissible one-prefix compression, three-term norm bounds, an effective length cutoff, and the exact finite remainder."
tags: []
sources: []
created: 2026-10-24T18:20:00Z
updated: 2026-10-24T18:20:00Z
---

# theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_proof

***

Let $\Delta=2^A-3^K>0$ and $\alpha=2^{1/K}$. All changed words
have the same length, exponent sum and full conductor. A hypothetical
integer cycle on such a word is nontrivial: the only word of the trivial
odd cycle is all 2, which would give $A=2K$ and contradict coprimality
for $K\ge2$. Its odd values are therefore at least 3. Multiplying
the exact odd-step recurrences yields

$$
2^A=\prod_{i<K}(3+1/x_i)\le(10/3)^K<4^K.
$$

Thus $A<2K$. Positivity of the conductor gives $A>K$; the mechanical
base letters are consequently 1 or 2. This reduction consumes the
integrality and positivity of the one putative cycle.

## Compression at an interior prefix

For a word with prefixes $E_i$, use the polynomial from
[[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|L1053]]:

$$
F=\sum_{i=0}^{K-1}\alpha^{KE_i-Ai}.
$$

For the mechanical base, the exponents are $-(Ai\bmod K)$.
Coprimality makes these exactly $0,-1,\ldots,-(K-1)$, so its
normalization is

$$
\alpha^{K-1}F=S=1+\alpha+\cdots+\alpha^{K-1},
\qquad (\alpha-1)S=1.
$$

An interior change at prefix $p\in\{1,\ldots,K-1\}$ means
adding $\sigma$ to letter $p-1$ and subtracting it from letter $p$.
Only $E_p$ changes. Put

$$
k_p=Ap\bmod K,\qquad j=K-1-k_p\in\{0,\ldots,K-2\}.
$$

For $\sigma=1$, the normalized polynomial is $S+\alpha^j$.
Multiplication by $\alpha-1$ gives

$$
f_+=1-\alpha^j+\alpha^{j+1}.
$$

Admissibility requires $v_p=2$, equivalently $k_p\ge2K-A$.
Therefore

$$
j+1\le A-K.
$$

For $\sigma=-1$, the normalized polynomial is $S-\alpha^j/2$.
Multiplication by $2\alpha^{-j}(\alpha-1)$ gives

$$
f_-=1-\alpha+\alpha^h,\qquad h=K-j=k_p+1.
$$

Here admissibility requires $v_{p-1}=2$, equivalently $k_p<A-K$,
so $h\le A-K$.

These multipliers belong to $\mathbb Z[1/2][\alpha]$. The result is
nonzero: the displayed polynomials have degree below $K$, and
$X^K-2$ is Eisenstein. The collapses $j=0$ and $h=1$ give
$f_+=\alpha$ and $f_-=1$, respectively. Their odd norms are one,
which already excludes the positive conductor $\Delta>1$.
That last inequality follows from the elementary fact that
$2^A-3^K=1$ is impossible for $K\ge2$: reduce modulo 8 if $A\ge3$,
and check smaller $A$ directly.

In every other case, the constant coefficient is odd and the remaining
coefficients are integers, so the field norm is an odd integer. L1053
shows that integer cycle closure would force

$$
\Delta\mid |N(f_\pm)|.
$$

This is full conductor divisibility, not a proper cyclotomic factor.
The coprime hypothesis is exactly the one required by that interface.

## Uniform norm bounds from admissibility

For $f=\sum_{s<K}f_s\alpha^s$, Fourier orthogonality and the
arithmetic-geometric mean inequality give

$$
|N(f)|\le
\left(\sum_{s<K}f_s^2 4^{s/K}\right)^{K/2}.
$$

For the three distinct terms of $f_+$, the squared-norm bound is

$$
E_+=1+4^{j/K}+4^{(j+1)/K}
 \le1+2\,4^{(A-K)/K}=1+\frac12 4^{A/K}<9.
$$

For $f_-$, it is

$$
E_-=1+4^{1/K}+4^{h/K}<1+2+4=7<9.
$$

The inequalities use $K\ge2$, $A<2K$, and the admissibility bounds
on $j$ and $h$. They are uniform in the carry position.

Put $B=\operatorname{bitlength}(3^K)$. If $A\ge B+1$, then
$2^A>2\cdot3^K$, so $\Delta>3^K>|N(f_\pm)|$ already excludes
integer closure. It remains only to treat $A=B$.

In that first positive cell,
$A/K<\log_2 3+1/K$. For $K\ge9$,
$4^{1/K}<7/6$, certified by $7^9>4\cdot6^9$. Hence

$$
E_+<1+\frac92 4^{1/K}<\frac{25}{4},
\qquad
E_-<1+\frac{13}{4}4^{1/K}<\frac{115}{24}<\frac{25}{4}.
$$

Thus $|N(f_\pm)|<(5/2)^K$ throughout the first cell for $K\ge9$.
No estimate on the number of odd/even blocks is used.

## Effective tail and exact finite remainder

Use [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] in
its stated effective form. With
$\Lambda=A\log2-K\log3\in(0,\log2)$, it gives

$$
\Lambda>\frac{\log2}{360K^{133/10}}.
$$

Since $1-e^{-\Lambda}>\Lambda/2$ and $\log2>2/3$,

$$
\Delta=2^A(1-e^{-\Lambda})>
\frac{3^K}{1080K^{133/10}}.
$$

The exact integer inequalities

$$
6^{5000}>1080^{10}5^{5000}500^{133},\qquad
6^{10}500^{133}>5^{10}501^{133}
$$

show $(6/5)^K>1080K^{133/10}$ for every $K\ge500$.
The ratio of successive left-to-right quotients is increasing with
$K$, so the second inequality propagates the first. Therefore
$\Delta>(5/2)^K>|N(f_\pm)|$ for every $K\ge500$.

Only $2\le K<500$, $A=\operatorname{bitlength}(3^K)$ and
$\gcd(A,K)=1$ remain. For each of the 305 such cells, let $r$ be
the mechanical numerator. At prefix $p$ set

$$
T_p=3^{K-1-p}2^{\lfloor pA/K\rfloor}.
$$

The two changed numerators are exactly $r+T_p$ and $r-T_p/2$.
The second is an integer since $p\ge1$. The evidence enumerates
every admissible positive carry ($v_p=2$, 44864 cases) and negative
carry ($v_{p-1}=2$, 44559 cases), and checks that neither numerator
is divisible by $\Delta$. There are no survivors. Direct whole-word
reconstruction checks these formulas in the small cases. This finite
remainder, together with the proved effective tail, establishes the
unbounded exclusion.

The logarithm theorem is consumed as published through L328's qualified
interface. Its primary proof is not re-derived here. Neither an
unrefereed revision nor an asymptotic bound with an unknown threshold
is used.

## The cyclic boundary and controls

For $K<A<2K$, the mechanical word has $v_0=1$ and $v_{K-1}=2$.
Only one boundary transfer is admissible: decrease the last letter by
one and increase the first by one. Every noninitial prefix increases
by one, so the normalized polynomial becomes
$2S-\alpha^{K-1}$. Multiplication by $\alpha-1$ gives
$\alpha^{K-1}$, of odd norm one. This excludes the boundary case
without a finite search. Rotation preserves integrality and the
conductor, proving the stated rotation extension.

The $3x-1$ cycles through 5 and 17 and the negative $3x+1$ cycles
through $-1,-5,-17$ have negative conductor and fail the positivity
hypothesis. The $5x+1$ cycles through 13 and 17 use a different
multiplier. In fact the latter word $(1,3,3)$ is a single carry of
the mechanical word $(2,2,3)$, with $(K,A)=(3,7)$. Its norm
certificate $1-\alpha+\alpha^2$ has norm 9, larger than its full
$5x+1$ conductor $2^7-5^3=3$. Thus the strict norm inequality
fails on an actual integer control; the argument does not exclude it.

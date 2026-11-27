---
name: research/models_computation/height_preserving_phases/tree_averaging
desc: "Height-preserving tree averages have an exact positive partition, coherent long heads and a rare-event observation bound."
tags: []
sources: []
created: 2026-10-24T21:00:00Z
updated: 2026-10-24T21:00:00Z
---

# research/models_computation/height_preserving_phases/tree_averaging

[[research/models_computation/height_preserving_phases/_index|..]]

***

All statements here are author-recorded. Write $y_B=Y_{|B|}(B)$ and
$\lambda_B=3^{|B|}2^{-A_B}$ in one fixed ambient modulus $q=3^k$.
Concatenation gives $y_{UV}=y_U+\lambda_U y_V$.

## Exact recursion and positive partition

For a word of dyadic length, average $e_q(-\eta y)$ over all independent
fair choices of swapping the two children at every node of its balanced
binary tree. Count group elements with multiplicity even when a word
has a stabilizer. The average obeys

$$
Z_{UV}(\eta)=\frac{Z_U(\eta)Z_V(\eta\lambda_U)
+Z_V(\eta)Z_U(\eta\lambda_V)}2. \tag{1}
$$

The ambient modulus is unchanged in this equation; shifted frequencies
may be nonunits. The geometric word law is invariant under these
permutations and all terms retain the same height. Hence

$$
\Phi_n(\xi,\tau)=\mathbb E[e^{i\tau A_n}Z_n(\xi)],\qquad
\sup_\tau|\Phi_n(\xi,\tau)|\leq U_{n,k}(\xi):=\mathbb E|Z_n(\xi)|.
$$

In (1), call the two products $A,B$. Put
$T=(|A|^2+|B|^2)/2$, $J=|A-B|^2/4$, and

$$
\kappa=\frac{|A+B|^2}{2(|A|^2+|B|^2)}\in[0,1],
$$

with $\kappa=1$ if the denominator vanishes. Then $|Z|^2=T-J$.
Recursively expanding $|Z|^2=\kappa T$ proves the exact identity

$$
|Z_n(\xi)|^2=\mathbb E_{\mathrm{orientations}}\prod_{v}\kappa_v. \tag{2}
$$

The orientation choices are independent fair bits. Each node's arguments
are inherited from the chosen ancestors; the factors themselves are
dependent. Averaging also over the original word law gives
$V_{n,k}=\mathbb E e^{-\mathcal L}$ with
$\mathcal L=\sum_v-\log\kappa_v$, allowing $+\infty$.
Since $U_{n,k}^2\leq V_{n,k}\leq U_{n,k}$, an exponential bound on
$U_{n,n}$ is equivalent to one on this positive partition, and to a
lower-tail estimate $\Pr(\mathcal L\leq\delta n)\leq C e^{-cn}$
for suitable positive constants. This would suffice for (H): for an
arbitrary length condition on its prefix and use a final dyadic block
of at least half its length. The uniform lower-tail estimate is open.

## Why separate worst-frequency norms do not close it

Let $F(m,k)=\sup_{3\nmid\eta}U_{m,k}(\eta)$ for dyadic $m\leq k$.
Taking absolute values in (1) and using independence gives the valid
but insufficient bound
$F(2m,k)\leq F(m,k)F(m,k-m)$ when $k\geq2m$.
Repeated splitting at $k=n$ ends at the product
$\prod_{j=1}^{n/2}F(2,2j)$.

For a two-letter word $(a,b)$ the absolute average is
$|\cos(\pi\eta(2^{-a}-2^{-b})/3^k)|$.
Choose the primitive frequency $\eta=2^k$. On $a,b\leq k$ the modular
phase equals the ordinary dyadic phase, of size at most $(2/3)^k/2$.
The complementary event has probability at most $2^{1-k}$. Therefore

$$
F(2,k)\geq1-2^{1-k}-\frac{\pi^2}{8}(4/9)^k. \tag{3}
$$

Also $F(2,k)\geq\Pr(a=b)=1/3$. The deficits in (3) are summable,
so the product of these separate norms stays bounded away from zero.
This shows that upper-bound procedure does not give decay. It is not
a lower bound on the actual tree average at a common frequency.

## Coherent macroscopic heads must be allowed

Let $\sigma=\log_2 3$, $0<\alpha<\sigma/2$ and $2\alpha<s<\sigma$.
Take dyadic $m\leq\alpha k$, $M=\lfloor sk\rfloor$, $\eta=2^M$.
On the event $A_m\leq M$, the modular character is the ordinary
character of $2^M Y_m/3^k$. Since $\mathbb E2^{-a}=1/3$,
$\mathbb E Y_m=m/3$. Invariance under the tree group gives

$$
\mathbb E|1-Z_m|\leq\frac{2\pi m}{3}\frac{2^M}{3^k}
+2\Pr(A_m>M). \tag{4}
$$

For $1<\lambda<2$ the last probability is at most
$\lambda^{-M}[\lambda/(2-\lambda)]^m$.
Choosing $\lambda$ close enough to one gives exponential decay in
$k$, because its logarithmic derivative at one is at most $2\alpha-s<0$.
Thus $1-V_{m,k}\leq2Ce^{-ck}$. By (2), for every fixed $d>0$,
$\Pr(\mathcal L\geq d)\leq2Ce^{-ck}/(1-e^{-d})$.
A proof that demands positive loss in every macroscopic head is false;
the full-conductor tail may still supply loss.

## A one-defect observation and its exact cost

Take the event that one of $m$ letters is 3 and all others are 2.
Its mass is $m2^{-(2m+1)}$. The tree group acts transitively on the
defect position, so its conditional average is uniform over $m$ phases
$y_i$. Their consecutive differences are

$$
y_{i+1}-y_i=\frac{3^{i-1}}{2^{2i+1}},\qquad 1\leq i<m.
$$

The binomial identity with coefficients
$(-1)^{i-1}\binom{m-2}{i-1}$ combines these differences to
$2^{-(2m-1)}$. Its square coefficient sum is
$\binom{2m-4}{m-2}$. The bounded-coefficient construction in
[[theory/models_computation/L1002_conditional_height_phase_observation/_proof|L1002's
proof]] improves this: there are integer $c_i$ with $|c_i|\leq3$ and
the same combined difference. Let $S_m=\sum c_i^2\leq9(m-1)$.

For $z_i=e_q(-\eta y_i)$, Cauchy--Schwarz bounds the observed phase
by $S_m\sum_{i<m}|z_{i+1}-z_i|^2$. This edge sum is at most
$\sum_{i<j}|z_i-z_j|^2=m^2(1-|m^{-1}\sum z_i|^2)$.
Multiplying by the event's mass proves

$$
1-V_{m,k}(\eta)\geq
\frac{2^{-(2m+1)}}{mS_m}
\left|1-e_{3^k}(-\eta2^{-(2m-1)})\right|^2. \tag{5}
$$

For $m=4$, $S_m=6$ gives coefficient $1/12288$ and observed inverse
$2^{-7}$. Conditioning on the total height places this loss at height
9: for any nonnegative function $f$ and fixed prior height $a$,

$$
\mathbb E[|Z_4(\eta)|^2f(a+A_4)]
\leq\sum_h\binom{h-1}{3}2^{-h}f(a+h)
-\frac{|1-e_q(-\eta/128)|^2}{12288}f(a+9).
$$

The integer coefficient cost is now polynomial, but the one-defect
event is still exponentially rare. The full-fiber replacement in
L1002 removes that rare-event cost using a larger averaging operator;
it does not prove a corresponding tree inequality.

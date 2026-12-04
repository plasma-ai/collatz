---
name: theory/g1_tower/L8491_aligned_binomial_path_finiteness/_proof
desc: A fixed smooth-binomial exponent cannot support an infinite aligned path under the pointwise toll floor.
tags: []
sources: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# theory/g1_tower/L8491_aligned_binomial_path_finiteness/_proof

***

Write $r=r(a)$ and $r'=r(a+D)>r$. The identity
$$
q^{a+D}-s=q^D(q^a-s)+s(q^D-1)
$$
shows that the second summand has exactly binary valuation $r$:
the left side has larger valuation while the first summand has valuation
$r$. Thus $C=(q^D-1)/2^r$ is a positive odd integer. It is prime to $q$,
as are both banks. Dividing the identity by $2^r$ proves the edge equation
with $K=r'-r$. All numbers are ordinary positive integers.

For $s=1$ suppose there were an infinite path starting at $a_0$. Let
$$
B_n=\sum_{i<n}K_i,\quad a_n=a_0+\sum_{i<n}D_i,
\quad r_i=r_0+B_i.
$$
The floor $C_i\le2^{.951K_i}$ and $q^{D_i}=2^{r_i}C_i+1$ imply
$$
D_i\log_2q\le r_i+.951K_i+1.
$$
Since every $K_i\ge1$, one has $n\le B_n$ and
$\sum_{i<n}B_i\le B_n^2$. Summing yields
$$
a_n\le a_0+\frac{B_n^2+(r_0+1.951)B_n}{\log_2q}.       \tag{1}
$$
For $q=3$, elementary factorization gives $r(a)=1$ when $a$ is odd,
and $r(a)=2+v_2(a)$ when $a$ is even. For $q=5$ it gives
$r(a)=2+v_2(a)$ for every $a$. To see the even case directly, repeatedly
factor $q^{2b}-1=(q^b-1)(q^b+1)$: the first doubling contributes
$v_2(q+1)$ and each further doubling contributes one. For odd $a$,
$(q^a-1)/(q-1)$ is odd. Consequently, in both cases
$r(a)\le2+\log_2a$, whence
$$
a_n\ge2^{r_0+B_n-2}.                                  \tag{2}
$$
As $B_n\ge n\to\infty$, (2) contradicts (1), because an exponential
function eventually exceeds that fixed quadratic. This proves finite
length for every fixed starting exponent. No growth-envelope hypothesis
is needed.

For $q=3,s=-1$, $v_2(3^a+1)=1$ for even $a$ and $2$ for odd $a$.
These follow respectively modulo $8$. A strictly increasing sequence of
these valuations has at most one edge; that edge has $K=1$.

## Scope and failed relaxation

This result uses the aligned rule $a_{i+1}=a_i+D_i$ essentially.
It does not extend to arbitrary edges between the same banks. For example
$$
2^4\cdot1=3^2\cdot1+7,\qquad 7^{1000}\le2^{951\cdot4},
$$
is a legal native edge with both exponent floors at least two. The only
representations $m(a)=1$ are $a=1,2$. For odd $a$, valuation one forces
$3^a-1=2$. For even $a$, the two even factors
$3^{a/2}-1$ and $3^{a/2}+1$ can both be powers of two only when they
are $2,4$, giving $a=2$. Neither pair of representations of the edge
satisfies $a_{i+1}=a_i+2$.

Thus recognizing family membership does not establish the parameter
invariant. The counterexample repeated forever has bounded $K$ and is
not a growing-clock counterexample. Natural-five uses units modulo ten;
its analogous finite-length proof is an algebraic control only.

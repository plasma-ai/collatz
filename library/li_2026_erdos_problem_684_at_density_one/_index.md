---
name: li_2026_erdos_problem_684_at_density_one
title: "Li (2026): Small-prime Parts of Binomial Coefficients and Gaussian Fluctuations"
desc: |
  For almost all n, the part of binom(n, k) made of primes at most k first
  exceeds n^c at k = (c/(1 - gamma) + o(1)) log n, and its logarithm, a
  weighted count of Kummer carries, has Gaussian fluctuations. Context and a
  possible technique for the carry statistics of L541's Kummer carry ledger;
  not consumed.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-16T00:44:01Z
---

# Li (2026): Small-prime Parts of Binomial Coefficients and Gaussian Fluctuations

[[_index|..]]

[[li_2026_erdos_problem_684_at_density_one/corollary_1_2|corollary_1_2]]: For almost all positive integers n, the least k at which the part of n
choose k made of primes at most k exceeds n^2 is (2/(1 - gamma) + o(1))
log n, that is 4.7305... log n; at density one, not at every n.

[[li_2026_erdos_problem_684_at_density_one/proposition_5_3|proposition_5_3]]: For fixed A, delta > 0, all but o(X) integers n in [X, 2X) satisfy
|log u(n,k) - (1 - gamma)k| <= delta log X simultaneously for every integer
k up to A log X, with a quantitative count of exceptions around the mean
m(k).

[[li_2026_erdos_problem_684_at_density_one/theorem_1_1|theorem_1_1]]: For each fixed c > 0, the least k at which the part of n choose k made of
primes at most k exceeds n^c is (c/(1 - gamma) + o(1)) log n for all n
outside a set of natural density zero; a normal-order result, not a bound
at every n.

[[li_2026_erdos_problem_684_at_density_one/theorem_1_3|theorem_1_3]]: For n uniform in [X, 2X) and k tending to infinity with k at most A log X,
log u(n,k) minus its complete-residue mean, divided by the square root of
V(k) ~ (2 - log(2 pi)) k log k, tends to a standard normal law.

***

Eric Li, *Erdős Problem 684 at Density One: Small-prime Parts of Binomial
Coefficients and Gaussian Fluctuations*. arXiv:2606.08216v1 (6 June 2026),
doi:10.48550/arXiv.2606.08216. The arXiv record names arXiv's non-exclusive
distribution license (arXiv:2606.08216), every other right reserved.
The acknowledgements (p. 18) record the use of OpenAI's ChatGPT in preparing
the manuscript, the author taking full responsibility for the accuracy of its
final contents.

**Reading scope.** The definitions, theorem statements, proof structure,
labels and page locators below were checked against the page images of the v1
PDF, whose printed and physical page numbers coincide. This is claims checking
and a proof map, not proof verification.

## Small-prime part and carry representation

For $0\leq k\leq n$, Li defines

$$
u(n,k):=\prod_{p\leq k}p^{\nu_p\binom nk},
$$

the largest divisor of $\binom nk$ supported on primes at most $k$, and, for
fixed $c>0$,

$$
f_c(n):=\min\{0\leq k\leq n:u(n,k)>n^c\},
$$

with $f_c(n)=\infty$ if the set is empty (Section 1, printed/physical pp. 1--2).
Kummer's theorem is used in the exact residue form

$$
\nu_p\binom nk
=\sum_{a\geq1}\mathbf 1_{[n]_{p^a}<[k]_{p^a}},
\qquad
U_k(n):=\log u(n,k)
=\sum_{p\leq k}\sum_{a\geq1}(\log p)
  \mathbf 1_{[n]_{p^a}<[k]_{p^a}},
$$

where $[x]_q$ is the least nonnegative residue modulo $q$ (equation (1.1),
printed/physical p. 3; Lemma 2.2 and its proof, p. 4). Thus divisibility by a
fixed prime is encoded by the occurrence of at least one carry level $p^a$.

Complete-residue averaging gives

$$
m(k):=\sum_{p\leq k}\log p\sum_{a\geq1}\frac{[k]_{p^a}}{p^a}
=k\sum_{p\leq k}\frac{\log p}{p-1}-\log k!
=(1-\gamma)k+o(k),
$$

as $k\to\infty$, and, for each fixed $A>0$,
$\sup_{1\leq k\leq AL}|m(k)-(1-\gamma)k|=o_A(L)$ as $L\to\infty$, used with
$L=\log X$ (Lemma 2.3, printed/physical p. 5). The cancellation between the
two terms of order $k\log k$ produces the constant $1-\gamma$.

## Concentration and first crossing

Proposition 5.3 (printed/physical pp. 10--11) proves that, for fixed $A>0$ and
$\delta>0$,

$$
\#\left\{X\leq n<2X:
\sup_{1\leq k\leq A\log X}
|U_k(n)-(1-\gamma)k|>\delta\log X\right\}=o_{A,\delta}(X).
$$

The estimate is simultaneous in every integer $k$ in the logarithmic window,
but only outside an exceptional set of $n$ of density zero. Lemma 3.1
(printed/physical pp. 6--7) supplies one part of that set: its proof discards
every $n$ with $p^a\mid n-b$ for some prime $p\leq A\log X$, some
$0\leq b\leq A\log X$ and some prime power $p^a\in(X^{1/10},2X]$. The other
part, $O_{A,\delta}(X(\log\log X)^2/\log X)$ integers, comes from the
fourth-moment bound of Lemmas 5.1 and 5.2 and Markov's inequality (p. 11).

Theorem 1.1 (printed/physical p. 2; proof in Section 6, pp. 11--12) consequently
shows, for each fixed $c>0$,

$$
f_c(n)=\left(\frac{c}{1-\gamma}+o(1)\right)\log n
$$

for almost all positive integers $n$. Corollary 1.2 (p. 2) specializes this to
$c=2$:

$$
f_2(n)=\left(\frac{2}{1-\gamma}+o(1)\right)\log n
=(4.730544237\ldots+o(1))\log n
$$

for almost all $n$. This is a normal-order result, not a worst-case bound.

## Gaussian fluctuations

For fixed $A>0$, $n$ uniform on $\mathcal I_X=[X,2X)\cap\mathbb Z$ and an
integer-valued $k=k(X)\to\infty$ with $k\leq A\log X$, set

$$
\alpha_p(k)=\frac{[k]_p}{p},\qquad
V(k)=\sum_{p\leq k}(\log p)^2\alpha_p(k)(1-\alpha_p(k)).
$$

Theorem 1.3 (printed/physical p. 3; proof on pp. 17--18) proves

$$
V(k)=(2-\log(2\pi)+o(1))k\log k,
\qquad
\frac{U_k(n)-m(k)}{\sqrt{V(k)}}\Rightarrow\mathcal N(0,1),
$$

together with
$\mathbb E_XU_k(n)=m(k)+o(\sqrt{V(k)})$,
$\operatorname{Var}_X(U_k(n))\sim V(k)$, and the corresponding fully
standardized central limit theorem. The variance asymptotic is Lemma 7.1
(pp. 13--14), the prime-level central limit theorem is Lemma 7.2 (pp. 14--15),
and the $L^2$-negligibility of the centered higher-prime-power contribution is
Lemma 7.3 (pp. 15--17). Higher powers remain necessary in the mean; only after
centering do the prime levels alone govern the Gaussian scale.

**Results.**

- [[li_2026_erdos_problem_684_at_density_one/theorem_1_1|Theorem 1.1]]
  (p. 2): $f_c(n)=(c/(1-\gamma)+o(1))\log n$ for almost all $n$, each fixed
  $c>0$.
- [[li_2026_erdos_problem_684_at_density_one/corollary_1_2|Corollary 1.2]]
  (p. 2): the case $c=2$.
- [[li_2026_erdos_problem_684_at_density_one/theorem_1_3|Theorem 1.3]]
  (p. 3): Gaussian fluctuations of $U_k(n)$ for $k\to\infty$ with
  $k\le A\log X$.
- [[li_2026_erdos_problem_684_at_density_one/proposition_5_3|Proposition 5.3]]
  (pp. 10--11): uniform concentration of $U_k(n)$ about $(1-\gamma)k$.

**Source artifact.** [arXiv:2606.08216v1](https://arxiv.org/abs/2606.08216v1),
submitted and dated 2026-06-06.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.**
[[../wiki/theory/g2_divergence/L541_saturation_ledger_and_dfa/_index|L541's Kummer carry ledger]]
counts, at each odd step of the 3x+1 map, the binary carries c in the addition
2x + (x+1) = 3x+1, and its clause (b), open there, is a Cesàro upper bound on
s_2(x_i) - c_i along an orbit of bounded depth. By Kummer's theorem that carry
count is the 2-adic valuation of the binomial coefficient binom(3x+1, x+1).
This paper's residue-indicator form of Kummer's theorem, its complete-residue
mean, and its central limit theorem for carry counts summed over many primes,
proved by comparison with independent Bernoulli variables through the Chinese
remainder theorem, are a possible technique for carry statistics in a
stochastic digit model. That is context, not a consumed result: the paper
averages over n uniform in [X, 2X), discards a set of density zero, takes
k at most A log X and sums over every prime p at most k, while the ledger needs
the single base 2 along one orbit, where an average over n says nothing; no
statement of the paper bears on clause (b). No claim or lead cites the source.

---
name: theory/models_computation/tao_power_rate/L14145_continuation_at_a_fixed_odd_count
desc: |
  On each allowed slice of the odd count, every continuation
  through length 28m/87 has probability 2^(-ell+o(m)). The
  two-sided estimate allows progressions of step 3^K for bounded K.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1).
id: L14145
statement: |
  Assume the finite-place rational Subspace Theorem at infinity, 2 and 3.
  On positive integers take T(2v)=v, T(2v+1)=3v+2. Let w_j(x) list
  the parities of T^i x for 0<=i<j in order, with one for odd,
  and let J_j(x) be their sum. Put lambda=log_3 2. For each fixed
  K_0>=0 take integers m,x_0>=1 and 0<=K<=K_0. Put x=x_0+3^K u
  with u uniform on the integers 0<=u<2^m. For K=0 this is the
  uniform interval [x_0,x_0+2^m). As m tends to infinity, given
  J_m(x)=k, the probability of w_ell(T^m x)=w lies between
  2^(-ell-o(m)) and 2^(-ell+o(m)) uniformly in x_0, K, integers
  floor(m/2)<=k<=ceil(lambda m), integers 0<=ell<=28m/87 and
  all binary words w of length ell. The errors depend only on K_0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14145_continuation_at_a_fixed_odd_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14145_continuation_at_a_fixed_odd_count/_proof|_proof]]: Choose a bias whose mean is within one of the required count.
Use the two-sided count of continuations on the progression
and divide by the size of the whole slice.

***

**Every prescribed word through length $28m/87$ occurs after
each of the stated odd counts, with the fair exponential rate.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
On positive integers use $T(2v)=v$, $T(2v+1)=3v+2$.
Let $w_j(x)$ be the ordered parities of $x,Tx,\ldots,T^{j-1}x$,
with one for odd, and let $J_j(x)$ be their sum. Take $w_0$ empty.
Put $\lambda=\log_3 2$.

Fix $K_0\ge0$. For integers $m,x_0\ge1$ and $0\le K\le K_0$
take $x=x_0+3^Ku$ with $u$ uniform on the integers $0\le u<2^m$.
In particular $K=0$ gives the uniform interval $[x_0,x_0+2^m)$.
As $m\to\infty$,
$$
 2^{-\ell-o(m)}\le
 \Pr(w_\ell(T^mx)=w\mid J_m(x)=k)
 \le 2^{-\ell+o(m)}
$$
uniformly in $x_0,K$, integers
$\lfloor m/2\rfloor\le k\le\lceil\lambda m\rceil$,
integers $0\le\ell\le28m/87$ and $w\in\{0,1\}^\ell$.
The error bounds depend only on $K_0$.

## What it says

The lower bound applies even to the least frequent word.
The count can be the integer just above $\lambda m$ or,
for odd $m$, the integer just below $m/2$.

## What it does not give

The logarithmic error gives no relative asymptotic over the
whole range. The proof of the lower bound uses bounded $K$
and does not cover additional ballot constraints. It gives no
effective error threshold.

## What was on file and what is new

L13841 and L13844 in the ledger give entropy estimates for
future parity intervals. Here the estimates bound each individual
word from both sides after conditioning on one exact count.

## Standing

Proved at tier 0 on the stated input. This is
`theorem_e_long_parity_words` (3)(b) in
`paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
derives the conditional bounds from the paper's count of starts
with a prescribed continuation.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
is checked at statement level. Over $\mathbb Q$ at the three
specified places it gives separation for a fixed number of
blocks in `lem_rate_separation`. The two orders of the primes
are needed for the binary upper and ternary lower bounds.

## How to verify

Run `python3 paper/checks/check_rates.py` for the finite digit
bound and matching margins. Check the low ternary digits fixed
in each addition in `thm_rate_every`, then check the distance
of both endpoint counts from the chosen binomial mean.

## Roadmap

The two bounds cover all words and both rounded endpoints.

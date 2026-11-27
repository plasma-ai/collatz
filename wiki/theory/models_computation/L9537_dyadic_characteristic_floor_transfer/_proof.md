---
name: theory/models_computation/L9537_dyadic_characteristic_floor_transfer/_proof
desc: "Author-recorded proof of L9537, including its hypotheses, exact scope and limitations."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9537_dyadic_characteristic_floor_transfer/_proof

***

**Verification record.** Author-recorded proof, tier 0; no independent examination or formal verification.

## Standard-word interface

The classical standard-prefix fact is imported at its published-source
standing from
[[../library/lothaire_2002_algebraic_combinatorics_words/proposition_2_2_24|Lothaire, Proposition 2.2.24]]:
for $n\ge1$, $S_n$ is a prefix of $C_\alpha$. Here the directive first
entry is $a_1-1$, not $a_1$. The exceptional initializer $S_0=A$ need not
be a characteristic prefix. This is a word identity, not an arithmetic
floor theorem.

The recursion gives that $S_nS_{n-1}$ and $S_{n-1}S_n$ agree except in
their final two symbols, which are $AB$ and $BA$. Inductively strip the
common $a_n$ copies of $S_{n-1}$ and apply the previous case; the base
pair is $B,BA$. It follows that $S_n^2$ is a prefix of $S_{n+2}$ for
$n\ge3$. If $a_{n+1}\ge2$ this is immediate. Otherwise
$S_{n+1}=S_nS_{n-1}$, and the common-prefix identity ensures that
$S_{n-1}S_n$ begins with $S_n$, since $q_{n-1}\ge2$.
Also $S_n^j$ is a prefix of $S_{n+1}$ whenever $j\le a_{n+1}$.

## Floor transfer

Let $f_n=\log_2\mu(S_n)$. A prefix floor is inherited without loss.
For $a_n\ge2$, the largest dyadic $j\le a_n$ has $j-1\ge a_n/4$, while
$q_n\le3a_nq_{n-1}/2$. Hence DP gives $f_n\ge\eta q_n/6$ eventually.
If $a_n=1$ but $a_{n-1}\ge2$, inherit the preceding bound and use
$q_n<2q_{n-1}$ to obtain $f_n\ge\eta q_n/12$. If both are one, then
$S_{n-2}^2$ is a prefix of $S_n$ and $q_n<3q_{n-2}$, yielding the stronger
$f_n>\eta q_n/3$. All finite initial exceptions can be absorbed in the
threshold, so $f_n\ge\eta q_n/12$ eventually.

Choose $q_n\le k<q_{n+1}$. If $k<2q_n$, then $S_n$ is a prefix of $h_k$
and $\log_2\mu(h_k)\ge\eta k/24$. Otherwise the largest dyadic
$j\le k/q_n$ satisfies $j\le a_{n+1}$ and $(j-1)q_n>k/4$; the prefix
$S_n^j$ yields the stronger bound. This proves the stated characteristic
floor. Apply L9533 and L9535 for the all-factor conclusion. Conversely,
an exponential all-factor floor applies directly at length $jq_n$ to
every critical power in DP, and is at least the required exponent
proportional to $(j-1)q_n$.

The proof retains the order of each concatenation; the word
$BC_\alpha$ keeps its separate initial $B$. It makes no same-source
commutation assumption and does not assert a positive charge at every
continued-fraction transition.

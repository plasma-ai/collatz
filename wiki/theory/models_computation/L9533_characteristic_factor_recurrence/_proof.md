---
name: theory/models_computation/L9533_characteristic_factor_recurrence/_proof
desc: "Author-recorded proof of L9533, including its hypotheses, exact scope and limitations."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-11-27T16:49:02Z
---

# theory/models_computation/L9533_characteristic_factor_recurrence/_proof

***

**Verification record.** Author-recorded proof, tier 0; no independent examination. The card's `lean:` field names the kernel formalization of the statement.

## Proof

For a finite circular set $E_N=\{0,\alpha,\ldots,(N-1)\alpha\}$, the new
point $N\alpha$ lies in a longest gap. Suppose otherwise and choose a longest
open gap $J$. Its backward translate by $\alpha$ has no old point in its
interior: the forward image of such a point would be an old point or
$N\alpha$, neither of which is in $J$. If neither endpoint of $J$ is zero,
the translated endpoints are old points with indices reduced by one, so
this is another longest gap. Repeat until an endpoint is zero. The next
translate has one old endpoint and the new endpoint $-\alpha$, but still
no old point inside. It lies strictly inside an old gap of larger length,
a contradiction. The case $N=1$ is immediate.

Reflection $x\mapsto(N-1)\alpha-x$ preserves $E_N$ and exchanges its next
and preceding points. Thus the preceding point also lies in a longest gap.
Apply this fact to $P_k=\{-j\alpha:0\le j\le k\}$: its preceding point is
$\alpha$, which is not a boundary. Its coding is exactly $h_k$.

If a phase cell $I$ has length $\ell$, every collection of $N$ consecutive
starts hits it exactly when the translates $I-j\alpha$, $0\le j<N$,
cover the circle. They cover exactly when the largest circular gap of
$\{j\alpha:0\le j<N\}$ is at most $\ell$. This includes equality for
either consistent half-open convention. For a longest cell of $P_k$ take
$N=k+1$: reflection preserves its gap lengths. The factor window has
$N+k-1=2k$ letters. This proves the claim for every phase and both boundary
codings.

## Arithmetic scope and evidence

This is a rotation theorem; it asserts no survivor floor. At
$\alpha=\log_2(3)-1$, identify $0=A$, $1=B$. The anchored native word is
$B C_\alpha$, with its initial $B$ separate from every standard-word
recursion. Nothing permits restarting that prefix at a new source.

The [local evidence](evidence/_index.md) checks every phase cell through
length 665 and the exact covers and both boundary words at the stated
characteristic scales. The proof does not use a bound on partial quotients.

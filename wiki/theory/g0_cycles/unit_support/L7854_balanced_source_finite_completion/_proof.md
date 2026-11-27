---
name: theory/g0_cycles/unit_support/L7854_balanced_source_finite_completion/_proof
desc: |
  Self-contained author proof with its exact scope and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7854_balanced_source_finite_completion/_proof

***

The ordinary path is

\[
65\to49\to37\to7\to11\to17\to13\to5\to1.
\]

For the eight selected edges the exponents are
$2;1,1,2;1,1,2;3$, hence $E=13$. Each displayed edge satisfies
$3n+1=2^e y$ with positive odd $n,y$ and $3\nmid n$. The product ratio is

\[
 (49/65)(13/7)^2(5/13)=1.
\]

Direct multiplication gives $1447891445$ for both products, but $65$
occurs among inputs and not among outputs. The multisets are different.

The initial pair parameters, with the universal seed, are
$C_0=\{1,2,3,8,21,33,39,51,195\}$. Four completions give the other
members of the claimed set:

\[
 \Phi(33,39)=220,\quad \Phi(39,51)=169,\quad
 \Phi(39,195)=49,\quad \Phi(169,195)=1274.
\]

The finite remaining obligation is to check all $\binom{13}{2}=78$
unordered pairs in the claimed set: whenever $(b-a)\mid a(b+1)$, the
quotient belongs to the set. The retained executable certificate performs
this exhaustive check using integer division, separately from the discovery
iteration. It also verifies every derivation parent and factors every
$t(t+1)$. This proves equality with the least completion closure.

For rank, the seed coordinates generate independent primes $2,3$. The
coordinates $21,22,33,34,39$ then successively generate primes
$7,11$ (already present again through $33$), $17,13$ after dividing by
$2,3$; coordinate $50=49+1$ supplies $5$. These are seven independent
rational prime directions and exhaust the support, so the coordinate rank
is exactly seven. Each pair supplies the solutions with first coordinate
$-t,t+1,-1/t,1/(t+1),t/(t+1),(t+1)/t$. Different positive integer
parameters have disjoint symmetry orbits: each has a unique negative integer
member $-t$ except that $t=1$ has a three-element orbit. Thus the count is
$6\cdot13-3=75$. The symmetry formula gives pair rank fourteen.

The proposed quantitative consumer would require more than $2^{120}$
solutions at this rank. The exact finite closure supplies only $75$.
This numerical comparison does not assume the consumer's theorem.

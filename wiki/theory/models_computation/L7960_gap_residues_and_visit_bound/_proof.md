---
name: theory/models_computation/L7960_gap_residues_and_visit_bound/_proof
desc: Native signed-digit residues and the conditional visit-count proof.
tags: []
sources: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:45:00Z
---

# theory/models_computation/L7960_gap_residues_and_visit_bound/_proof

***

This is an author-recorded proof of
[[theory/models_computation/L7960_gap_residues_and_visit_bound/_index|L7960]].
The asymptotic visit bound in its hypothesis is open.

## Exact survivor residues

Write each native step as

$$
d_i=(2^{e_i}d_{i-1}+\delta_i)/3.
$$

At $A$, $\delta_i=0$ and the input must be divisible by three. At $B$,
the correction for input residues $0,1,2$ is respectively $0,-1,1$.
Telescoping gives

$$
3^j d_j=2^{s_j}d_0+
\sum_{i=1}^j\delta_i3^{i-1}2^{s_j-s_i}.
$$

Thus survival through $k$ steps requires

$$
d_0\equiv-\sum_{i:e_i=2}\delta_i3^{i-1}2^{-s_i}\pmod{3^k}.
$$

Conversely, suppose this congruence holds for a chosen signed correction
vector. After the first $j-1$ native steps, the telescoping identity gives
$d_{j-1}\equiv-\delta_j2^{-e_j}\pmod3$. At $A$ this is precisely
the divisibility guard. At $B$, $4\equiv1\pmod3$, so the residue
selects exactly the proposed correction. Induction proves native survival.
The argument applies on integers or on $\mathbb Z_3$; positivity is an
additional ordinary-integer condition, preserved by both native maps.

If two vectors first differ at position $i$, the difference of their
sums has 3-adic valuation $i-1$, since the first differing digit is one
of $\pm1,\pm2$. They cannot agree modulo $3^k$. This proves the
direct-sum formula and the exact cardinality $3^b$.

## Count states with a future window

Let $\alpha=\log_2 3-1$ and $k=\lceil\log_3(M+1)\rceil$, so
$M<3^k$. There are exactly $k+1$ critical length-$k$ factors: the
rotation partition has $k+1$ distinct boundary points. Each has at most
$\alpha k+1$ letters $B$. The union $U_k(M)$ of their native domains
in $\{1,\ldots,M\}$ therefore satisfies

$$
|U_k(M)|\le(k+1)3^{\alpha k+1}.
$$

Each residue class contributes at most one integer because $M<3^k$.
On a confined path $d_0,\ldots,d_n$, each index $i\le n-k$ has an
actual length-$k$ future driver, so $d_i\in U_k(M)$. If each integer
is visited at most $V(M)$ times on this one path, then

$$
n-k+1\le V(M)|U_k(M)|.
$$

For $n<k$ the claimed bound is immediate. Maximizing over confined paths,
whose lengths are finite by
[[theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/_index|L7959]],
proves the displayed bound for $T(M)$.

This counts actual states of one ordinary-integer trajectory. It does not
align unrelated phase fibres or infer a least positive input from density.

## Conditional termination

For fixed $c\ge0$, a bound $V(M)=O((\log(M+1))^c)$ would imply

$$
T(M)=O\bigl(M^\alpha(\log(M+1))^{c+1}\bigr)=o(M),
\qquad 0<\alpha<1.
$$

The normalized increment identity in L7959 gives
$d_j<2d_0+2j/3$. Taking $M=4d_0$ for sufficiently large $d_0$,
a path of $T(M)+1$ steps would remain in the box, contradicting the
definition of $T(M)$. This proves the claimed uniform polynomial survival
bound. The finitely many smaller inputs are handled uniformly over phase
by choosing one larger box satisfying the same inequality. It follows that
no infinite positive critical gap trajectory could exist under this
hypothesis.

More generally a polynomial visit bound of exponent strictly less than
$1-\alpha$ suffices for termination. A bound $H(M)$ on the separation
of any two equal states implies $V(M)\le\lfloor H(M)\rfloor+1$.
None of these visit or separation estimates is proved here.

The conditional exponent $\alpha$ is not a logarithmic bound and does
not improve the existing exponent for full native restricted paths. Its
possible new consequence is qualitative gap termination. All-wide
coverage and the forward FAST input remain separate.

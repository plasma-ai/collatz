---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/source_surgery
title: "Local source surgery and changed reset histories"
desc: "A late prefix-preserving pullback cannot make a smaller positive source, and the known reset's eleven-letter input cylinder always loses its original minimum."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Local source surgery and changed reset histories

***

These author-recorded arguments constrain specific constructions in the
[paid-source sketch](_index.md). They do not exclude an ordinary coasting
orbit or an arbitrary nonlocal output history.

## The unchanged-prefix obstruction

For odd $q>1,c$, a fixed word of length $r$ gives
$2^rT_w(z)=q^Oz+C_w$. Since $q^O$ is odd, two ordinary sources
following that word satisfy $2^r\mid m-n$. In fact, for distinct
sources the length of their common initial parity prefix is exactly
$v_2(m-n)$, by the parity-residue bijection.

Fix an ordinary positive $n$, and put $B=\operatorname{bitlength}(n)$.
If $0<m<n$ and $r\ge B$, then $0<n-m<2^r$, a contradiction.
Therefore a construction that keeps the original history through
$t-h$ and changes only the final $h$ letters cannot pull back to a
positive source $m<n$ once $t-h\ge B$.

Along coasting cuts with $\log x_t/t\to0$, every final window
$h\le C\log x_t+C$ has $t-h\ge B$ eventually. The same conclusion
holds for any $h=o(t)$. This rules out local late-window source surgery.
It does not cover paid sources larger in ordinary numerical value, or
histories that already disagree near the original source.

The fixed bound $n<2^B$ is the ordinary-source input. The
[[theory/g2_divergence/L4541_formal_polynomial_h2_tape/_index|formal forced-bit tape]]
uses changing finite representatives and has infinitely many source bits;
it violates none of these congruences. Signed ternary and positive quinary
maps satisfy the same prefix proof. After the last bit, the actual source
residue is constant, but $q^O$ and $C_w$ remain unbounded variables.
No positive-three growth inequality follows from this observation alone.

The evidence retains the original carry equation at all tested cuts of
six fixed sources on each of the three maps, and checks 597 endpoint
pullbacks. This finite test supports the stated controls; the congruence
proof supplies the universal local obstruction.

## The entire known reset cylinder loses its minimum

The input word `11011011000` has residue 507 modulo 2048, six odd
letters, and endpoint 181 at source 507. Thus, for every $k\ge0$,

$$
n=507+2048k,\qquad (u(n),d(n))=(127+512k,2),\qquad
x_{11}=181+729k.
$$

If $k$ is even, $x_{11}$ is odd and
$u(x_{11})\le(182+729k)/2<127+512k$.
If $k$ is odd, $x_{11}$ is even and
$u(x_{12})\le x_{12}+1=(183+729k)/2<127+512k$.
Every member of this whole cylinder loses the original lexicographic
minimum by time 12, regardless of the output continuation.

In particular the fixed-history family $507+2^{57}k$ loses it at time
11. The retained 32-lift test checks both this loss and
$3y_{56}-x_{11}-2=3^6(3^{29}-2^{46})k$.
The family $2555+4096k$ changes the following input parity but keeps
the fatal eleven-letter prefix; the theorem already excludes its use
as a divergent H2 minimum.

For the signed map the reflected positive sources are
$-507+2048\ell$, $\ell\ge1$, with endpoint $-181+729\ell$.
Using the native coordinate $z-1$ yields the same loss by time 12.
For positive five the word instead has residue 1897 and endpoint 14476.
The large-source contraction used above would require $5^6<2^{10}$,
which is false. Seven of the eight retained quinary lifts keep their
native order through time 12. This comparison distinguishes three from
five, without furnishing a positive-versus-negative-three exclusion.

## An earlier history change and its exact limit

Keep only the nine input letters and eight output letters reaching
the entrance of the [known reset](merger_hits.md). For each fixed pair

$$
n=507+512k,\qquad m=(n-1)/2,\qquad
(x_9,y_8)=(724+729k,728+729k),
$$

the entrance is $y_8=x_9+4$. Allow both later histories to be their
actual continuations. This changes the early source and avoids the
eleven-letter obstruction; it is not a final-window surgery.

The exact first test covers $0\le k<1024$. Thirty sources retain their
original minimum beyond their bit length. For each such source, compute
the output orbit to its first repeated state and examine every post-bit
input cut before the first loss of the original minimum. None shares a
value with that complete output future, and none hits the
[[theory/g2_divergence/L9337_paid_merger_cylinder/_index|L9337 merger cylinder]].
The check fails if either finite cap is reached, so an incomplete search
cannot count as a no-hit result.

This is a finite failure, not a universal no-return theorem. The open
step is an occurrence law for the two actual fixed histories, retaining
both source carries. Enlarging the sample alone would not prove such a
law. The alternative of arbitrary early disagreement remains outside
the local obstruction, without an unbounded supplier supplied here.

All literal sources, words and test domains are specified by
`util/boundary_models.py` and `util/paired_models.py` under the
[evidence owner](evidence/_index.md).

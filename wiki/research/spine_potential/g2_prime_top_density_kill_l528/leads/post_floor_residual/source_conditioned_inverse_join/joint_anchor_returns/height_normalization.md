---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns/height_normalization
desc: "Bounded physical source height gives a finite integer pool after a strict binary boundary; late-depth gain assertions remain no-divergence statements, not a prerequisite against direct constructions."
tags: []
sources: []
created: 2026-10-26T22:10:27Z
updated: 2026-10-26T22:10:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns/height_normalization

***

Use \(L_t(n)=T^t(n)/(3^{O_t(n)}/2^t)\) and
\(L(n)=\lim_tL_t(n)\), allowing infinity.

## Finite completion and minimum representatives

A positive integer orbit that repeats is eventually periodic.
A positive \(+1\) cycle of length \(p\), odd count \(q\), and
carry \(C>0\) satisfies
\[
 (2^p-3^q)x=C.
\]
It has multiplier below one, so \(L_t\) tends to infinity.
If the orbit never repeats, distinct positive integer values tend
to infinity.
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the reciprocal sum]]
on every such prefix uniformly. The product defining \(L_t/n\)
therefore converges. For this multiplier-three map,
\[
 L(n)<\infty\quad\Longleftrightarrow\quad
 T^t(n)\longrightarrow\infty.                    \tag{1}
\]
The reverse implication has not been established here for
\(5x+1\); L6000's compression argument is multiplier specific.

Since \(L(n)\geq n\), a joining class with a finite-completion
member has only finitely many sources of completion at most that
member's completion. Its minimum completion, and the smallest
integer source at that minimum, therefore exist.
A head with relative clock \(\gamma\) gives
\(L(y)=L(n)/\gamma\). Forcing either a strict gain or a smaller
equal-clock source on every such minimum representative is
equivalent to absence of divergent orbits. This is a scope
statement, not a proof that such a construction is impossible.

## Canonical source height

For a real bound \(L\geq1\), let \(W_L(N)\) be the length-\(N\)
words whose canonical positive realizer \(r\), \(1\leq r<2^N\),
satisfies \(L_N(r)\leq L\). Their physical height is
\[
 2^Nq_w/3^{O_w}=r+C_w/3^{O_w}.
\]
When \(2^N>L\), identifying words with their canonical realizers
gives the exact set
\[
 W_L(N)=\{1\leq r\leq\lfloor L\rfloor:L_N(r)\leq L\}. \tag{2}
\]
The strict binary bound matters. At \(L=2,N=1\), source 2 has
\(L_1(2)=2\) but canonical residue zero, which \(W_L\) excludes.

Let \(E_L=\{r\in\mathbb Z_{>0}:L(r)\leq L\}\).
Define \(N_0(L)\) as the maximum of the first times
\(L_N(r)>L\), over integers \(r\leq\lfloor L\rfloor\) for which
\(L(r)>L\), with empty maximum zero. Every such exit exists
by monotonicity; there are only finitely many sources. Thus
\(N_0(L)<\infty\) unconditionally, without an effective bound
supplied by this argument. The definition includes any divergent
source whose finite completion exceeds \(L\).

For \(N\geq N_0(L)\) and \(2^N>L\), (2) is exactly \(E_L\).
A fully guarded strict improvement from a member has
\(y<L_N(r)\leq L\) and
\(L(y)=L(r)/\gamma<L(r)\), so \(y\in E_L\).
If every member had a strict improvement, minimizing completion
in this finite set would contradict it. Consequently the late-depth
uniform improvement assertion is equivalent to \(E_L=\varnothing\).
The empty candidate head, of clock one and carry zero, is allowed
and respects the same argument.

This does not mean that a direct construction must know it is
beyond \(N_0(L)\). At \(L=2,N=2\), the only member of \(W_L(N)\)
is source 1, word \(10\), endpoint 1, clock \(3/4\).
Its empty head strictly improves it. Yet the first height-two
exit times of sources 1 and 2 are five and two, so \(N_0(2)=5\).
A nonempty uniform improvement instance thus holds before that
depth. An unspecified quantitative bound on \(N_0(L)\) has not
been proved equivalent to the Collatz conjecture.

The remaining input is the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns/_index|guarded source construction]],
not the already proved finiteness of this exit depth. Likewise
an upper hazard bound or finite expected count need not exclude
one deterministic first arrival; no all-source no-arrival theorem
follows from those quantities alone.

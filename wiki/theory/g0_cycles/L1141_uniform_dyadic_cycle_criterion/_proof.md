---
name: theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/_proof
desc: "Proof of the dyadic criterion using the exact numerator window, L328, and the complete ten-word exception set."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T15:33:02Z
---

# theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/_proof

Use the notation of [[theory/g0_cycles/L1140_nonnegative_carry_closure/_proof|the
canonical-carry proof]]. Its elementary implications give

\[
 (\forall i,\ r_i<M/4)\Longrightarrow
 (\forall i,\ r_i<M/2)\Longrightarrow
 (\forall i,\ q_i\ge0)\Longrightarrow
 (\forall i,\ q_i=0)\Longrightarrow d\mid\rho_0.
 \tag{1}
\]

Only the reverse implication needs a height bound. The numerator window
in that proof gives, even for the rational cycle,

\[
 x_{\max}\le\frac{2^{N-K}(3^K-2^K)}{2^N-3^K}
      <\frac{(3/2)^K}{1-e^{-\Lambda}},\qquad
 \Lambda=N\ln2-K\ln3>0.
 \tag{2}
\]

Apply [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
measure]] at \((p,q)=(N,K)\). It implies

\[
 \Lambda>\frac{\ln2}{360K^{133/10}},\qquad
 1-e^{-\Lambda}>\frac{\ln2}{720K^{133/10}}.
 \tag{3}
\]

For the second assertion use \(1-e^{-x}\ge x/2\) on \([0,1]\),
and monotonicity beyond 1. Thus

\[
 x_{\max}<\frac{720}{\ln2}K^{133/10}(3/2)^K.
 \tag{4}
\]

For \(K\ge101\), the following exact comparisons suffice:

\[
 \ln2>\frac23+\frac{2}{81}=\frac{56}{81}>\frac{69}{100},
 \qquad
 2^{1010}69^{10}>288000^{10}101^{133},
 \qquad
 2^{10}101^{133}>102^{133}.
 \tag{5}
\]

The logarithm lower bound follows from the positive series for
\(2\operatorname{arctanh}(1/3)\). The last comparison makes
\(2^{10K}/K^{133}\) strictly increasing from \(K=101\), since its
successive ratio is \(2^{10}(K/(K+1))^{133}\), increasing in \(K\).
Consequently

\[
 2^K>\frac{2880}{\ln2}K^{133/10},\qquad
 x_{\max}<3^K/4<M/4.
 \tag{6}
\]

If \(d\mid\rho_0\), recurrence (1) of L1140 and the oddness of
\(d\) imply \(d\mid\rho_i\) at every rotation. The positive
rational states are then positive integers, whose least residues are the
states themselves by (6). This proves the required implication in this
range.

For \(1\le K\le100\), the first window in (2) is below \(M/s\)
whenever

\[
 s(3^K-2^K)<2^K(2^N-3^K).                 \tag{7}
\]

At fixed \(K\) the right side increases with \(N\). Exact integer
arithmetic at the least allowed \(N=\operatorname{bitlength}(3^K)\)
gives only these exceptions:

| Cutoff | Exceptional \((N,K)\) |
| --- | --- |
| \(s=2\) | \((2,1),(8,5)\) |
| \(s=4\) | \((2,1),(5,3),(8,5)\) |

The next \(N\) satisfies (7) at each exceptional \(K\), covering
its entire remaining tail. There are respectively one, two and seven
binary necklaces in those three cells. Exact computation of \(\rho\)
shows that only \((2,1)\), the word \(01\), satisfies \(d\mid\rho\).
The
[[research/g0_cycles/integer_root_arithmetic/evidence/_index|retained checker]]
enumerates every exception and writes its word, numerator and residues to
its disposable output. The inputs and complete checking procedure are in
the corpus; a previous success output is not a premise.

For \(N\ge3\) no exceptional integral word remains. Equations (6)
and (7) prove divisibility implies all residues below \(M/4\), completing
the equivalence with (1). At \(N=2\), the actual trivial cycle has
residues 1 and 2, so the small-residue conditions do fail. Its longer
nonprimitive repetitions satisfy the stated \(N\ge3\) result.

The source qualification on (3) is precisely that of L328, stated on the
claim card. The finite comparisons do not constitute a verification of
that source theorem or an independent review of this proof.

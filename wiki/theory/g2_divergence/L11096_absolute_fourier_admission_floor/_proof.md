---
name: theory/g2_divergence/L11096_absolute_fourier_admission_floor/_proof
title: "Absolute Fourier admission has an exact unit floor \u2014 argument"
desc: "Complete author argument, exact dependencies and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Absolute Fourier admission has an exact unit floor — argument

***

In the difference of two distinct subset sums, let $j$ be the first
different digit. Its summand has 2-adic valuation exactly $tj$, since
$a,M$ are odd; all later terms have valuation at least $t(j+1)$.
The difference cannot be zero modulo $2^{tN}$. This also proves that the
all-zero word is the unique word representing zero.

Expanding the product $F_N$ sums the additive characters of exactly those
subset sums. Character orthogonality at the zero residue gives the first
identity. Triangle inequality gives the unit absolute floor. The omitted
zero-frequency term has magnitude $2^N/Q=(2/b)^N$, giving the second
bound. Thus the absolute error sum cannot tend to zero when $b>2$.
For $b=2$ all residues occur and the main term already equals one.

Iteration of the affine recurrence shows that these subset sums are
precisely the residues modulo $b^N$ admitting $N$ binary steps. Splitting
at the first digit proves the exact recursion. There is at most one
admitted digit since $M$ is odd. No averaging factor appears after this
phase information is retained.

For every fixed finite $N$, the changing positive source $y=b^N$ survives
$N$ all-zero steps. This refutes a uniform finite termination depth over
all positive sources, not termination for each fixed source. For
$M=a-b$, the negative source $-1$ survives forever with all-one digits;
for $(a,b,M)=(3,2,-1)$ the positive source 1 is fixed. Changing $M$ to
$-M$ conjugates the Fourier characters and preserves their absolute
magnitudes. These controls expose the missing use of positive sparse
ordinary arithmetic.

The evidence checks the exact recursion, unchanged source repetitions
and all frequencies for $(a,b,M)=(9,8,1)$ through $N=7$. Its floating
Fourier values only test normalization; orthogonality and the valuation
argument above prove the exact floor. A pointwise cancellation estimate
for one fixed positive integer remains unknown.


**Verification record.** Author-recorded complete argument with the finite checks specified on the shared evidence page. No external theorem, independent review or Lean proof is used beyond the dependencies explicitly named above.

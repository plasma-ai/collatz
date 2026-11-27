---
name: research/g0_cycles/recursive_denominator_targets/marked_source_targets/counting
desc: "A qualified ordinary entropy bound, its repeated-presentation countercontrol, and why neither supplies a selector."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/recursive_denominator_targets/marked_source_targets/counting

***

A residue-count argument does not replace the ordinary-source condition.
The source word itself occupies residue zero. To force a useful target,
a counting proof must exploit that conditioning and the rank requirement.

## Qualified ordinary bound

Assume $H(2^{68})$: every positive integer at most $2^{68}$ converges
to the unit cycle. For a nontrivial ordinary cycle, its minimum satisfies
$m>2^{68}$, and
[[theory/g0_cycles/L46_records_are_rungs/_index|L46's conditional length floor]]
gives $K\ge72057431991$. The complete product identity gives
\[
\log_2 3<\lambda=A/K<\log_2(3+2^{-68})<158497/100000.
\]
It does **not** imply $A=\lceil K\log_2 3\rceil$ for unbounded $K$.

The only external approximation premise used is
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective measure]],
with its published-source qualification: its derivation consumes Rhin's
published proposition, whose proof is not re-derived here. Specializing
$p=A,q=K$ gives $A-K\log_2 3>1/(360K^{133/10})$. Hence
\[
D>\frac{3^K\log2}{360K^{133/10}}
 >\frac{3^K}{520K^{14}}.
\]
For $F(\lambda)=\lambda\log_2\lambda-(\lambda-1)\log_2(\lambda-1)-\log_2 3$,
$F$ is increasing, and exact rational logarithm enclosures give
$F(158497/100000)<-793/10000$. The binomial entropy bound yields
\[
\frac{\binom{A-1}{K-1}}D
 <520K^{14}2^{-0.0793K}<2^{-5700000000}.
\]
For the last comparison, $K_*=72057431991<2^{37}$ and $520<2^{10}$,
so $10+14\cdot37-(793/10000)K_*<-5700000000$; its logarithm
decreases thereafter. The limiting critical exponent is
$-0.0793186127\ldots$, so $-0.0794$ would be an invalid upper bound.
The exact arithmetic is replayed; neither $H(2^{68})$ nor the external
measure is established by that replay.

## Primitive and repeated native regimes differ

The complete primitive binary test in positive determinant cells
$K\le18$, $A<2K$ has $8122$ necklaces and verifies
$\binom{A-1}{K-1}\ge6G$, with equality at $122$.
This finite observation fails for repeated presentations in the retained
class set. In particular
\[
w=(122)^4,\quad t=(113)^4,\quad
(K,A,D,G,c)=(12,20,517135,103427,5),
\]
while $\binom{19}{11}=75582<G$. Both gcds are the entire $103427$,
and the original primitive ranks are $(2,2,23)$ and $(2,1,19)$.

For any fixed positive native word with $A<2K$ and denominator $c$,
repetition gives $G_s=(2^{sA}-3^{sK})/c$, so
\[
\frac{\binom{sA-1}{sK-1}}{G_s}
\le\frac{c\,2^{-sA(1-H(K/A))}}
           {1-(3^K/2^A)^s}\longrightarrow0,
\]
where $H$ is binary entropy. The exponent is negative because
$1/2<K/A<1$. Native forcing and primitive rank stay fixed. Thus
count divided by displayed gcd is not an invariant separation between
rational and ordinary cycles.

A sparse unit language could still contain every ordinary countercycle.
Neither these counts nor a hypothetical entropy deficit for the language
would exclude that possibility without a source-conditioned theorem.
The [complete-source sketch](_index.md) keeps this implication open.

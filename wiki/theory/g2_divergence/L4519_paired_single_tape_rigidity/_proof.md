---
name: theory/g2_divergence/L4519_paired_single_tape_rigidity/_proof
title: "Rational leading ratios on one word-complete paired tape — proof"
desc: "An integral bounded correction gives a deterministic finite machine, whose complete component supplies a full cylinder for prefix rigidity."
tags: []
sources: []
created: 2026-10-27T01:20:00Z
updated: 2026-10-27T01:20:00Z
---

# Rational leading ratios on one word-complete paired tape — proof

***

This proves [[theory/g2_divergence/L4519_paired_single_tape_rigidity/_index|L4519's single-tape conclusion]]
at author standing.

## A finite graph lemma

Consider a finite partial deterministic graph with edge labels zero and
one. A path reading a tape containing every finite binary word eventually
stays in a strongly connected component whose internal graph has both
labels at every vertex.

Indeed, each finite word occurs infinitely often: otherwise the tape
could not contain arbitrarily high powers of that word. A path eventually
stays in one component of the finite condensation graph. Suppose this
component has $S$ vertices and an absent internal labelled edge. Starting
with all $S$ possible vertices, choose one surviving endpoint, append a
path of length at most $S-1$ to an absent edge, and then append its
missing label. Determinism eliminates at least one possible start and
never restores an eliminated start. After at most $S$ repetitions, the
result is unreadable from every vertex while remaining in the component.
Its length is at most $S^2$. Its arbitrarily late occurrences contradict
the surviving path. Completeness follows. Determinism then makes this
component closed under both labels.

## A bounded integer correction

Write $p=243$, $q=128$ and $r=p/q$. The recurrence gives

$$
c(v)=v_0-\frac1q\sum_{j\ge0}(9-e_j)r^{-j-1},
\qquad
v_0-\frac9{115}\le c(v)\le v_0-\frac8{115}.
$$

In particular $c(v)>0$, and similarly $c(w)>0$. The identity
$\mathbb Z[243/128]=\mathbb Z[1/2]$ follows from Bezout's identity
for 243 and 128. For rational $\lambda>0$ choose a positive odd
integer $D$ and $F\in\mathbb Z[X]$ such that $F(r)=D\lambda$.
Let $d=\deg F$ and

$$
h_j=Dw_j-\sum_{i=0}^dF_i v_{j+i}.
$$

These are ordinary integers, and $r^{-j}h_j\to0$ by the assumed
leading ratio. Direct subtraction gives

$$
qh_{j+1}=ph_j+E_j,\qquad
E_j=D\delta_j-\sum_iF_ie_{j+i}-9D+9F(1).
$$

Set $M=D+\sum_i|F_i|+9|F(1)-D|$. Solving backward from the zero
homogeneous coefficient yields

$$
h_j=-\frac1q\sum_{\ell\ge0}E_{j+\ell}r^{-\ell-1},
\qquad |h_j|\le\frac M{p-q}=\frac M{115}.
$$

Thus $h_j$ ranges over a finite set. No boundedness of a correction
has been inserted as an extra hypothesis.

At time $j$ store $h_j$ and the next $d$ input bits. Read the new bit
$e_{j+d}$. Integrality of $h_{j+1}$ determines $\delta_j\in\{0,1\}$
uniquely if it exists, since $D$ is odd and hence invertible modulo
128. The recurrence then determines the next state. Keep only the
edges whose next correction remains in the stated bound. This is a
finite partial deterministic graph, and the actual input survives in it.
The labels read a shifted word-complete tape, so the graph lemma gives
a complete component reached by the actual path.

## From that component to a whole cylinder

Fix one reached state, including its finite input prefix $u$ of length
$d$. Every binary continuation now survives. Interpret the input chain
in $\mathbb Z_2$ using

$$
V(e)=\frac9{115}-\frac1{243}
       \sum_{j\ge0}e_j(128/243)^j.
$$

For each continuation, set $v_j=V(\operatorname{shift}^j e)$ and
$w_j=(\sum_iF_iv_{j+i}+h_j)/D$. These are in $\mathbb Z_2$ since
$D$ is odd, and satisfy the paired recurrence with the produced binary
output digits. Such a chain is uniquely determined by its digits:
the difference of two chains at time zero is $(128/243)^J$ times
their difference at time $J$, which tends to zero 2-adically.
Therefore the produced chain is exactly the $V$-chain of its output.

With $u$ fixed, every $v_i$ in the affine expression at time zero is
$r^i v_0$ plus a fixed rational constant. Consequently the reached
state supplies a rational $\beta$ such that, for every tail $e$,

$$
V(H(e))=\lambda V(ue)+\beta.
$$

[[theory/g2_divergence/L4516_paired_affine_prefix_substitution/_index|L4516 classifies precisely this whole-cylinder identity]]:
there is a fixed finite word $a$ such that $H(e)=ae$ for every
continuation. On the original ordinary chain this gives a literal
paired endpoint equality. If its global indices are $w_A=v_B$, the
common future and the leading limits give
$r^A c(w)=r^B c(v)$, hence $\lambda=r^{B-A}$.

## Scope and controls

Ordinary integrality makes the correction finite; a bounded real
correction alone would not give finitely many states. The conclusion
uses one fixed ordinary input and output, not a sequence of finite lifts.
For literal paired shortcut realizations, equality of normalized
endpoints also gives equality of the endpoints $36v-5$.

The word-complete hypothesis is not a density assertion about ordinary
divergent inputs. A companion outside this paired grand orbit must have
an irrational leading ratio, but growing rational filters can have such
a limit. No impossibility for those constructions follows.

The finite-state and small-coefficient arguments also accommodate the
signed additive constant and the quinary paired numerator. Their
conclusion is still shared-endpoint coding, not an exclusion of control
cycles or divergent control orbits. The guarded prefix controls already
exhibit rational contractions that join their input after a prefix.

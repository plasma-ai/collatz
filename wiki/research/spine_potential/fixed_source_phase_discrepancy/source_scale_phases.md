---
name: research/spine_potential/fixed_source_phase_discrepancy/source_scale_phases
desc: "Future coefficient minima give a scale-density reduction; exact Fourier zero modes, selected cuts and negative embeddings delimit the arithmetic estimate."
tags: []
sources: []
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:02:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/source_scale_phases

***

All sources in the intended estimate are fixed ordinary positive
integers. Two useful reductions survive, while two tempting
quantifier changes do not.

## Scale density from an actual survivor

[[theory/models_computation/pair_trace/L7764_survivor_scale_density/_index|L7764]]
shows that one infinite coefficient survivor gives actual survivor
sources $z_i$ with $z_i+1\le\Gamma_\infty(3/2)^i$ and
$\limsup z_{i+1}/z_i\le3/2$. Thus cofinally empty dyadic bands,
or a survivor-count liminf below $1/\log(3/2)$, would imply L529.
Both are open arithmetic inputs. This is a sharper consumer, not a
proved supply of empty bands.

For consecutive future minima $u<v$, put $j=v-u$,
$a=o_v-o_u$ and $a_r=o_{u+r}-o_u$. The full carry identity is

$$
2^j(x_v+1)-3^a(x_u+1)
=\sum_{\substack{0\le r<j\\x_{u+r}\ {\rm even}}}2^r3^{a-a_r}.
$$

The lower coefficient endpoints and positive carries cannot be
discarded when trying to bound the resulting survivor counts.

## Exact phase and selected cut

For a length-$H$ parity word $w$, let $o_v$ count its odd edges
before $v$. Its unique source residue modulo $q=2^H$ is

$$
r_H(w)\equiv-1-
\sum_{\substack{v<H\\w_v=0}}2^v3^{-o_v}\pmod q.
$$

This follows by multiplying the exact shifted identity by $2^H$
and reducing after division by the odd factor $3^{o_H}$.
Let $W_H$ be the coefficient-surviving words and
$Z_H(a)=\sum_{w\in W_H}e(ar_H(w)/q)$.
For the original $I_N=(N,2N]$ put $S_N(a)=\sum_{m\in I_N}e(am/q)$.
The unselected full survival count satisfies

$$
C_N^{\rm full}(H)=q^{-1}\sum_{a=0}^{q-1}S_N(a)Z_H(-a).
$$

Its zero mode is $Np_H$, $p_H=|W_H|/q$, not the selected-cut
fair mass $\mu_0$. If the selected count $C_N$ agrees with this
full count, then

$$
C_N-\mu_0=(Np_H-\mu_0)+q^{-1}\sum_{a\ne0}S_N(a)Z_H(-a).
$$

In general retain the additional selection term
$C_N-C_N^{\rm full}$ as well. Equivalently work source by source
with the actual selected set, which avoids that term.
On a selected source $m$ and its actual cut $q_m$, the conditional
averages of the full survival indicator are

$$
F_h(m)=\mathbf1_{\sigma(m)>h}\,
P^0_{H-h}(o_h(m),h),\qquad q_m\le h\le H.
$$

Here $P^0$ is the fair remaining survival probability from the
displayed coefficient state. Averaging $f_H$ over the residue class
$m+2^h\mathbb Z$ proves the formula: the remaining parities are a
bijection on that finite cylinder. The successive conductor
differences telescope exactly to

$$
\sum_{h=q_m}^{H-1}(F_{h+1}(m)-F_h(m))
=\mathbf1_{\sigma(m)>H}-F_{q_m}(m).
$$

Summing only over the original selected sources gives the required
coefficient defect. It retains every actual cut and terminal, including
the 27/31 tests at $N=16,H=22,55,65,100$. Neither identity estimates
the signed arithmetic sum.

The [[theory/models_computation/pair_trace/L7765_negative_residue_survival/_index|negative-cycle embeddings]]
give three survivors in moving intervals of length seventeen. They
force a translation-uniform absolute Fourier bound to retain a
nonvanishing contribution, but do not refute one fixed interval with
source-dependent constants.

## Five-map reference and ordinary integers

For fair $5x+1$ coefficient increments $\log(5/2)$ and $-\log2$,
take $\eta=1/4$. Then

$$
\mathbb E e^{-\eta\Delta s}
=\frac{(2/5)^{1/4}+2^{1/4}}2<1,
$$

because the two terms are respectively less than $4/5$ and $6/5$,
as direct fourth-power comparisons show. After an initial odd edge
the starting height is $\log(5/2)$. Stop the nonnegative
supermartingale at its first negative height or a deterministic finite
horizon. On the hit event its stopped value exceeds one, so
the hit probability is at most $(2/5)^{1/4}<4/5$.
Letting the deterministic horizon increase proves fair infinite
survival probability greater than $1/10$, including the initial
odd-edge probability $1/2$. This is legitimate stopping of a fair
reference process, not of an arithmetic source.

This fair survival does not imply positive natural density of ordinary
integer infinite survivors. For a direct quantifier counterexample,
remove from $\mathbb Z_2$ the cylinders
$n+2^{n+2}\mathbb Z_2$, $n=1,2,\ldots$.
Every finite complement is periodic with density at least
$1-\sum_{n\ge1}2^{-n-2}=3/4$, but the intersection of all complements
contains no positive integer. A Haar or finite-horizon lower bound
cannot exchange these quantifiers. No density or divergent-orbit
claim for ordinary $5x+1$ is made here, and no finite normalized-carry
theorem for that map is supplied.

## Standing of the remaining suppliers

The all-source admissible Abel ceiling is equivalent to coefficient
extinction under the qualified bridge. The structured uniform-cap
construction, the paid-cost construction, FACT and AREA are sufficient
inputs whose necessity is not proved. Finite stopping alone does not
prove any of those quantitative inequalities. Their open standing must
not be replaced by a claimed equivalence to L529.

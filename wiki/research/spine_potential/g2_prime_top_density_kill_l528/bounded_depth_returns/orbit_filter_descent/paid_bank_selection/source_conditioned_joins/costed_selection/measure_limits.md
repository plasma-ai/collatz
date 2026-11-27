---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/measure_limits
title: "First-passage measures and actual source correlation"
desc: "Carry-sensitive mass bounds, source-conditioning counterexamples, and the exact scope of an independent ternary model."
tags: []
sources: []
created: "2026-10-29T10:25:29Z"
updated: 2026-10-29T10:31:57Z
---

# First-passage measures and actual source correlation

***

[[theory/g2_divergence/L11810_inverse_first_passage_mass/_index|L11810 bounds the complete literal first-passage bank]]
by $((n+2)/(r+2))^2$ and proves that its generic bound after conditioning
on the actual source's compulsory $O_t$ ternary digits is always vacuous.
The same ordinary integer supplies every digit; that source relation cannot
be replaced by independent Haar draws.

There is an exact conditional-mass-one example. All $n=15+64N$,
$N\ge0$, have source word $111100$, endpoint $r=20+81N$, and
$$
m=13+54N=\frac{27n+11}{32}<n,\qquad T(m)=T^6(n).
$$
For the fixed real bank $r=20,n=15$, the compulsory class $z=20\pmod{81}$
is therefore entirely contained in the first-passage union. Minimumhood
excludes this particular ordinary source class; the example demonstrates
the strength of source correlation.

Positive conditional mass also does not force the actual point into the
bank. [[theory/g2_divergence/L11809_paired_shallow_join_delay/_index|L11809 certifies all-length nonpayment at the shallow return of 60507]],
while the finite bank below already has positive conditional mass. These
are measures of ternary cylinders at fixed real cuts, not densities of
ordinary originals:

| $n$ and map | Source time | Source odds | Inverse-odd ceiling | Conditional union mass | Actual paid output in the bank |
|---|---:|---:|---:|---:|---|
| 15, positive three | 6 | 4 | 9 | 1 | 13 |
| 60507, positive three | 7 | 5 | 12 | $359/729$ | none |
| 92583, positive three | 7 | 5 | 12 | $359/729$ | none |
| 10459, positive three | 7 | 5 | 12 | $359/729$ | 8263 |
| 263259, positive three | 8 | 6 | 13 | $1078/2187$ | 246527 |
| 5, negative three | 3 | 2 | 8 | $32/81$ | none |
| 17, negative three | 11 | 7 | 12 | $38/81$ | none |
| 5, positive five | 8 | 4 | 8 | $316/625$ | none |
| 17, positive five | 7 | 3 | 7 | $62/125$ | none |

The equal masses at 60507 and 10459 give different actual membership
outcomes. The extra source digits, not the mass, decide those fixtures.

## What late binary determination says

A literal parity prefix of length $t$ determines the original modulo
$2^t$. Together with the separate ordinary size condition $0<n<2^t$,
it therefore determines $n$ itself, and hence its actual endpoint and all
inverse congruences. The identity $2^t x_t=3^{O_t}n+C_t$ also gives
$$
x_t=C_t2^{-t}\pmod{3^{O_t}},\qquad
x_t<3^{O_t}\ \Longleftrightarrow\ n+C_t/3^{O_t}<2^t.
$$
Under the latter inequality the actual endpoint is the least nonnegative
representative of its compulsory ternary class. These are exact finite
determination statements. They do not make the source digits independent,
or prove that a source-dependent condition is impossible at all horizons.
A CRT completion chosen separately for each finite word is not a single
positive original realizing the whole future.

## A slope-stopping bound

Let $V_K$, $K>1$, be the union of ternary integrality classes of inverse
words whose slope $p(w)=2^L/3^A$ is at most $1/K$. Replace each such
word by its first slope-crossing prefix. Its class is contained in that
prefix's class. Give inverse even/odd letters probabilities $1/4,3/4$.
The stopping prefixes form an antichain, so their probabilities
$3^A/4^L$ sum to at most one. Since
$$
3^{-A}=p(w)^2\frac{3^A}{4^L},
$$
$$
\mu_3(V_K)\le\sum_{\text{first crossings}}3^{-A}\le K^{-2}.
$$
No independence between the ternary classes is used. A bank using threshold
$2/K$ instead has bound $4/K^2$ for $K>2$; at $K=2$ it includes the
empty word and has mass one. An enumeration that excludes the empty word
computes a different bank at that endpoint.

At inverse-odd ceiling12 the normalized $1/K$ banks for $K=2,4,8,16$
have respective union masses
$83585/531441,15752/531441,3538/531441,724/531441$.
A renewal constant for the expected number of all paid words is not a
union measure or a deterministic hitting rate. No renewal asymptotic is
needed for either stopping bound, and none is used here.

## Distinctness and a genuinely independent model

On a hypothetical divergent minimum, all later $x_t>n$ are distinct
positive integers. Thus for $s>1$,
$$
\sum_{t\ge1}(n/x_t)^s<\frac{n}{s-1},\qquad
\sum_{t\ge1}\left(\frac{n+2}{x_t+2}\right)^2<n+2.
$$
This follows by bounding the sum over all integers larger than $n$ by
the integral of the decreasing positive function. If
$F_t=\min_{t-D\le j\le t}x_j/n$, the corresponding unshifted term is
$F_t^{-s}$, not $(n/F_t)^s$. Each value supplies the minimum of at most
$D+1$ windows. Omit windows containing $x_0=n$ when requiring a term
strictly below one.

In a separate model, hold the distinct real sequence $x_t$ fixed and
draw independent Haar ternary coordinates $z_t$ at the different clocks.
Let $p_t$ be the first-passage union measure and put $k=n+2$. Then
$$
\Pr(\text{no event at any }t\ge1)
 =\prod_t(1-p_t)
 \ge\prod_{z=k+1}^{\infty}(1-k^2/z^2)
 =\frac{(k!)^2}{(2k)!}
 =\binom{2k}{k}^{-1}\ge4^{-k}.
$$
Indeed, the finite product through $M$ equals
$$
\frac{(k!)^2(M-k)!(M+k)!}{(2k)!(M!)^2},
$$
and its final factorial ratio tends to one. For fixed windows after the
initial $D$ clocks, the same multiplicity argument gives lower bound
$\binom{2k}{k}^{-(D+1)}$ in the analogous independent model.

These product bounds do not apply to actual source-conditioned integers.
The compulsory source cylinder already violates the model's premise.
Without independence, finite total event probability does not imply a
positive probability of avoiding every event: one compulsory event has
finite total mass. Therefore summability leaves an arithmetic hitting
mechanism open. Native cycles repeat values and fail the distinctness
hypothesis; none is excluded.

## Positive carry and the remaining repair

For the positive-three map, the untranslated potential $y^{-2}$ has
positive transfer defect
$$
\frac1{4y^2}+\frac3{(2y-1)^2}-\frac1{y^2}
 =\frac{3(4y-1)}{4y^2(2y-1)^2}>0.
$$
A positive defect by itself does not force eventual payment: the translated
potential in L11810 absorbs it for every $y\ge4$. Positive-five has a
positive analogous defect with $1/y$ as well. A forcing argument would
need an additional source-linked lower bound or boundary condition.
That missing implication is open, not refuted by a summability estimate.

---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/phase_transport
title: "Positive source transfer and arithmetic phase budgets"
desc: "A quantitative reduction to one boundary progression, exact tail payments, adaptive-block counterexamples and the remaining growing-burst occupation estimate."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T13:09:58Z
---

# Positive source transfer and arithmetic phase budgets

***

The target is convergence of every positive integer under the shortcut
$3x+1$ map. Positive source atoms and their original ranks are retained
through exact coupled families. The all-horizon occupation estimate
remains open. The complete partial proofs below are author-recorded;
none has independent review or a whole-target acceptance verdict.

## Source reduction with one remaining positive tail

Use the quotient $Q$, positive pushforward $L$ and weight
$a(j,v)=2^{-j}v^{-2}$ from
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|the full positive-source sketch]].
The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/sparse_boundaries|coupled boundary construction]]
keeps $n=N_0+3\cdot2^{59}\ell$, $N_0=2098057969659$, its original
rank $R=n+1$ and the companion $m=(3n+11)/4$. Fix a nonempty original
progression $P$ by fixing the finite boundary parameters. Its canonical
sources have $j=2$. With $a_P$ the restricted source, boundary clock $h$
and $b_P=L^ha_P$, the complete chain is:

1. [[theory/models_computation/sparse_transport/L5193_progression_source_transfer/_index|L5193 constructs a bounded-clock, linear-height ancestor lift]]
   from every positive three-unit into $P$. A signed summable path correction
   retains every original and every unequal-time merger. For the auxiliary
   full-support $c(j,v)=(2^jv)^{-2}$ it gives explicit finite $M,B$ with
   $\|w_N(c)\|_2\le M\|w_N(b_P)\|_2+B$ for every $N$.
2. **Open:** bound $\|w_N(b_P)\|_2^2=o(N)$, or construct
   $\sum_{t\ge0}L^tb_P\in c_0$. This single fixed-progression criterion
   is C-equivalent; there is no additional admission gap for this chain.
3. The persistent positive atom excludes every nonterminating integer if
   step 2 holds. Conversely termination gives both occupation criteria for
   every summable positive source by dominated convergence and finite-source
   approximation, including the original $a$. These implications give no rate
   and do not construct step 2.

The older original-rank-selector route still needs its own coverage theorem;
L5193 gives an alternative complete reduction. A C-equivalent criterion can
be the objective of an attack. Equivalence does not show that the progression's
arithmetic structure cannot help.

## Actual endpoint payments and unpaid classes

Fix $p,q\ge1,K\ge4$ in L5190's $r=2$ family. It reaches $X=2^Kv-1$,
then $3^Kv-1$ and its odd part $n'$, retaining the full ternary source
congruence. [[theory/models_computation/sparse_transport/L5194_exact_tail_payment/_index|L5194 supplies both normalization valuations and exact endpoint payment]].
If $e=v_2(3^Kv-1)$ and $s=v_3(n'+1)$, then

$$ R=\lambda v+\delta,\qquad \rho(\pi(n'))=\mu v+\eta,\qquad
\delta<0,\quad\lambda,\mu,\eta>0. $$

Payment by $8/9$ is exactly
$8\lambda/9>\mu$ and
$v\ge(\eta-8\delta/9)/(8\lambda/9-\mu)$.
Four complete progressions pay, including a resonant $e=54,s=7$ class.
The $e=1,2$ classes remain strictly above $(3/2)^KR$; arbitrarily large
even tails can remain unpaid too. This split is exact but supplies no
selector making the fixed original enter a paying class.

A proposed first-descent quotient cost of at most $(97/100)\ln R$ is
already false at $n=N_0$: the first rank drop is at quotient clock 45,
with rank 876859201180. Since $R<2^{41}$ and $\ln2<7/10$, the proposed
bound is less than 28. A larger logarithmic supplier remains a different
question.

## Variable blocks and their conditional consumer

Put $\mathcal B(x)=T^{\operatorname{bitlength}(x)}x$. Any fixed number
of such blocks has $O(\log x)$ literal and quotient cost because
$T(t)\le2t$; a height gain is the missing input.
[[theory/models_computation/sparse_transport/L5195_adaptive_block_obstructions/_index|L5195 gives actual-source counterfamilies]]:
one block can grow at leading bitlength factor $\log_2 3$, and one
specified 4186-bit original is unpaid through three blocks. The eighteen
specified tests pass an eight-block power gain, but no universal eight-block
statement or probability interpretation follows.

A precise sufficient consumer is available. Suppose every sufficiently
large $n\in P$ has a proved actual orbit endpoint $z\le n^\theta$,
$\theta<1$, at some finite time. Strip evens and, if needed, take one odd
step to reach a three-unit $\eta\le2z$. L5193 lifts $\eta$ to a co-orbit
source $y\in P$ with

$$ y+1\le2C_Pn^\theta<n $$

for $n>(2C_P)^{1/(1-\theta)}$. Proper induction on the sources in $P$
then proves their termination, provided all sources below the resulting
finite threshold have actual termination certificates. These certificates
are an additional premise; the very large lift constant does not make them
affordable or automatic. Together the supplier and finite base would give
C and the original occupation estimate. Both remain unproved. An
$O(\log n)$ descent-time bound is an optional stronger supplier; its
converse from convergence is unknown. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/occupation_suppliers|supplier scope analysis]]
gives an explicit countermodel to dropping the finite base and the exact
failure points of inverse-tree, two-place-series and minimality closures.

## Arithmetic compatibility of successive bursts

[[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196 proves fixed-run arithmetic budgets]]
using the published finite-place rational Subspace Theorem. At actual odd
endpoints, write $n_i+1=2^{k_i}v_i$, $v_i$ odd, and let $e_i$ be the
entire following even tail. For every fixed $r$ and $\varepsilon>0$,

$$ \sum_{i<r}k_i\le(1+\varepsilon)\log_2(n_0+1)+C_{r,\varepsilon}, $$

and also
$k_0+e_0+k_1\le(1+\varepsilon)\log_2(n_0+1)+C_\varepsilon$.
The proof keeps a positive sparse numerator and its exact partial-sum
valuations. Grouping across bounded connecting gaps treats the exceptional
hyperplanes without imposing a cutoff on $e_i$. These are ineffective
fixed-dimensional bounds, not automatic finite-depth summability.

On the actual affine boundary progression, an unpaid two-block window
must contain arbitrarily many bursts as the original grows. For every
fixed orbit, the logarithmic height $H_t=\log_2(n_t+1)$ satisfies
$\log H_t/t\to0$. Neither consequence forces descent. The original
integer may still grow exponentially, and cycles remain compatible with
constants depending on $r$.

Two attempted strengthenings have exact failures. The nested positive
family in L5195 makes the excess of two odd runs over $\log_2R$ unbounded
while keeping only one intervening even step. Thus neither a constant
error nor a fixed finite even-step credit repairs a unit-coefficient bound.
The large unpaid tails of L5194 refute a fixed even-tail cutoff; L5196's
product includes them without that assumption.

The exact open link is uniformity as the burst count grows with source
height. Fixed-dimensional thresholds and exceptional-subspace coefficients
cannot be used with $r$ of order $\log R$ without a new argument. The
$J=4096,\ell=1$ two-block witness has length 10760, odd count 7431 and
even count 3329 from a 4190-bit boundary. Small proportional error with
zero overhead is already false there. A qualitative growing count supplies
no loss rate.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/renewal_transport|short-chain and renewal construction]]
keeps the original height through arbitrarily long $k=2$ chains. L5198
shows that their complete primitive grouping can cost more than a fixed
multiple of $R$, and their completed exit still need not pay $R$.
L5199 instead decodes the exact renewal forest, including internal quotient
states, and controls all nonleast source lifts uniformly. Its diagonal
reduces to the least source in each exact progression. A bound for those
atoms, for complementary exits and for every other original source remains
open. The complementary five-letter return has an exact inverse and a
full original first test, but no mixed-path occupation estimate yet.

As a separate partial restriction,
[[theory/models_computation/sparse_transport/L5197_adjacent_return_count_budget/_index|L5197 couples consecutive D/P counts]]
by $3^{7p}2^{11q+14}\le C_\varepsilon u^{1+\varepsilon}$ at actual
integer $D$ inputs. Its two-step logarithmic-height recurrence has
coefficient $7\log_2 3/11>1$ and allows growth. It supplies neither exit
coverage nor a count bound.

## Controls and retained evidence

Each formula refers to an ordinary positive source and its unchanged
record. No Haar measure, density or independently selected finite word
removes its positive atom. The native cycles $5$ and $17,41$ for $3x-1$,
and $13$ and $17,27$ for $5x+1$, retain quadratic occupation; a simple
ray retains linear occupation. The ancestor lift and fixed-run budgets
are not asserted to exclude them. The block consumer would have to use
literal $3,+1$ arithmetic and prove its finite base.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/_index|source and phase evidence]]
retains exact inputs, full original reconstruction, signed occupation
checks, actual tail valuations, complete finite counterexample replay and
form products. All asymptotic applications depend on their written proofs.
The missing uniform growing-burst or occupation estimate is neither proved
false nor replaced by the passing finite panel.

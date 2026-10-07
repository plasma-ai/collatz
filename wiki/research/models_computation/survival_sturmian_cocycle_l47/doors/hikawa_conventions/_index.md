---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions
desc: |
  Hikawa/L47 convention dictionary and an author-derived equivalence of
  the weight and length ballot refinements via first-crossing losses.
  Corrects rotation uniqueness, states the endpoint upper-bound criterion,
  and records the incomplete primary page-image check.
tags: []
sources: []
created: 2026-09-15T07:11:15Z
updated: 2026-10-07T21:16:46Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions

[[research/models_computation/survival_sturmian_cocycle_l47/doors/_index|..]]

[[research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/evidence/_index|evidence/]]: Exact finite checks of the strict-prefix dictionary, rotation witness,
weight-to-crossing bijection, boundary counts, and crossing-tail identities.
Full mode enumerates through length 14 and builds the DP through 320.

[[research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/source_read|source_read]]: Exact Hikawa v2.1 landing-page identity and inspected result labels,
with the PDF-level page check still open on the library card.

[[research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/weight_length_transfer|weight_length_transfer]]: Self-contained rotation bounds, crossing bijection and tail transform.
Proves equivalence of weight and length Theta ballot refinements,
rules out a constant length prefactor, and isolates a sufficient
uniform endpoint upper bound.

***

The weight and length ballot refinements are **equivalent for these counts**.
The bridge is an exact first-crossing transform, proved on
[weight_length_transfer](weight_length_transfer.md). Substituting one index
for the other would not establish that equivalence. The elementary rotation
argument already supplies the lower bound of the proposed order. The separate
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival argument supplies both matching upper bounds at author standing]].

This is author-recorded collaborative mathematics, with no independent
verification or tier claim. The [source read record](source_read.md) identifies
Hikawa's v2.1 landing page and separates the text inspected from the
**outstanding PDF/page-image verification**; the library card's read status
is unread. The derivations below and in the transfer page are self-contained
and do not depend on an uninspected PDF.

## Dictionary

Use unambiguous names here:

$$
\beta=\log_3 2,\qquad \lambda=1/\beta=\log_2 3,\qquad
\nu(k)=\lfloor\beta k\rfloor+1,\qquad t_d=\lceil\lambda d\rceil.
$$

For a binary word let $a_j$ be its prefix weight. Let $C(k,d)$ count words
of length $k$, weight $d$, with $a_j>\beta j$ for every $1\le j\le k$.
Define

$$
N(k)=\sum_{d=\nu(k)}^k C(k,d),\qquad
B(d)=\sum_{k=d}^{t_d-1}C(k,d),\qquad d\ge1.
$$

The column headings distinguish Hikawa's notation as displayed in the primary
HTML extraction from the target definition in
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47, which supplies the strict survivor count and boundary seed]].

| Hikawa notation | Target dictionary |
| --- | --- |
| $\lambda$; $k,d$ | $1/\beta$; shortcut length, number of ones |
| $U$; condition (18) | $a_j>\beta j$ at every nonempty prefix, endpoint included |
| $W(k,d)$ | $C(k,d)=g_k(d-\nu(k))$ for $d\ge\nu(k)$ |
| Length $W(k)$ | $N(k)=N_3(k)$ |
| Weight $W(d)$ | $B(d)$, a sum over lengths |
| $J(d)$; $X(d)$ | First crossing of weight $d$; its count $X_d$ |
| $k_{\min}(d)$ | $t_d$, the crossing length; survivors end earlier |
| Walk $S_j$ | $a_j-\beta j=(a_j-\nu(j))+(\nu(j)-\beta j)$ |
| $W[1][1]=1$ | $g_1=(1,0,\ldots)$ |
| $\rho_k$; $\rho_d$ | $N(k)/2^k$; $B(d)/2^{t_d}$ |

These two occurrences of $W$ are different functions, not typographical
variants. For example, $B(4)=7$ whereas $N(\lfloor4\lambda\rfloor)=N(6)=8$.
The weight normalization divides a count over several lengths by one binary
length scale; it is not the length-basis survival probability.

**Prefixes and endpoints.** Because $\beta$ is irrational, replacing $>$ by
$\ge$ changes no positive-length prefix condition. Requiring positivity at
the empty prefix would instead exclude everything. Rational approximants can
hit their boundary and require a fresh strict/weak choice. The first bit is
automatically 1. Surviving words may end in either bit: 1110 and 1101 both
survive, and the length-four total is 3, including 1111. A first-crossing word
necessarily ends in 0. Our optional $N(0)=1$ counts the empty prefix;
Hikawa's nonempty $U$ gives $B(0)=0$, so $X_1=1$ is an exceptional case.
The seed counts the forced first bit, not a chosen integer orbit. The density
$N(k)/2^k$ uses all binary words; conditioning on an odd start would double it.

**State and dimension.** The real height $S_j$ differs from the ladder excess
by the phase $\nu(j)-\beta j\in(0,1)$. Finite word length does not produce a
fixed finite-dimensional transfer system. L47's supports grow with $j$. On
the unweighted $\ell^1$ ladder, every product of $L$ step operators has norm
exactly $2^L$: start at excess at least $L$, and every binary extension
survives; no column sum can exceed $2^L$. Its norm rate is therefore 2,
while the boundary-seeded count has the smaller rate proved below. A theorem
about arbitrary initial states or finite-matrix norm growth needs a separate
bridge to this seed.

## What is settled and what remains

Let $H(p)=-p\log_2p-(1-p)\log_2(1-p)$ and set

$$
r=2^{H(\beta)},\qquad \gamma=\lambda H(\beta),\qquad
c=\lambda-\gamma>0.
$$

The rate conversion is $\beta\gamma=H(\beta)$ and
$\beta c=1-H(\beta)$. Under the sharp refinement, the corresponding
normalized orders are $d^{-3/2}2^{-cd}$ and
$k^{-3/2}2^{-(1-H(\beta))k}$. In the weight normalization the rounding factor
is exactly $2^{\{\lambda d\}-1}$ after extracting $2^{-\lambda d}$.
Its boundedness preserves Theta order, not a fixed limiting amplitude.

The self-contained [transfer argument](weight_length_transfer.md) gives:

- The minimum rotation supplies existence, not uniqueness; the binomial
  lower bound survives the false uniqueness sentence in the extracted source.
- Unconditionally, $\log_2N(k)=kH(\beta)+O(\log k)$ and
  $\lim N(k)^{1/k}=r$. These sharpen the rate interval recorded by
  [[theory/models_computation/L497_m3_survival_growth_floor/_index|L497's lower floor]]
  and [[theory/models_computation/L492_survival_spectral_gap/_index|L492's upper-rate separation]],
  without changing either claim's standing.
- $B(d)=\Theta(d^{-3/2}2^{\gamma d})$ if and only if
  $N(k)=\Theta(k^{-3/2}r^k)$. Both lower bounds already follow from rotation
  and Stirling estimates. The separate sharp-survival argument supplies
  both upper bounds; the equivalence here does not assume its proof.
- A stronger asymptotic $N(k)\sim A k^{-3/2}r^k$ with a fixed $A>0$ is
  impossible: infinitely many consecutive ratios are exactly 2. Neither the
  equivalence nor the entropy rate decides C-finiteness.

The uniform positive-path endpoint upper bound isolated at the end of the
transfer page is proved at author standing in the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/positive_walk_toolkit|positive-walk toolkit, with the strict boundary seed and translated-lattice endpoints]].
The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/phase_transfer|phase transform retains the crossing ceilings and the empty half-mass]],
and the separate sharp-survival argument establishes non-C-finiteness at
author standing. The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/_index|exact_rate door retains the comparison owed by finite-dimensional operator approaches]].
All these results concern coefficient survival. They do not decide an
individual Collatz orbit or remove the additive-constant limitation of L47.

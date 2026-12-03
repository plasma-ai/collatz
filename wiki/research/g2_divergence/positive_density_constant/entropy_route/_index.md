---
name: research/g2_divergence/positive_density_constant/entropy_route
desc: |
  An author-recorded derivation of an explicit
  lower density for the starts reaching 1: at least Delta > 2^(-3^327513)
  with every deadline above (3/log(4/3)) log n, and an all-scale count with
  denominator 2^(71 + (21/10) K) < 2^(2^(2^19)) at Lau's clocks. An entropy
  floor on a cylinder of depth 3561250 replaces Fourier mixing, and a routing
  theorem resting on Vandehey's exponential-sum bound replaces the
  single-letter seed. Claims L13547, L13548 and L13549 state the results.
  Each has a fresh-context review and a separate grade on file and stands
  at tier 1 for the implication from the statements it imports.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-03T04:29:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route

[[research/g2_divergence/positive_density_constant/_index|..]]

[[research/g2_divergence/positive_density_constant/entropy_route/evidence/_index|evidence/]]: The finite certificates of the entropy route: an entry point, eight
certificate modules and two integer kernels in C++. They check the
enclosures of J_1 to J_17, the profiles behind E(m) <= 2^96 m^-6, the
depth-22 mass above 89/50, the startup at d = 385000, the conductor
intervals of Theorem 9.1 and the terminal, clock and tower gates. They
check no proof.

[[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02_offset_law_information]]: The offset law of a fair gap word on Z_3, its digit informations J_h and
their rules: convexity, unit invariance, the bound J_h(A + B) <= J_h(A) J_h(B)/2
for independent summands, monotonicity for the stationary law, the linear
ternary entropy inequality and the prefix product bound.

[[research/g2_divergence/positive_density_constant/entropy_route/s03_real_distribution_bound|s03_real_distribution_bound]]: A closed-form subsolution G of the renewal equation for the real offset series:
F >= G, hence P(Y > x) <= 361/(150x + 325) and E sqrt(Y) < 13/5, by a
maximum principle that assumes no continuity.

[[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04_adaptive_entropy_tail]]: Choosing the ternary precision from the actual binary total gives
J_(12m) <= J_m ((log m + 16)/(2 a_0 m) + exp(-5m/256)) and the tail
E(m) <= 2^128 m^-6, with 1760 exact comparisons.

[[research/g2_divergence/positive_density_constant/entropy_route/s05_harmonic_recurrence|s05_harmonic_recurrence]]: Keeping the whole denominator of the digit-deficit row gives a harmonic
inequality for J_h; with exact enclosures of J_3 to J_17 and a finite profile
below 2^30 it proves J_h <= 6 2^97 h^-7 and E(m) <= 2^97 m^-6, and Hellinger
control of the finite-level densities.

[[research/g2_divergence/positive_density_constant/entropy_route/s06_continuous_reference|s06_continuous_reference]]: A reference law for the unobserved quotient at its own scale removes the
conductor-rounding cost from the entropy budget and sharpens the certified
tail to J_h <= 6 2^96 h^-7 and E(m) <= 2^96 m^-6.

[[research/g2_divergence/positive_density_constant/entropy_route/s07_inverse_words_transport|s07_inverse_words_transport]]: Degree, weight, offset and validity of an inverse word, the transfer
operators of a prefix-disjoint family, and the Hellinger transfer lemma:
under a positive functional bounded by H times the mean, square roots move
by at most sqrt(H) times the entropy and missing-mass terms.

[[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08_fixed_length_prefixes]]: Selected blocks of fixed lengths with central valuations, their packing
histogram and square-root propagation, and an initial mass above 89/50 from
an exact enumeration of 22-letter words: one unit cylinder of depth
q = 3561250 on every lift of which sqrt(Z_j) > 1/30 for all j.

[[research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing|s09_common_total_routing]]: Theorem 9.1: for every q <= 3570000, every positive odd x prime to 3 and
every unit class y mod 3^q, an inverse word from x to y with exactly 480000
odd steps and total valuation K = 240000 (2 3^327501 + 1) < 3^327513, from
two-step blocks of common slope and an explicit bound of Vandehey for
exponential sums over powers of 2.

[[research/g2_divergence/positive_density_constant/entropy_route/s10_terminal_crossing|s10_terminal_crossing]]: The terminal first-crossing family after the fixed-length prefixes: global
source heights, overlap of reachable windows with the onset
X >= 2^(2^100) t_1, and a source-dependent terminal transfer that keeps
sqrt(Z^term) > 1/40.

[[research/g2_divergence/positive_density_constant/entropy_route/s11_hellinger_census|s11_hellinger_census]]: A square-root comparison under a counting functional, with an elementary
clipped density, turns the weighted terminal density into a count of
distinct sources: more than 2^-66 t_1^(-21/10) X in [X, 32X) for
X >= 2^(2^100) t_1.

[[research/g2_divergence/positive_density_constant/entropy_route/s12_clocks|s12_clocks]]: With a seed reached by a bridge of 480000 odd steps and total valuation K,
every counted source s reaches t within 10.46 log(s/t) ordinary steps and
3.4881 log(s/t) odd steps.

[[research/g2_divergence/positive_density_constant/entropy_route/s13_all_scale_bound|s13_all_scale_bound]]: The routed seed t_1 with 2^(K - 2m) t <= t_1 < 2^K t and the all-scale count:
at least floor(X/(t^(21/10) D_all)) odd n < X reach t within both clocks,
D_all = 2^(71 + (21/10) K) < 2^(2^(2^19)).

[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14_joint_information_density]]: Joint information of total valuation and offset, the independent-tail
identity, a joint floor on the favorable cylinder, the sum over all routing
prefixes, their first-hit property and a local-limit count: lower density at
least Delta = Lambda^N 3^-q 2^-K/(450 log(4/3)), with every deadline above
(3/L) log n, half of it at the critical deadline, and a Gaussian profile.

[[research/g2_divergence/positive_density_constant/entropy_route/s15_time_restriction|s15_time_restriction]]: Under a clock theorem of Leen that is not an input to the two lower bounds,
the starts reaching 1 within c log n steps have density 0, h/2 or h as c is
below, at or above 3/log(4/3), so the deadline 10.46 log n loses nothing in
the limit.

***

This folder holds one argument for
[[research/g2_divergence/positive_density_constant/_index|the attack on the
explicit constant of positive-density convergence]]: a written derivation of
an explicit lower density for the positive integers whose Collatz orbit
reaches 1, with the finite computations it cites. The derivation is this
project's own. It is author-recorded, and each of its three results has had
an independent review. Three claim cards state its results:
[[theory/g2_divergence/L13547_entropy_route_all_scale_count/_index|L13547 (tier 1, for the implication from Vandehey's bound and two lemmas of Lau) states Theorem 1.1, the all-scale count]],
[[theory/g2_divergence/L13548_entropy_route_density_constant/_index|L13548 (tier 1, for the implication from Vandehey's bound) states Theorem 1.2, the density]],
and
[[theory/g2_divergence/L13549_common_total_modular_bridge/_index|L13549 (tier 1, for the implication from Vandehey's bound) states Theorem 9.1 with Corollary 9.2, the modular bridge]].
This page is its Section 1 and its guide; Sections 2 to 15 are the pages
beside it.

## 1. Results, conventions and comparison

Let $\mathcal C(n)=n/2$ for even $n$ and $\mathcal C(n)=3n+1$ for odd $n$. On
positive odd integers let $S(n)=(3n+1)/2^{v_2(3n+1)}$. An ordinary step applies
$\mathcal C$ once; an odd or Syracuse step applies $S$ once. All unsubscripted
logarithms are natural. A point reaches itself in zero steps. For
$A\subseteq\mathbb N_{>0}$ put

$$
\underline d(A)=\liminf_{X\to\infty}
       X^{-1}\#\{n<X:n\in A\}.
$$

Set

$$
\begin{gathered}
 q=3561250,\quad N_*=240000,\quad
 \Lambda=2\cdot3^{327501},\quad K=N_*(\Lambda+1),\\[3pt]
 D_{\rm all}=2^{71+(21/10)K},\qquad D=2^{2^{2^{19}}}.
\end{gathered}
$$

**Theorem 1.1 (All-scale predecessor count).** One has $D_{\rm all}<D$. For
every real $X>0$, at least $\lfloor X/D_{\rm all}\rfloor$ odd positive integers
$n<X$ reach one within $\lfloor10.46\log n\rfloor$ ordinary steps and
$\lfloor3.4881\log n\rfloor$ Syracuse steps.

More generally, for every positive integer $t$ with $3\nmid t$, at least

$$
\boxed{\left\lfloor\frac{X}{t^{21/10}D_{\rm all}}\right\rfloor}
$$

odd $n<X$ reach $t$ within $\lfloor10.46\log(n/t)\rfloor$ ordinary steps and
reach the odd part of $t$ within $\lfloor3.4881\log(n/t)\rfloor$ Syracuse steps.
The same conclusions hold with $D$ in place of $D_{\rm all}$.

The proof of Theorem 1.1 is completed in
[[research/g2_divergence/positive_density_constant/entropy_route/s13_all_scale_bound|Section 13]].
Its odd starts alone have lower density at least $D_{\rm all}^{-1}$ inside all
positive integers. Disjoint dyadic dilations give $2D_{\rm all}^{-1}$ for all
starts. The following stronger asymptotic coefficient is proved separately.

**Theorem 1.2 (Stronger limiting coefficient).** Put $L=\log(4/3)$ and

$$
\boxed{\Delta=\frac{\Lambda^{N_*}3^{-q}2^{-K}}{450L}.}
$$

The set $\mathcal B$ of positive integers reaching one satisfies

$$
\underline d(\mathcal B)\ge\Delta
   >2^{-3^{327513}}>2^{-2^{2^{19}}}.
$$

For every fixed $c>3/L$, the same lower bound holds for those reaching one
within $c\log n$ ordinary steps. At $c=3/L$, the lower bound $\Delta/2$ holds.
On odd starts, measured relative to all positive integers, the corresponding
bounds for the Syracuse deadline are $\Delta/2$ for every $c_S>1/L$ and
$\Delta/4$ at $c_S=1/L$. No effective onset is asserted for these stronger
asymptotic coefficients.

Theorem 14.1 and Corollary 14.2, in
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|Section 14]],
prove the second statement without assuming that a natural density exists.
Corollary 14.3 adds a Gaussian profile of lower bounds for deadlines within a
square-root window of $(3/L)\log n$.

**Comparison with Lau's constants.**
[[../library/lau_2026_explicit_positive_lower_density/corollary_1_2|Lau's
Corollary 1.2]] states the all-scale floor with denominator
$2^{2^{2^{163}}}$ at the same two clocks, and the first version of his
preprint the density $1/D$ with $D=2^{2^{2^{87640}}}$ past a cutoff $2^{D}$;
[[../library/lau_2026_explicit_positive_lower_density/_index|his card]]
records both. Theorem 1.1 replaces the last exponent $163$ by $19$ and the
exponent $25/11$ of the target by $21/10$. It does not remove an exponential
level: the seed is still exponential in the precision it must reach, as
"The route beside the attack's sketch" below explains. Written as $2^{2^k}$,
the denominator $D_{\rm all}$ has $k$ near $519097$ and Lau's has $k=2^{163}$.
None of these proportions is a practical estimate of the true density.

## Standing

**Author-recorded; reviewed claim by claim.** The argument is retained as
its author wrote it, with the corrections that the three reviews gave and
that the three cards list. Checks made while it was drafted are not
review records under the verification contract and are not retained. The
three claim cards record the results as their author's. A fresh-context
review and a separate grade are filed for each:
[[theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/_index|for L13549, on Section 9]],
[[theory/g2_divergence/L13548_entropy_route_density_constant/evidence/verify/refutation_review/_index|for L13548, on Sections 2 to 8 and 14]],
and
[[theory/g2_divergence/L13547_entropy_route_all_scale_count/evidence/verify/refutation_review/_index|for L13547, on Sections 2 to 8 and 10 to 13]].
Each card is at tier 1 for the implication from the statements it imports
to its own statement, the last two while L13549 stands at tier 1. The
imported statements are assumed and not verified. Corollary 14.3, Section
14.8 and Section 15 belong to no claim and are not reviewed.

**What was checked when the pages were filed.** The section pages are a
mechanical conversion of the draft that keeps its equation and theorem
numbers. The finite computations were rerun from the
[[research/g2_divergence/positive_density_constant/entropy_route/evidence/_index|evidence]],
both integer kernels rebuilt. The statement of the one imported theorem with
constants,
[[../library/vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1|Vandehey's
Theorem 5.1]], was compared with the form Section 9 quotes, and they agree.
No proof on these pages was checked in the filing.

**What the results are conditional on.**

- Theorem 9.1, and through it both Theorem 1.1 and Theorem 1.2, rests on
  Vandehey's Theorem 5.1 (claims checked; proof not verified).
- Theorem 1.1 also uses the terminal first-crossing family of Lau's paper:
  its definitions, the weight and source estimates of his Lemma 5.2 and the
  omission bound of his Lemma 15.7. The labels on the pages are those of the
  held print, and the definitions and the statements of the two lemmas were
  read against its page images, as
  [[../library/lau_2026_explicit_positive_lower_density/_index|Lau's card
  records]] (claims checked; proofs not verified). The clipping bound of his
  Lemma 6.13 is rederived in Section 11.
- Theorem 1.2 and its corollaries use limits with no explicit onset: the
  joint mixing of Section 14.1, the local limit for a sum of geometric
  variables, and the equidistribution of an irrational rotation.
- [[research/g2_divergence/positive_density_constant/entropy_route/s15_time_restriction|Section 15]]
  is a comparison and rests on
  [[../library/leen_2026_gaussian_law_collatz_total_stopping_times/_index|Leen's
  clock law]], which is unread here. Neither theorem uses it.

## How the argument runs

Each link is author-recorded; the evidence clause names the finite part that
the programs check.

1. **An entropy tail (Sections 2 to 6).** The digit informations $J_h$ of the
   offset law satisfy $J_h\le6\cdot2^{96}h^{-7}$, hence
   $E(m)\le2^{96}m^{-6}$, with no Fourier decay estimate.
   [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|Section 2]]
   proves the information rules,
   [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|Section 4]]
   the adaptive-precision recurrence,
   [[research/g2_divergence/positive_density_constant/entropy_route/s05_harmonic_recurrence|Section 5]]
   the harmonic recurrence and
   [[research/g2_divergence/positive_density_constant/entropy_route/s06_continuous_reference|Section 6]]
   the final constant. Evidence clauses (a) to (d).
2. **A positive cylinder (Sections 7 and 8).** Square-root transport through
   fixed-length selected blocks, started from an exact enumeration of
   22-letter words, gives one unit cylinder of depth $q=3561250$ on every
   lift of which the selected densities satisfy $\sqrt{Z_j}>1/30$
   ([[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|Section 8]]).
   Evidence clauses (a) and (e).
3. **A route into the cylinder (Section 9).**
   [[research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing|Theorem 9.1]]
   gives, from every positive integer prime to 3, an inverse word of 480000
   odd steps and total valuation $K$ into any unit class mod $3^q$.
   Conditional on Vandehey's Theorem 5.1. Evidence clause (f).
4. **The all-scale count (Sections 10 to 13).** A terminal first crossing,
   a census of distinct sources by a second square-root comparison, and the
   two clocks give Theorem 1.1 from links 2 and 3. Evidence clause (g).
5. **The asymptotic density (Section 14).** Joint information of offset and
   total valuation, the sum over all routing words, their first-hit property
   at 1 and a local-limit count give Theorem 1.2 from links 1 to 3, without
   the terminal crossing of link 4.

## Where each numbered item lives

Equations are numbered through all sections and theorems by section.

- Section 2: equations (1) to (3), Lemma 2.1.
- Section 3: equations (4) and (5), Lemma 3.1.
- Section 4: equations (6) to (10), Theorem 4.1.
- Section 5: equations (11) to (16), Theorem 5.1, Corollary 5.2.
- Section 6: equations (17) to (21), Lemma 6.1, Proposition 6.2.
- Section 7: equations (22) to (26), Lemma 7.1.
- Section 8: equations (27) to (41).
- Section 9: equations (42) to (45), Theorem 9.1, Corollary 9.2, Lemma 9.3.
- Section 10: equations (46) to (56).
- Section 11: equations (57) to (62).
- Section 12: equations (63) to (68).
- Section 13: equation (69).
- Section 14: equations (70) to (92), Theorem 14.1, Corollaries 14.2 and
  14.3.
- Section 15: equations (93) and (94).

## Sources

The section pages cite sources in parentheses by short name. Their cards:

- [[../library/lau_2026_explicit_positive_lower_density/_index|Lau's paper
  supplies the two clocks, the terminal first-crossing family and the
  constant compared against]] ("Lau, version 2"; "Lau, version 1" is the
  first version of the same preprint).
- [[../library/mazur_2026_positive_lower_density_predecessors/_index|Mazur's
  predecessor-density paper is credited, with Lau's, for the terminal
  crossing and the clipping]]; no statement of it is imported.
- [[../library/vandehey_2016_differencing_methods_korobov_type_exponential_sums/_index|Vandehey's
  paper supplies the exponential-sum bound that Theorem 9.1 imports]].
- [[../library/leen_2026_tilted_3_adic_syracuse_laws/_index|Leen's paper on
  tilted laws is credited for the information rules that Section 2 proves]]
  ("Leen, tilted laws").
- [[../library/el_jaouhari_2026_uniform_syracuse_atoms/_index|El Jaouhari's
  paper is credited for the selected blocks and packing whose arguments
  Section 8 gives]].
- [[../library/rstation_2026_uniform_linear_lower_bound_predecessor_counts/_index|rStation
  paper 10 is credited for the fixed-total transport that Section 14
  follows]].
- [[../library/rstation_2026_almost_linear_valuation_budgets_modular_routing/_index|rStation
  paper 37 states routes of almost linear cost with constants it does not
  compute]]; it is a comparison, not an input.
- [[../library/leen_2026_gaussian_law_collatz_total_stopping_times/_index|Leen's
  clock law is the one input of Section 15]] ("Leen, clock law").

No search of the literature for priority was made. In particular the
routing construction of Section 9 is not claimed as new beyond these pages.

## Evidence

The
[[research/g2_divergence/positive_density_constant/entropy_route/evidence/_index|evidence
folder]] holds the entry point, eight certificate modules, two helper
modules and two integer kernels in C++. The default run rebuilds both kernels
and checks the finite inequalities and enclosures that the evidence page
lists under clauses (a) to (g); it takes under a minute. The
programs do not check the entropy inequalities, the transport and census
lemmas, the routing construction, the local-limit count or Vandehey's
theorem. Those are the written arguments of the pages.

## Where the gain comes from and what was rejected

The numerical gain comes from the analytic inequalities and from the route,
not from a choice of parameters. The adaptive conductor records the true
binary total, and the continuous reference of Section 6 cancels the
conductor-rounding entropy exactly. The harmonic recurrence keeps the whole
reciprocal-information profile. Hellinger transport controls square roots of
the selected masses, so the histogram factor is paid once under a root.
Conditioning the first 22 letters avoids a rejection charge of $3^{22}$. In
the route, fixed-length pairs of one common total have a common affine slope,
so their transform factors into exponential sums over powers of two. Keeping
the total valuation in the entropy argument gives joint mixing, and the
routing words leave the fixed point 1 at once, so selected words count first
hits with no repetition across lengths.

Three inferences were tried while the argument was drafted and rejected, and
neither theorem uses them. Averaged ternary mixing does not give a lower
bound at a specified integer. Conditioning on one total valuation does not
remove the degree histogram without paying for the rarity of that total.
Finite inverse coverage, even at large moduli, does not prove coverage at all
precisions.

## The route beside the attack's sketch

[[research/g2_divergence/positive_density_constant/_index|The attack's
sketch]] keeps Lau's construction and replaces his seed. This route changes
the construction instead. Its favorable set is a cylinder of depth
$q=3561250$, against the depth $d_0=5\cdot2^{160}$ of Lau's good residues, and
no cutoff $2^{2^{352}}$ enters Theorem 1.2. Its seed is the routing word of
Theorem 9.1, whose total valuation $K$ is near $3^{q/10.9}$: Lau's single
letter with a smaller exponent. So both constants here have the shape $2^{-K}$
with $K$ exponential in the conductor, and the remaining level is the route.
[[research/g2_divergence/positive_density_constant/seed_coverage|The seed
page]] lists the leads for a shorter route. The attack's target asks for a
double tower $2^{2^k}$ with a moderate explicit $k$. The attack page records
this route as meeting that form, with $k$ near $519097$, and stays open for a
smaller $k$.

**What a shorter route would give.** Sections 14.4 to 14.6 use the routing
words only through three properties: each is a legal inverse word at the
integer 1 whose source lies in the favorable class mod $3^q$, each leaves 1
at its first step, and all have one length $d$ and one total valuation $K_r$.
Read with a single such word in place of the family of Section 14.4, they
give

$$
\underline d(\mathcal B)\ge\frac{3^{d}\,2^{-K_r}}{450L}.
$$

A word with every letter at most 6 has $K_r\le6d$, so the statement RC of the
seed page, at precision $q$ and a depth linear in $q$, would give a density
constant $2^{-O(q)}$, a single exponential. This reading of
Section 14 is made here and has no check beyond that; it does not transfer
to Theorem 1.1, whose clocks use the reserve $K>20002\cdot480000$ of
Section 12.

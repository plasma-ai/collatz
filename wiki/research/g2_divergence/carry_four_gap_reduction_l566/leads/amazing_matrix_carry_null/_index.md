---
name: research/g2_divergence/carry_four_gap_reduction_l566/leads/amazing_matrix_carry_null
desc: |
  Open lead (literature): Holte's amazing-matrix theory, developed
  by Diaconis-Fulman, gives the exact Markov law of base-b carries
  under repeated addition -- explicit stationary distribution and
  spectral gap -- the natural null model for the frequency of
  near-saturated times in L541's Kummer gauge, and a template for
  the G1 design law's distributional toll consumption stated as a
  theorem, not a Cesaro average.  The summands 2x and x+1 are
  dependent: a target model, not a proof.  Tier-0 context.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T22:12:08Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/leads/amazing_matrix_carry_null

[[research/g2_divergence/carry_four_gap_reduction_l566/leads/_index|..]]

***

**Status: open.**

**The observation.** J. M. Holte, "Carries, combinatorics, and an amazing
matrix", American Mathematical Monthly 104 (1997), 138-149, proves that when
\(n\) integers with iid uniform base-\(b\) digits are added, the column
carries form a Markov chain on \(\{0,\dots,n-1\}\) with an explicit
transition matrix, stationary distribution the Eulerian law
\(\pi(j)=A(n,j)/n!\), and eigenvalues \(1,b^{-1},\dots,b^{-(n-1)}\);
P. Diaconis and J. Fulman, "Carries, shuffling, and an amazing matrix",
American Mathematical Monthly 116 (2009), 788-803, identify that matrix with
the descent process of repeated riffle shuffles and make the convergence
rates explicit.  The Syracuse odd step is one such addition per step: the
two-summand sum \(2x_i+(x_i+1)=3x_i+1\), whose carry count \(c_i\) is the
statistic [[theory/g2_divergence/L541_saturation_ledger_and_dfa/_index|L541]] (tier 0)
pins in the exact per-step ledger \(s_2(x_{i+1})=2s_2(x_i)+1-t_i-c_i\) and,
in its clause (b), bounds in the Kummer gauge at bounded depth
(\(\limsup_n n^{-1}\sum_{i<n}(s_2(x_i)-c_i)\le B-0.415\) when
\(t_i\le B\)); that Cesaro bound is quoted on L541 at author-recorded
standing, with no proof filed in this repository.  At the instance the ledger consumes -- base 2, two summands
-- the null chain lives on \(\{0,1\}\) with stationary law \((1/2,1/2)\) and
spectral gap \(1/2\): under the iid-digit null, carry columns come at
density one half with geometric decorrelation.  Cited as literature: tier-0
context, and nothing here re-proves or grades either paper.

**Where it points.** The G1 gap,
[[research/g2_divergence/carry_four_gap_reduction_l566/doors/cesaro_positive_density/_index|the
cesaro_positive_density door]]: the SAT branch holds Cesaro saturation only,
and the branch kill needs positive density of near-saturated times
(\(s_2-c\) near its ceiling).  The amazing matrix supplies the two things
that upgrade lacks a shape for.  First, a null model: an exact stationary
frequency for every carry state, against which "the orbit is near-saturated
with positive density" becomes a measured deviation from an explicit law
rather than an unquantified hope.  Second, a template for the door's design
law -- a SAT-side kill must consume the \(v_2(x_i+1)\) toll distributionally
-- rendered as what such a theorem LOOKS like when finished: a stationary
distribution with explicit mass per state and a spectral gap, not a Cesaro
average.

**What it rests on.** Corpus side:
[[theory/g2_divergence/L541_saturation_ledger_and_dfa/_index|L541]]'s clauses (a)
and (b) supply the exact ledger and the Cesaro bound the null model would
calibrate, and the G1 door (linked above) carries the design law for which
this lead supplies the target shape.  Literature side: the two Monthly
papers cited above in full.  Neither is on the shelf; the nearest held
material, [[../library/collatz_stochastic_models|the stochastic-models
shelf]], models orbit sizes and stopping times (Kontorovich-Lagarias,
Terras, Korec), never the per-column carry process itself.

**The honest caveat, stated as the obstruction it is.** Holte's hypothesis
is iid uniform digits across summands, and the ledger's summands are
maximally dependent: \(2x_i\) is \(x_i\) shifted one column, and \(x_i+1\)
is \(x_i\) with its trailing one-block flipped.  The iid-digit hypothesis
fails outright, so the amazing matrix is a target model -- the null to
measure the true carry process against -- never a proof about T-orbits, and
no standing moves anywhere in this tree on its account.

**Sign-site.** The \(+1\) is the second summand itself: the toll
\(t_i=v_2(x_i+1)\) reads exactly the trailing flip that distinguishes
\(x_i+1\) from \(x_i\), so the dependence that breaks the iid null is
concentrated at the sign-site.  A repaired null that keeps the +1's digit
correlation while randomizing the rest is precisely a distributional
consumption of the toll -- the design law again, read off the model's
failure mode.

**What would upgrade it.** Derive the stationary law of the actual carry
chain of L541's ledger -- the addition \(2x+(x+1)\) with the summands'
dependence kept -- conditioned on bounded depth \(t\le B\), and compare its
saturated-state mass against the quoted Cesaro bound \(B-0.415\).  Then
price the orbit-vs-chain discrepancy with a tilt certificate in the corpus's
own style:
[[theory/g2_divergence/div/L536_corridor_entrance_band_package/_index|L536]] (open,
quoted with no proof in this tree) tilts confined-word counts to the iid
geometric law at \(x^*\) and records the deficit as certified;
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]] prices
survival with an exact rational tilt (\(t=41/24\)) and a Beatty floor from
one integer inequality.  A chain law plus such a certificate promotes this
lead to a route on the G1 door; a proof that no conditioning of the
dependent chain keeps positive saturated-state mass would kill it, and
would be worth recording as a fence in its own right.

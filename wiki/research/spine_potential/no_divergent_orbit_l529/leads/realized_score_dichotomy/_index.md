---
name: research/spine_potential/no_divergent_orbit_l529/leads/realized_score_dichotomy
desc: |
  Lead: every positive integer's word is score-forced -- theta ->
  -infinity linearly (home; side by L147(c)) or theta -> +infinity
  with summable deficit (divergent; by L683 through the exact deposit
  product) -- the middle band is empty of realizers. The deposit
  half of DIV* is seedless; the enemy narrows to the
  summable-escape class E; L529 iff per-seed real divergence of the
  deposit series (2-adic sum -n). Core duplicates
  floor_forced_word_law; delta: tape form, E-narrowing, escape clock.
  Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T20:55:23Z
updated: 2026-10-07T20:45:03Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/realized_score_dichotomy

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

***

**Lead, tier 0 (author-recorded). The composition has been
re-derived and machine-checked (600,000 fresh exact orbit clocks;
mutation controls firing), but no script, output or record of that
check is retained with this page — unretained probe evidence, never a
tier.** Held inputs cited at live standing:
L683 (FLOOR, tier 0), L146(P3)/L147(c) (tier 0), L601/L685 tape frames
(tier 0, cited as leads). The score/summability CORE of this page is not
novel on this tree: it already lives in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]]
in Syracuse/anchor coordinates (at the p-th odd shortcut clock,
2^(-theta) = 1/R_p and the deposit term is exactly 1/(3R_p)) and in
L325(c)/(e). This page states the tape-coordinate form, the middle-band
emptiness, the enemy narrowing, and the walking-rung/escape-clock
instruments that the anchor-coordinate row does not carry.

## The dichotomy

With theta_N = O_N log2(3) - N (used only through integer power
comparisons), S_N = Sigma_{k<N, w_k=1} 2^k 3^(-O_{k+1}), and the exact
identity m_N := x_N 2^N 3^(-O_N) = n + S_N = n Prod_{odd k<N}
(1 + 1/(3 x_k)): every positive integer seed satisfies exactly one of

- (HOME) theta_N -> -infinity linearly; the orbit is eventually
  periodic; the side is forced by L147(c) (tier 0) -- 2^p > 3^r on any
  plus cycle -- and independently by deposit positivity read on the
  self-reading law's diagonal;
- (ESC) theta_N -> +infinity AND Sigma_{odd k} 2^(-theta_k) < infinity;
  the orbit diverges; forced by L683 (tier 0): the reciprocal-sum floor
  bounds the deposit product, so 2^(theta_N) = x_N/m_N -> infinity and
  the deficit sum is exactly 3 S_infinity < infinity (each odd term
  2^k 3^(-O_{k+1}) of S_N is 2^(-theta_k)/3).

Middle-band emptiness: a two-sided-bounded theta forces infinitely many
odd deposit increments >= 2^(-sup theta)/3, so m_N -> infinity, while
x_N = 2^(theta_N) m_N bounded-or-divergent both contradict (bounded
orbits revisit and go HOME; divergent orbits force m_infinity finite by
L683). No positive integer's word tracks density log_3(2) with bounded
score discrepancy.

## Consequences

1. **Deposit-driven fragment kill.** A DIV* word with S_infinity =
   infinity has NO seed in Z_{>=1}: a seed would diverge
   (x_N >= P_N(1+S_N) -> infinity), and divergence forces S_infinity
   finite. The enemy class of the tape form narrows to
   E := {theta_N -> +infinity, Sigma_odd 2^(-theta_k) < infinity}.
2. **Two-completion series form (equivalent reformulation).** L529 is
   equivalent to: for every n >= 1 the positive series
   Sigma_{w_k(n)=1} 2^k 3^(-O_{k+1}) diverges in R. The same series has
   2-adic sum -n. Bridges: (=>) L683 + the product identity; (<=)
   integrality floor + L147(c). The enemy object is a positive rational
   series with prescribed {2,3}-monomial terms, R-finite, with Z_2-sum a
   negative integer -- the q-difference/Tschakaloff object class. This
   narrows the hypothesis class of
   [[research/spine_potential/no_divergent_orbit_l529/leads/expanding_word_master_reformulation/_index|expanding_word_master_reformulation]]
   (the word-side integrality master): realized expanding words
   additionally carry summable deficit.
3. **Walking-rung self-reading laws.** At the orbit's own rung
   (N, O_N), conductor D_N = |2^N - 3^{O_N}|: the bridge numerator IS
   the deposit stream ([D_N(n mod 2^N)]_{2^N} = [eps_N C_N]_{2^N}); the
   exact displacement law n eps_N D_N = C_N - 2^N(x_N - n) has the cycle
   side law as its x_N = n diagonal; when the conductor outweighs the
   displacement the residue decodes the orbit value. One deposit stream
   read at three completions (seed mod 2^N; displacement mod D_N; growth
   in R). Machine-checked at 41,737 rung clocks with four mutation
   controls firing (no script retained with this page); candidate
   consumer: the inter-event transfer law
   named missing on
   [[research/spine_potential/no_divergent_orbit_l529/routes/residual_region_map/_index|residual_region_map]]
   (event-free companion: one integer at one conductor per clock).
4. **Escape clock.** Every divergent orbit has a finite last admissible
   walking clock N* (walking-rung admissibility trichotomy: home orbits
   eventually tight Q_N = 1; divergent orbits eventually Q_N = 0 at
   summable speed; the pinned transport spine's Q in [6,478] is the
   strip-approximant middle). L529 in one sentence: every orbit's
   walking rung is eventually tight. A death-height companion on fixed
   conductors: positive integer towers die (r_m = 0 for 2^m > Dx) while
   verified TIF*-class words and the ghost never die -- the observable
   consumes integrality in its domain by definition.

## Map

1. HELD -- L685's shell (tier 0) or L315's two-horn assembly (tier 2):
   L529 read on words.
2. HELD -- L683 (tier 0): convergent reciprocal sums on divergent
   orbits.
3. HELD -- the product/deposit identity (elementary, L10(b)-shaped,
   machine-verified; core in floor_forced_word_law).
4. GAP (small; the dichotomy composition as one auditable statement) --
   owner: offered upward for minting; the write-up plus fresh-context
   audit is the work.
5. GAP (the residual, the real fight) -- no word of E is
   integer-seeded. Quasi-affine E-words fall to VW-conditional families
   (L602's source lead, conditional on published VW 1989). The un-priced
   remainder is the sub-linear score band of E; its canonical structured
   inhabitants are Sturmian-corridor words (see
   [[research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/_index|sturmian_corridor_annex]]
   for the annexation instrument on the H1 side). Owners: the tower
   front's theta/tape program and the bounded-depth face. The +1 must be
   spent again here: deposit positivity alone does not decide
   integer-seededness of E-words (verified TIF*-class words live in E in
   every cylinder).

## Lens

Completion pair R x Z_2 on ONE series (2-adic value = the seed; real
value = seed minus growth constant). The +1 enters as deposit
positivity, spent twice: L683's floor and the HOME side selection.
Ghost: every step consumes actual orbit integers (reciprocals, integer
congruences) -- the ghost ray supplies no seed. Twin: the side selection
flips (2^p < 3^r on twin cycles, exact: the 17-cycle's period product is
2^11/3^7) and L683 has no twin counterpart -- nothing transports;
divergence-side content, wall-scoped.

## What would sharpen this

An exact statement and fresh-context audit of the dichotomy as one
mintable row; a bound N* <= f(n) on the escape clock; and the residual
integrality bridge for E's sub-linear band -- the word-indexed
integrality demand that overlaps the recorded q-difference hole (a
positive {2,3}-monomial series R-finite with negative-integer 2-adic
sum must not exist).

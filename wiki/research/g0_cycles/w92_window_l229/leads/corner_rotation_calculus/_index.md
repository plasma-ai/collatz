---
name: research/g0_cycles/w92_window_l229/leads/corner_rotation_calculus
desc: |-
  Open lead: the corner cell is a certified CF convergent pair of
  log2 3 (L370), L120 parametrizes corner words as displacement
  perturbations of the mechanical rung word, and L363's convergent-free
  Lemma B already holds exact block-granularity regularity for that
  word's rotation class -- deviation multiset exactly q consecutive
  integers, extremal rotation pinned -- with L363's word constant c_w
  literally L120's rho. The instrument the zero-bin door's regularity
  question waits on. Tier-0 lead.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T22:29:11Z
---

# research/g0_cycles/w92_window_l229/leads/corner_rotation_calculus

[[research/g0_cycles/w92_window_l229/leads/_index|..]]

***

**Status: open.**

**Where it points.** The
[[research/g0_cycles/w92_window_l229/doors/zero_bin_automaton/_index|zero_bin_automaton
door's sharp unasked question -- is the residual word-class regular at
block granularity?]] -- and through it the
[[research/g0_cycles/w92_window_l229/doors/m92_residue/_index|(M92)/(M92+)
residue target, the one statement whose truth closes m = 92 without
the brute-force floor raise to X*]]. The observation: the corpus already holds an exact
block-granularity regularity calculus for precisely the word family
that inhabits the corner cell. It lives in another area, proved about
another program's schedule words, and it transports because it is
word-level exact arithmetic with no dynamical content.

**What it rests on.** Three recorded results, each read at its own
page's strength:

- [[theory/g0_cycles/L370_duty_atlas_descent/_index|L370 identifies the
  descent atlas's rung-184 sector as the doubled corner cell's shadow
  of the corner window W92*, in bijection with the surviving m = 92
  corner population, and its evidence certifies the corner cell (A, K)
  as a CF convergent pair of log2 3]]: the corner rung is a rung of the CF ladder of
  log2 3 -- the upper-convergent side, since Delta = 2^A - 3^K > 0 --
  and everything descent-side funnels to this one window.
- [[theory/g0_cycles/L120_achievable_set_parametrization/_index|L120
  parametrizes the corner's full word population exactly: the
  shape-(A, K) parity words are the valid displacements u of the
  mechanical base word p_t = floor(tA/K), every one reached through
  valid intermediates by single block-moves, with rho(s(u)) =
  sum_t 3^(K-1-t) 2^(p_t + u_t)]]: the residual word-class at the
  corner is a displacement ball around the rung's mechanical word,
  with block-moves as its native moves.
- [[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363's Lemma B
  proves, convergent-free -- only gcd(h, q) = 1 and q <= h enter --
  that the deviation multiset of EVERY rotation of the mechanical rung
  profile is exactly q consecutive integers ending at h - m_r, with the
  maximal deviation (h-1)/q attained once per pair, at the rotation
  r* = q^(-1) mod h]]: exact block-granularity regularity for the
  rotation class of the corner's base word, already a theorem.

**One evaluator, two names.** L363's word constant
c_w = sum_i 3^(q-1-i) 2^(j_i) over the 1-positions
j_0 < ... < j_(q-1) is formula-identical to L120's evaluator
rho = sum_t M_t 2^(u_t) = sum_t 3^(K-1-t) 2^(p_t + u_t) -- and both
pages name the object the same way, the affine constant of the T-side
pricing of the word. The two areas compute one object under two names,
and the dictionary between their coordinates is one line: with
j_i = p_i + u_i and p_i = floor(ih/q) (h = A, q = K), L363's deviation
j_i q - ih equals q u_i - (ih mod q). Lemma B's consecutive-integers
closed form is therefore a statement about L120's displacement ball:
the rotation class threads the ball as an exactly-understood skeleton
-- its deviation multisets are rigid, one window per rotation -- and
every corner word is a perturbation of a profile whose block structure
is exactly known.

**Fences.** Three, each load-bearing. First, only L363's Lemmas A and
B are convergent-free; the A = 3 budget theorem, the total rotation
order (argmax at the previous convergent numerator), and the extremal
limits are proved at SUPERCRITICAL rungs (3^q > 2^h), and the corner
sits on the opposite side of log2 3 (Delta > 0) -- their corner-side
analogs are work the upgrade owes, not citations. Second, L363 is
word-level exact arithmetic -- its own fence says no orbit statement,
no map dynamics, no sign content -- so the transported calculus is
sign-blind and can only ever be the instrument of a residue argument,
never the kill: the twin duty on the m92_residue door still gates any
closing statement. Third, navigation only: this lead asserts that the
pieces compose, never standing -- each endpoint's grade lives on its
own page.

**What would upgrade it.** Restate L363's deviation-multiset and
rotation-order calculus in L120's displacement coordinates at the
corner rung, and derive an explicit residue/deviation normal form for
the surviving word ball at the L229 cell -- the block-granularity
description of the residual word-class the zero-bin door's product
automaton would have to recognize. Then aim the (M92+) residue test at
that normal form, and with it
[[theory/g0_cycles/L371_t_equals_f/_index|L371-style determinant-prime
certificates -- the corner strip is already killed by three modexp
residues at the determinant prime 17218217]]. A route files when the
corner-side (upper-convergent) analog of Lemma B's rotation calculus
is written down together with its normal form; the lead dies if the
corner's displacement ball provably escapes every rotation's deviation
window with no block-granularity residue structure surviving the
perturbation.

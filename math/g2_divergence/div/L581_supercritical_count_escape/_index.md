---
name: g2_divergence/div/L581_supercritical_count_escape
desc: |
  L581 (supercritical count escape): on every divergent positive
  T-orbit whose tail is cofinally W-tame, the supercritical count
  nu -- and with it the strict supercritical mass S -- escapes to
  infinity along the (W+1)-tame times. Clause (ii) of the
  windowed_minimum_bound door bar, carried by proof; divergence
  consumed exactly once, through L326(iii). The DIV-face kill
  reduces to the H2 cap (clause iii) alone. Map: T, tail-window
  coordinates.
tags: []
sources: []
id: L581
statement: |
  Setting: positive shortcut orbit T(x) = (3x+1)/2 (x odd), x/2
  (x even); tail at r >= 0; w_j = x_{r+j} mod 2;
  O(N) = #{j < N : w_j = 1}; A(N) = 3^{O(N)}/2^N;
  T_W = {N >= 1 : A(N) <= 2^W};
  S(N) = (A(N)/3) sum_{j<N, w_j=1, A(j)<A(N)} 1/A(j) (the
  supercritical mass); nu(N) = #{j < N : w_j = 1, A(j) < A(N)}
  (the supercritical count);
  Psi^{sc}_{r,W}(M) = max({S(N) : N <= M, N in T_W} union {0})
  (the strict supercritical candidate). CLAIM: if the orbit is not
  eventually periodic (for positive integer orbits, equivalently
  divergent: a finite liminf revisits a value and closes a cycle)
  and T_W is infinite (cofinal W-tameness), then
  limsup_{N in T_{W+1}} nu(N) = infinity, hence
  limsup_{N in T_{W+1}} S(N) = infinity (each supercritical term
  exceeds 1/3) and Psi^{sc}_{r,W+1}(M) -> infinity. Divergence is
  consumed exactly once, through L326(iii) (unbounded odd-point
  ratio on distinct-value orbits); every other step is elementary
  word/orbit arithmetic. COROLLARY (realizability of the critical
  mechanical word): the mechanical word w from
  e(n) = max{j : 3^j <= 2^n} (multipliers in (1/3,3)) fires the
  same conclusion through its record highs with BOUNDED ratio on
  the computed schedule -- and it is not realizable as an infinite
  positive integer orbit: every fixed entering value is excluded
  at some prefix length by L584's Theorem C (all-scale values-form
  exclusion; B_safe >= h'-2 unbounded along the rung ladder), the
  tail sentence being L362's. [map: T, shortcut clock; tail-window
  coordinates; the width increment W -> W+1 is load-bearing in
  case 1b and not claimed optimal]
status: proved
tier: 0
depends_on:
  - L325
  - L326
  - L362
  - L584
created: 2026-07-29T17:20:00Z
updated: 2026-07-30T11:49:09Z
---

# g2_divergence/div/L581_supercritical_count_escape

[[g2_divergence/div/_index|..]]

[[g2_divergence/div/L581_supercritical_count_escape/_proof|_proof]]: Proof of L581: the even-run lemma, the band-crossing lemma, and
the exhaustive three-case analysis on the odd tame multiplier
sequence, with L326(iii) consumed exactly once (null-limit case)
and the realizability corollary for the critical mechanical word.

[[g2_divergence/div/L581_supercritical_count_escape/doors/_index|doors/]]: ...

[[g2_divergence/div/L581_supercritical_count_escape/evidence/_index|evidence/]]:
Machine evidence for L581: the S/R/Gamma skeleton and count/ratio bracket
exhaustively on all 4096 length-12 parity words with least positive
realizers, the crossing lemma with a narrow-band mutation control, the
even-run and odd-step lemmas, the L325(c) factorization bridge, the
mechanical schedule regenerated independently (multiplier band, bounded
ratio, unbounded S along record highs), and the capped (100)^inf stream
exhibit. Exact int/Fraction arithmetic; exit 0 = green.

[[g2_divergence/div/L581_supercritical_count_escape/leads/_index|leads/]]: L581's leads shelf: the post-FLOOR wall and sign records — the
diagonal-exposure wall (Statement A the brick; the pinch scoped to
depth >= 3) and the anchored cost's plus/mirror sign separation.

[[g2_divergence/div/L581_supercritical_count_escape/routes/_index|routes/]]: Route shelf of the supercritical count escape: sharpenings and
successor statements of L581's escape mechanism.

***

**Significance.** The first clause of the
[[g2_divergence/L568_coset_minimum_reduction/doors/windowed_minimum_bound/_index|windowed_minimum_bound]]
door bar carried by proof rather than by candidate design: on every
divergent, cofinally-tame germ the strict supercritical candidate fires one
width up. Through the face freeze on
[[spine_potential/L528_g2_prime_top_density_kill/_index|L528]]'s ladder this
reduces the DIV face {Div and CT and H2} to its 2-adic half alone -- the H2
cap on S along the tame times (the SC_HIRC obligation): if that cap holds on
the escaping-germ family, the face is empty. The proof's shape is the
door's design law in action: cases 1a/1b/2a are pure word arithmetic, and
the single step that consumes the orbit -- the null-limit case, where
[[g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]](iii)'s
unbounded ratio forces band-crossings -- is exactly the value-growth
consumption the bar demands of clause (ii). The corollary closes the
realizability question the critical mechanical countermodel leaves open:
that word fences proofs, not orbits.

**What this claim does NOT assert.** No H2 cap: clause (iii) (SC_HIRC --
H2 bounds S along the pd/tame subsequence) is untouched and remains the
door's single remaining obligation; the face is not killed and L528 is not
advanced at the ledger level. Width optimality (whether width W itself
suffices) is open. No novelty is claimed for the ingredients -- the
multiplier walk, the crossing observation, and the record-time device are
elementary, and [[g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]/L326
own the factorization and the unbounded-ratio theorem; what is claimed is
the composition. The twin is out of scope by construction (the strict
candidate reads the +1 carry, which changes sign on T_-; L326 is a +1-side
row); the creature's hypothesis fails (eventually periodic); the
constant-stride ghost is not a T-orbit and A, S, nu are undefined on it.

## Roadmap

- **Verify leg (staged this iteration):** fresh-context adversarial
  verification of the whole statement -- the proof is two lemmas + three
  cases + one tier-1 citation, sized for a single verify pass; pooled with
  the standing docket (L563, L564, L571) at the owning front's next PLAN.
- **The consumer chain:** the door's clause-(ii) row cites this claim; the
  next pose at the door is clause (iii) (SC_HIRC at width W+1), fenced by
  the critical-word countermodel (any proof must consume a fixed integer
  realizer at unbounded precision) and shaped by the tame-skeleton fence
  (S at tame N reads only W-tame indices).
- **Width optimality** (does W suffice?) -- open, cosmetic for the face.

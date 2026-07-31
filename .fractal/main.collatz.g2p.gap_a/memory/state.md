---
name: state
desc: |
  GAP A lane position: what is filed and stands, the live thread and its
  frontier, and the next-pose material. Describes the work, not the
  timeline.
tags: []
sources: []
created: 2026-07-31T15:00:00Z
updated: 2026-07-31T17:30:00Z
---

# state

## Position

The route
`math/spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/`
is FILED (status open, tier 0, all rungs candidate-proof unless marked
computational). Its standing content:

- **Theorem A** (exact-regime rigidity): `EXACT_N ⟺ v₂(u_N) = 1 + d_{N+1}`;
  forced successor (FORCE); A3 tail-realization equivalence with the **E1\*
  effective onset** (`N > log₃ m₀`); pullback-sign qualifier discharged for
  the kill direction.
- **Theorem B** (all-period periodic exact-skeleton kill): NT forces the
  pattern supercritical; the affine return's valuation drain forces
  `y₀ = y* < 0`, impossible. No period bound. Classical core declared.
- **Corner valuation laws** (ADM/LET/DROP/ODD/RUN/V3) with the even-valuation
  subclass kill at exact exit time `(V−2)/2`; twin control (ODD transports,
  twin cycle satisfies it — necessary, never a kill).
- **The equivalence box**: GAP A on the corner ⟺ no corner-confined
  divergent positive integer; all-odd valuation invariant necessary.
- **Theorem C** (the depth-2 return system): every confined orbit ≠ 1 has
  infinitely many depth-2 returns; `3X_k−1 = 2^{2r_k+4}u_k`; run length
  exactly `r_k`; recurrence `1 + 3^{r_k+2}u_k = 2^{2r_{k+1}+3}u_{k+1}`;
  affine form `z_{k+1} = λ(r_k)z_k + 1`, `λ(r) = 3^{r+2}/2^{2r+3}`,
  `z = (3X−1)/2`; corrected-scope C3 exit table (the x=27 → 31 witness kills
  the unqualified continuation reading); converse exact with `u₀ ≡ 2 mod 3`
  (no spurious trajectories); C4 cylinder pin `2^{3K+2R+4}` (driver's
  augmented code reads `3K+2R+5` — both sharp, both documented).
- **Theorem F** (the mod-8 return criterion — the door's own object): exit
  alternative at the next candidate anchor is a function of
  `(r mod 2, u mod 8)`, one admitting cell per row,
  `u ≡ −3^{−(r+2)} (mod 8)` (mod 24 with the free `u ≡ 2 mod 3`); F1′ the
  3-adic side auto-rigidifies at return images (mod-9 pinned by r mod 3) so
  mod 8/24 is the ENTIRE fixed-modulus content; F4 the residual
  odd-valuation face is a congruence at NO fixed modulus. Twin transport:
  the twin's realized cycle sits exactly in the twin's admitted cell
  `(r,u) = (0,1)` — sign spent.
- **Theorem G** (unconditional, cycles included): G1 zero resets recur
  (descent: `λ(1) = 27/32 < 1` against floor `z ≥ 160`); G2 unconditional
  reset-mean cap 0.4974/zero-density floor 0.5335; G3 the rate dictionary
  `γ = α − βρ` exactly (growth rate and reset mean in linear
  correspondence).
- **Theorem D** (divergence price): exact telescope; divergent orbits have
  reset mean ≤ `(1−p*)/p* = 0.4094…`, zero-reset density ≥ 0.5906, depth-2
  density ≥ p* — the value-side face of M2's price, derived without
  consuming M1/M2. Sharp for the abstract affine recurrence only.
- **Theorem E** (the two-frame weld): the corner is a bounded-depth class
  (V=2), so DICT's IFF + L647's monotonicity give — GAP A's corner
  obligation ⟺ `Φ_j → ∞` on every corner NT word ⟺ `Z_j → ∞`. One lever,
  not two. The reset→window translation is NON-LOCAL at tested widths ≤ 3
  (prose judgment, dead_route_probes probe 2).
- **Bounded-reset stretch obstruction**: every finite reset word is one
  inhabited cylinder (C4), so no finite-forbidden-pattern or bounded-horizon
  proof kills the subclass; three reopening conditions filed (coercive
  height inequality; exact Φ/Z lower bound from bounded resets + NT;
  bounded-reset realizer must be eventually periodic).
- **Dead-route facts**: no forbidden reset transition (census scope, prose);
  fixed-modulus face exhausted at 8/24 (theorem-grade wall on
  modulus-refinement poses); local reset→window translation dead.
- **Evidence**: five deterministic stdlib drivers green at the filed
  location (main.py, corner_law.py, return_system.py — patched
  discriminating gate, mod8_return_criterion.py, dead_route_probes.py);
  carded outputs under evidence/out/.

GAP A is OPEN. Bar clauses 1 (full quantifier) and 4 (L260/L261 aperiodic
bulk) FAIL/OPEN; 2, 3, 5 PASS for the partial theorems. All ground gained,
never bar-passing.

## The live thread and its frontier

The open gap (route chain item 4): pointwise repulsion on the adaptive
aperiodic exact bulk — no positive solution of (C-rec) sustains the
odd-valuation demand forever while diverging; equivalently `Φ_j → ∞` on
every corner NT word. Next-pose material, in the route page's priority
order:

1. Reopening condition 1: a pointwise coercive height/valuation inequality
   coupling the moving demand to the growth of `z_k` — tested first on
   `r ∈ {0,1}`, stated for arbitrary bounded B. Sharpest levers: F's exact
   per-return cost (2 congruence bits + 1 parity bit; densities 1/4, 1/6,
   census-matched twice) and G3's dictionary (an enemy choosing its growth
   rate has no freedom left in its reset mean — test against the
   moved-corner RATE statement).
2. Theorem E's Φ-form: an exact lower bound on Φ_j/Z_j from bounded resets
   plus NT (reopening condition 2).
3. Do NOT spend on: x mod 2^k automaton refinements; density arguments;
   modulus refinements of F (exhausted at 8/24 — theorem-grade); forbidden
   reset-transition poses; local reset→window translations (widths ≤ 3
   dead); digit-only/finite-state poses (cylinder fullness pre-kills).

Off-charge lead routed to the parent: the cycle-side Diophantine window
(`R_p/p − c` pinned in `(0, ~2.1/z_min]` on a corner cycle of return period
p — Steiner/Simons–de Weger shape in return coordinates; GAP A does not
pose the cycle case; no rung).

## Standing duties

- Door page = parent's pen; the door-edit proposals are inline on the route
  page ("Proposed door edits"); never edit the door.
- Mint nothing; row-worthy results radio the parent.
- Race: gap_b runs GAP B on the same door under OR terms; the risk
  asymmetry (GAP A hard-equivalent vs GAP B sufficient-only) is with the
  parent (ACK `2AB1BA74`). The seed-pointer flag `45C6D798` is closed
  (parent ACK; the 4.14 filing landed the ground).
- Keep posting earmark pricing at each PLAN; parent judges at $750/$1,125.
- Display-gate note: two pre-existing offending displays on
  `L527 leads/corridor_family_dimension` (parent's terrain) were repaired
  mechanically this iteration (truncation markers only, no content change) —
  named in the outbox line.

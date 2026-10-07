---
name: research/spine_potential/g1_tower_kill_l527/routes/sparse_bank_stratification
desc: |
  Digit-sparsity strata restore fixed term count to the hop equation:
  a deep hop onto a bank with at most k nonzero binary digits is a
  (k+2)-term two-power S-unit form with 3-part linearly above the
  S-unit ceiling — per stratum globally finite. Along H1 this forces
  the bank's binary and ternary digit masses to infinity: the first
  theorem-shaped motion of the tape-infinitude currency along the
  demand stream. Fragment route; composition target: the reload law
  (digit-mass non-autarky).
tags: []
sources: []
status: open
created: 2026-07-30T04:35:00Z
updated: 2026-10-07T20:56:12Z
---

# research/spine_potential/g1_tower_kill_l527/routes/sparse_bank_stratification

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/sparse_bank_stratification/evidence/_index|evidence/]]: Exact-integer probes for the sparse-bank stratification: the seed/
conjugacy dictionary check, v_3-records on sparse banks against the
linear demand, and the two-base digit split of the hop integer on
108,227 separated-face census hops with zero failures.

***

**Status: open route (tier-0 throughout). Serves map gap g1 in the tape
currency of
[[research/spine_potential/g1_tower_kill_l527/leads/tape_infinitude_form/_index|tape_infinitude_form]]
(L527 ⟺ TIF\*). FRAGMENT ROUTE, twice-flagged: it survives weakening
TENDING → merely-unbounded (H2 overlap — opens nothing alone, the door's
clause 2), and it is SIGN-BLIND (the 3x−1 mirror satisfies the same
exclusions; the kill leg must be sign-consuming — a −1-mirror audit is
mandatory on any candidate composition). The digit-rigidity lane's
standing grave (measure rigidity is ghost-admitting; base-sparse-only
is structural) is reopened here exactly because TIF\* makes the enemy
configuration itself the tape-finite — base-2-finite — seed; the
grave's reasons remain the bar any result here must clear.**

Corrected on 2026-10-07: the forced binary tail of `3^d·m` (it is
`0 1^{d'} 0^{g−1} 1`, not an all-ones block, once `g ≥ 2`), the odd case
of the LTE face (`v_3 = 0`), the scale of the sparse-bank `v_3` records,
the strictness of Stewart's bound, and which form of Evertse's theorem the
stratification needs.

Lens: R (DIV\* growth `P_N(1+S_N) → ∞`) vs Z_2 (the binary tape of
`ν(w)`); transfer identity the cylinder identity `x_N = P_N(n + S_N)`
(the tape lead); sign-site the carry recursion
`C_{N+1} = 3^{ω_N}C_N + ω_N·2^N`, compounding through an odd run into
the Mersenne carry — in the displays below the +1 enters as the
inhomogeneous term `−(2^g − 1)`, whose positivity is the forms'
nonvanishing.

## The digit split of the hop integer (elementary; probed exactly)

At every anchor hop THEOREM U (L379, tier 1, fenced to the hop identity)
gives `B := 3^d·m + (2^g − 1) = 2^{d'+g}·m'`, and on the separated face
`2^g − 1 < 3^d`:

    s_2(B) = s_2(m')                    (the 2-power shift preserves ones)
    s_3(B) = s_3(m) + s_3(2^g − 1)      (no ternary carries below 3^d)

— **the hop integer carries the landing bank's binary digit count and
the source bank's ternary digit count simultaneously** (probe:
108,227 separated-face hops over odd seeds < 20000, zero failures —
`evidence/probe.py`). The deep demand `v_2(B) = d' + g` says the binary
tail of `3^d·m` is forced: `3^d·m ≡ 2^{d'+g} − 2^g + 1 (mod 2^{d'+g+1})`,
read from the top a 0, then `d'` ones, `g − 1` zeros and a final one
(for `g = 1`, a 0 above `d' + 1` ones); dually,
`v_3(2^{d'+g}·m' − (2^g − 1)) = d + v_3(m) ≥ d`: the 3-part of an
integer assembled from the landing bank's binary digits is at least the
source depth.

## The stratification (the route's mechanism)

For fixed `k`: a hop landing on a bank with `s_2(m') ≤ k` writes
`2^{d'+g}·m' − (2^g − 1) = 3^d·m` as a **(k+2)-term ±2-power S-unit
form with 3-part `≥ 3^d ≈ 3^{0.63(d'+g)}`** — FIXED term count per
stratum. This is what re-opens the S-unit lane that died on term-count
growth (the unrolled N-term relation): sparsity strata are the
fixed-count slices the S-unit machinery demands, and the sliced
statistic is the demand stream's own digit mass. Per stratum, split
honestly:

- the `(k=1, g=1)` face is EXACT and elementary by lifting-the-exponent:
  `v_3(2^{d'+1} − 1) = 1 + v_3((d'+1)/2)` for `d'+1` even, `0`
  otherwise — a Mersenne landing can never absorb a deep source;
- SHORT banks (`log m'` small against `A/(log A)²`, any digit pattern)
  close effectively via the dual v_3-side two-log cap below;
- TALL sparse banks (few bits, spread out) are the stratum's honest
  ineffective corner: Evertse's S-unit finiteness (the import already
  carried for L580, cited as printed — ineffective, no count of
  solutions in the 1984 paper; the term `3^d·m` is no S-unit, so the
  stratum consumes
  [[../library/evertse_1984_sums_of_s_units/theorem_1|Theorem 1]]
  (page 227) in its (c, d, S)-admissible form, which admits that term
  only while the 3-free part of `m` stays below a fixed power of the
  height — the S-unit case L580 states does not reach it; the
  coefficient-uniform count upgrade
  is the ESS import already posed on L580's shelf) gives global
  finiteness per stratum without onsets; the covering-congruence sieve
  genre (Dimitrov–Howe, arXiv:2105.06440: powers of 3 that are sums of
  ≤ 22 distinct powers of 2 are explicitly bounded, elementary, beating
  Baker by tens of orders on its instance) is the posed effectivity
  upgrade for small k.

Probe (exact, `evidence/probe.py`): records of
`v_3(m'·2^A − (2^g − 1))` over `1 ≤ g ≤ 12`, `A ≤ 1500`, sparse banks
`m' ∈ {1, 3, 5, 9, 17, 257, 65537}` are 8–9, below `2·ln A` (≈ 14.6
at `A = 1500`) and near `log_3` of the ≈ 18,000 `(g, A)` pairs tried,
against the demand's needed `d ≈ 0.63·A` (hundreds) — the daylight the
strata live in. Scope: these are SHORT sparse banks; the tall-sparse
corner needs its own sweep.

**The dual v_3-side two-log cap (support display; referee owed).** The
in-corpus 2-adic Bugeaud–Laurent cap (the trichotomy route's certify
branch) has a p = 3 dual: `v_3(m'·2^A − (2^g − 1)) ≤
C·max(g, log m')·(log A)²` — "a deep source cannot land on a low bank,"
effective, and sign-consuming (nonvanishing of the form IS carry
positivity). Candidate rung pending a two-log hypotheses referee at
p = 3 (degenerate faces routed as in the 2-adic leg). Convergence
obligation, stated: this is the per-hop v_3-side of the same transfer
boundary bounded per-window by the endpoint-bank window ceiling and
per-pair by the Steiner-reduction sharpening on the recycling funnel's
hop-ceiling route — one boundary, three grains; any mint must cite all
three.

## What the route gives (the fragment, stated honestly)

Per fixed k, finitely many deep k-sparse landings EVER on a divergent
tail — so along any H1 tail `s_2(m_n) → ∞` AND (symmetrically in base 3
via the v_2 side) `s_3(m_n) → ∞`: **the bank's digit mass in both bases
blows up along the demand stream.** This strictly extends the
bounded-bank exclusions (bounded height `m ≤ M`) to unbounded sparse
families (a k-sparse bank can be astronomically tall): the door's
surviving "low returns" complement narrows to low HEIGHT — low digit
mass is excluded. Published per-instance calibration at the same site:
the two-base digit-count floor genre
([[../library/stewart_1980_two_bases/theorem_1|Stewart's]] effective
`s_2(N) + s_3(N) > loglog N/(logloglog N + C) − 1` for `N > 25`;
through the digit split it moves `s_2(m') + s_3(m)` at rate
`≈ log d/loglog d` along deep hops — doubly-log slow, and
window-financeable, so calibration not kill;
the growing-k technique of Bugeaud–Kaneko, arXiv 1704.00432, is the one
published method whose sparsity parameter may grow, the import candidate
for the k-diagonal). The onsets are per-k ineffective (or
doubly-exponential where effective) — the route's conclusions file under
the obstruction record's surviving shapes (consume the infinite tail;
per-orbit ineffective), never as finite-window laws.

## The composition target (the gap, named in the route's own currency)

**The reload law (digit-mass non-autarky).** With `η_M` the M-th binary
digit of `ν(w)` (the tape), TIF\* is exactly: DIV\* ∧ H1 ⟹ `η_M = 1`
infinitely often. The enemy is "the residue stream is eventually
constant"; the extended post-tape universality lead proves no finite
window of positional data forces a single `η = 1`, so the reload law —
each sufficiently deep new demand must consume a fresh seed bit,
infinitely often — can only be true tail-consuming or per-orbit
ineffectively. It is the demand-rate door's frequency law translated
into tape currency, and it is the door's territory; this route sharpens
it to one question: **can a word finance unbounded bank digit mass from
carry alone forever while DIV\* holds?** First construction step: the
exact carry-propagation formula for `η` at a run boundary (how the
Mersenne carry writes into `R_{M+1} − R_M`), then η-weight-vs-schedule
measurements on the tape lead's divergent-shaped templates (ones-density
≈ 1/2 there — the reload is empirically paid in full; the law must
explain why a word cannot cheat it while DIV\* holds).

## Posed sub-problem (the route's first rung; cheap, in order)

1. The derivation pass: the stratification from the Evertse import as
   printed, the vanishing-subsum induction walked explicitly (the one
   real seam); the `(k=1, g=1)` LTE face and the short-bank two-log face
   written with the in-corpus constants; the tall-sparse residue named.
2. The falsifier sweep (exact integers; `evidence/probe.py` is the seed
   script): all census anchor hops + all sparse odd `m' < 2^20` with
   `s_2(m') ≤ 3` at `A ≤ 10^4`; mutation controls — the 3x−1 mirror must
   behave identically (sign-blindness declared), the planted 3x+q
   inhabited-pole word (`q = 5077565 = 2^27 − 3^17`) must NOT be
   excluded, and a wrong-carry mutation `+(2^g + 1)` must break the
   identity plumbing.
3. The mechanical H2 check (the law must survive TENDING → unbounded —
   it does; file as fragment currency accordingly).
4. The ESS coefficient-uniform count import as the k-diagonal upgrade,
   converging with the upgrade already posed on L580's shelf.

## Dead ends (recorded so nobody re-walks)

Incompressibility/normality/complexity lanes are lens-blind here (the
enemy tape is finite by hypothesis and the word is computable from the
seed — complexity can never separate). Unrolling the S-unit machinery on
the seed's OWN sparse form fails — the carry `C_M` has unboundedly many
terms; the stratification works on the BANK side only. Real-side
readings of the seed series diverge on DIV\* words — the identity is
Z_2-only. The ergodic ×2×3 lane stays dead even with the enemy
base-sparse: the seed is an integer — the rational point where toral
rigidity says nothing; dimension statements are vacuous on points; and
in Z_2 the ×3 direction is an isometry (no expansion, no Furstenberg
phenomenon). The usable rigidity behind the reopened gate is
Diophantine — digits cost the subspace theorem, heights cost Baker; the
effective/ineffective boundary sits exactly between height and digit
mass.

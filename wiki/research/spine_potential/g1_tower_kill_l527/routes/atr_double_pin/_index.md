---
name: research/spine_potential/g1_tower_kill_l527/routes/atr_double_pin
desc: |
  Mint pose (candidate proofs, tier 0, audited on this ladder): the
  sharp carry sandwich (3^r-2^r) <= C_N <= 2^{N-r}(3^r-2^r) and the
  all-state 3-adic pin — past the optimal threshold H(j,r) every
  realized point is the least nonnegative residue of 2^{-N}C_N mod
  3^{O_N} and enemy tails are self-generated with zero free choices.
  Buys adversary removal and the Omega-closure bridge; the
  tail-exclusion stays outside; the sharp constant sits unnamed in
  L218's proof Step 0(a).
tags: []
sources: []
status: open
created: 2026-07-31T11:10:00Z
updated: 2026-10-07T21:16:46Z
---

# research/spine_potential/g1_tower_kill_l527/routes/atr_double_pin

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Status: open route (tier 0 throughout, author-recorded; the two candidate
proofs survived a fresh-context adversarial audit at this ladder's own rung —
a rung on this ladder, never a corpus tier). Mint decision belongs to the
L527 program; this entry is the pose, its evidence summary, and its honest
scope fences.**

## The pose (candidate proof, tier 0 pending grading on the L527 program)

**The sharp carry ceiling and the all-state 3-adic pin, in L601 tape
coordinates.** For every parity word and every `N` with `O_N = r`:

> `(3^r − 2^r) <= C_N <= 2^{N−r}(3^r − 2^r)`,

both ends sharp (`1^r 0^{N−r}` / `0^{N−r} 1^r`); equivalently
`P_N S_N <= (3/2)^r − 1`. Consequently, for every seed `n >= 1` and every `N`
with `r >= 1` and

> `n <= H(N,r) = 2^N − 2^{N−r} + floor((2^N − 1)/3^r)`:

the realized point `T^N(n)` is the least nonnegative residue of
`2^{−N} C_N mod 3^{O_N}`, and the entire tail word is the parity itinerary of
that residue — enemy tails are self-generated word functionals with zero free
choices past an explicit index `j_1(n) = log2 n + O(1)`.

**Claims:** adversary/adaptivity removal for every demand-law consumer (the
u-system normal form); the exact Z3-side class-splitting coordinate (dyadic
carry position within each `(N,r)` class) with its own earned archimedean
leg; the sharpened general form of
[[theory/wall/wallb/connector/L402_am3_arrival_lock/_index|L402]]'s AM-3 mechanism (tier read
live at filing: proved 0) in the full-state, every-index coordinate.

**Does NOT claim:** the tail-exclusion — that the Omega-word cannot stay in
the residual cell — which is the full hard gap and remains open; any cycle
statement (the twin's five-cycle survives the sign flip — calibration exact:
`Sum 2^{i_k} 3^{−k} = 5` on the twin's five-cycle); any archimedean growth or
DIV* input; any novelty for the congruence itself (Terras / L66(3) / L218
terrain).

**Priority line (required at mint):** the sharp constant appears verbatim as
an unnamed pointed-word intermediate inside
[[theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218]]'s proof Step 0(a)
(`S_w <= 2^{N−K}(3^K − 2^K)`, the same push-to-top argument; tier read live:
proved 0). New content is confined to: all-word scope, equality-word
identification, the optimal-truncation threshold `H(j,r)` (proved optimal via
the `ceil − 1 = floor` identity; at `j = r` the first word-compatible seed
past `H` genuinely fails, `M = 2^{j+1} − 1`, `x_j = 2·3^j − 1 > 3^j`), the
autonomy packaging, and the sandwich's lower end `3^r − 2^r <= C_N`. One
outside lookup owed before any novelty wording: Garner 1981 (PAMS 82(1)) /
Terras 1976, for the rho-normalized form `rho_j <= (3/2)^{a_j} − 1` with
equality-word identification — presence there demotes residual novelty to
corpus packaging, which the route's value case survives (it never rested on
world-novelty).

**Kernel path:** pose over `Collatz.L601.carry/ones/sValue`, consuming the
kernel-proved `Collatz.L601.cylinder_identity` and `sValue_succ`
([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]], tier read live: proved
0) — no identity re-derivation; two arithmetic inductions, low price.

## Evidence the pose stands on (machine-checked, exact arithmetic; all at
this ladder's tier-0 rung)

The counts below are author-recorded; no harness is retained with this route,
so they are not re-runnable from the tree.

- Reconstruction of the pin on every seed `M <= 2^20`: 4,194,304 checks, zero
  failures; 821,046 tail letters regenerated from the residue alone; the
  threshold mutation (first seed past `H`) fired 1,398,052 times.
- Sharp-bound leg at fixed odd mass: 13,622,934 checks, zero failures,
  including 340,983 instances beyond the pre-sharpening threshold.
- Fresh-context adversarial audit of both candidate proofs: proof (a)
  survives with one repairable enthymeme at the maximization step (replace
  "every summand is positive" by monotonicity in each `k_i` plus the
  componentwise greatest element `k_i <= j − 1 − (r − i)`); proof (b)
  survives and is strengthened (optimality of `H`); the autonomy recursion
  survives in both branches including modulus-lift validity.

## Map sketch (for the L527 program to adopt, rank, or grade dead)

1. **Pin (this route).** Candidate-proved above; kernel-priceable over
   `Collatz.L601` (tiers read live: L601 proved 0, L687 proved 0, L688
   proved 0).
2. **Partition consequence (short, derivable at mint; WordH1 reading
   disclosure: H_K, the kernel-literal eventual-forall form — the pd-free
   stratum is free-killed by the pd-discharge corollary under either
   reading).** Call an infinite word *eventually self-generated* if from some
   index its tail equals the autonomous extension of its own prefix. For
   abstract H_K words: if `w` is never eventually self-generated then `nu(w)`
   has infinite binary support. Derivation: finite support means
   `nu(w) = n in Z_{>=0}` (L601); `n = 0` forces the all-zero word, whose
   every position is pd at depth 0, failing H_K non-vacuously; so `n >= 1`,
   `w` is realized by `n`, the orbit eventually has `O_j >= 1` and passes the
   threshold at `j_1(n)`, making `w` eventually self-generated —
   contradiction. So TIF*_min's content collapses onto the eventually
   self-generated class: **the only H_K words that can falsify the tower
   kill are those whose tail is exactly the parity itinerary of their own
   least-residue stream.** Implication direction: equivalent (both sides land
   back on L527 via L687); bridge price: the two candidate lemmas plus
   L601/L687, all present at their live tiers.
3. **Residual-cell demand law (GAP, owner: the L527 program).** On the
   self-generated class the whole state is `(y_j, 3^{O_j})` with `y_j`
   evolving by `T` and H1 constraining the word; a kill needs H1 to force the
   residue stream to exit every cell cofinally — the tail-exclusion. Nothing
   in this route advances it; the moving-ball/cocycle coordinate (the
   least-residue closure off periodic rays) is the natural vocabulary. This
   is the full hard gap, stated as owned and open.

## Lens accounting

Sign-site: monomial positivity closes the archimedean tangency channel for
`c = +1` (`Lambda = M + s_inf > 1`; the twin's open channel carries its real
cycles — calibration exact); the Mersenne carries live in `C_j`.
Ghost-separating at every tail step: `x_j in Z_{>=1}` is the lift; the
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] ghost has no integer
values, so the rule never fires. The Omega-closure reading is a
reformulation of realized (equivalent; bridge as map item 2).

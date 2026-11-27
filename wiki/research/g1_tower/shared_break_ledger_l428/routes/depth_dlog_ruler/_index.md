---
name: research/g1_tower/shared_break_ledger_l428/routes/depth_dlog_ruler
desc: |
  The depth–dlog ruler: depth is pinned in one class mod 2^{K−2} by
  the mantissa-carry phase, equal at deep arrivals to its truncated
  base-3 dlog. The phase-transport recursion is derived and
  verified at scale: the demand stream is the valuation ruler
  sampled along a one-variable dlog walk with poles at the two unit
  rungs, a half-Fermat ladder converging to log_2adic(−3)/4, and one
  tracking class per scale. Serves g1. Posed: mint the dictionary,
  then the scale-doubling digit-overlap lemma.
tags: []
sources: []
status: open
created: 2026-07-29T17:20:00Z
updated: 2026-11-25T08:44:18Z
---

# research/g1_tower/shared_break_ledger_l428/routes/depth_dlog_ruler

[[research/g1_tower/shared_break_ledger_l428/routes/_index|..]]

***

**Status: open route (tier-0 throughout). Serves gap g1 of
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/_index|the
map of record]] — the same object as this claim's coset form, read with
the dependence inverted: the depth is demanded BY the mantissa state,
not the mantissa by the depths.**

## The dictionary and the ruler

At a THEOREM U hop `(d, m) → (g, d', m')`
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1;
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] coordinates, tier
1), put `K = d' + g`. For `K >= 3`:

- **(R1, gate)** `u := (1 − 2^g)·m^{−1} mod 2^K` lies in the cyclic
  subgroup `<3> <= (Z/2^K)^×` — equivalently `u ≡ 1, 3 (mod 8)`, an
  index-2 condition coupling `m mod 8` and `g`. On the `g = 1` face:
  mantissas `≢ 5, 7 (mod 8)` are demand dead-ends
  (`v_2(3^d m + 1) <= 2` for EVERY `d`), and depth parity is pinned by
  `m mod 8`.
- **(R2, ruler)** `ord(3 mod 2^K) = 2^{K−2}` (LTE at 2 — the exact
  2-side mirror of L579(i)'s `ord(2 mod 3^k) = 2·3^{k−1}`), so
  `d ≡ ind_3(u) (mod 2^{K−2})`: the current depth is pinned in a single
  class by the current mantissa-and-carry phase. Equivalently (the
  dictionary form): for live `m` there is a unique
  `s(m) = dlog_3(−1/m) ∈ Z_2` with `v_2(3^d m + 1) = v_2(d − s(m)) + 2`
  on the correct parity; demand-`>= L` depths form ONE class mod
  `2^{L−2}` (AP-rigidity).
- **(R3, pinning)** Whenever `2^{K−2} > d` — every deep arrival — the
  congruence has one admissible value below the modulus and `d EQUALS
  ind_3(u)`: the depth IS the truncated base-3 discrete logarithm of its
  own phase.

Through L577(E) and
[[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](e): H1 in tending
form demands the depth stream to track its own phase stream to
ever-growing precision, eventually always, window by window — the
cross-hop, pd-history-conditional object in dynamical coordinates. The
records lens adds the burn-guard: pd is a suffix record, the clearance
recursion is a reversed-time Lindley recursion, the canonical witness
decomposition is regenerative splitting — that deterministic Wiener–Hopf
package is EXHAUSTED by L577/L578/L579; the silent spot is exactly the
record-increment law this route poses.

## Evidence (exact integers, inlined)

Exhaustive dictionary/dead-end checks over odd `m <= 511`, `d <= 512`, 20
dlog bits: 65,536 + 65,536 checks, zero exceptions; 1,536 AP-rigidity
checks; on genuine orbits (2,691 seeds: odd `x < 5001` and `2^N − 1`
skeletons through `N = 200`, 200 hops per seed) 49,069 ruler/gate checks,
40,237 minimal-representative equalities, 34,650 gap-one demand checks —
zero exceptions. Mutation controls all fire: negated carry, dropped `+1`
(the `m = 3^k` degeneracy), ruler shifted one class; the formal index-2
gate rejects exactly half (3,456/6,912) of formal pairs.

The transport recursion and its structure constants carry an independent
re-implementation at scale: 500,181 odd seeds (below 1,000,001),
11,521,388 hop occurrences, zero identity errors across the readout, all
four sampling formulas, the multiplicative `Φ` recursion at three levels,
the pole congruence (two-sided), the renormalization and sign law, the
ladder identities (`v_2(dlog_3 t_k) = k − 1`, `k = 2..12`;
`v_2(u_ν − Λ_3) = ν + 1`, `ν = 1..30`), and the one-class tracking census
through `ν = 20` (`b*_20 = 2868503` among 2^21 odd classes); every
mutation control fired at its predicted exact count (negated carry,
dropped `+1`, shifted ruler, dropped sign each 2,250/2,250 deduplicated
live hops; wrong-pole exactly the 556 hops with `ν >= 3`). Block law on
rung-center distances: zero violations over 139,107 maximal
constant-type blocks. One structure finding, scale-stratified honestly:
a reproducible pd-conditioned anti-tracking effect exists at `ν = 1`
ONLY (non-pd residual split 508:1,940 at the million-seed census, residue
0 mod 8 carrying it; the `ν = 2, 3, 4` splits are null) — `b*_1` is
exactly the class making the next hop live again, so this is a
bookkeeping lemma candidate, never cross-scale rigidity evidence.

## Lens

Completion pair: Z_2 depth at the address `−1` (`v_2(x+1)`, the run law)
vs the R height of the phase's coset representative. The `+1` enters in
the phase argument `1 − 2^g` (the Mersenne carry), at the tracked address
`v_2(x+1)`, and as the gate's index-2 cut. Ghost input: the law's objects
— mantissa, carry, coset phase — do not exist on
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]'s ghost (any integer
pair `(d, m)` generates a genuine orbit by hop autonomy, so synthetic
comparators must be word-level with formal mantissas, where (R1)–(R3) are
unsatisfiable as stated). Creature honesty (sharper than a bare
existence claim): the bounded-storage creature DOES carry the full walk
(a complete exact anchor table on its 27-cycle — it is the inhabited
pole of its own ladder rung, `5077565 = 2^{27} − 3^{17}`, base mantissa
equal to its word functional exactly), so per-block walk solvability can
never carry a rate law; the genuine map's discriminator is conductor
absorption — the `+1` leaves every rung conductor unabsorbed beyond the
two unit rungs, so every 2-adic approach to every pole costs exact
archimedean bits (per-word cap
`v_2(m·D_w − W_w) <= log2(m·D_w + W_w)`), refreshable only through the
carry channel; at `c = D_w` the torus collapses and the approach is
free. The whole identity layer is `3x + q`-covariant (the address
recursion cancels q exactly) — a rate law reading only walk objects is
pre-killed; the two non-covariant slots are carry positivity/pole
vacancy (the plus lane's pole is vacant always; the twin's is hit) and
the unabsorbed-conductor integrality above. Twin transport: the twin hop
identity swaps the two poles exactly (its deep-demand target is
`+(2^g−1)·3^{−d}`); a kill built on phase arithmetic must locate its
final pinch at the pole-role swap or the `q = 1` ladder.

## The transport recursion (derived; the route's first leg landed)

With the full address `m = ε·3^θ` in `Z_2^× = {±1}×3^{Z_2}` and the walk
coordinate `w = θ + d` (the address of `±3^d·m`), THEOREM U factors
multiplicatively through `f = 1 + (2^g − 1)·ε·3^{−w}` with
`v_2(f) = d' + g` exactly — the telescope factor carries the entire level
drop. Writing `Φ = 2^{−(d'+g)}·f = m'·(3^d m)^{−1} ∈ Z_2^×`:

```
ε' = ε·ε(Φ),   θ' = w + dlog_3(ε(Φ)·Φ),   w' = θ' + d'
```

— the G1 analog of the coset-minimum reduction's descent step
`δ_k = dlog(3^K·e'^{−1})` with the prime roles swapped: this walk moves on
the `⟨3⟩`-line mod `2^L` with steps from the unit parts of the `+1`'s
telescope factors, and division by `2^{d'+g}` is pure level descent — one
address bit consumed per T-step (`Σ(d'+g) = A`, the step index). On the
live face (`ε = −1`, `w` even — the `g ≡ 1` deep-demand face; the mod-8
gate recovered) everything collapses to one variable:
`demand = 2 + v_2(w)`, `m' = −u(w)` with `u(w) = (3^w − 1)/2^{2+v_2(w)}`
— **the demand stream is the valuation ruler sampled along a one-variable
2-adic walk.** Equivalently, in mantissa coordinates the demand is
`v_2(m − t(d,g))` with pole `t = −(2^g−1)·3^{−d}`: the rung-center family
`m*(d,g) = (2^g−1)/(2^{d+g}−3^d)` has EXACTLY two integral members (all
`d, g < 40`), the unit rungs `m*(1,1) = +1` (the trivial cycle) and
`m*(2,1) = −1` (the twin fixed point) — the two poles are the two rungs
where the S-unit ladder degenerates to a unit, and the `g ≡ 1` deep
target is `−1` itself, the trivial cycle's sign-twin (three coincident
identifications; the pole ladder `p_d = −1 − 2^d·3^{−d} → −1`).

Structure constants, all exact: renormalized step
`−m' = u_ν·(w/2^ν) mod 2^{ν+2}` at scale `ν = v_2(w)` with the
half-Fermat ladder `u_ν = (3^{2^ν} − 1)/2^{ν+2} =
Π_{0<k<ν}(3^{2^k}+1)/2 → Λ_3 = log_2adic(−3)/4` (`v_2(u_ν − Λ_3) = ν + 1`
exactly; the ladder is realized as the first anchors of the Mersenne
skeletons `2^{2^ν} − 1`);
constant-scale blocks freeze the step to "AP mod 2^ν" ONLY (the step is
mantissa-dependent above `ν + 2` bits — never import the S-unit family's
full-precision AP wording); and per scale EXACTLY ONE steering class
tracks (demand persists), closed form
`b*_ν = (3^{ν+1}·u_ν)^{−1} mod 2^{ν+2}` — the zero-counting-slack finding
as a theorem-shaped finite-table fact. Block law on rung-center
distances: per-hop distance drop exactly `d + g`, block length
`⌈v_0/(d+g)⌉ − 1` with the tail rule (`v_f > g` keeps the breaking hop).

The missing theorem is the **cross-block half alone**: the carry is
the only channel that refreshes distance-to-pole bits after a break, and
the needed statement — no positive orbit's address stream recites the
`b*`-chain at pd times eventually always — must consume magnitude
(financing) or the pd record; its 2-adic half is rigidity of the digit
stream of `dlog_3(−Λ_3)` (one universal constant, where the S-unit family
has many) against ladder-inverse words. First increment: the
scale-doubling digit-overlap lemma — tracking at scale `2ν` forces the
seed's address digits at scales `ν..2ν` to equal a ladder word twice
(once as steering, once as the next block's position); quantify the
overlap exactly. No published record-process statement has this
dependence structure (perimeter re-verified against the fetched
frontier), and log-size floors alone remain archimedean-comfortable —
the incompatibility half is the new mathematics, hardness honestly the
coset-minimum wall's in new coordinates.

## Standing debts

Novelty: (R1)–(R3) are elementary 2-adic group theory, surely
known-to-experts in isolation; the mintable content is the assembly onto
the anchor stream and the pd-record reading. Check against
Rowland–Yassawi / Medina–Moll 2-adic valuation trees and the 2-adic
conjugacy classics before any mint ships — the polynomial-sequence half
of that check is paid (the valuation-tree literature, arXiv 2012.10332
fetched: periodic-vs-unbounded classification by 2-adic zeros, compatible
with this frame, never treating exponential sequences or orbit streams);
the conjugacy-classics half remains owed. The dlog reading at 2-power
conductors is a THIRD conductor family beside L568's S-unit conductors
and the `3^{2k_1}` stratum — the conductor-transport question recurs here
and is not discharged by this route.

## Formal counterparts (references, not imports)

The dictionary form of (R2) is one case of a general identity. Let
`plog` be the 2-adic discrete logarithm on `Z_2^×` with `plog(3) = 1`
and `plog(−1) = 0`; for live `m`, `s(m) = plog(−1/m)`. For odd 2-adic
units `X ≡ Y (mod 4)`,
`v_2(X − Y) = 2 + v_2(plog X − plog Y)`: the quotient `X/Y` lies in
`1 + 4Z_2`, which `−3` generates topologically, so `X/Y = (−3)^t` with
`t = plog X − plog Y`, and `v_2((−3)^t − 1) = 2 + v_2(t)` by lifting
the exponent. The case `X = 3^d`, `Y = −1/m` is the dictionary, and
`X ≡ Y (mod 4)` is its parity clause. This derivation is the corpus's
own, elementary and not independently reviewed.

The
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Lean
development that proves the Riemann hypothesis and the Riemann
hypothesis for Dirichlet L-functions, whose source also defines this
logarithm]] holds formal counterparts of the objects, not of the
identity. Every theorem named below is stated and proved in the
development at the cleanup commit its card names (statements read,
proofs not read, nothing built here; they lie outside the five
theorems the card accepts, and no record cited there covers them);
those named in parentheses lie in the namespace
`GroundTheory.Global.Cyclotomic`.
`GroundTheory.Global.Cyclotomic.padicUnitsLog` is a
continuous homomorphism from `Z_l^×` onto `Z_l`
(`continuous_padicUnitsLog`, `padicUnitsLog_surjective`) whose kernel
is the torsion subgroup (`ker_padicUnitsLog`), which at `l = 2` is `{±1}`
(`mem_torsion_two_iff`); at `l = 2` it sends 3 to 1
(`padicUnitsLog_genPadicUnit`), so there it is `plog`. Its reduction
mod `2^n` is the exponent `a` with `9^a = x^2` in `(Z/2^{n+3})^×`
(`toZModPow_padicUnitsLog` with `logMod_eq_iff`). The ladder's limit
has a counterpart: `GroundTheory.LocalField.tendsto_logSeries` states
that in a characteristic-zero nonarchimedean local field of residue
characteristic `p`, `((1 + x)^{p^n} − 1)/p^n` tends to the logarithm
series of `x` for every `x` of positive valuation; at `Q_2` with
`x = −4` it gives `((−3)^{2^n} − 1)/2^n → log_2adic(−3)`, and
`(−3)^{2^n} = 3^{2^n}` for `n >= 1` turns this into `u_ν → Λ_3`. A
search of the development's source by name found no counterpart of
the exact rate `v_2(u_ν − Λ_3) = ν + 1`; a search by name is not a
proof of absence. Nothing is imported: Mathlib at the version this
corpus's Lean project pins has no p-adic logarithm (a search by name),
and the development builds on a different Mathlib. The dictionary mint stays owed.

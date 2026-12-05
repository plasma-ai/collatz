---
name: research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport
desc: |
  The cylinder endpoint is always the canonical LOW representative:
  0 <= a_N < 3^{O_N} at every prefix. An exact anchor<->tape
  dictionary confines band_to_digit_transfer's high-lift branch to
  the boundary a_N = P_N; L582(ii) empties that boundary inside that
  page's scope fence (necessary, never sufficient). The endpoint
  gives the digit formula bit_N = (a_N + w_N) mod 2, whose w = 0 case
  is the filed fixed-modulus long division. A structural increment,
  no route. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-30T23:21:17Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/evidence/_index|evidence/]]: Exact-arithmetic driver for the all-low endpoint entry: Theorem 1
exhaustively on all binary words of bounded length with the residue
grown by honest per-step dynamics (no closed formula on the primary
path), the anchor<->tape dictionary and the endpoint ceiling on a
bounded anchor-word census, the boundary law's divisibility on every
boundary case with the in-scope emptiness read off, the converse
refuted by census, and the digit formula with its zero-letter
reduction — four mutations firing.

***

**Status: open; tier 0 throughout.** Nothing here asserts a tier the tree can
warrant beyond author-recorded standing. No claim id is minted.
[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582]](i)–(ii)
(tier 0) and [[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1)
(tier 0) are cited at their filed tiers;
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] at tier 0 and
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](D) at tier 0,
read live.

## Setting

`T(x) = (3x+1)/2` at odd `x`, `x/2` at even `x`. For a parity word
`w = (ω_0, ω_1, …)` take L601's objects verbatim: `O_N = Σ_{k<N} ω_k`,
`A_N = 3^{O_N}`, `Q_N = 2^N`, `P_N = A_N/Q_N`, the cylinder carry `C_0 = 0`,
`C_{N+1} = 3^{ω_N}C_N + ω_N 2^N`, and
`S_N = C_N/A_N = Σ_{k<N} ω_k 2^k 3^{−O_{k+1}}`, so that `T^N(m) = P_N(m + S_N)`
on any realization. Write `R_N = [−C_N A_N^{−1}]_{Q_N}` for the unique residue
mod `2^N` realizing the length-`N` prefix (L260(T1)'s parity-vector bijection)
and

    a_N := (A_N R_N + C_N)/Q_N = T^N(R_N)

for its endpoint — an integer by the defining congruence, positive once the
prefix contains a one. The interface identity `Q_N a_N / A_N = R_N + S_N` is
then definitional.

## 1. The all-low endpoint theorem

> **THEOREM 1 (candidate proof; tier 0).** For every parity word and every `N`,
>
>     0 <= a_N < A_N,   equivalently   R_N + S_N < 2^N.
>
> Consequently, once the prefix contains a one, `a_N = [C_N Q_N^{−1}]_{A_N}` —
> the endpoint is always the **conductor-canonical low representative**, and
> the high branch of the endpoint dichotomy is an algebraically valid
> alternative that the dynamical recursion never inhabits.

*Proof.* Induct. `a_0 = 0 < A_0 = 1`. The two residue lifts `R_N, R_N + 2^N`
of `R_N` have time-`N` endpoints `a_N` and `a_N + A_N`; since `A_N` is odd
exactly one has the demanded parity `ω_N`, and that lift is `R_{N+1}` (its
endpoint is `e_N`, with `0 ≤ e_N < 2A_N` by the inductive hypothesis). If
`ω_N = 0` then `a_{N+1} = e_N/2 < A_N = A_{N+1}`. If `ω_N = 1` then `e_N` is
odd, so `e_N ≤ 2A_N − 1` and `a_{N+1} = (3e_N+1)/2 ≤ 3A_N − 1 < 3A_N =
A_{N+1}`. The second display is the first divided by `A_N` against the
interface identity. For the canonical form, reduce `Q_N a_N = A_N R_N + C_N`
mod `A_N`: `a_N ≡ C_N Q_N^{−1}`, and `0 ≤ a_N < A_N` makes it the least
residue; `3 ∤ C_N` by **L582(i)** (tier 0) makes it nonzero once `O_N ≥ 1`. ∎

The bound is attained: the all-ones word has `R_N = 2^N − 1` and
`a_N = 3^N − 1 = A_N − 1` at every `N`, so no better constant is available.
The `+1` enters only through the positive term `ω_N 2^N` of the `C_N`
recurrence; the `3x−1` twin sends `C_N ↦ −C_N` and no twin conclusion is
claimed.

*Prior art, stated so it is not over-read.* The dichotomy itself is filed —
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]]
(C), in anchor-mantissa coordinates — and that page already records the
**observation** that its live words never visit the high branch (3,000+ hops,
three implementations, "exercised only on synthetic affine cases"). What is
new here is the **proof**, and §2's transport of it.

## 2. The anchor↔tape dictionary, and what it empties

Write `band_to_digit_transfer`'s anchor coordinates as that page does:
`D_{N+1} = D_N + d_N`, `H_{N+1} = H_N + g_N + d_{N+1}`,
`C^a_{N+1} = 3^{d_N}C^a_N + 2^{H_N}(2^{g_N} − 1)`, `P^a_N = 3^{D_N}`,
`Q^a_N = 2^{H_N}`, `r̄_N = [−C^a_N (P^a_N)^{−1}]_{Q^a_N}`,
`a^a_N = (P^a_N r̄_N + C^a_N)/Q^a_N`, all from `D_0 = H_0 = C^a_0 = 0`
(stage 0 is the empty state).

> **LEMMA 2 (the dictionary; candidate proof, tier 0).** Let
> `G_N = Σ_{k<N} g_k` and `n_N = D_N + G_N` (the shortcut time at the `N`-th
> anchor). For every stage `N ≥ 1`: `2^{H_N + d_0} = 2^{n_N + d_N}`, the
> integer `2^{d_0} r̄_N − 1` **is** the tape residue `R_{n_N + d_N}` of the
> word `1^{d_0}0^{g_0}…1^{d_N}`, and `x_{n_N+d_N} + 1 = 3^{d_N} a^a_N` on the
> orbit of that residue. NOT asserted — refuted at the second-cycle record
> (`evidence/verify/`, exact witness `d = (1,2)`, `g = (1)`, `N = 1`): that
> `a^a_N` is that seed's mantissa at the `N`-th anchor; the least
> representative need not preserve exact terminal depth, and the
> transported value can be even.

*Proof.* `H_N = G_N + D_{N+1} − d_0` from the recursion, so
`H_N + d_0 = G_N + D_N + d_N = n_N + d_N`. `C^a_N` is odd for `N ≥ 1` (the
`k = 0` term `2^{g_0} − 1` is odd, every later increment carries `2^{H_k}`
with `H_k ≥ 1`), so `r̄_N` is odd and `2^{d_0} r̄_N − 1 ∈ [0, 2^{n_N+d_N})`.
The anchor cylinder pins the mantissa class `m_0 ≡ r̄_N (mod 2^{H_N})`
(the page's own lifting fence `2^{H_N} m_N = 3^{D_N} m_0 + C^a_N` on every
realization), and the odd mantissa class corresponds under `x_0 = 2^{d_0}m_0 − 1`
to the seed class `x_0 ≡ 2^{d_0}r̄_N − 1 (mod 2^{H_N + d_0})` — a single
residue class at exactly the modulus of the length-`(n_N+d_N)` parity prefix.
Every seed in it realizes the finite parity prefix (the fence again — the
one-prefix, NOT the exact anchor word through stage `N`: exact terminal
depth is not preserved by the least representative); the prefix's realizer
class is also a single class at that modulus (L260(T1)), and a class
contained in a class of the same modulus equals it. The least
representative is `2^{d_0}r̄_N − 1` itself (`r̄_N < 2^{H_N}`). The displayed
endpoint identity is the fence read at `m_0 = r̄_N` along the realized
prefix — a displayed equality only, never
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](D)'s block-exit
law (`x_r + 1 = 2^d m_r` ⟹ `x_{e(r)} = 3^d m_r − 1`) read on that orbit,
whose hypotheses (exact anchor depth, odd quotient) the canonical
representative can fail. ∎

> **THEOREM 3 (candidate proof; tier 0).** `a^a_N ≤ P^a_N` at every stage of
> every anchor word: the high-lift branch of `band_to_digit_transfer` (C) is
> confined to the single boundary value `a^a_N = P^a_N`.

*Proof.* Theorem 1 at tape time `n_N + d_N` gives
`3^{d_N}a^a_N − 1 = x_{n_N+d_N} < A_{n_N+d_N} = 3^{D_N + d_N}`, so
`a^a_N < P^a_N + 3^{−d_N}`, and `a^a_N ≤ P^a_N` by integrality. (At stage 0,
`a^a_0 = 0 ≤ 1` trivially.) ∎

> **THEOREM 4 (the boundary law; candidate proof; tier 0).** If
> `a^a_N = P^a_N` at a stage `N ≥ 1`, then `2^{g_{N−1}} ≡ 1 (mod 3^{d_{N−1}})`,
> hence `ord_{3^{d_{N−1}}}(2) = 2·3^{d_{N−1}−1}` divides `g_{N−1}` and
> `g_{N−1}` is **even**.

*Proof.* Three steps on the tape endpoint, with deficit `δ_N := A_N − a_N ≥ 1`
(Theorem 1). (i) A `0`-letter acts as `a ↦ a·2^{−1} (mod A)` with `A` fixed —
a bijection of the residues since `A` is odd. A `1`-letter sends `δ` to
`(3δ−1)/2` when the endpoint's high residue lift is taken and to
`(3A + 3δ − 1)/2 ≥ 3` when the low one is; hence `δ = 1` at the end of a
one-run forces `δ = 1` at its start. (ii) The endpoint at the end of a one-run
of length `d` satisfies `a ≡ −1 (mod 3^d)`, by the cylinder
computation `C_{s+d} = 3^d C_s + 2^s(3^d − 2^d)` and
`2^{−d}(3^d − 2^d) ≡ −1 (mod 3^d)`, which uses only the `d` one-letters.
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](D)'s block-exit law
is the same congruence at an exact-depth anchor; it is not cited here,
since the least-residue orbit can fail its exact-depth hypothesis (Lemma 2).
(iii) `a^a_N = P^a_N` is `δ = 1` at tape time `n_N + d_N` (Lemma 2), hence
`δ = 1` at `n_N`, i.e. `a_{n_N} ≡ −1 (mod 3^{D_N})`. Running the zero-run of
length `g_{N−1}` backwards by (i) gives
`a_{end of run N−1} ≡ −2^{g_{N−1}} (mod 3^{D_N})`; reducing modulo
`3^{d_{N−1}}` against (ii) gives `2^{g_{N−1}} ≡ 1 (mod 3^{d_{N−1}})`.
**L582(ii)** (tier 0: `2` is a primitive root mod `3^k`) makes the order
`2·3^{d_{N−1}−1}`, which is even. ∎

*The converse is false (computational evidence).* The divisibility does not
force the boundary: in the census 7,134 of the 12,108 stage-cases satisfying
`2·3^{d_{N−1}−1} | g_{N−1}` are not boundary cases — smallest witness
`d = (1,1,1)`, `g = (1,2)` at stage `N = 2`, where `g_1 = 2` satisfies the
divisibility but `a^a_2 = 3 ≠ 9 = P^a_2`. Theorem 4 is necessary, never
sufficient. The boundary itself is inhabited in the wider formal setting —
4,974 census cases, smallest `d = (1,1)`, `g = (2)` at stage `1` with
`a^a_1 = P^a_1 = 3` and `C^a_1 = 3` — every one outside the scope fence,
exactly as Theorem 4 predicts.

> **COROLLARY 5 (tier 0).** `band_to_digit_transfer` fences its own object by
> `3 ∤ C^a_N`, whose exact condition that page states as `g_{N−1}` **odd**.
> Theorem 4 forces `g_{N−1}` **even**. Hence on every word inside that page's
> own scope the high-lift branch of (C) is **empty**, (C)'s marginal claim
> "the high-lift branch as an outright kill" fires on no admitted word, and
> (C) collapses to its low branch — which that page's own overlap note
> identifies as the already-filed coset route
> ([[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]],
> `m_N = b_N`, "the coset route's entire refutable content is the boundedness
> of `(r_N)`"). The other two marginal items of (C) — the hypotheses weakened
> to `B` alone, and the frontier rate — are untouched.

*Ownership.* L528's ladder is L528's own page. `band_to_digit_transfer`
carries Corollary 5 as a cross-cite on its (C), with the scope fence; the
re-scoping of (C) belongs on that page.

## 3. The digit formula the endpoint carries

Step (i) of Theorem 4 says the residue lift at `N` is high exactly when `a_N`
and `ω_N` have opposite parity (`A_N` is odd, so adding it flips the
endpoint's parity, and the demanded letter selects). Since bit `N` of `ν(w)`
is `(R_{N+1} − R_N)/2^N`:

> **THEOREM D (candidate proof; tier 0).** For every parity word and every `N`,
>
>     bit_N(ν(w)) = (a_N + ω_N) mod 2,      a_N = [C_N Q_N^{−1}]_{A_N}.
>
> **COROLLARY.** For a word with `DIV*` and `H1`, the TIF\* demand of
> [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] holds iff
> `a_N ≢ ω_N (mod 2)` for infinitely many `N`.

`band_to_digit_transfer` (B) owns the **fixed-modulus** case: for odd `P ≥ 3`
with `gcd(C,P) = 1`, the parities `ε_i = s_i mod 2` of the lifted
long-division states `s_i ≡ C2^{−i} (mod P)` are the LSB-first digits of
`−C/P` (that page states its strip clause for `C > 0` and carries the
integer lift as a load-bearing fence). On a zero letter `(C_N, A_N)` are
unchanged and Theorem D reduces exactly to that `ε_i = s_i mod 2`; on a one
letter both the carry and the conductor move, and the digit acquires the
`+ω_N` correction. So (B) is Theorem D's `ω = 0` case, and Theorem D is the
form needed to speak about `ν(w)` — a 2-adic integer with a growing
conductor — rather than about a fixed rational `−C/P`. This *adds* to that
page where §2 *subtracts* from it.

## 4. Scope, stated so it is not over-read

This page proves **no exclusion**. Theorem 1 is a normalization statement, not
a constraint on realizability: for a realized word `R_N` is eventually the
seed and `R_N + S_N < 2^N` is then automatic, so the theorem's force is
entirely on the representation, and it removes a case split — nothing more.
Theorems 3–4 remove a leg from a tier-0 lead on another ladder; they do not
bear on L527, L528, L529 or the conjecture. No claim about the
Archimedean/2-adic comparison is made or implied here; the carry-split
question that motivated this work is a duplicate of
[[research/spine_potential/g1_tower_kill_l527/leads/tail_fed_floor_instrument/_index|tail_fed_floor_instrument]]
§2(IV) and is recorded there, not here.

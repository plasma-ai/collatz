---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/rho_coset_identification
desc: |
  Open lead: the claim's ladder shares five rungs with L337's
  convergent ladder; there N5 makes the hover coset the <2>-coset
  of the rung word's cycle numerator rho -- a windowed floor at a
  shared rung also floors cycle-equation residues, paying G2' and
  G0 at once. The named Upgrade is DELIVERED: (UW)/(UT), proved
  (tier 0) -- the adjacent Wronskian of every unimodular
  mechanical-word pair is +2^x 3^b exactly, and rho at every
  mediant lies in the parent hover coset. Runnable evidence
  attached.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T22:47:23Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/rho_coset_identification

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rho_coset_identification/evidence/_index|evidence/]]: Runnable evidence for the delivered Upgrade (UW)/(UT): exact
integer arithmetic, stdlib only, deterministic, exit 0 iff every
asserted identity holds. Covers (L3)+(UW)+(UT) on every unimodular
pair with A, K <= 26, the eight L568 rung pairs, the smoothness
control, the S_a single-step boundary, the N5 crosscheck, and the
<2>-index non-vacuity table over the nine rungs (an index at eight;
rung (3,2) has D = 1).

***

**Status: open** (the (UW)/(UT) unimodular-Wronskian-transport upgrade
below has had its evidence re-run on bare python3 by a second reader,
reproducing "ALL ASSERTED IDENTITIES HOLD" with the unfactored-modulus
NOT-VERIFIED row and the (149,94) I >= 1920 certification; no review
record is retained and an independent pass is still owed; the upgrade
stands as tier-0 lead content and has no claim page of its own). On
2026-10-07 this page's citations of the RECURSIVE DOMAIN and BOTH PRIMES
clauses were repointed to L419, whose statement carries them; L568's
re-scoped statement drops both. The same date records that (UW)'s
Wronskian half is already in L375's proof (Lemmas 3 and 5, below). The
claim's nine-rung ladder and G0's necklace ladder are two different ladders sharing five rungs -- and at the
shared rungs the hover coset is the <2>-coset of the cycle
equation's own numerator. Reconstructed exactly from the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/_index|ladder_step_closure
lead's e'-sequence (+1, -1, -139, +13, -7153, -7153, -7153, e_6)]],
the (149,94) endpoint, and -- the sequence plus endpoint alone
admit two reconstructions -- this claim's own evidence D_prev data
(main.py's RUNGS: (8,5) carries D_prev = 5 = D(5,3), (5,3) carries
D_prev = 1 = D(3,2)), matching the transport spine of
[[research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/_index|the
transport_window_induction route's Rung convention (the list
carrying the step-error sequence)]], the rungs are (3,2), (5,3),
(8,5), (19,12), (27,17), (46,29), (65,41), (84,53), (149,94) -- a
mediant-generated, semiconvergent-bearing ladder ((149,94) =
(84+65, 53+41) is not a convergent of log2 3) -- whereas the
standard-word ladder of
[[theory/g0_cycles/L337_necklace_gcd_package/_index|L337, whose closed
forms N1/N5/N5-general/N6 are proved in-tree at its recorded
standing (author's tier 0, adversarial pass owed)]] sits at the
convergents (1,1), (2,1), (3,2), (8,5), (19,12), (65,41), (84,53),
(485,306). Shared rungs: (3,2), (8,5), (19,12), (65,41), (84,53);
shared consecutive pairs: exactly ((8,5),(19,12)) and
((65,41),(84,53)).

**The identification, literal at the shared pairs.** At a shared
consecutive pair N5 reads rho_k == (-1)^k 2^{p_k+p_{k-1}-2}
D_{k-1}^{-1} (mod D_k): the transport coset
+-3^b (D_{k-1})^{-1}<2> IS -- up to the explicit sign and the
3-power translate the ladder_step_closure lead records collapsing
into <2> at every computed rung -- the <2>-coset rho_k<2> of the
Bohm-Sontacchi numerator of the rung word (the transport coset is
[[theory/g2_divergence/L419_coset_minimum_reduction/_index|L419]]'s
RECURSIVE DOMAIN clause, recorded there as finite data and not carried
into L568's re-scoped statement). Author-checked in exact
integers at both pairs, in index-free form:
rho_k * D_{k-1} == +2^25 (mod 7153) at the (19,12) rung and
== +2^147 (mod 40432553845953101497907) at (84,53), the exponent
p_k + p_{k-1} - 2 in both cases. Extending the identification
across the semiconvergent rungs is the proposal, and N1 arms it:
the word-universal bilinear law
D(uv) = 3^{|v|} D(u) + 2^{E_u} D(v), instantiated at a rung's step
decomposition (u the step word with E_u = a, |u| = c; v the
previous rung word), is the conductor step identity
e_k = 2^a e_{k-1} + 3^{K_{k-1}} e' verbatim -- already recorded on
the ladder_step_closure lead -- so the mediant rungs' conductors
and numerators obey the concatenation calculus off the convergent
ladder too.

**Rotations land in the BOTH PRIMES cap.** rho obeys the same
bilinear law, whence rho(vu) == 3^{-|v|} 2^{E_v} rho(uv)
(mod D(w)) for any split w = uv (gcd(D, 6) = 1 on the family) --
consistent with
[[theory/g0_cycles/L117_rotation_identity_catalog/_index|L117's (R1),
whose mod-D form makes the rotation orbit a multiplicative
<2,3>-orbit mod D (proved, tier 0)]] -- so every rotation of the
rung word's numerator lives in the single coset rho<2,3>,
precisely the joint <2,3>-coset-minimum cap L419's BOTH PRIMES clause
names (a recorded premise there; L568's defect record finds its "one
rational" ledger source-only and absent from the evidence). A windowed
coset-minimum floor at a shared rung is therefore simultaneously a
floor on |cycle-equation residues| over all rotations of the rung
word: one repulsion increment pays the
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|windowed_minimum_bound
door]] and the cycle side at once --
[[theory/g0_cycles/L367_rc0_statement/_index|RC-0's (U7) conductor sieve
clause consumes the same residue closed forms]] on the road to
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the G0 kill
L526]]. For the door's opening move, N5-general -- rho at any
deeper level, reduced at a shallow conductor, is exactly linear in
rho_i with a pure 3-power coefficient -- is the general transport
form the door names, and N6's cross-level gcd law
gcd(D_i, D_j) | gcd(2^d - 1, 3^d - 1) is proved arithmetic for the
chain structure behind the pinned statement's chain-deduped pooled
null.

**Upgrade DELIVERED: the unimodular Wronskian transport (UW)/(UT),
proved (tier 0, author-recorded; a tier move requires independent
verification).** The extension this entry asked for — the
identification across the semiconvergent rungs — holds in full
generality, with the sign resolved and the 3-power translate in
closed form. Fix the lower mechanical word
`w(A,K) = (e_i)`, `e_i = ⌊iA/K⌋ − ⌊(i−1)A/K⌋`; for any word `x` put
`ρ(x) = Σ_i 3^{|x|−1−i} 2^{h_i}` (the Böhm–Sontacchi numerator,
`h_i` the prefix heights), `D(x) = 2^{E(x)} − 3^{|x|}`, and
`W(x,y) = ρ(x)D(y) − ρ(y)D(x)`. Call cells `(A_u,K_u)`, `(A_v,K_v)`
unimodular when `A_u K_v − A_v K_u = −1` (Stern–Brocot neighbors),
with mediant `m = (A_u+A_v, K_u+K_v)`.

> **(UW)** For every unimodular pair, `W(w_u, w_v) = 2^x 3^b` —
> positive and `{2,3}`-smooth — with `x, b` from a terminating
> parent descent.
> **(UT)** Modulo `D_m = D(w_m)`:
> `ρ(w_m)·D(w_v) ≡ +2^x 3^{b+K_v}` (right parent) and
> `ρ(w_m)·D(w_u) ≡ −2^{A_u+x} 3^b` (left parent). So `ρ(w_m)` lies
> constructively in the hover coset `±3^β D_parent^{−1}⟨2⟩ (mod D_m)`
> at EVERY mediant step, convergent or semiconvergent — and the ± is
> not a free choice: `+` from the right (larger-slope) parent, `−`
> from the left.

*Proof, four elementary steps.* (L1) `ρ` and `D` are cocycles for
one pair: `F(xy) = 3^{|y|}F(x) + 2^{E(x)}F(y)` for both — `D`'s law
is L337's N1, `ρ`'s is recorded above; equivalently
`M(x) = [[2^{E(x)}, ρ(x)], [0, 3^{|x|}]]` is a monoid morphism.
(L2) hence `W(x, xy) = 2^{E(x)}W(x,y)` and `W(xy, y) = 3^{|y|}W(x,y)`
(four-term expansions, cross terms cancel). (L3) Stern–Brocot
concatenation is exact: `w(mediant) = w(left)·w(right)` as words —
classical (the standard factorization of Christoffel words:
Berstel–Lauve–Reutenauer–Saliola, *Combinatorics on Words*;
Reutenauer, *From Christoffel Words to Markoff Numbers*), with a
self-contained two-floor-identity proof kept in the evidence
(`iA/K − iA_u/K_u = i/(KK_u)` and
`(K_u+j)A/K − A_u − jA_v/K_v = (K_v−j)/(KK_v)`, both below the
carry threshold). (UW) then follows by descent — `K_u > K_v` steps
factor out `3^{K_v}` via `w_u = w_t·w_v`, `K_u < K_v` steps factor
out `2^{A_u}` via `w_v = w_u·w_s`, `K_u + K_v` strictly decreases,
and the base `K_u = K_v = 1`, `A_v = A_u + 1` gives `W = 2^{A_u}`
directly. (UT) is (L2) read mod `D_m` with `w_m = w_u·w_v`; `D_m`
is odd since `A_u + A_v ≥ 1`. **Corollary (parent–mediant conductor
coprimality):** `gcd(D(w_u), D_m) = gcd(D(w_v), D_m) = 1` — a common
prime would divide `2^x 3^{b+K_v}`, impossible for conductors odd
and prime to 3. The `D_{k−1}^{−1}` notation this entry uses is
thereby grounded at every unimodular step, not assumed.

**Not N5 renamed.** On the CF standard words the adjacent Wronskian
is the pure 2-power `(−1)^j 2^{p_j+p_{j−1}−2}` (`b = 0`, checked
j = 2..7); the mechanical words at the same cells are proper
rotations, `ρ` is not rotation-invariant, and at `(19,12)` vs
`(8,5)` the mechanical `W = +2^7 3^{11}`. (UW) is the
rotation-canonical form that holds at every unimodular pair; N5 is
its standard-word, consecutive-convergent specialization.

**Single-step only, permanently.** A multi-step version would need
`S_a(u) = Σ_{t<a} 3^{(a−1−t)|u|}2^{tE(u)}` to be `{2,3}`-smooth,
and it is not — smooth at 0/100 mechanical cells for every
`a = 2..4` (standard-ladder residuals 17 at j = 3, 499 at j = 4).
The ladder transports because every rung step is a single mediant.

**Non-vacuity at the rungs.** The membership statement has content
iff `⟨2⟩` is a proper subgroup mod `D`. The ⟨2⟩-index
`I = φ(D)/ord_D(2)` down the ladder's eight non-unit rungs runs 1, 1,
4, 4, 48, 112, 32, and — from the full factorization
`2^149 − 3^94 = 7^3·30809·1765553·1009273943·353617911534038093791`
(not squarefree) — **1920 at (149,94)**. So (UT) is vacuous only at
`(5,3)` and `(8,5)` and carries content at every wall-relevant
rung, the deepest included. The evidence machine-gates the seven
factorable rungs and `I ≥ 1920` at the ninth; the exact 1920, i.e.
ord-minimality, is certified in the iteration record.

**What it does NOT give.** No lower bound on any windowed coset
minimum — the
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|windowed_minimum_bound door]]
is untouched. It identifies and signs the coset; it says nothing
about the size of its small elements.

**Published context (bounded search performed).** The ingredients
are classical in shape — (L3) as cited; 2×2 morphisms on
Christoffel words are Markoff-theory staples; and
arXiv:2607.24844 (July 2026, "Christoffel Words as Extremal
Structures in Collatz Dynamics") proves Christoffel words uniquely
maximize this `ρ` at fixed length/density — extremal structure,
no Wronskian, no mediant transport, no conductor congruences
(full-text scan). The composite here was not found in that bounded
search; that wording, never "novel, period", is the claim.

**Claim-page note:** the statement is word-universal and citable by
anything transporting along the ladder; it has no claim page in
theory yet, and a consumer that needs it as a claim may make one.
For slopes in [1,2], which hold the whole ladder, (UW) is already in-tree:
[[theory/g0_cycles/L375_c1_kernel/_index|L375]]'s proof (proved, tier 0)
gives X(u,v) = 2^{a+1} 3^b at every Stern–Brocot word pair (its Lemma 3,
the (L1)-(L2) argument here) and the concatenation
mech(p,q) = mech(p_1,q_1) mech(p_2,q_2) (its Lemma 5, step (L3) here),
and L337's N2 cites that rigidity for the lower Christoffel words. What
this entry adds is the (UT) reading modulo D_m with its sign, and the
exponent bookkeeping along the ladder.

**Kill:** the shared-pair identification is checked arithmetic (N5
plus the recorded 3-collapse), and the semiconvergent extension is
now proved above; the lead dies in relevance only if the windowed
bound arrives by a mechanism blind to the rung word's rotations.

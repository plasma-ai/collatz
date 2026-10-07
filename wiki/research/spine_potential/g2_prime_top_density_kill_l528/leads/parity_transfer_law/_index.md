---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/parity_transfer_law
desc: |
  Lead (Tier 0, author-recorded): the exact canonical-representative
  parity transfer law on the gap-one depth-{1,2} corner -- the next
  representative's parity IS the top bit of the unique correction
  lifted one modulus further, with an exact 160-row finite carrier.
  Reduces the door's minimal-modulus target (b_N even i.o.) to a
  one-bit function of bounded state. Not a closed finite-state
  dynamics: iterating costs 2-adic precision.
tags: []
sources: []
research_state: candidate
review_status: reviewed
created: 2026-07-30T22:00:59Z
updated: 2026-10-07T20:34:14Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/parity_transfer_law

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/parity_transfer_law/evidence/_index|evidence/]]: The primary integer-exact driver (1,610 exact law transitions on
three live corner words and two adaptive adversarial words, the
160-row carrier exhausted, the twin formula at every transition,
both mutations firing on every word) plus an independent
brute-enumeration re-verification of every transition on a disjoint
code path; exit 0 = green.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/parity_transfer_law/verification_record|verification_record]]: Non-author adversarial disposition for the parity transfer law —
REFUTATION-FAILED whole:
the transfer identity, lift uniqueness, 160-row compressed
carrier, exact one-hop state, twin/dead-cylinder consequences,
and the fixed-carrier nonclosure clause all survived the
exhibited attacks. Carrier-specific scope caveat carried. No
tier is asserted; the lead remains tier 0.

***

**Tier 0 (author-recorded). Standing: candidate proof; one non-author adversarial pass survived (refutation-failed, see verification_record).** The derivation was re-walked line by line and
re-implemented on a disjoint code path in a second author-side pass, no
gap found. Neither author-side pass is a non-author audit, and the
non-author pass asserts no tier, so no tier above 0 is asserted.

## Statement

On the filed gap-one corner conventions `D_{N+1} = D_N + d_N`,
`H_{N+1} = H_N + 1 + d_{N+1}`, `C_{N+1} = 3^{d_N}C_N + 2^{H_N}` with
`d_N ∈ {1,2}`, write `P_N = 3^{D_N}`, `Q_N = 2^{H_N}`,
`b_N = [C_N Q_N^{-1}]_{P_N} ∈ (0, P_N)`. For one hop set
`e = 1 + d_{N+1}`, `P' = 3^{D_{N+1}}`, `A = 3^{d_N} b_N + 1`, and let

    j  = [-A (P')^{-1}] mod 2^e,        ĵ = [-A (P')^{-1}] mod 2^{e+1}

be the least nonnegative correction residues. Then

    b_{N+1} = (A + j P') / 2^e,        b_{N+1} mod 2 = (ĵ - j)/2^e.

So `ĵ ∈ {j, j + 2^e}`: the **lower** extra-bit lift makes the next
canonical representative even, the **upper** lift makes it odd. The
hop preserves parity exactly when that top bit equals `b_N mod 2`.

## Proof

`C_N ≡ Q_N b_N (mod P_N)` scaled by `3^{d_N}` is a congruence mod
`P'`; with the deposit this gives `C_{N+1} ≡ Q_N A (mod P')`, and
`Q_{N+1} = 2^e Q_N` gives `b_{N+1} ≡ A 2^{-e} (mod P')`. The bound
`0 < A = 3^{d_N}b_N + 1 ≤ P' - 3^{d_N} + 1 < P'` forces
`0 < (A + jP')/2^e < P'`, so that quotient **is** the canonical
representative. Finally `ĵ = j + η2^e` with `η ∈ {0,1}` gives
`A + ĵP' = 2^e(b_{N+1} + ηP')`; divisibility by `2^{e+1}` and `P'`
odd force `b_{N+1} ≡ η (mod 2)`.

## The exact carrier, and why it is not a Markov state

One parity decision is determined by
`(d_N, d_{N+1}, b_N mod 2^{e+1}, D_{N+1} mod ord_{2^{e+1}}(3))`, with
`ord_8(3) = 2` and `ord_16(3) = 4` — a table of exactly
`2·(8·2) + 2·(16·4) = 160` rows. The fixed carrier
`(d_N, d_{N+1}, b_N mod 16, D_{N+1} mod 4)` therefore always
determines the next parity.

It is **not** a closed dynamics: recovering `b_{N+1} mod 16` after the
division by `2^e` needs `b_N mod 2^{e+4}` and the matching higher
conductor phase, so each further lookahead costs 2-adic precision.
Projecting to modulus 16 and iterating admits spurious paths; keeping
exactness reconstructs the unbounded representative. This is the
standing obstruction to a finite-automaton classification of all-odd
tails.

## Why this lead matters to the door

The [[research/spine_potential/g2_prime_top_density_kill_l528/doors/stabilization_bridge/_index|stabilization_bridge]]
door's Frontier item 3 target — `b_N` even infinitely often, sufficient
for non-realization by the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]]
lead's clause (E′) — becomes a **one-bit function of bounded state**
rather than a statement about an unbounded representative. The
consequence that does the work is filed separately as the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
lead.

## Sign-site, twin, ghost

The `+1` is the boxed deposit in `A = 3^{d_N} b_N + 1`; it fixes `ĵ`
and hence the parity bit. Deleting it changes the predicted parity at
857 of 1,610 exactly-checked transitions — the oriented additive read
L146/L147 require, pointwise at modulus 2, never an average. Using the
old conductor exponent in the lift changes it 566 times.

Twin (`3x-1`): `b_N^- = P_N - b_N`, the deposit becomes `-1`, and
`2^e b_{N+1}^- = 3^{d_N} b_N^- - 1 + j_N^- P'`. A plus-lane **odd**
representative is a twin-lane **even** one, so the all-odd condition
does not transport; FLOOR calibration stays plus-lane-only and L683
has no twin counterpart. Checked at all 1,610 transitions.

Ghost L34: no exact carry recurrence, hence no integral
`b_N, j_N, ĵ_N`; it fails at the first marked transition
(`2·6 ≠ 3·4+1`), before any congruence in the proof is available.

No periodicity or distribution theorem enters. The law is pointwise
and uniform over adaptively chosen gap-one depth words, which is what
L260/L261's aperiodic bulk requires.

## Evidence

`evidence/main.py` runs the primary driver
(`evidence/util/parity_transfer.py`): it checks the law against the
independently recomputed carry recurrence at 1,610 exact transitions
on three live corner words and two adaptive adversarial words (322
hops each, all low lift), exhausts the 160-row carrier and the
all-odd dead-cylinder table, checks the twin formula at every
transition, and fires both mutations on every word, writing
`evidence/output/parity_transfer.json`; the artifact is then
re-verified transition by transition through the independent
brute-enumeration checker (`evidence/util/independent_check.py`, a
disjoint code path finding each correction lift by exhaustive
search). Integer arithmetic only. The checker's second leg consumes
an all-odd enemy dossier from development records not retained in this
tree, and is not exercised here.

---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/kc_corner_window_weld
desc: |
  Cross-front weld, tier 0: K_C, the sufficiency ladder's shared cycle
  clause (= K_0), restricted to a cell (p,k) IS the corner_window
  door's no-integral-closure demand there — x_w = c_w/Delta is the
  composed shortcut fixed point, verified exactly through p <= 12. So
  G0's mechanism walls filter every universal K_C pose (the survivor
  spec transfers verbatim), and partial K_C theorems land at the
  one-defect novelty threshold: uniform in m, K unbounded.
  Identification, not warrant.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-08-05T22:36:50Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/reaching_one_iff_kills_l315/leads/kc_corner_window_weld

[[research/spine_potential/reaching_one_iff_kills_l315/leads/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/leads/kc_corner_window_weld/evidence/_index|evidence/]]: Exit-bound stdlib driver for the weld: on all 6,411 subcritical
words through p <= 12 the composed shortcut map is
(3^k x + c_w)/2^p with fixed point c_w/Delta; Delta | c_w fires on
exactly the 12 trivial rotations, realizers {1, 2} closing under
T-iteration; and the twin sign control at deposit -1 realizes
{5, 7, 10}. Any mismatch exits nonzero.

***

**Status: open; tier 0.** The weld itself is definitional — a
coordinate identification, exact on its finite support (evidence
below) — and everything it transfers is consumed at its recorded
rung. No tier motion is implied for \(K_C\) itself in either
direction: the deliverable is the identification and the
obstructions it transfers, not warrant, and not a kill.

## 1. The weld: one predicate on two fronts

\(K_C\) — the cycle clause of the
[[research/spine_potential/reaching_one_iff_kills_l315/leads/anchor_coordinate_sufficiency/_index|anchor
card]] (§2) and, character for character, the
[[research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency/_index|integrality
card]]'s \(K_0\) (§2 there; both cards' facts of record state the
identification: one condition under two names, the sufficiency
ladder's ONE shared cycle clause) — asserts \(\Delta\nmid c_w\) for
every nontrivial word \(w\) of length \(p\) with \(k\ge1\) ones and
\(\Delta=2^p-3^k>0\). Lemma H on the anchor card (§10, candidate
proof over L260(T1)/(T2), tier 0) makes it exactly equivalent to
L526's cycle kill.

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|corner_window]]
is a door on L526 — the G0 coordinate of the corpus's shared one-bit
port — and its closure demand at a cell is the same predicate read in
the negative: an integral closure at \((K,A)\) is \(\Delta\mid S(w)\)
with seed \(S(w)/\Delta\) (the
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/keyhole_deposit_dictionary/_index|keyhole
deposit dictionary]]'s A2 row: integer iff \(D\mid\rho\), seed
\(x_0=\rho/D\)). The coordinates align exactly:
the door's cell \((K,A)\) is the clause's \((p,k)=(A,K)\); the
door's carry \(S(w)\)
([[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/carry_collapse|carry_collapse]])
is the sufficiency cards' \(c_w\) — same time-ordered convention,
same affine composite \(A_w(x)=(3^k x+c_w)/2^p\) — and the
coupling-faithfulness proposition ties the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/full_modulus_exponential_congruence/_index|full-modulus
lead]]'s block congruence
\(\sum_j 2^{F_j}u^{I_j-1}(u^{k_j}-1)\equiv0\pmod\Delta\) to
\(-3^{-K}S(w)\bmod\Delta\) exactly. Hence **\(K_C\) at cell
\((p,k)\) IS G0's "no integral closure at that cell"**, and the
corner cell itself (\(A-K=120287136981023372109\),
\(\log_2\Delta\approx3.26\times10^{20}\)) is one specific cell
inside \(K_C\)'s quantifier domain — the cell where the corpus's
recorded obstructions are densest.

The weld's finite support is checked exactly (`evidence/main.py`):
on all 6,411 subcritical words through \(p\le12\) — the anchor
card's own census range — the composed shortcut map equals
\((3^kx+c_w)/2^p\) and its fixed point is the seed \(c_w/\Delta\);
\(\Delta\mid c_w\) fires on exactly the 12 trivial rotations, whose
realizers \(\{1,2\}\) close under \(T\)-iteration along their own
words; and the twin sign control at deposit \(-1\) realizes
\(\{5,7,10\}\) (L260 T2-\(\sigma\)'s inhabitation — the sign-site
both fronts spend).

## 2. Transfer, first direction: the corner battery is a pose filter

A universal \(K_C\) instrument must in particular decide the
\(m=92\) corner cell. By modus tollens, every genre the corner
door has proved information-free or collapsed at that cell is dead
as a universal \(K_C\) pose. The mechanism walls transfer, each
consumed at its recorded rung:

- **Phase-blind functionals** —
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/relative_phase_wall|relative_phase_wall]],
  tier 1: the carry set occupies \(<2^{A-74}<\Delta\) residues, so
  hit and avoiding phases coexist with any phase-blind summary fixed.
- **Local reads** —
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/padic_depth_wall|padic_depth_wall]]
  and the door's seventh amendment, tier 0: every invertible local
  modulus below \(\sim1.2\times10^{20}\) is blind at the cell; mod
  \(2^h\) the carry decodes to the forward orbit, mod \(3^m\) to the
  branching backward orbit, both closed.
- **Normalized-kernel aggregates** — the door's eighth amendment,
  tier 0, carried with its own scope: a **no-free-lunch wall, not an
  impossibility theorem** — any proof that the aggregate sits below 1
  is already a proof the cell is empty, so the family's parameter
  freedom gains nothing at the diagonal; it removes the family's
  motivation, it does not prove the bound unprovable.
- **\(S\)-degree \(\le1\) carry forms** —
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/carry_collapse|carry_collapse]]'s
  kill test, tier 0 and one-sided (sound in the pre-kill direction
  only): every \(\mathbb Z\)-linear functional of factor carries
  collapses to combinations of \(\{2^{A(V)}z,3^{K(V)}y\}\) and
  carries no arithmetic about \(\Delta\).
- **Ring-generic mechanisms** — the function-field fence on
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|s_unit_ascent_path]],
  tier 0: transcribe \(2\to t\), \(3\to1+t\); any argument valid
  verbatim over \(\mathbb F_2[t]\) is pre-killed by the committed
  witnesses at the cells \((K,A)=(2^k-1,\,2(2^k-1))\), so a pose must
  name the archimedean, char-0 p-adic, or torsion-smallness place it
  consumes.

Behind the local walls stand the L526 tree's standing tier-0
blindness rows, read live:
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]] (Archimedean
relaxation), [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]
(joint-local blindness; its (C) locates the coupling in exactly the
closure divisibility \(K_C\) quantifies), and
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]] (no
MARF decrease certificate).

The surviving spec transfers verbatim with the walls: what remains
for any universal \(K_C\) instrument at the corner cell is a
**global oriented comparison at the full modulus, phase-sensitive by
theorem**, with \(S\)-degree \(\ge2\) on unreduced magnitudes
\(\ge\Delta\).

What does **not** transfer: the door's cost comparisons — the
finishing-price bar and its first two amendments, the interval-cover
floor (third amendment), the counting saturation (fourth amendment)
— compare the cost of any corner-cell exclusion (a residue theorem,
sieve, or floor raise) against the whole-window sweep in odd steps.
They say nothing about the validity of a universal mechanism, so a
\(K_C\) pose is filtered by the mechanism walls above and by nothing
else here.

## 3. Transfer, second direction: where partial \(K_C\) results land

The covering step, stated explicitly: every cycle word has
\(m\le k\) — each of the \(m\) blocks of a cycle's circuit
decomposition contains at least one odd letter (and a power
\(w=v^r\) only lowers the cycle's own odd count below \(k\)). A
\(K_C\) failure at a cell with \(k\le91\) would therefore give, via
L260(T1)'s word-to-cycle realizer (tier 0; \(x_w=c_w/\Delta\) a
positive integer whose orbit closes along \(w\), nontrivial since
\(x_w\notin\{1,2\}\)), a nontrivial positive \(m\)-cycle with
\(m\le k\le91\) — excluded by Hercher's \(m\le91\), published ground
held on [[library/collatz_cycles|the collatz cycles shelf]]
and consumed in-tree through the
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]]/[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]]
chain (L119 tier 0). So \(K_C\) stands proved on every cell with
\(k\le91\), and a bounded-\(k\) scan filed as a \(K_C\) partial is a
false-novelty defect in exactly the sense defined by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/_index|one_defect_uck_rung
route]].

That route's novelty threshold is exact — **uniform in \(m\) with
\(K\) unbounded** — and it is precisely the shape of a genuinely new
partial \(K_C\) theorem. The route's posed theorem is the named
first instance: the bottom-band rung, the first uniform-in-m
exclusion on a primitive word family, in the route's own words (the
L372 Christoffel-necklace shell is a different object; the route's
page distinguishes its cell-general comb family from that shell).
The registry runs both ways: a partial result on the sufficiency
ladder's cycle clause has a named G0 landing site, and G0's
uniform-in-\(m\) exclusions are partial \(K_C\) theorems on the
ladder's shared clause.

## 4. The need this serves, and the honest rung

The sufficiency ladder identifies \(K_C\)'s truth cell as exactly the
original cycle problem and names its foreign domain: exponential
Diophantine arithmetic and cyclic carry residues modulo
\(2^p-3^k\), a finite-word divisibility problem at each \((p,k)\)
(anchor card §7, §10 cost item 2, §11 fact 4). An attack on
\(K_C\) mounted in that domain without this weld enters ground G0
has already mapped: the natural first poses are provably dead and
the novelty floor is unstated. The weld supplies those obstructions
and the landing site before a pose is made — a connection that
prevents provably dead poses, in both directions.

**Rung, stated plainly.** The weld is definitional, exact on its
committed finite support. Transferred fences at their recorded
rungs: relative_phase_wall and L5/L118/L167 tier 0; the door
amendments, carry_collapse's kill test, the full-modulus
reformulation, and the function-field fence tier 0, author-recorded
with runnable witnesses. Lemma H rides L260(T1)/(T2) (tier 0) at
the anchor card's candidate standing. No tier motion is implied for
\(K_C\) itself — the deliverable is the identification and its
transferred obstructions, not warrant.

## Posed first act

A two-part filter run, described here as shape and estimate only.
(i) Classify the \(K_C\)-natural naive poses — the divisibility read
as a \(\mathbb Z\)-linear carry functional in window-bounded
quantities — against carry_collapse's \(S\)-degree test, confirming
the pre-kill; a finite syntactic classification against the test's
stated classes, exact and stdlib. (ii) Transcribe \(K_C\) through
the function-field fence (\(2\to t\), \(3\to1+t\): carry
\(\rho_t\), conductor \(\Delta_t=t^A+(1+t)^K\)) and decide the
analog at the \((2^k-1,\,2(2^k-1))\) witness cells in exact
GF(2) arithmetic. Either outcome of (ii) is a binding filter line
for this page: an analog failure extends the ring-generic
pre-kill to \(K_C\) verbatim; an analog survival localizes which
wall a \(K_C\) pose escapes and why. Both legs are exact stdlib
computations at committed small cells — the fence's evidence
already carries the cell family.

## Evidence

`evidence/main.py` — deterministic, stdlib + fractions, exit 0 =
green, runtime seconds. It checks the weld exactly on the census
range: 6,411 subcritical words through \(p\le12\); composed map
\(=(3^kx+c_w)/2^p\) with fixed point \(c_w/\Delta\) (zero
mismatches); \(\Delta\mid c_w\) on exactly the 12 trivial rotations
with realizer set \(\{1,2\}\), each closing under \(T\)-iteration
along its own word; twin deposit \(-1\) realizing \(\{5,7,10\}\).
Finite consistency support for a definitional identity — nothing
here proves \(K_C\) or promotes a tier.

---
name: research/g0_cycles/difference_lattice_autocorrelation_l135/leads/sinai_structure_source
desc: |-
  Open lead: a candidate printed source for L135's Part B run-start
  separation in the ergodic line -- Sinai's Structure Theorem realizes
  each Syracuse valuation word by a SINGLE arithmetic progression,
  printed as Theorems 5.1(iii) and 5.2 of the
  Kontorovich-Lagarias restatement. Run-start separation would be the
  all-ones specialization; neither primary source prints it, so that
  specialization and the Pi-domain reconciliation are the corpus's own
  computation from the printed theorem. The print covers positive run
  starts prime to 3 only; negative and 3-divisible starts need a
  separate line.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-19T01:04:30Z
---

# research/g0_cycles/difference_lattice_autocorrelation_l135/leads/sinai_structure_source

[[research/g0_cycles/difference_lattice_autocorrelation_l135/leads/_index|..]]

***

**Status: open.** The printed theorem covers positive run starts
prime to 3 only, so this lead alone does not demote all of Part B to
a citation (see the domain caution below).

**Where it points.**
[[theory/g0_cycles/L135_difference_lattice_autocorrelation/_index|L135]]'s
Part B provenance rider -- the run-start separation (starts of runs
of length >= k share the single class -1 mod 2^k) has no located
printed source in the Simons--de Weger or Hercher line; if one is
found, Part B demotes to a citation without content change -- may be
dischargeable from the ergodic line for positive run starts prime to
3, once the upgrade condition below is met. Sinai's Structure Theorem
(stated on page 2 of the arXiv v2 text, proved by induction on
pages 3-8) proves that the set of x in Pi^(eps) realizing a given
Syracuse valuation word (k_1, ..., k_m) is a SINGLE arithmetic
progression {6(2^(k_1+...+k_m) p + q_m) + eps_m}, with image
{6(3^m p + r_m) + delta_m} at the same p; Kontorovich--Sinai's
Theorem 1.2 (page 3 of their arXiv text) states it for
(d, g, h)-maps, with one progression per word and residue class at
d = 2. Kontorovich--Lagarias
restate it, crediting Sinai and Kontorovich--Sinai: their Theorem
5.1, part (iii), prints the single-AP realizer form
Sigma^(eps)(o_1, ..., o_k) = {6 * 2^s * m + n_0}, and their Theorem
5.2 (Iterated Structure Theorem) prints the image AP
U^(k)(6 * 2^s * m + n_0) = 6(3^k * m + r_k) + delta_k at the same
m. Run-start separation would be the all-drops-equal-1 specialization:
the single-class realizer per word is the whole content, and
identifying that class as -1 mod 2^k is a one-line computation from
the printed theorem. Neither primary source prints that
specialization: Sinai prints q values only in the m = 1 case
computations, from which the word (1) has least realizers 7 and 11
(the second after undoing a coordinate shift in the print), both
-1 mod 4 (pages 3-5), and Kontorovich--Sinai only for the page-2
example path (2, 3).

**What it rests on.** The full citations, tier-0 context: Ya. G.
Sinai, "Statistical (3x+1) problem", Comm. Pure Appl. Math. 56
(2003), no. 7, 1016-1028 (the Structure Theorem, secs. 1-2;
arXiv:math/0201102); A. V. Kontorovich and J. C. Lagarias,
"Stochastic models for the 3x+1 and 5x+1 problems",
arXiv:0910.1944, Theorems 5.1-5.2; A. Kontorovich and Ya. G. Sinai,
"Structure theorem for (d,g,h)-maps", Bull. Braz. Math. Soc. (N.S.)
33 (2002), no. 2, 213-224 (Theorem 1.2; arXiv:math/0601622). The
restatement is carded on
[[../library/collatz_stochastic_models|the stochastic-models
shelf]]: the
Kontorovich-Lagarias scan prints both theorems in sec. 5.1
(pp. 28-29), attributing them to Sinai and Kontorovich-Sinai. The
two primary texts are carded as well,
[[../library/sinai_2003_statistical_3x1_problem/_index|Sinai (2003)]]
read in its arXiv v2 and
[[../library/kontorovich_sinai_2002_structure_theorem_dgh_maps/_index|Kontorovich--Sinai
(2002)]] in its 2006 arXiv posting, each with claims checked and
proofs not verified. On the corpus side the realizer content is carried at
warranted grade in Syr convention:
[[theory/spine_potential/L93_entry_sequence_realizer/_index|L93's Lemma V
clause (V1) proves every finite valuation word is exactly one
nonempty odd residue class mod 2^(e(u)+1)]] -- the structure
theorem's clause (iii) with modulus 2^(e+1) on all odds in place of
6 * 2^s on Pi split by eps. The lead lands the card's own hunt
line: [[theory/wall/adelic/L219_halo_law/_index|L219's
Bernstein--Lagarias attribution points the printed-source hunt at
the ergodic/conjugacy line rather than the cycle-bound
literature]], and it is the ergodic-line counterpart of
[[research/g0_cycles/difference_lattice_autocorrelation_l135/leads/terras_run_start_source/_index|the
terras_run_start_source sibling, which hunts the same rider through
the Terras 1976 primary text]] -- this lead's closing covers the
positive starts prime to 3 only.
Convention caution: Sinai and Kontorovich--Lagarias work with the
accelerated map U (corpus Syr) on Pi = {n : gcd(n, 6) = 1}, while
Part B is stated for T; a T-run of length >= k is the all-ones
Syracuse word of length k - 1, so the specialization crosses the
T <-> Syr dictionary that L135's halo-law provenance paragraph
already carries. Domain caution: the printed theorems concern the
positive integers prime to 6, while Part B is sign-uniform and covers
every odd run start. The citation therefore covers positive run starts
prime to 3 only; negative starts (the -17 cousin cycle, Part B's
sharpness witness, is negative) and starts divisible by 3 keep the
corpus's own one-line computation.

**What it buys toward G0.** Settling the rider for positive starts
prime to 3 demotes that part of Part B to a citation without content
change, per the rider's own discharge condition; the remaining starts
stay on the corpus's computation. Together they would close the open
Part B roadmap obligation on the separation card and harden the
separation-route (spread A) derivation of the m-log window ceiling,
Part C, behind the ceiling triangulation the ascent-control door
prices. It also records that Part B's separation and L93's realizer
clause are two corpus instances of one printed theorem in the ergodic
line.

**Upgrade condition.** Verify that the realizer class at the
all-ones word is -1 mod 2^k: the one-line 2-adic computation from
the printed theorem, plus the Pi-domain reconciliation (at the word
(1)^(k-1) the theorem's modulus is 6 * 2^(k-1) per eps, and the two
eps-classes glue by CRT to exactly {z == -1 mod 2^k} on Pi). Neither
primary source prints that specialization, and their printed q
values cover only the cases named above, so both steps are the
corpus's own computation from the printed theorem, not a check
against printed values. The
Kontorovich--Lagarias scan suffices for the printed statement, and
either carded primary text can be the cited source; on success, file
the citation on L135 for positive starts prime to 3, with the
remaining starts kept on L135's own computation.

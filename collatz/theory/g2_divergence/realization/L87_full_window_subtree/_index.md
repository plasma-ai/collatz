---
name: theory/g2_divergence/realization/L87_full_window_subtree
desc: |
  L87 (windowed full-window subtree): W_h keeps children t = 1..3^h
  of every unit -- a stationary exact subsystem of Anc(1) with full
  windows (zero boundary), exact type counts, strict expansion,
  and an exact counting recursion; the pairing obstruction (level-j
  window maps need u mod 3^(j+1) -- the 3-adic tower survives full
  windows); certified bracket theta(W_1) in [3/20, 2/5]: stationary
  fixed-window exactness is sub-density. Proved; map: charter
  C(n) = n/2, 3n+1.
tags: []
sources: []
id: L87
statement: |
  Windowed full-window subtree W_h (kept window t = 1..3^h):
  stationary exact subsystem of Anc(1) -- full window at every node
  (zero boundary), exact type counts 3^(h-1)/3^(h-1)/3^(h-1)
  (sterile / eps' = 2 / eps' = 1) with deterministic offsets,
  strict expansion (every kept child > 2u, enumeration provably
  complete), exact counting recursion; PAIRING OBSTRUCTION: level-j
  window maps need u mod 3^(j+1) -- full windows kill the boundary
  indicator B(a) but not the tower (witness u = 1 vs 13); CERTIFIED
  exponent bracket theta(W_1) in [3/20, 2/5] (rational
  certificates, integer power inequalities): stationary
  fixed-window exactness is provably SUB-DENSITY at h = 1;
  construction + comparison systems sign-blind, root-membership the
  only +1 input. [map: C is the charter map C(n) = n/2 (n even),
  3n + 1 (n odd) on Z+; Anc(1) its backward tree of 1; a unit is a
  positive integer coprime to 3; the odd-children family of a unit
  u is v_t = (2^(eps(u)+2t) u - 1)/3 with eps(u) = 2 for u == 1
  (mod 3), 1 for u == 2 (mod 3)]
status: proved
tier: 0
depends_on: [L12, L13, L14, L36, L55, L56]
created: 2026-07-23T22:05:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/realization/L87_full_window_subtree

[[theory/g2_divergence/realization/_index|..]]

[[theory/g2_divergence/realization/L87_full_window_subtree/_proof|_proof]]: Proof of L87: construction of W_h, the stationary exact structure
(full windows, type counts, offsets, marginal closure), strict
expansion and complete pruned enumeration, the exact counting
recursion and ray identity, the pairing obstruction with the
1-vs-13 witness, the certified bracket theta(W_1) in [3/20, 2/5]
with explicit constants (six-window weighted domination above,
max-k comparison rows below), and the sign mirror.

[[theory/g2_divergence/realization/L87_full_window_subtree/evidence/_index|evidence/]]: Evidence for L87: pruned enumerations of OddW_1/OddW_2 with 32
checks -- structure and type counts, ancestry to 1, expansion,
full windows, the mod-9 bijection and marginal closure, the
pairing witness, recursion and ray identities, the sign mirror
(root 5, x = 4 overcount witness), and the exact-rational bracket
certificates for theta(W_1) in [3/20, 2/5]. ~0.1 s.

***

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L87 as the realization program's exactness benchmark: the stationary
full-window subsystem whose every count is an identity, priced at a
certified exponent bracket]].

## Standing

Proved. W_h is the explicit answer to "how exact can a stationary
windowed subsystem of the backward tree be": every per-node count
is an identity (full windows, zero boundary), enumeration is
provably complete (strict expansion, (b)), and the member count
obeys a closed recursion with no inequality anywhere ((c)). The
price is certified: theta(W_1) in [3/20, 2/5]
(_proof.md (e), exact rational certificates with pure-integer power
inequalities; upper constant C_up = 900000000/13938251 ~ 64.6 from
the six-window weighted domination at w = (1, 3/4), lower constant
c_lo = 1/4 from the max-k comparison rows and the base-range
calibration 2^4 <= 27). Stationary fixed-window exactness is
sub-density at h = 1 — density in exact covers must come from
boundary consumption, not from pruned stationary windows.

The construction consumes the c1 spine: the odd-children rotation
facts of
[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]] (the
family v_t, sigma = 4x + 1, the 3^j-cycle), root membership via
[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]] and
[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|L13]] as
packaged by
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|L55]]
(a)-(b) (the only +1-specific input), the ambient odd-tree
uniqueness used by the recursion from
[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]]'s
decomposition, and the pairing obstruction instantiates the
mechanism of
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]] (II)
inside a zero-boundary system.

The pairing obstruction (d) is the claim's structural teeth: the
level-j window map is determined by u mod 3^(j+1) and not by
u mod 3^j (witness u = 1 vs 13 inside OddW_2), so even at zero
boundary no finite 3-adic level closes the (size, next-state)
pairing — any finite-state exact self-similar cover must carry
non-3-adic state. On the realization side, W_h is an exact
NON-model of the congruence-counting class: it prunes odd children
of available elements, which element models never do — the drop
witness and steering-rigidity consequence live on
[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]
(a), so level-2 certificates do not bind W_h and the sub-density
bracket here contradicts nothing there.

The claim is recorded by its author (tier 0). This card describes a
fresh-context refutation review that matched the filed statement to the
registry row (two faithful glosses verified against source, the corrected
depends_on enumeration exact); re-derived the construction hostilely (the
odd-children family and eps classes from scratch, the 4x+1 cycle by
lifting-the-exponent, the six-type fertile-branch table row by row, all six
upper-window inequalities cross-checked with the minimum slack matching the
exhibited delta, both inductions including well-foundedness and the base-range
calibration); confirmed all 32 evidence checks green both modes with five
mutation probes convicting red and fast; and mounted original attacks (an
independent bottom-up membership predicate agreeing exactly with the evidence's
top-down BFS at two scales, the final bracket inequality checked in pure
integers at every count-jump point to 2e6 -- a region the primary evidence never
exercises -- and closure of the untested h = 3 / level-2 quantifiers) that
failed to refute the claim. One display repair is folded in
[_proof.md](_proof.md) (the lower-half base-range chain carried a spurious
factor 2). The review's harness is retained verbatim under
[[theory/g2_divergence/realization/L87_full_window_subtree/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.

## Honesty

- The bracket (e) is certified for h = 1 only; the scheme applies
  per fixed h but no h >= 2 bracket is certified (open door
  `doors/higher_h_brackets/`).
- The bracket brackets W_1's own exponent, not any density
  statement about Anc(1); the sub-density conclusion is about this
  subsystem shape.
- The sign mirror transfers construction and comparison systems
  wholesale; only root membership consumes +1 input, and the mirror
  recursion holds for x >= its root 5 (the formula's root term
  overcounts below it, witness x = 4).
- The upper-half constant depends on the certified entry-bound
  rounding (8 decimal digits here); any admissible certified tuple
  yields the same exponent 2/5 — the constants are exhibited, not
  optimal.

## Roadmap

- [x] The t >= 0 window variant walled: complete pruned enumeration is
  equivalent to excluding the contracting branch
  ([[research/g2_divergence/realization/full_window_subtree_l87/doors/t0_window_variant/_index|t0_window_variant]]).
- [ ]
  [[research/g2_divergence/realization/full_window_subtree_l87/doors/higher_h_brackets/_index|higher_h_brackets]]
  — certified brackets theta(W_h) for h >= 2; does theta(W_h) stay boundedly
  below 1 as the window deepens?
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths, verdict) and
  a distinct grader's grade retained under `evidence/verify/`; the reviewer
  harness retained there is a leg, not a report.

**Next:**

1. [[research/g2_divergence/realization/full_window_subtree_l87/doors/higher_h_brackets/_index|higher_h_brackets]]
   — the h = 1 certification scheme is h-generic (per-window weighted domination
   above, max-k comparison rows below); run it at h = 2, 3 to start the
   theta(W_h) sequence and test for a uniform sup < 1.

## Research

Approaches and exploratory work concerning L87 are collected in
[[research/g2_divergence/realization/full_window_subtree_l87/_index|its research collection]].

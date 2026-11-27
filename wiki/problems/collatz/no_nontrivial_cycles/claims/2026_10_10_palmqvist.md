---
name: problems/collatz/no_nontrivial_cycles/claims/2026_10_10_palmqvist
title: Palmqvist, no m-cycle with m at most 104
desc: |
  Palmqvist's note claiming the Lean theorem Collatz.no_104_cycle_2_71 on
  Alick's development: if every 0 < n ≤ 2^71 reaches 1 and Simons–de
  Weger's Lemma 12 holds on every nontrivial cycle, every nontrivial cycle
  of the shortcut map has at least 105 local minima. Lean modules
  unpublished; unrefereed; partial.
authors:
- Daniel Palmqvist
status: claimed
claim: proved
scope: partial
published: 2026-10-10
submitted: null
links:
- url: https://github.com/dpalmqvist/kollatz/blob/main/notes/mcycles_extension.md
  kind: discussion
  date: 2026-10-10
created: 2026-11-25T06:50:12Z
updated: 2026-11-25T08:37:20Z
---

***

**Claim.** The note `notes/mcycles_extension.md` in the repository
dpalmqvist/kollatz states (its Section 8) the Lean theorem
`Collatz.no_104_cycle_2_71`: if every n with 0 < n ≤ 2^71 reaches 1 under
T (hypothesis `hX`) and `RhinBound` holds, then for all x and p with
0 < x, 0 < p, T^p(x) = x, x ≠ 1 and x ≠ 2, `numLocalMin x p` is at least
105. T, `numLocalMin` and `RhinBound` are the definitions of
[[problems/collatz/no_nontrivial_cycles/claims/2026_09_28_alick|Alick's
development, whose claim page states them]], which the note says it uses
unchanged. In the problem's terms: every cycle of T on the positive
integers other than {1, 2} has at least 105 local minima, so no m-cycle
with m ≤ 104 exists. The note derives the theorem from Alick's
`Collatz.no_101_cycle_2_71` through new modules for m = 102, 103 and 104:
two more grid points of the two-rise bound for each m, and data modules of
cycle shapes and chain certificates in Alick's format, checked by
`decide +kernel`, with the data produced by a generator of its own that it
leaves outside the trusted base. It also states a restatement,
`AuditExt104.no_small_m_cycle_C`, in definitions of its own: the ordinary
map for the verification hypothesis, local minima counted over the least
period, and Rhin's bound in its raw form. The note says that the new
modules were built outside the repository, in a private copy of Alick's
tree, and that nothing of them was committed, pushed or posted; the
repository holds the note and none of the modules, so the development it
describes is not public.

**Covers.** Rungs 1 through 104 of the local-minimum ladder of
[[problems/collatz/no_nontrivial_cycles/_index|the cycle problem]]: no
cycle of T on the positive integers other than {1, 2} has at most 104
local minima, three rungs beyond
[[problems/collatz/no_nontrivial_cycles/claims/2026_09_28_alick|Alick's
pending claim through m = 101]], whose development it extends, and below
[[problems/collatz/no_nontrivial_cycles/claims/2026_10_24_marshall|Marshall's
later pending claim through m = 111]], whose README names this note as the
best public claim it found before its own work. Left open: every m ≥ 105,
divergent trajectories, the negative integers.

**Depends on.** The two hypotheses, which the Lean theorem assumes and
does not prove.
[[../library/barina_2025_improved_verification_limit/section_6|Barina's
published verification that every positive start below 2^71 reaches 1 is
`hX`]], since 2^71 itself is a power of 2. `RhinBound` is Simons and de
Weger's Lemma 12 asserted on every nontrivial cycle, which their 2010
version derives from
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's
Proposition on page 160, the two-logarithm measure with exponent 13.3]]
and their Lemma 8, as Alick's page records. The rest is the note's
unpublished Lean proof, Alick's development included, and consumes no wiki
page.

**Dating.** The page is dated by the commit that adds the note to the
repository, on October 10, 2026 at 09:45 UTC, whose note already states
the m ≤ 104 theorem without its nanoda replay, which the commit message
reports as still running; a second commit, at 10:10 UTC the same day, records
that replay (GitHub API, read 2026-11-25). The repository was created on
October 8, 2026; the date it became public is not recorded there.

**Acceptance.** None recorded, so the claim stands as claimed. The note is
unrefereed, and a search of the Palomar registry on 2026-11-25 found no
entry. Both commits carry a co-author trailer naming Claude Opus 5.5, an AI
system. The note reports that the theorem and its restatement depend only
on `propext`, `Classical.choice` and `Quot.sound`, that each new module was
built and replayed with `leanchecker` under Alick's pin
`leanprover/lean4:v4.35.0-rc3`, and that the full closure passed nanoda
0.4.17: "Checked 30580 declarations with no errors". That toolchain,
v4.35.0-rc3, lies outside the range that the advisory of 2026-08-02 on a
Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states as affected:
all Lean 4 versions up to and including v4.31.0, with nightlies through
2026-07-27, fixed in nightly-2026-07-29. These are the
author's checks, reported here and not counted: the modules are not
public, so the corpus cannot build, replay or audit them, and the link
records the note, not a formalization.

**Read depth.** Read on 2026-11-25: the note in full on the repository's
main line, the messages of the two commits, the repository's commit list
and metadata (GitHub API), and its README, which does not mention the
extension. No Lean module of the extension is public, so none was read and
no Lean was executed here. This page claims the theorem as the note states
it and nothing about its proof.

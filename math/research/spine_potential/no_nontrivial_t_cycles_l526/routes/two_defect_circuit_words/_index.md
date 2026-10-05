---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words
desc: |
  Open route: extend L717's one-defect exclusion to circuit words with
  two circuits distinct from the repeated one, w = C' C^s C'' C^t. The
  composite-block Wronskian transfer is the foothold; the missing input
  is a separation-uniform statement about W(C, C' C^s C'') strong enough
  for L328 width control at m >= 92. Author-recorded throughout, tier 0;
  no claim ID.
tags: []
sources: []
status: open
created: 2026-09-21T18:14:34Z
updated: 2026-09-21T18:14:34Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

***

**Status: open route, author-recorded (tier 0); no claim ID is allocated.**
This route extends
[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717, the one-defect
circuit-word exclusion this route builds on]] (proved, tier 0) to circuit
words with two circuits distinct from the repeated one. The target is a
consequence of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the open
no-nontrivial-cycles target L526]]; it closes neither L526 nor the corner
cell, and a positive integer quotient in the family would be a nontrivial
cycle refuting L526. A proof would be the first uniform-in-m exclusion on a
circuit-word family with two defects and unbounded separation between them,
the next family increment after L717. Beyond the reduction lemma in the
Target section and the transfer identities in the Sketch, both
author-recorded, nothing below is proved: the rest is a sketch with its gaps
named. A theorem the route produces lives on this page at tier 0 until a
maintainer allocates a claim ID.

**Name.** "Two-defect" names a different object elsewhere in the corpus.
[[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576's two-defect
words]] (open, no tier), the
[[research/g0_cycles/area1_shell_l372/doors/two_defect_frontier/_index|two-defect
frontier door]], the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/area2_shell_battery/_index|area-2
shell battery route]] and the
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier/_index|straddle-class
frontier lead]] all concern two seam moves on a rotation of the standard
word `s_j` at a convergent level of `log2 3`: the S-unit stratum above
[[theory/g0_cycles/L372_area1_shell/_index|L372's closed area-1 shell]]
(proved, tier 0). The words here are built from circuits, not from `s_j`.
This route consumes nothing from those pages, and a result here would say
nothing about them.

## Target

Notation follows the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/wronskian_transfer|one-defect
transfer sketch, whose lemmas are cited by number below]]. Use the odd map
`U(x) = (3x+1)/2^{v_2(3x+1)}` on positive odd integers. A circuit
`C = (k, h) = (1^{k-1}, h+1)`, `k, h >= 1`, is an exponent word of length `k`
and letter sum `k+h`; under the shortcut map it is `k` consecutive odd
steps followed by `h` consecutive even steps, so each circuit supplies one
local minimum. For a word `u`: `|u|` is its length, `A(u)` its letter sum,
`E_0 = 0` and `E_i = e_0 + ... + e_{i-1}` its prefix sums,
`rho(u) = SUM_{i<|u|} 3^{|u|-1-i} 2^{E_i}`, and `D(u) = 2^{A(u)} - 3^{|u|}`.
For a circuit, `D(C) = 2^{k+h} - 3^k` (never zero) and
`r_C = rho(C) = 3^k - 2^k`.

**The family.** Take circuits `C = (k, h)`, `C' = (k', h')` and
`C'' = (k'', h'')`, all six parameters positive integers, with `C' != C` and
`C'' != C` (`C' = C''` is allowed), and integers `s, t >= 0` with
`s + t >= 1`. The word is

    w = C' C^s C'' C^t,    m = s + t + 2,
    K = |w| = k' + k'' + (s+t) k,
    A = A(w) = (k'+h') + (k''+h'') + (s+t)(k+h),
    Delta = D(w) = 2^A - 3^K.

`m` counts the circuits, so an actual orbit through `w` has `m` local
minima. Every cyclic word of `m >= 3` circuits, exactly two of which differ
from the repeated circuit `C`, is a rotation of such a `w`, and `Delta | rho`
has one truth value on a cyclic word (Lemma 2, since `gcd(6, Delta) = 1`),
so every statement is issued at the rotation beginning with `C'`.

**Target.** For every such word with `Delta > 0`, `Delta` does not divide
`rho(w)`; equivalently, since `rho(w) > 0`, `rho(w)/Delta` is not a positive
integer. The statement is to hold uniformly in `s`, `t` and all six circuit
parameters, with `K` unbounded. Standing: open; nothing on record proves it.

**Why a positive integer quotient is a cycle.** A positive integer
`x = rho(w)/Delta` returns to itself under the affine steps `y -> (3y+1)/2^e`
that `w` prescribes, and the hit-to-cycle bridge on the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|one-defect
closure page, proved there for an arbitrary positive exponent word]] applies
verbatim: every iterate is an odd integer and every exponent is exact, so
`x` lies on a genuine odd cycle with exactly the exponents of `w`. The cycle
is nontrivial because the trivial odd cycle's exponent word consists of 2's
alone, that is of the circuit `(1, 1)` alone, while `C' != C` puts two
distinct circuits in `w`.
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 (proved, tier 1)
supplies the shortcut-map cycle equation behind the quotient]]; the
sufficiency bridge is the closure page's, at tier 0, not a stronger reading
of L2.

**Lemma 0 (members L717 already excludes; author-recorded).** Two kinds of
member are one-defect words in another reading, and the sketch hands them to
L717 rather than reproving them.

(a) `C' = C''` and `s + t = 1`. As a cyclic word, `w` is `C'^2 C`: two equal
circuits `C'` and one circuit `C != C'`. This is the one-defect word with
repeated circuit `C'`, defect `C` and `m = 3`, which L717 excludes.

(b) `C' = C''` and `s = t >= 1`. Then `w = u u` with `u = C' C^s`, a
one-defect word with `s + 1 >= 2` circuits. Lemma 1 (concatenation) gives
`rho(uu) = (3^{|u|} + 2^{A(u)}) rho(u)` and
`D(uu) = (2^{A(u)} + 3^{|u|}) D(u)`, so `rho(w)/Delta = rho(u)/D(u)` and
`Delta > 0` iff `D(u) > 0`: the affine map of `uu` is the square of the
affine map of `u` and shares its fixed point. L717 excludes `rho(u)/D(u)`
from being a positive integer, hence `rho(w)/Delta` too.

Every other member is primitive and genuinely two-defect: with `C' != C''`
each defect occurs once in the cyclic word, and with `C' = C''`, `s != t`
and `s + t >= 2` the two equal defects are unequally spaced, so no proper
rotation fixes the circuit sequence. These are the words the sketch is
about.

## Held links and provisional premises

Every premise is consumed at its live ledger standing (`math/lemmas.md`);
nothing here promises a tier.

- [[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717 excludes the
  members of Lemma 0 and is the record this route extends]]: proved, tier 0,
  `depends_on` L328. Its composition, recorded on the one-defect route
  pages, is the pattern the sketch follows: the transfer
  `D(C) rho(C' C^s) = r_C Delta + 3^{sk} W` with
  `W = r_{C'} D(C) - r_C D(C')` free of `m`; Theorem A (`Delta > |W|` when
  both conductors are positive); Theorem B (the first positive cell in the
  positive-repeated, negative-defect stratum); the exact depth
  `v_2(rho + Delta) = k'`; the width lemma `1 < 2^A/Delta < 2^{10} K^{14}`;
  the exclusion of `Delta | W` for every `m >= 92`; and Hercher's Theorem 23
  for `m <= 91`.
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
  effective measure behind the width lemma]]: proved, tier 1;
  `|log2 3 - p/q| > 1/(360 q^{143/10})` for all integers `p` and `q >= 1`.
  It enters only through the closure page's width lemma, whose derivation
  (tier 0) uses `Delta > 0` and nothing about the word, so it holds at every
  positive cell of this family unchanged.
- [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 supplies the
  shortcut-map cycle equation]]: proved, tier 1. The hit-to-cycle bridge for
  positive exponent words is the closure page's, tier 0, stated for an
  arbitrary positive exponent word; it applies to this family verbatim.
- [[../library/hercher_2023_no_mcycles_91/_index|Hercher's Theorem 23 excludes
  nontrivial positive cycles with at most 91 local minima]]: a library source
  at claims-checked read status, consumed as published. Its computational
  corollaries are unverified, and its printed Theorem 21 proof is recorded
  broken and repaired as
  [[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183, the in-tree
  repair the small-m row inherits]] (proved, tier 0). Each circuit supplies
  one local minimum and a nonprimitive word's minimal cycle has at most `m`
  of them, so an actual hit on a member with `m <= 91` is excluded exactly
  as on L717's small-`m` row, with the same qualifications inherited. The
  row `m >= 92` is where new mathematics is needed.
- The
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/_index|one-defect
  route pages supply the lemmas that transfer]] (author-recorded, tier 0, no
  ledger row of their own). Lemma 1 (concatenation), Lemma 2 (rotation,
  `gcd(6, Delta) = 1`), Lemma 3 (the general transfer
  `D(u) rho(vu) = rho(u) D(vu) + 3^{|u|} W(u, v)` with
  `W(u, v) = rho(v) D(u) - rho(u) D(v)`), Lemma 4 (comb specialization:
  `rho(C^j) = r_C Sigma_j`, `D(C^j) = D(C) Sigma_j`) and the block identity
  (`v_2(rho + Delta) = t_1`, the position of the first letter above 1) are
  stated for arbitrary positive exponent words and transfer directly.
  Lemma 5 (nonvanishing and 2-adic depth of `W`), Lemma 6 (the `m`-free
  transfer and the criterion (J)), Theorems A and B, and the (P)/(N)
  closures for `m >= 92` are one-defect statements and transfer nothing
  without a new proof. Of Lemma 6, the divisibility step is re-derived for
  the composite block in the Sketch; its size window
  `0 < Delta <= |W|/2^{v_2(W)}` needs `W(C, v) != 0`, not yet proved for the
  composite block.
- L587 is open, no tier, and is not consumed. L618 is context only: its
  transfer determinant is the same identity family as Lemma 3.

## Sketch

The route mirrors L717's composition with the two defects and the run
between them grouped into one block.

**Composite-block transfer (author-recorded).** Put `v = C' C^s C''` and
`u = C^t`, so `w = v u`. A nonempty trailing run can always be arranged:
`s + t >= 1`, and the same cyclic word read from `C''` is `C'' C^t C' C^s`,
with the roles of `(C', s)` and `(C'', t)` exchanged. So take `t >= 1`.
Lemma 3 with this `u` and `v`, together with Lemma 4's
`D(C^t) = D(C) Sigma_t`, `rho(C^t) = r_C Sigma_t` and hence
`W(C^t, v) = Sigma_t W(C, v)`, gives after division by the integer `Sigma_t`

    D(C) rho(w) = r_C Delta + 3^{tk} W(C, v),
    W(C, v) = rho(v) D(C) - r_C D(v),    v = C' C^s C''.

**Divisibility and the criterion (J), re-derived.** If `Delta | rho(w)`,
then `Delta | 3^{tk} W(C, v)`, and `gcd(3, Delta) = 1` gives
`Delta | W(C, v)`. When `Delta | W(C, v)`, write `j = W(C, v)/Delta`;
dividing the identity by `Delta` shows

    Delta | rho(w)   iff   D(C) | r_C + 3^{tk} j.                          (J)

`W`-divisibility is therefore necessary, not sufficient, for an integer
quotient; the full conductor condition on the right is retained wherever
integrality is asserted. These two steps are the one-defect derivation with
`(m-1)k` replaced by `tk` and `W` by `W(C, v)`.

**Separation dependence.** Unlike the one-defect Wronskian, `W(C, v)`
depends on the separation `s`, through `rho(v)` and `D(v)`
(`|v| = k' + sk + k''`), and not on `t`. So `Delta | rho(w)` forces `Delta`
to divide a Wronskian that is no longer free of the position of the second
defect. When `s >= 1`, the reading from `C''` has a nonempty trailing run
too, and the identity with `(C', s)` and `(C'', t)` exchanged gives a second
necessary relation, `Delta | W(C, C'' C^t C')`.

**Exact depth.** At the rotation beginning with `C'`, the block identity
gives `v_2(rho(w) + Delta) = k'`. When `Delta | W(C, v)`, the integer

    V = D(C) (rho(w)/Delta + 1) = 2^{k+h} - 2^k + 3^{tk} j

has `v_2(V) = k'` because `D(C)` and `Delta` are odd, so `2^{k'} <= |V|` and
`sign V = sign D(C)`: the analogue of the closure page's input (I), valid
even when `rho(w)/Delta` is only rational. This is the integer of known
2-adic depth to which L328 width control would be applied.

**Alternatives.** The grouping above is one choice. Others on the table: a
two-stage transfer (`C' C^s` against `C` first, then `C''` against the
result); a different grouping of the blocks; a conductor-sign case split
extending the one-defect cover table's four rows to the eight sign patterns
of `D(C), D(C'), D(C'')`; or a direct residue argument. Any of these may
replace the route while keeping the target and its limits.

## Gaps

**The missing input.** A separation-uniform statement about
`W(C, C' C^s C'')`, in one of three shapes: nonvanishing with a computed
2-adic depth (the analogue of Lemma 5, which would make `j` a nonzero
integer of known depth and restore Lemma 6's size window); a size bound
against `Delta` (a Theorem A analogue where all three conductors are
positive); or a residue constraint compatible with the exact depth `k'`. It
must be strong enough that L328 width control, applied to `V` as on the
closure page, closes every `m >= 92` uniformly in `s`, `t` and all six
circuit parameters. Nothing here proves any of the three.

**Nonvanishing.** `W(C, v) = D(C) D(v) (rho(v)/D(v) - r_C/D(C))` vanishes
exactly when the affine maps of `v` and of `C` share their fixed point. For
the one-defect block `v = C'`, Lemma 5 settles this by the exact 2-adic
valuation of `W`; for the composite block no valuation formula is recorded,
and without one Lemma 6's size window is unavailable.

**Subclasses short of the whole family.** Three proper subfamilies are
natural first targets; a proof on any of them is a partial result whose
exact relationship to the full target must be stated with it. All three
conductors positive (`D(C), D(C'), D(C'') > 0`): the Theorem A analogue.
Equal defects (`C' = C''` with `s != t`, `s + t >= 2`): the members Lemma 0
does not reach. Adjacent defects (`s = 0`): here `v = C' C''` and
`W(C, C' C'')` is free of the separation, as the one-defect Wronskian is
free of `m`.

**Outcomes and their standing.** Each of the following would be a result
at author-recorded tier 0: the whole-family exclusion, every step proved on
this page; a uniform large-`m` tail (every `m >= M` for an explicit `M`,
uniformly in all circuit parameters) with the residual `92 <= m < M` named
as open; a substantive infinite subclass proved uniformly with unbounded
parameters, with its relationship to the full target stated; an explicit
member with `rho(w)/Delta` a positive integer, checked exactly, which would
be a candidate nontrivial cycle and a potential counterexample to L526
needing validation before anything is asserted; or a proved obstruction to
a specified candidate mechanism, with explicit hypotheses and class, naming
the missing input. Restating the missing input, or a larger census, is not
progress.

## Fences

- `delta = A - K log2 3` is not the regime coordinate. L328 is width
  control applied after an integer of known 2-adic depth exists (`V`
  above), never an assumed estimate on the conductor ratio; treating `k'`
  as free under `Delta | W` omits the exact-depth condition, as the closure
  page records.
- Rotation transport (Lemma 2) is per cyclic word. It transports nothing
  between circuit triples or between cells.
- `W`-divisibility is necessary, not sufficient, for an actual hit; the full
  conductor condition `D(C) | r_C + 3^{tk} W(C, v)/Delta` is retained
  wherever integrality is asserted.
- Parameter-bounded scans under a proved tail cap are legitimate controls;
  no finite scan proves the unbounded target.
- Hercher's Theorem 23 covers actual hits only, and only for `m <= 91`; a
  nonprimitive word's minimal cycle has at most `m` local minima, not
  exactly `m`. A proved tail threshold `M > 92` therefore leaves
  `92 <= m < M`, with unbounded circuit parameters, open: bounded scans do
  not close it and Hercher does not reach it. The one-defect closure
  reaches `m >= 92` exactly, so no such residual arose there.

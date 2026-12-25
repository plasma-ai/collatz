---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words
title: "Two-defect circuit words: candidate uniform exclusion"
desc: |
  Complete author-recorded candidate exclusion of the two-defect circuit
  family, uniform in both runs and all six parameters. Signed depth bounds
  and an exact width certificate close m >= 92; the qualified published
  small-cycle theorem covers the rest. Tier 0; independent review owed.
tags: []
sources: []
status: open
created: 2026-09-21T18:14:34Z
updated: 2026-12-24T11:57:56Z
---

# Two-defect circuit words: candidate uniform exclusion

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/bounded_defect_sketch|bounded_defect_sketch]]: Author-recorded cyclic Wronskian bounds for both conductor signs,
excluding divisibility through three defects and integral quotients
through four. The separate actual-entrance argument gives a finite
bound for every fixed defect count and exclusion through seventeen,
with its published-source qualifications.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/cofactor_chain_boundary|cofactor_chain_boundary]]: The exact circuit-entrance cofactor equations form the classical
cyclic chain matrix. Its Smith form has only one nontrivial
invariant factor, the full conductor. Linear elimination alone
supplies no independent congruence to remove the defect-count loss.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/_index|defect_count_dependence/]]: A closed attempt to make the integral r-defect cycle bound subexponential
in r. The target implies a subexponential m-cycle ceiling. Non-integral
tower words meet every integrality input of the bound's proof, and the
two-point separation through r = 8, with K near alpha^(2r). A short-defect
bound and a two-point inequality survive.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/_index|evidence/]]: Exact circuit-word transfers, depth and sign tests, the complete
finite width certificate, cyclic Wronskian identities, and actual
integer-entrance interfaces for the fixed-defect height bound.
Finite orbit segments, mixed-exponent constants and relaxation
witnesses support the exposed proofs without replacing them.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integral_cycle_bound]]: Independently reviewed bound K < 11(64/25)^r(10+14 log2 K) for an actual
positive cycle with r exceptional circuits, uniform in every run and
circuit parameter. It gives a finite parameter reduction for each r
and, using Hercher's qualified published all-m floor, exclusion through
seventeen defects. The unrestricted defect count remains open.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/uniform_closure|uniform_closure]]: Author-recorded candidate exclusion of every positive integral two-defect
circuit quotient. Two signed depth bounds force K below 8192 for m at
least 92; an exact finite width certificate closes that range, and the
qualified published small-cycle theorem covers the rest.

***

**Status: complete candidate proof, author-recorded (tier 0); no claim ID
is allocated and independent review is owed.**
This route extends
[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717, the one-defect
circuit-word exclusion this route builds on]] (proved, tier 0) to circuit
words with two circuits distinct from the repeated one. The target is a
consequence of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the open
no-nontrivial-cycles target L526]]; it closes neither L526 nor the corner
cell, and a positive integer quotient in the family would be a nontrivial
cycle refuting L526. The candidate extends the circuit family beyond
L717 to two defects with unbounded separation. The reduction lemma, transfer
identities and depth deductions are author-recorded. The finite account
tests their implementation, and the candidate comparisons below expose
proposed deductions with their exact hypotheses. A theorem the route
produces lives on this page at tier 0 until a maintainer allocates a
claim ID.

**What the route establishes at author standing.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/uniform_closure|complete
uniform-closure argument]] excludes `Delta | W(C,C' C^s C'')` for every
`m>=92`, in all conductor-sign patterns and with all parameters unbounded.
It retains both signs and exact depths, bounds `K<8192`, and uses an
exact width certificate on that finite range to obtain a contradiction.
For `3<=m<=91`, the hit-to-cycle bridge and Hercher's Theorem 23, at the
qualified source standing below, exclude an integral `rho(w)/Delta`.
Thus the whole two-defect target has a complete candidate proof; the
remaining obligation is whole-conclusion independent scrutiny. No proof
of L526 is asserted. The separate
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/bounded_defect_sketch|cyclic
depth argument]] excludes the stronger Wronskian-divisibility condition
through three defects. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|actual-entrance
bound]] gives `K<11(64/25)^r(10+14 log2 K)` for every fixed defect count
and excludes integral quotients through seventeen defects using Hercher's
published all-m odd-length floor. Its [independent review and passing grade](evidence/verify/integral_cycle_bound/_index.md)
retain the source and computation qualifications; unrestricted defect
counts remain open.

The normalized all-positive comparison below is a stronger size inequality
on its own stratum at `m>=4`. Its failure at `m=3`, the joint-window
witnesses with large `m` and the unsplit-relaxation obstruction remain
useful limits on those particular arguments. They are compatible with
the signed-depth proof of the whole family.

**Name.** "Two-defect" names a different object elsewhere in the corpus.
[[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576's two-defect
words]] (tier 0), the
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
parameters, with `K` unbounded. Standing: complete candidate proof on the
uniform-closure page, author-recorded at tier 0, pending independent review.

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
about. The uniform-closure argument includes the Lemma 0 members directly;
it does not require L717 as a premise.

## Held links and provisional premises

Every premise is consumed at its live ledger standing (`wiki/lemmas.md`);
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
  broken;
  [[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183 records the
  in-tree repair and qualifies this source]] (proved, tier 0). L183 is a
  source qualification, not a premise here; Theorem 23 is consumed as
  published at the stated source standing. Each circuit supplies one
  local minimum and a nonprimitive word's minimal cycle has at most `m`
  of them, so an actual hit on a member with `m <= 91` lies in that
  theorem's range. The uniform-closure page supplies the candidate
  `m >= 92` argument independently of this source.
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
  the composite block in the Sketch. The candidate valuation below takes
  pair Lemma 5 as a stated input and separately derives its proposed
  composite nonvanishing and size window
  `0 < Delta <= |W|/2^{v_2(W)}`. This is a new candidate deduction, not an
  automatic transfer of the one-defect size window or sign cover.
- L587 is at tier 0 and is unused here. L618 is context only. Its
  transfer determinant is the same identity family as Lemma 3.

**Scope of the author re-check.** On 2026-10-19, Lemmas 1-4, the composite
transfer and full (J), the two-reading identity, the block identity and
both depths, the width-lemma derivation and the hit-to-cycle bridge with
Hercher's local-minimum convention were re-derived. The source passages are
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/wronskian_transfer|the
transfer lemmas]],
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/_index|the
block identity]] and
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|the
width derivation and hit-to-cycle bridge]]. The literal-word
implementation was checked against these formulas, and a separate exact
composition of circuit carries reproduced the finite account. No flaw
was found in this scope. This is internal author work and confers no
independent verification tier. Rhin's proof and L328's certification,
Hercher's proof and computations (including `X_0`, the Simons-de Weger
bounds and the Theorem 21 qualification recorded by L183), and L2's Lean
proof were not reverified. Their recorded standings and qualifications
remain the inputs listed above.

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
defect. Lemma 1 and `D(xy) = 2^{A(x)} D(y) + 3^{|y|} D(x)` give
`W(u, xy) = 3^{|y|} W(u, x) + 2^{A(x)} W(u, y)` for any words, and Lemma 4
gives `W(C, C^s) = 0`, so

    W(C, C' C^s C'') = 3^{sk+k''} W(C, C') + 2^{k'+h'+s(k+h)} W(C, C''):

the composite Wronskian is a combination of the two one-defect Wronskians,
which are free of `s` and `t`, with separation-dependent weights.

**The second reading (author-recorded).** Read from `C''`, the same cyclic
word is `w' = C'' C^t C' C^s` with block `v' = C'' C^t C'`. When `s >= 1`
its trailing run is nonempty and the transfer gives a second necessary
relation, `Delta | rho(w) => Delta | W(C, v')`. That relation is not
independent of the first. The same expansion gives
`W(C, v') = 3^{tk+k'} W(C, C'') + 2^{k''+h''+t(k+h)} W(C, C')`, and
eliminating `W(C, C')` between the two expansions leaves the two-reading
identity

    2^{k''+h''+t(k+h)} W(C, v) - 3^{k''+sk} W(C, v') = Delta W(C, C''),

the coefficient of `W(C, C'')` being `2^A - 3^K` because the exponents of
the two weights add up to `A` and to `K`. Since `gcd(6, Delta) = 1`,
`Delta | W(C, v)` iff `Delta | W(C, v')`, for every member. The second
reading adds no divisibility
information; it adds size and depth. Under `Delta | W(C, v)` the quotients
`j = W(C, v)/Delta` and `j' = W(C, v')/Delta` are integers with
`2^{k''+h''+t(k+h)} j - 3^{k''+sk} j' = W(C, C'')`, and a hit needs both
`|W(C, v)|` and `|W(C, v')|` at least `Delta` when both are nonzero. The
identity settles only this divisibility question. The uniform-closure
argument separately combines the two signed depths with the affine carry
sum to supply the separation-uniform bound.

**Exact depth.** At the rotation beginning with `C'`, the block identity
gives `v_2(rho(w) + Delta) = k'`. When `Delta | W(C, v)`, the integer

    V = D(C) (rho(w)/Delta + 1) = 2^{k+h} - 2^k + 3^{tk} j

has `v_2(V) = k'` because `D(C)` and `Delta` are odd, so `2^{k'} <= |V|`.
When `Delta > 0`, also `sign V = sign D(C)`, since `rho(w)/Delta > 0`.
These are the analogues of the closure page's input (I), valid even when
`rho(w)/Delta` is only rational. This is the integer of known
2-adic depth to which L328 width control would be applied. The second
reading supplies a second such integer: `V' = 2^{k+h} - 2^k + 3^{sk} j'`
has `v_2(V') = k''` by the block identity at `w'`. When `s = 0` the
identity `D(C) rho(w') = r_C Delta + W(C, w')` holds by the definition of
`W`, so `V'` and its depth are available then too. Under `Delta | W` both
give size conditions, `2^{k'} <= 2^{k+h} - 2^k + 3^{tk} |W(C, v)|/Delta`
and `2^{k''} <= 2^{k+h} - 2^k + 3^{sk} |W(C, v')|/Delta`.

**Alternatives.** The grouping above is one choice. Others on the table: a
two-stage transfer (`C' C^s` against `C` first, then `C''` against the
result); a different grouping of the blocks; a conductor-sign case split
extending the one-defect cover table's four rows to the eight sign patterns
of `D(C), D(C'), D(C'')`; or a direct residue argument. Any of these may
replace the route while keeping the target and its limits.

## Finite account

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/_index|The
exact harness checks the transfer interface on a finite box]], building
every member's exponent word letter by letter and reading its carry and
conductor off that word. Everything below is finite evidence at
author-recorded standing. None of it is a step of a uniform proof, and no
statement about unbounded parameters follows from it.

**Box and normalization.** `k, k', k''` in 1..5, `h, h', h''` in 1..3 and
`s, t` in 0..3, with the family restrictions: 44,100 raw tuples. The 8,820
with `t = 0` are read from `C''`, as `(C, C'', C', 0, s)`, which has
`t >= 1`; the literal rotation, the exact rotation identity of Lemma 2 and
the agreement of `Delta | rho` in both readings are checked for each. That
leaves 35,280 distinct normalized tuples, those with `s = 0` having two raw
descriptions. This is the minimal normalization the transfer needs, not a
choice of one representative per cyclic word. Lemma 0 covers 420 raw tuples
in form (a), 210 after normalization, and 630 in form (b); the 8,190
normalized tuples with `C' != C''` and `s = t` remain in scope. In the raw
reading of a `t = 0` tuple the block `C' C^s C''` is the whole word, and the
transfer reduces to the definition of `W`; statistics of `W` are therefore
taken in the normalized reading.

**Identities.** On every normalized tuple the transfer, the expansion, the
block identity with depth `k'`, the second-reading depth `k''` and the
two-reading identity hold exactly, and the second transfer holds on all
26,460 tuples with `s >= 1`. `W(C, v)` and `W(C, v')` never vanish, and
`v_2(W(C, v))` equals the one-defect valuation of `W(C, C')`, which is
`min(k, k')` when `k != k'` and `k + min(h, h')` when `k = k'`, on all
35,280 tuples, the 8,820 adjacent ones (`s = 0`) included. The box
observes this valuation; the candidate derivation below gives its proposed
uniform explanation. The scan does not certify that argument. The sign
and valuation counts are:

| Cell | `W > 0` | `W < 0` | `W = 0` |
| ---- | ------: | ------: | ------: |
| `Delta > 0` | 13,729 | 8,097 | 0 |
| `Delta < 0` | 3,977 | 9,477 | 0 |

Across both cell signs, the exact nonzero `v_2(W)` histogram is
`{1:12096, 2:9744, 3:7056, 4:4032, 5:1008, 6:1008, 7:336}`. Zeros have
their own category and are never passed to the valuation helper.

**Divisibility and (J).** None of the 21,826 normalized positive cells
(27,373 raw) has `Delta | W(C, v)`, so none has `Delta | rho(w)`. The
antecedent of the second relation therefore has no positive instance, and
its positive-cell coverage is vacuous, as is that of the sign assertion for
`V`. Among the 26,460 tuples with both runs nonempty, the second transfer
is checked on 16,279 positive and 10,181 negative cells. Its necessary
relation is tested under the antecedent `Delta | rho(w)`: zero positive
instances and two negative ones. The integer identities and depths of
`V` and `V'`, conditional on `Delta | W`, also have zero positive and two
negative instances. No positive conditional coverage is inferred from
these zeros. Two negative cells have `Delta | W`; both pass (J), and both are actual
hits: `(C, C', C'', s, t) = ((3,3), (4,1), (4,1), 1, 1)` with `x = -17` and
`((4,1), (3,3), (3,3), 1, 1)` with `x = -41`. Both are Lemma 0 (b) squares of
descriptions of the 17-cycle of `3n - 1`, read in `3n + 1` as negative
integers, and both pass the signed-integer orbit check. The first has
`Delta = -588665`, `W = 14127960`, `rho(w) = 10007305` and `j = -24`, the
same `j` as the one-defect `(K, A) = (7, 11)` twin `C = (3,3)`,
`C' = (4,1)`, `m = 2`, with `Delta = -139`, `W = 3336` and `rho = 2363`,
which is a one-defect word and not a member of this family. No member in
the box passes `Delta | W` and fails (J).

A separate literal member outside the box does exercise rejection:
`C = (5,2)`, `C' = (5,4)`, `C'' = (2,1)`, `s = 0`, `t = 1`. Here
`Delta = -7153`, `W = -915584 = 128 Delta`, `rho(w) = 1947793`,
`D(C) = -115`, `r_C = 211` and `r_C + 3^{tk} j = 31315`. The last
integer is divisible by 5 but has residue 35 modulo 115; full (J) rejects
it, agreeing with `Delta` not dividing `rho(w)`. The evidence entry point
accepts `--tuple 5 2 5 4 2 1 0 1` to reproduce it. This is one
negative-cell conditional instance outside the census, with no positive
conditional coverage. A synthetic predicate control separately tests
prime powers: at `C = (4,1)`, `t = 1` and synthetic `j = 3`, supplied
independently of a word, `r_C + 3^{tk} j = 65 + 243 = 308` is divisible
by 7, the radical of `D(C) = -49`, and not by 49 (residue 14). The literal
control's conductor 115 is squarefree, so it detects projection to 5;
the synthetic control detects replacement of 49 by its radical. Both
explain why (J) keeps the full conductor.

**Size.** By the conductor signs of `(C, C', C'')`, over the 35,280
normalized tuples:

| Signs | Tuples | `Delta > 0` | `Delta <= abs(W)` | `Delta <= min(abs(W), abs(W'))` |
| ----- | -----: | ----------: | ----------------: | ------------------------------: |
| + + + | 6,912 | 6,912 | 18 | 18 |
| + + - | 5,184 | 4,836 | 831 | 283 |
| + - + | 5,184 | 4,836 | 253 | 213 |
| + - - | 3,888 | 2,449 | 580 | 258 |
| - + + | 5,832 | 2,311 | 808 | 537 |
| - + - | 3,240 | 241 | 120 | 81 |
| - - + | 3,240 | 241 | 101 | 75 |
| - - - | 1,800 | 0 | 0 | 0 |

Here `W = W(C, v)`, `W' = W(C, v')`, and the last two columns count
positive cells. The mirror signs `(-,-,-)` force `Delta < 0`. With three
positive conductors the proposed bound `Delta > |W|` fails on 18 tuples,
every one with `s = 0` and `t = 1`, that is `m = 3`. Taking `W` in the raw
reading instead, it fails on 1,448 of the 8,640 raw all-positive tuples
(498, 478 and 472 at `m = 3, 4, 5`); 1,430 of these are `t = 0`
readings, whose whole-word blocks give degenerate size readings. A hit at a positive cell needs both
Wronskians at least `Delta`, since both are nonzero here: the joint window
keeps 1,465 positive cells, 872, 554, 28 and 11 at `m = 3, 4, 5, 6`, and
none at `m = 7, 8`. For equal
defects with `s != t` and `s + t >= 2`, the members Lemma 0 does not
reach, there are 1,680 normalized tuples. The condition `s != t` alone
would also admit the 210 Lemma 0 (a) tuples with `s = 0` and `t = 1`,
for 1,890 in all (630, 420, 420 and 420 at `s = 0, 1, 2, 3`). On the
1,680 the expansion factors as
`W = W(C, C') (3^{sk+k'} + 2^{k'+h'+s(k+h)})`, with an odd second factor;
the positive cells with `Delta <= |W|` number 4, 1, 40 and 35 at
`s = 0, 1, 2, 3`, all in the mixed patterns. Each of these four rows has
420 tuples, split evenly between the two nonzero Wronskian signs, and
the same nonzero valuation histogram
`{1:144, 2:116, 3:84, 4:48, 5:12, 6:12, 7:4}`. The factorization and
its odd factor are checked literally; no unbounded valuation inference
is drawn from the repeated histogram.

**Large m.** The joint window is not empty at `m >= 92`. The members

- `(C, C', C'', s, t) = ((1,5), (1643,221), (74,311), 103, 4)`, with
  `m = 109`, `K = 1824`, `A = 2891` and conductor signs `(+,-,+)`, and
- `((3,2), (130,770), (1312,51), 0, 92)`, with `m = 94`, `K = 1718`,
  `A = 2723` and signs `(+,+,-)`,

both have `0 < Delta <= min(|W|, |W'|)` and `Delta` not dividing
`W`. So the statement "`Delta > min(|W|, |W'|)` for every positive
cell with `m >= 92`" is false. This rejects that proposed joint size
exclusion, without deciding whether a sharper inequality could work.
Both members also satisfy `Delta 2^{v_2(W)} <= |W|` and
`Delta 2^{v_2(W')} <= |W'|`: their two Wronskian valuations are respectively
`(1,1)` and `(3,3)`. Thus those sharper windows alone do not exclude them.
For the first member, the displayed magnitude condition for `V`
(depth `k'`) fails and the one for `V'` (depth `k''`) holds; for the
second, the reverse. Each is therefore excluded by one of those two
tests, while the other test leaves it undecided. The same depth still
excludes each after replacing `Delta` by its width lower bound as below.
These are two exact
instances, not an unbounded family or an infinite-subclass exclusion.
The adversaries are
long defects at cells where `Delta` is small against `2^A`, as in the
one-defect closure, where the exact depth makes the width lemma effective.

**Controls for the width lower bound.** The next-test inequalities in the
Gaps section distinguish the actual conductor from its L328 lower bound.
Two fixed members satisfy all three inequalities after replacement by
`2^A/(1024 K^{14})`:

| `(k,h,k',h',k'',h'',s,t)` | `m` | `K` | `A` |
| ------------------------ | --: | --: | --: |
| `(1,1,2,1,66,2,45,45)` | 92 | 158 | 251 |
| `(1,1,1,3,106,2,70,70)` | 142 | 247 | 392 |

In each case `3^K < 2^A < 2 * 3^K`, while the actual conductor satisfies
`Delta > |W| > 0`. Neither is W-divisible or a cycle hit. Their defects
are distinct, so their equal run lengths do not put them in Lemma 0.
The default and quick harness runs check them separately from the census;
`--tuple 1 1 2 1 66 2 45 45` and `--tuple 1 1 1 3 106 2 70 70` print
their literal records and the three relaxed predicates. These instances
refute the claim that the weaker system is empty throughout `m >= 92`.
They do not refute emptiness of the system using the actual `Delta`, and do not show
that the surviving region is bounded or unbounded.

## The proposed all-positive size bound

**Proposal.** Transfer Theorem A to the composite block: if `D(C)`,
`D(C')` and `D(C'')` are all positive, then `Delta > |W(C, v)|` for every
member and every `m`.

**Witness against it.** `C = (1,3)`, `C' = (3,2)`, `C'' = (5,3)`, `s = 0`,
`t = 1`: conductors 13, 5 and 13, `m = 3`, `K = 9`, `A = 17`;
`rho(v) = 11369`, `D(v) = 1631`, `W = 146166`; `Delta = 111389`,
`rho(w) = 42299`; and `13 * 42299 = 111389 + 3 * 146166 = 549887`. So
`0 < Delta < |W|`, while `Delta` divides neither `W` nor `rho(w)`. From the
repository root,

    uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/main.py --tuple 1 3 3 2 5 3 0 1

prints and checks the full literal record.

**What it refutes.** Only the proposed all-`m` bound. It is not a cycle.
It does not touch the one-defect Theorem A, whose hypothesis has a single
defect. It is not a member with `m >= 92`, and it does not decide the
all-positive subclass there, which needs a statement uniform in unbounded
parameters.

**Post-mortem.** Theorem A's proof bounds `|W(C, C')|` and `Delta` by the
same quantity built from one defect. The expansion adds the second term
`2^{k'+h'+s(k+h)} W(C, C'')`, and at `s = 0`, `t = 1` the cell
`Delta = 3^K (Q Q' Q'' - 1)`, with `Q = 2^{k+h}/3^k` and likewise `Q'`,
`Q''`, has a single repeated circuit, too short to dominate it; in the
witness `Q' = 32/27` and `Q'' = 256/243` are close to 1. Positivity of the three conductors did not
control `W`. The transfer survived: it holds exactly on every member
checked, the witness included. Over the box every all-positive failure has
`(s, t) = (0, 1)`. The candidate comparison below modifies this angle to
a normalized nonempty trailing run and `m >= 4`. Its boundary leaves the
`m = 3` witness intact. Hercher's theorem concerns actual small-`m` hits,
at the stated source standing, not this inequality.
The unmodified bound should not be retried.

## Candidate comparisons

The following derivations are author-recorded candidates at tier-0
standing. They are retained with their hypotheses and exposed deductions.
Their inputs are the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/wronskian_transfer|pair
lemmas and elementary triangle bounds]],
also author-recorded. The finite account tests instances and implementation
interfaces; it does not supply independent scrutiny or prove uniformity.
Composed with the transfer, the valuation and the normalized
positive-conductor comparison exclude the all-positive stratum at
`m >= 4`, as the end of this section states. That exclusion is a
complete argument and remains an unreviewed candidate; L328 is not
assumed in that composition.

Write `a=k+h`, `a'=k'+h'`, `a''=k''+h''`, and

    P=W(C,C'),  Q_w=W(C,C''),
    W_1=W(C,C' C^s C''),  W_2=W(C,C'' C^t C').

Both defects differ from C; all six circuit parameters are positive,
and s,t >= 0 with s+t >= 1. Normalize to t >= 1 whenever invoking
the size comparison. Swapping the two defects and the two run lengths
when t=0 accomplishes this by a cyclic rotation; it need not select a
unique representative of a cyclic word.

**Candidate valuation.** Concatenation gives the same two-term law for
rho and D, and hence

    W(C,uv)=3^{|v|}W(C,u)+2^{A(u)}W(C,v).

Since W(C,C^s)=0, including the empty word at s=0, it follows that

    W_1=3^{sk+k''}P+2^{a'+sa}Q_w.

The pair Lemma 5 gives a finite valuation

    nu=v_2(P)=min(k,k')                    if k != k',
              k+min(h,h')                 if k = k'.

In either case nu <= a'. The other pair Wronskian is nonzero and even.
Thus the two summands have valuations nu and
`a'+sa+v_2(Q_w) >= a'+sa+1 > nu`. Their valuations cannot cancel.
The candidate consequence is

    W_1 != 0,  v_2(W_1)=nu.

The same reasoning after exchange gives W_2 != 0 and
`nu_2=v_2(W_2)=v_2(W(C,C''))`. Because Delta is odd, Delta dividing
W_1 would make j_1=W_1/Delta a nonzero integer of valuation nu.
At Delta>0 this supplies the necessary candidate window

    2^nu Delta <= |W_1|.

There is an analogous window for W_2. Neither window alone controls
the mixed-sign separation problem: the m=109 and m=94 members in the
finite account satisfy both of them.

**The two readings have different depths.** The opposite expansion is

    W_2=3^{tk+k'}Q_w+2^{a''+ta}P.

Eliminating P gives

    2^{a''+ta}W_1-3^{k''+sk}W_2=Delta Q_w.

The coefficient of Q_w is Delta because its two terms are 2^A and 3^K.
Both displayed coefficients are units modulo Delta. Therefore Delta
divides W_1 exactly when it divides W_2; these are not two independent
divisibility restrictions. This identity includes s=0. At s=0 the
opposite transfer is the defining identity for W(C,w'), with
`w'=C'' C^t C'`; there is no division by Sigma_0.

Under the common divisibility antecedent, put j_i=W_i/Delta. The
two integer depth quantities are

    V_1=2^a-2^k+3^{tk}j_1,    v_2(V_1)=k',
    V_2=2^a-2^k+3^{sk}j_2,    v_2(V_2)=k''.

These depths follow from the positive-block identity at the corresponding
rotation and the oddness of D(C) and Delta. No ordinary integrality of
rho/Delta is assumed for this step. Ordinary integrality still requires
the full conductor test

    Delta | rho(w) iff D(C) | r_C+3^{tk}j_1,

under Delta | W_1. Keep the whole modulus, including all its prime
powers; the literal modulus-115 and synthetic modulus-49 controls in
the finite account test distinct losses of that information.

**Candidate positive-conductor comparison.** Suppose all three circuit
conductors are positive, t>=1 and s+t>=2, so m>=4. Set

    Q=2^a/3^k,  Q'=2^{a'}/3^{k'},  Q''=2^{a''}/3^{k''},
    x=Q-1,  x'=Q'-1,  x''=Q''-1,
    B=x+x'+Q^s Q'(x+x''),
    T=Q^{s+t}Q'Q''-1,  tau=3^{-(t-1)k}.

All three x's are positive and tau<=1. The elementary bounds

    |P| < 3^{k+k'}(x+x'),
    |Q_w| < 3^{k+k''}(x+x'')

follow from `0<r_C<3^k` and the analogous inequalities for the
two defects, by the triangle inequality. They are the pair estimates
inside the one-defect Theorem A argument, not an application of that
theorem to a composite defect. The expansion for W_1 now gives

    |W_1|/3^K < tau B,    Delta/3^K=T.

To compare B and T, use

    T-B=c_0+c_1 x'+c_2 Q'x'',
    c_0=Q^{s+t}-1-x-Q^s x,
    c_1=Q^{s+t}-1-Q^s x,
    c_2=Q^{s+t}-Q^s.

For n=s+t-1, the hypotheses give n>=1 and n>=s. Thus

    c_0=(Q-1)(Q^n-Q^s)+(Q^n-Q) >= 0,
    c_1=Q^s(Q^t-Q)+(Q^s-1) >= 0,
    c_2=Q^s(Q^t-1) > 0.

The candidate conclusion is `|W_1|<Delta` on this normalized m>=4
domain. The formulas isolate the boundary: at s=0,t=1, c_0=-x<0,
so this deduction supplies no all-m comparison. The retained m=3
member has Delta=111389 and |W_1|=146166, with no integral hit.
The published small-m theorem applies to actual hits through the
qualified bridge, not to the proposed Wronskian inequality.

**The all-positive stratum at m>=4.** Every all-positive member with
m>=4 has a normalized reading with t>=1 and s+t>=2, and Delta | rho(w)
has one truth value on its cyclic word (Lemma 2). At that reading the
candidate valuation gives W_1 != 0 and the comparison gives
|W_1| < Delta, so Delta does not divide W_1, and by the transfer Delta
does not divide rho(w). These three steps exclude the stratum
completely, with no step missing. The exclusion is a candidate in
standing, author-recorded at tier 0, and nothing is promoted. At m=3
the comparison fails, and the stratum is excluded there only through
Hercher's Theorem 23, which reaches an integral hit through the
hit-to-cycle bridge above. Neither comparison is used for the mixed-sign members; the
uniform-closure page supplies their separate signed-depth argument.

## Gaps

**Verification obligation.** The uniform-closure page exposes every step
of a candidate separation-uniform exclusion, including nonvanishing,
both depth identities, the two signs of the repeated conductor, the
analytic reduction on `K`, the exact finite width certificate and the
small-cycle bridge. No mathematical residual within this target is
left unnamed; independent review of that whole conclusion remains owed.
An author check or the finite census does not discharge that obligation.

**Extension boundary.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/bounded_defect_sketch|bounded-defect
sketch]] controls exceptional slope products by a cyclic normalization
for both signs of the repeated conductor. The actual-entrance bound
linked above removes the conductor factor from the depth inequality and
bounds every fixed defect count, with an exclusion through seventeen.
The exponential dependence on the defect count remains the next hard
link: the finite reduction for each count does not control a count that
grows with the orbit. The separate two-defect Wronskian proof
does not use the extension and awaits independent review. The
review and passing grade linked above cover the entrance bound,
the finite reduction and the corollary using Hercher's table
with the recorded qualifications. The alternative proof of
the seventeen-defect corollary remains unreviewed.

## Limits of weaker size estimates

The large-`m` members of the Finite account refute the proposed strict
joint size bound: in two mixed-sign patterns a positive cell with
`m >= 92` has `Delta` below both Wronskians. The exact depths `k'` and
`k''` provide additional constraints, as depth `k'` does in the one-defect
closure.

**Nonvanishing.** `W(C, v) = D(C) D(v) (rho(v)/D(v) - r_C/D(C))` vanishes
exactly when the affine maps of `v` and of `C` share their fixed point. For
the one-defect block `v = C'`, Lemma 5 settles this by the exact 2-adic
valuation of `W`. The candidate composite deduction proposes nonzero
integers `j_1,j_2` of known depth under W-divisibility, and hence the
sharper necessary size windows below. The finite observation agrees with
that deduction but does not prove it. The uniform-closure page supplies
the exposed nonvanishing argument and the separate uniform control.

**Proper subclasses.** Three proper subfamilies illustrate different
features of the target. All three
conductors positive (`D(C), D(C'), D(C'') > 0`): the candidate valuation,
the normalized comparison and the transfer exclude it at `m >= 4`, a
complete argument whose standing is a tier-0 candidate, while the
all-`m` bound fails at the retained `m = 3` witness; at `m = 3` the
exclusion rests on Hercher's Theorem 23 through the hit-to-cycle bridge.
The full uniform-closure argument also covers mixed signs. Equal defects
(`C' = C''` with `s != t`, `s + t >= 2`): the members Lemma 0 does not
reach. Adjacent defects (`s = 0`): here `v = C' C''` and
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

**Magnitude-only system.** The simultaneous size consequences of
both depths keep the actual conductor distinct from its lower bound. Put
`B_0 = 2^{k+h} - 2^k`, `W = W(C,v)` and `W' = W(C,v')`. At a positive
cell with `Delta | W` and both Wronskians nonzero, the following integer
inequalities are necessary:

    Delta <= min(|W|, |W'|),
    2^{k'} Delta <= B_0 Delta + 3^{tk} |W|,
    2^{k''} Delta <= B_0 Delta + 3^{sk} |W'|.

Conditional on the candidate valuation, its first line can be sharpened
to the two inequalities

    2^nu Delta <= |W|,    2^{nu_2} Delta <= |W'|.

The `m = 109` and `m = 94` controls satisfy both sharper windows but fail
different depth inequalities. Thus the two readings supply useful
different bounds despite their equivalent divisibility conditions.
This system uses `Delta = 2^A - 3^K` exactly. A uniform argument may use
that expression. Any surviving W-divisibility hit still requires full (J).
The width lemma separately gives `2^A < 1024 K^{14} Delta`
at every positive cell; appending it adds no restriction on actual
members. An argument retaining only this lower bound on `Delta` uses a
weaker system. With `P = 2^A` and `R = 1024 K^{14}`, its integer form is

    P <= R min(|W|, |W'|),
    2^{k'} P <= B_0 P + R 3^{tk} |W|,
    2^{k''} P <= B_0 P + R 3^{sk} |W'|.

The window follows from `Delta > P/R`. The depth relaxation follows from

    2^{k'} <= B_0 + 3^{tk}|W|/Delta < B_0 + R 3^{tk}|W|/P,

and likewise for the other reading. Multiplication by positive `P`
justifies the displayed weak inequalities; no substitution into an
inequality with an unknown coefficient sign is used.

**Obstruction to the unsplit relaxation.** This weaker system has
survivors with unbounded `h''`, even at fixed `m = 92` and `K = 158`.
The following exposed estimate is author-recorded and concerns only that
weaker system. Set

    C=(1,1), C'=(2,1), C''=(66,H), s=t=45, H>=41,
    a''=66+H, X=2^{a''}, c=2*3^{66}-2^{66}.

Then `A = a'' + 183`, `P = 2^{183} X`, `B_0 = 2` and the pair
Wronskians are `6` and `c-X`. Their composite expansions give

    W = 6*3^{111} + 2^{93}(c-X),
    W' = 3^{47}(c-X) + 6*2^{90}X.

The exact constant comparisons `0 < c < 2^{106}`,
`6*3^{111} < 2^{198}`, `3^{47} < 2^{91}` and `X >= 2^{107}` imply

    2^{91} X < |W| < 2^{93} X,    W < 0,
    2^{92} X < W' < 2^{93} X.

Indeed `c-X < -X/2`, and the positive term `6*3^{111}` is smaller
than `2^{91} X`; for the second line compare
`6*2^{90}-3^{47}` with `2^{92}`. The other exact comparisons
`R = 1024*158^{14} > 2^{112}` and `3^{45} > 2^{71}` give

    R min(|W|,|W'|) > 2^{203} X > P,
    R 3^{45}|W|/P > 2^{91},
    R 3^{45}|W'|/P > 2^{92}.

Thus both weak depth bounds hold, since their left sides after division
by `P` are `4` and `2^{66}`. Yet `3^{158} < 2^{251}` and `P >= 2^{290}`
give `Delta > P/2 > |W| > 0`. Every member fails the actual window and
is neither W-divisible nor an actual hit. This unbounded survivor family
prevents bounds on all parameters from the unsplit relaxation; it is
not a survivor family for the actual system or a subclass kill. The
fixed control `(1,1,2,1,66,3,45,45)` likewise survives the unsplit
relaxation but fails the window obtained from `Delta > P/2`.

**Exact-power split for the magnitude-only system.** In the far regime
`2^A >= 2*3^K`, equality is impossible for positive `K`, and
`Delta > P/2`. Use `R = 2` in the three weak inequalities there;
no L328 estimate is needed. In the near-resonant regime
`3^K < 2^A < 2*3^K`, the only possible integer `A` for a fixed `K` is
`ceil(K log2 3)`. Here

    A-K = h'+h''+(s+t)h < (log2 3-1)K+1.

Consequently a bound on `K` bounds all three `h` parameters, both runs
and all three `k` parameters. The `m = 109`, `94`, `92` and `142`
controls above all lie in this near-resonant regime; they still test the
necessity of keeping both depths and distinguish actual from relaxed
windows.

These two relaxed systems remain distinct from the proof's signed
integer system. Their uniform emptiness is not asserted. The
uniform-closure proof retains `sign V_i=sign D`, obtains a finite `K`
cap from both readings, then bounds the actual width for all positive
cells in that range. This avoids the unbounded `h''` survivors of the
unsplit relaxation without asserting an estimate that they refute.
The all-positive comparison and the whole-family proof each retain
their own exact scope and author standing.

## Fences

- The near/far split uses exact comparisons of `2^A` and `3^K`; no bound
  on `delta = A - K log2 3` is presumed. L328 supplies the stated width
  control, applied to an integer of known 2-adic depth (`V` above),
  never an assumed estimate on the conductor ratio; treating `k'`
  as free under `Delta | W` omits the exact-depth condition, as the closure
  page records.
- Rotation transport (Lemma 2) is per cyclic word. It transports nothing
  between circuit triples or between cells.
- `W`-divisibility is necessary, not sufficient, for an actual hit; the full
  conductor condition `D(C) | r_C + 3^{tk} W(C, v)/Delta` is retained
  wherever integrality is asserted.
- Parameter-bounded scans under a proved tail cap are legitimate controls;
  no finite scan proves the unbounded target.
- The transfer is taken at a reading with a nonempty trailing run. In a
  reading with `t = 0` the block is the whole word and the transfer reduces
  to the definition of `W(C, w)`, so size statistics of that `W` are not
  transfer data.
- The second necessary relation is equivalent to the first by the
  two-reading identity; it supplies size and depth, never a second
  divisibility condition.
- Hercher's Theorem 23 covers actual hits only, and only for `m <= 91`; a
  nonprimitive word's minimal cycle has at most `m` local minima, not
  exactly `m`. A proved tail threshold `M > 92` therefore leaves
  `92 <= m < M`, with unbounded circuit parameters, open: bounded scans do
  not close it and Hercher does not reach it. The one-defect closure
  reaches `m >= 92` exactly, so no such residual arose there.

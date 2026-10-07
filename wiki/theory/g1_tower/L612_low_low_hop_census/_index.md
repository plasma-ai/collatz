---
name: theory/g1_tower/L612_low_low_hop_census
desc: |
  L612 (the low-low hop census): ESS coefficient-uniform counts applied
  to L580's endpoint-only bridge identity give an explicit whole-orbit
  bound on every fixed-span low-bank pair, a prefix-free close-pair
  budget, uniform upper-Banach-density zero for every fixed bank, and
  an explicit return-gap exception distribution — stated as an explicit
  conditional on the L580(b) and repaired-L611 carriers. Counts but does
  not locate; no effective last exception or pd transfer. Map: T.
tags: []
sources: []
id: L612
statement: |
  THE LOW-LOW HOP CENSUS. Use L379's positive shortcut-`T` anchor
  coordinates and L580(b)'s `W`-hop endpoint-only bridge identity.
  Index the anchors in all-anchor order by `k = 0,1,...`, and write
  `m_k` for their mantissas. Let the orbit be divergent, let
  `M,K >= 1` be integers, and put

      q_M = ceil(M/2),
      B_W = exp((6(2W+1))^(3(2W+1)) * (2W+2)),
      C_M(K) = q_M^2 * sum_{W=1}^K B_W.

  The census is stated as an explicit conditional on its two cited
  carriers, read live at their rows (standing the ledger's to state),
  never a silent citation: L580(b)'s bridge identity, nondegeneracy, ratio recovery,
  and visit-once assembly (cited, never re-proved here), and L611's
  coefficient-uniform ESS count with its `B_W` specialization (as
  repaired on that row). Conditional on those carriers and nothing
  stronger:

  (a) FIXED-SPAN AND CUMULATIVE CENSUS. For each `W >= 1`, at most
  `q_M^2 B_W` forward-ordered anchor pairs `(k,k+W)` have both endpoint
  mantissas at most `M`. Hence at most `C_M(K)` forward-ordered pairs
  `(k,l)` with `1 <= l-k <= K` are low-low. In particular the number of
  adjacent low-low hops ever is at most

      q_M^2 B_1 = q_M^2 exp(4*18^9).

  (b) PREFIX-FREE WINDOW DISPLAYS. In every window of `N >= 1`
  consecutive anchors, independently of its starting index:

      # {low-low pairs (k,l) in the window: k < l, l-k <= K}
          <= C_M(K),

      # {anchors in the window with mantissa <= M}
          <= ceil(N/(K+1)) + C_M(K).

  Consequently fixed-bank anchors have uniform upper Banach density
  zero. Explicitly, for `0 < epsilon <= 1`, set

      K_epsilon = ceil(2/epsilon),
      N_epsilon =
        ceil(2(C_M(K_epsilon)+1)/epsilon).

  Every anchor window of length `N >= N_epsilon` has low-bank fraction
  strictly less than `epsilon`.

  (c) RETURN-GAP EXCEPTION DISTRIBUTION. If the ordinal indices of the
  low-bank anchors in the all-anchor stream are
  `ell_1 < ell_2 < ...`, then for every `K,R >= 1` for which
  `ell_{R+1}` is defined,

      # {1 <= j <= R : ell_{j+1} - ell_j <= K} <= C_M(K).

  Thus for `0 < delta <= 1`, at least a `1-delta` fraction of the first
  `R` return gaps exceed every `K` with `C_M(K) <= delta R`. Defining

      K_{M,delta}(R) =
        max({0} union {K >= 1 : C_M(K) <= delta R}),

  this quantile threshold tends to infinity with `R`. No effective index
  after which every gap is large is asserted. The limit assertion is
  conditional on infinitely many low-bank anchors; it is vacuous when
  only finitely many occur.

  The count consumes divergence only through L29(i)'s visit-once input.
  It uses no H1 hypothesis and gives no height, onset, last-occurrence,
  moving-bank, or pd-substream bound. [map: T]
status: proved
tier: 0
depends_on: [L29, L379, L580, L611]
created: 2026-07-30T07:20:00Z
updated: 2026-10-07T19:48:05Z
---

# theory/g1_tower/L612_low_low_hop_census

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L612_low_low_hop_census/_proof|_proof]]: The five-step fixed-group ESS normalization of L580's endpoint-only
bridge identity, the whole-orbit census, the exact window-density
corollaries, and the obstruction to an effective last-exception index.

[[theory/g1_tower/L612_low_low_hop_census/evidence/_index|evidence/]]: Exact falsifier sweep for the low-low census: exponent-matrix rank,
bridge and normalized identities, nondegeneracy including W=2,
ratio recovery, ESS constants, window combinatorics, and mutation
controls.

***

**Dependency roles.** The setting uses
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s positive
shortcut-`T` anchor coordinates.

## Significance

This is the coefficient-uniform quantitative strengthening of
[[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580(b)]].
L580 gives qualitative finiteness for each fixed \((M,K)\); this row
counts all exceptional pairs without locating any of them.  It composes
with [[theory/g1_tower/L610_two_run_hop_ceiling/_index|L610]] on the adjacent
face: L610 bounds the size of every adjacent low-low source, while this
row bounds how many endpoint-pair/word exceptions exist.  Neither
statement implies the other.

Two ingredients are new here and it is worth separating them.  The
block-packing step is elementary and is what converts "finitely many
close pairs" into a window law: applied to L580(b)'s ineffective count it
already yields uniform upper Banach density zero for each fixed bank,
with no ESS input.  What L611 buys is the **explicit modulus**: the
ineffective constant is replaced by \(C_M(K)\), so the density statement
acquires a computable \((K_\epsilon, N_\epsilon)\).  The modulus is
explicit but astronomical, and its scale is \(B_{K_\epsilon}\), not
\(B_1\): the display's own \(K_\epsilon=\lceil2/\epsilon\rceil\) is at
least \(2\) on all of \(0<\epsilon\le1\), so every \(N_\epsilon\)
contains \(B_2=\exp(6\cdot30^{15})\).  At the largest allowed
\(\epsilon=1\),
\(N_1=\lceil2(q_M^2(B_1+B_2)+1)\rceil>2\exp(6\cdot30^{15})\), with
\(6\cdot30^{15}=86093442000000000000000\) against
\(\log B_1=4\cdot18^9=793437161472\) — the density display first bites
at that \(B_2\) anchor scale; and \(C_M(1)=q_M^2B_1\) exactly, carrying
its \(q_M^2\) \(M\)-dependence.  "Explicit" here
means computable, not usable; no consumer should read a finite window
size out of it.  This remains a demand-side census.  There is no
transfer to the pd-anchor substream and no recurrence forcing.

## Import and dependency disclosures

[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] supplies the ESS theorem and constants only.  L580 supplies exactly
its bridge identity, nondegeneracy proof, ratio recovery, and visit-once
assembly.  Both edges are explicit conditionals of the statement, never
silent citations: L580(b) is an out-of-batch carrier — the census
conditions on its cited bridge mathematics as filed on that row, its
standing the ledger's to state — and L611 is consumed as repaired on
its row, read live.  The Evertse primary-pass lead's explicitly defective old
phrase — “no bound on the solutions is available, only on their number”
— conflated two absent outputs.  The two repairs are: Evertse 1984 gives
neither a numerical cardinality bound nor a coordinate-height/location
bound; it gives qualitative, ineffective finiteness only.  L580's current
proof states this repaired scope.  This row consumes no count clause from
L580; its cardinality bound comes solely from L611, and it still supplies
no height or location.

L591 is not a dependency.  Its frozen-source card was used only as a
formatting model, with its refuted-as-stated audit adjudication and the
survival of its source-pin discipline disclosed on L611.

## Obstruction-class clearance

The census is a global whole-orbit statement.  The injection from
occurrences to ESS tuples uses the infinite-tail divergence hypothesis
through [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i)'s pairwise distinctness, so the row is not a finite-window
positional law and is not fenced by
[[theory/g1_tower/L600_post_tape_universality/_index|L600]].

The conclusion is deliberately only a count.  ESS provides no coordinate
height and hence no last-occurrence or onset bound.  The
HEIGHT-CUTOFF, MOVING-BANK, and PD-TRANSFER obligations remain open.  In
particular the explicit exception budget cannot be reordered into a
pointwise return-distance onset: its last exception may occur arbitrarily
late.

## Sign-site

The \(+1\) enters THEOREM U as the positive Mersenne carry
\(2^g-1\).  Splitting that carry into \((+2^g,-1)\) creates the signed
\(2W+2\)-term identity.  Its strict \(2\)-adic valuation ladder proves
nondegeneracy, and the normalized-away \(-1\) term becomes ESS's
right-hand side \(1\).  A carry-free count is not this argument.

## Novelty embargo

No novelty is claimed.  The uniform-count theorem and its S-unit
lineage are published, and the fleet-wide Steiner/Simons–de Weger
prior-art sweep remains owed.  The statement here records only the
corpus-side composition and its proved scope.

## How to verify

From the repository root:

```sh
python3 wiki/theory/g1_tower/L612_low_low_hop_census/evidence/main.py \
  --root "$PWD"
```

The finite evidence tests every algebraic seam it can falsify.  It does
not prove ESS or exhaust a divergent orbit.

## Current standing

Proved as repaired, tier 0 — the statement above is the repaired
statement; the refuted verdict attaches to the pre-repair statement only.
The batch dependency-ordered verification pass of record (frozen on
2026-07-30) adjudicated the pinned card refuted-as-stated, graded and
accepted in the commissioning chain, not by the author, on a false
consequence note and two dependency edges, quoted: "At the largest
allowed ε=1, the card's own formula gives K_ε=2, not 1", so
"N_1 = ⌈2(q_M²(B_1+B_2)+1)⌉ > 2 exp(6·30^15)" and the density modulus
"cannot first bite near exp(4·18^9), whose logarithmic exponent is only
793437161472. Moreover C_M(1)=q_M²B_1, so the unqualified approximation
by B_1 suppresses arbitrary M-dependence"; and the L580(b) and L611
citations fail the report contract's dependency rule (an out-of-batch
tier-0 load-bearing citation, and a batch-internal citation whose row
did not pass as pinned). The repair executes exactly that shape: the
B_1-derived onset sentence is replaced by the B_{K_ε} modulus the pass
computes (above), and both dependency edges are restated as explicit
conditionals of the statement. The pass's surviving list, quoted: "The
fixed-span count, cumulative census, uniform
upper-Banach-density-zero theorem with its actual B_{K_ε} modulus,
return-gap quantile, and no-onset cut survived the stated mathematical
attacks conditional on repaired, passing L580(b) and L611 carriers."
The pass's keeper harness is adopted under `evidence/verify/`
(structurally disjoint: closed-endpoint anchor jumps, valuation
left-inverse rank certificates, subset-by-cardinality window
enumeration; four named failing inputs). The row stays proved, tier 0,
as repaired. The batch post-repair pass over L591 and L610–L613 ran
(L611's card records it, with this row in its list, and its verdict on
L611), but no record of its verdict on this row is retained on this card
or under `evidence/`, so it confers nothing here and a post-repair
re-verification of this row remains open.
Statement-fidelity pass run: every quantifier, hypothesis, and constant
in the repaired statement traced to its proof or evidence line; no
orphan claims.

## Roadmap

- [x] Fixed-group normalization, rank, nondegeneracy equivalence, word
  injection, whole-orbit count, window laws, and negative onset cut
  assembled with runnable evidence.
- [x] Statement repair per the batch verification verdict (by the owner):
  the density-onset note restated at the B_{K_ε} modulus; the L580(b) and
  L611 edges restated as explicit conditionals; the pass's keeper
  harness adopted under evidence/verify/.
- [ ] The batch post-repair re-verification of the repaired row
  (hardest seams first: complement-side nondegeneracy, fixed-group
  rank, and visit-once injection).
- [ ] HEIGHT-CUTOFF / MOVING-BANK / PD-TRANSFER; none is supplied here.

**Next:**

1. A post-repair re-verification of this row with a retained record
   (L611 passed its own post-repair review and is tier 1; the batch's
   other repaired rows are L610, L613, and L591's repaired clauses).
2. Compose the count currency with L610 and the standing bank-length
   pricing without smuggling in a location or pd-transfer claim.

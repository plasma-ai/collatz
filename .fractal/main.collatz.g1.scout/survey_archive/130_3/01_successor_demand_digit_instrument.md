# Survey 01 — successor_demand_digit_instrument

Angle: the saturation demand (`ρ_i ≥ g_i + c·d_{i+1}` for fixed `c > 0` at
infinitely many `i` on a designed schedule; `r_i = [3^{−d_i}(1−2^{g_i})] mod
2^{g_i+d_{i+1}}`, `ρ_i = ⌊log₂r_i⌋`), swept against the published
digit/correlation shelf per field (a)–(e), plus the invention corner (f):
gap principles / determinant eliminations across blocks. The (*) reduction
(door record `math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index.md`,
saturation-demand obstruction record): failure of `r ≥ 2^{g+j}` (`j = ⌈cd'⌉`)
at block `(d, g, d')` is exactly

    (*)  m·2^{g+d'} − ρ·3^d = 2^g − 1,  odd 1 ≤ ρ < 2^{g+j},  m ≥ 1,

equivalently a zero-run of length ≈ `(1−c)d'` in the 2-adic digits of
`3^{−d}(1−2^g)` starting at height ≈ `g + cd'`. Fences honored throughout:
no linear-forms instruments proposed for the demand (escape-(ii) wall);
Lang-quality named only as counterpoint; every proposed instrument answers
the sign-site question. All tiers read live from `math/lemmas.md`:
L604 tier 0, L605 tier 0, L577 tier 1, L328 tier 1, L568 tier 0, L527 open.

**Executive summary.** Fields (a)–(e) confirm the door's pricing: no
published digit/correlation result reaches a per-`d` (or even per-window
density) statement in our regime — the exponent range is logarithmic in the
modulus, and every published engine needs either an archimedean top anchor
(Stewart-class), polynomial sequence density (Gelfond/Mauduit–Rivat-class),
subgroup size `q^δ` (Bourgain-class), or delivers only
dimension-of-exceptional-parameters (Furstenberg/Shmerkin/Wu-class). The
design freedom does NOT rescue any of them: what design converts the demand
into is a statement about PAIRS of blocks at multiplicative spacing `≈ R−1`,
and none of the published fields prices pairs. The invention corner (f)
does: an explicit two-step elimination (same-`d` two-gap determinant, then
cross-`d` 3-power elimination) yields a candidate FORBIDDEN-ANNULUS LEMMA —
two consecutive blocks of the designed `(6/5, 3/10)` schedule cannot both
fail the saturation threshold — which, if it survives verification, supplies
the saturation demand outright with effective constants and elementary
means, and composes with the toll-corrected deficit criterion into the first
word-family kill strictly outside the parametric wedge. Machine legs (exact
integers, this run, code inlined in the appendix) are green on all three
checkable faces. This is the report's strongest lead by a wide margin.

---

## Findings, per field

### (a) Stewart-class digit bounds for powers (Senge–Straus, Stewart 1980, Bugeaud-class)

**Nearest prints.**
- C. L. Stewart, "On the representation of an integer in two different
  bases", J. reine angew. Math. 319 (1980) 63–72. REVIEW-LEVEL (statement
  taken from search-surfaced secondary descriptions and the paper's
  well-documented citation record; the de Gruyter page was located but the
  text not opened): for multiplicatively independent bases, effective
  version of Senge–Straus; in particular for every sufficiently large `n`
  the base-`b` representation of `a^n` has more than `log n / (2 log log n)`
  nonzero digits; refinement cited in the literature for `2^m` in base 3:
  digit sum `> log m/(log log m + c) − 3` for `m ≥ 25`. Engine: linear forms
  in archimedean AND p-adic logarithms.
- Yu. Bugeaud, M. Cipu, M. Mignotte and successors (products/integers with
  few nonzero digits; Bugeaud–Kaneko, digital representation of smooth
  numbers, arXiv:1704.00432). REVIEW-LEVEL: same engine, same shape — few
  TOTAL nonzero digits or few digit BLOCKS, effective, with log-factor
  losses.

**Exact quantitative gap against the demand.** Three independent
disqualifiers, each fatal alone:

1. **Count vs run.** Stewart-class bounds the NUMBER of nonzero digits (or
   digit blocks) of the archimedean integer `3^n` from below by
   `~ log n / log log n`. Our event is a zero-RUN of length `Θ(d)` inside a
   window of width `Θ(d)`; a number can have such a run while carrying
   `Θ(d)` nonzero digits elsewhere. A Stewart-type count excludes only runs
   that cover all but `O(log n / log log n)` of the digit positions —
   i.e. it excludes zero-runs of length `L` only when `L ≥ αn − o(n)`,
   against our needed `L ≈ (1−c)·d'` inside a `(β+R)d`-bit window with
   unbounded complement. Rewriting a hypothetical run of `3^n` as a two-term
   form: `3^n = 2^{h+L}u + v`, `v < 2^h` gives
   `0 < Λ = (h+L)ln2 + ln u − n·ln3 < 2^{h−αn}`, coefficient height
   `h(u) ≈ (αn−h−L)` bits, `B ≈ n`: Baker–Matveev exclusion needs
   `αn − h < C·(αn−h−L)·log n`, i.e. only runs with
   `L > (αn−h)(1 − 1/(C log n))` are excludable — the same
   budget/required → ∞ failure the door's escape-(ii) record certifies for
   (*) at the maximally charitable `C = 1`. So even in the friendliest
   (positive-power, top-anchored) mirror, Stewart's engine excludes only
   runs longer than `(1 − 1/(C log d))·(remaining window)` — versus our
   `(1−c)` FIXED fraction. The shortfall is a factor `≈ C log d / (1−c)`
   in run length, `→ ∞`.

2. **Top-anchor transfer failure (the bottom-window question, answered).**
   Our object is `3^{−d} mod 2^k` — the BOTTOM `k` digits of the modular
   inverse. The only positive-power representative is
   `3^{−d} ≡ 3^{ord−d} (mod 2^k)` with `ord = 2^{k−2}`: the exponent is
   EXPONENTIAL in the digit height `k`. Transferring any Stewart-class
   statement to this representative sets `n = 2^{k−2} − d`, so `log B ≈ k ≈
   (β+R)d` — the Baker budget `C·h·log B` inflates by a factor `Θ(d)`
   beyond even the failing case (1). No published bottom-window analogue
   exists: p-adic Stewart-type results (nonzero digit counts in base `b` of
   `a^n`) still read digits of the ARCHIMEDEAN integer `a^n`, whose
   expansion terminates; `3^{−d} ∈ Z_2` has no top, and the engine's
   endgame (the highest nonzero digit exists and dominates) cannot be
   stated. Verdict: does not transfer, not even weakly.

3. **Coefficient blowup already priced.** In (*) both `m` and `ρ` are
   `Θ(d)`-bit (bulk `ρ ≥ 2^{(β+c R)d−O(1)}`; `m ≈ 2^{(α−R+cR)d}`), so (*)
   is not a "few digit blocks in two bases" event at all — the number of
   digit blocks of `m` and `ρ` is unbounded, and the Senge–Straus/Stewart
   setup (finitely many blocks, each contributing one term to a short
   linear form) cannot even be posed. This matches the door's certified
   escape-(ii) wall; nothing new to buy here.

**Design-freedom verdict.** Design does not help: Stewart-class statements
are per-integer and effective, so schedulability is not the issue — strength
is. The excludable run length is off by an unbounded factor at EVERY block,
so no choice of `(d_i, g_i)` within sub-critical shape brings the demand
into Stewart range. DEAD for the demand; correctly named by the door as
"never L328-shaped" (and note L328, tier 1, is an integer-coefficient
`(1, ln2, ln3)` measure — (*) never supplies an integer coefficient; read
live, consistent).

### (b) Furstenberg ×2/×3 rigidity: Shmerkin, Wu, and the Lagarias mirror

**Nearest prints.**
- P. Shmerkin, "On Furstenberg's intersection conjecture, self-similar
  measures, and the `L^q` norms of convolutions", Ann. of Math. 189 (2019).
  PRIMARY-READ (arXiv:1609.07802, pp. 2–5 read this run): Theorem 1.2
  verbatim scope: for `p, q` multiplicatively independent, `A, B` closed
  `T_p`-, `T_q`-invariant subsets of the circle, ANY invertible affine `g`:
  `dim_B(A ∩ g(B)) ≤ max(dim_H A + dim_H B − 1, 0)`. (Wu, Ann. of Math. 189
  (2019), proves the Hausdorff-dimension version independently;
  REVIEW-LEVEL.) The intro (primary-read) states the ×2,×3 measure-rigidity
  conjecture remains open and contains NO per-exponent digit corollary; the
  documented corollaries are dimension statements for invariant sets and
  parameter families (Bernoulli convolutions), with an explicitly
  NON-EFFECTIVE `δ` in the embedding-type corollaries quoted from [17].
- J. C. Lagarias, "Ternary expansions of powers of 2", J. London Math. Soc.
  79 (2009) 562–588. PRIMARY-READ (arXiv:math/0512006v4, pp. 1–6 read this
  run). This is the exact mirror of our field (e) object and the sharpest
  calibration available. Read statements:
  - Narkiewicz 1980 (quoted there): `N_1(X) = #{n ≤ X : (2^n)_3 omits
    digit 2} ≤ 1.62·X^{α₀}`, `α₀ = log₃2 ≈ 0.63092`. Erdős's conjecture
    (finiteness) OPEN; no exceptions `9 ≤ n < 4374` (Gupta).
  - Thm 1.1: for each real `λ > 0`, `#{n ≤ X : ⌊λ2^n⌋ omits digit 2} ≤
    25·X^{0.9725}` for `X ≥ n₀(λ)`.
  - Thm 1.4: for each nonzero 3-adic `λ`: `#{n ≤ X : (λ2^n)_3 omits digit 2}
    ≤ 2·X^{α₀}` — the p-adic count bound, same entropy exponent.
  - Thm 1.2 (THE WARNING): there is an infinite exponent set
    `S = {n_k}` with `2^{(n_{k−1}+2k−7)/14} ≤ n_k ≤ 2^{27(n_{k−1}+2k+6)}`
    (tower-sparse; `#(S ∩ [1,X]) ≥ log_*(X) − 4`) such that UNCOUNTABLY many
    `λ` have ALL `⌊λ2^n⌋`, `n ∈ S`, omitting digit 2. So along sufficiently
    thin exponent sequences the digit-avoidance CAN be made to hold at every
    member, by an uncountable set of seeds.
  - Thm 1.3 / 1.5: exceptional-`λ` sets have Hausdorff dimension exactly
    `log₃2` (truncated real case) resp. `α₀` (3-adic, `k = 1` approximant),
    with bounds `[⅙log₃2, ½]` for deeper approximants (Thm 1.5(2),(3), via
    Thm 1.6: `dim_H(Σ ∩ (1/M)Σ) ≤ ½` for `M` not a power of 3).

**What slicing yields for zero-runs of `3^{±d}` in base 2 — exactly.** A
zero-run of length `L` at height `h` in `3^{−d} mod 2^{h+L}` is membership
of the orbit point in a cylinder of measure `2^{−L}`; the set of 2-adics
with infinitely many `Θ(height)`-length runs is a `×2`-invariant set of
Hausdorff dimension `< 1`. What Shmerkin/Wu bound is the dimension of
INTERSECTIONS of such sets with `×3`-invariant sets — from which the
literature (documented in the Lagarias paper's framework, primary-read)
extracts statements of two kinds only: (i) counts `#{n ≤ X : orbit point in
a FIXED positive-dimension invariant set} = O(X^{dim})` — polynomial counts,
NOT density-zero-with-rate, and useless per-window: an `X^{0.63}` global
count is compatible with the bad set containing the entire geometric
schedule `{d_i}` (which has only `log X` points below `X`); (ii)
dimension bounds on the exceptional PARAMETER (`λ`) set — statements about
how many seeds are bad, never about whether the specific seed `λ = 1` (our
case: the specific sequence `3^{−d}`) is good; Lagarias states explicitly
(primary-read, after Thm 1.3) that deciding membership of a particular
number in this small exceptional set is likely hard. Effectivity: the
slicing corollaries quoted in Shmerkin's intro carry a non-effective `δ`
(stated as non-effective in the text, primary-read); no per-`d` or
per-window effective content exists in this field.

**Does ineffectivity block schedulability? (thought through, as charged.)**
No — and this is worth recording precisely, because it sharpens what to ask
this field for. A statement of the form "the set `BAD ⊂ N` of depths `d`
whose block fails has natural density 0" — even ineffective — WOULD suffice
for the demand: if `GOOD = N \ BAD` has density 1, then `GOOD` meets every
window `[x, (1+ε)x]` for `x` large (else the complement has upper density
`≥ ε/(1+ε) > 0`), so a designer choosing `d_{i+1} ∈ [Rd_i, (R+ε)d_i] ∩ GOOD`
succeeds at every large `i`, and `d_{i+1}/d_i → R` still holds with the
window shrinking `ε → 0` slowly. Infinitely-many-`i` is all the criterion
needs, so ineffectivity costs only the unquantified onset — tolerable
(flagged) on the census route. THE ACTUAL BLOCKER is different: the failing
event at depth `d` depends on `d` twice (through `3^{−d}` AND through the
window geometry `g = βd`, `d' = Rd`), so "BAD" is not membership of a fixed
orbit in a fixed invariant set — it is a diagonal across a `d`-indexed
family of shrinking cylinders (measure `2^{−Θ(d)}`), and NO published
slicing/rigidity statement speaks about diagonal families (their invariant
set is fixed while our target shrinks). First-moment heuristics
(`Σ_d 2^{−(1−c)Rd} < ∞`) say BAD is finite; nothing published localizes it.
Verdict: the field's known outputs (polynomial counts for fixed targets,
exceptional-set dimensions, tower-sparse counterexample constructions) all
miss the demand's shape; the ONE formulation that would serve — density-0
of BAD for the diagonal family, even ineffective — is not in print and is
not what the slicing machinery naturally emits. The Lagarias Thm 1.2
construction is the standing caution: thin sequences can be uniformly bad
for uncountably many seeds — so any proof of the demand must consume the
GEOMETRIC density of the designed depths (gaps `s_i ≈ (R−1)d_i`, far denser
than the tower gaps of Thm 1.2). The invention corner below consumes
exactly that.

### (c) Digit-correlation methods (Gelfond problems; Mauduit–Rivat; Drmota–Mauduit–Rivat)

**Nearest prints.** Mauduit–Rivat, "Sur un problème de Gelfond: la somme
des chiffres des nombres premiers" (Ann. of Math. 171 (2010)); Mauduit–
Rivat, digit sums of squares (Acta Math. 203 (2009)); Drmota–Mauduit–Rivat,
"The sum-of-digits function of polynomial sequences" (J. London Math. Soc.
2011; PDF located at TU Wien, dmr6.pdf). REVIEW-LEVEL (statements from the
located survey/talk sources this run): squares and primes are SOLVED;
polynomial sequences of degree ≥ 3 (in a fixed small base — in particular
`n³` base 2) remain OPEN; the DMR result for general polynomials needs the
base `q` sufficiently large relative to the degree.

**Exact regime wall.** The Fourier-plus-carry machinery prices as follows:
a sequence `E ⊂ [1, N]` whose members' digits are analyzed in windows up to
height `log₂N` needs bilinear (type I/II) structure with enough density for
carry-propagation averaging; the solved cases have `|E| ≈ N/log N` (primes)
and `|E| ≈ N^{1/2}` (squares); already `|E| ≈ N^{1/3}` (cubes) defeats the
method — this is the documented open frontier of the field. Our "sequence"
is `{3^{−d} mod 2^m : d ≤ D}` with `D = Θ(m)`: inside its ambient space
`(Z/2^m)^*` of size `2^{m−1}` it has `Θ(log(size))` elements —
`|E| ≈ log N` in the field's normalization. The shortfall against the open
frontier (never mind the solved one) is `N^{1/3} / log N → ∞`: not a gap, a
different universe. Moreover the field's conclusions (digit-sum
equidistribution mod small integers, Sarnak/Möbius correlations) are
STATISTICAL over the sequence, while the demand needs a per-element (or
per-pair) exclusion.

**Shortest bridge that would.** A hypothetical "digit correlations along
multiplicatively-defined logarithmic-density sequences" — concretely: any
nontrivial bound on `#{d ≤ D : 3^{−d} mod 2^{m} ∈ I}` for an interval
`I` of length `2^{m(1−η)}`, with `D = Θ(m)`, beating the trivial `D` — would
already be a breakthrough strictly stronger than the cubes case of
Gelfond's problem (which has polynomial density to spend). Nobody is close.
Design freedom changes nothing: shrinking or shifting windows does not
change `|E|/N`. DEAD for the demand; name it as the conditional far shore
only.

### (d) Exponential sums over the subgroup generated by 3 in `(Z/2^m)^*`

**Nearest prints.** Bourgain–Glibichuk–Konyagin, "Estimates for the number
of sums and products and for exponential sums in fields of prime order"
(J. London Math. Soc. 2006); Bourgain–Chang and Bourgain's "Exponential sum
estimates over subgroups of `Z_q^*`, `q` arbitrary" (J. Anal. Math. 2005–
2008 circle); Korobov's classical bounds on exponential sums with
exponential functions (full-period, and incomplete via completion);
Shparlinski's open-problems survey (located this run) and
"On exponential sums over multiplicative subgroups of medium size"
(arXiv:1311.5726); "Equidistribution of exponential sums indexed by a
subgroup of fixed cardinality" (arXiv:2112.05441). All REVIEW-LEVEL this
run (statements from abstracts/secondary text).

**The regime wall, precisely.** The subgroup `H = ⟨3⟩ ≤ (Z/2^m)^*` is HUGE:
`ord(3, 2^m) = 2^{m−2}` for `m ≥ 3`, index 2 (the corpus's coset-union
framing: closure of `⟨3⟩` in `Z_2^*` is `{u ≡ 1, 3 mod 8}`). Full-period
sums over `H` are strongly bounded (Korobov-class) and give exact
equidistribution statements over the subgroup — this is why the FULL-PERIOD
census of our failure event is elementary (see (e)/(f)). The demand,
though, lives on the initial SEGMENT `{3^{−d} : d ≤ D}`, `D = Θ(m)`. The
published incomplete-sum technology needs, in every variant: segment length
`≥ q^δ` for some fixed `δ > 0` (Bourgain-class, `ε(δ)` cancellation;
prime-power and general `q` covered by Bourgain–Chang / Bourgain's general-
modulus paper), or `≥ p^{c/log log p}`-type lengths in the very best
prime-field refinements of the BGK circle — all still `exp(Θ(m/log log))`
against our `Θ(m)`. A logarithmic-length segment carries `≤ m` points and
its exponential sum admits NO nontrivial unconditional bound in any
published modulus family — the trivial bound is essentially sharp
information-theoretically until length passes `polylog(q)` at least, and no
print reaches below `q^{δ}` in our family. (The arXiv:2112.05441 line
averages over families of subgroups of fixed small cardinality — an
on-average statement over the family, not per-instance, so it cannot speak
about the one orbit `⟨3⟩`.) Segment equidistribution at length `Θ(m)` for
`3^d mod 2^m` is, note, exactly the strength of the open
"leading digits / short segments of `2^n mod n`-type" problems Shparlinski
catalogs as open. Design freedom: none — the segment length IS the depth
budget of the schedule; sub-criticality caps `D/m ≤ 1/(β+R) < 1` and no
design raises `D` past `Θ(m)`. DEAD for the demand as an equidistribution
route. What survives from this field is only the structural fact the
invention corner uses: within a full period everything is exact, so all
hardness is localization — and pairs localize for free.

### (e) 2-adic prints specific to `3^{±d}`, and Collatz-adjacent uses

**Nearest prints.**
- D. J. Bernstein, J. C. Lagarias, "The 3x+1 conjugacy map", Canad. J.
  Math. 48 (1996). PRIMARY-READ at the formula level (retypeset PDF at
  cr.yp.to located; formula confirmed by the search snippet of the paper
  text): the conjugacy `Φ` with `Φ∘S∘Φ^{−1} = T` on `Z_2` satisfies
  `Φ(2^{d₀} + 2^{d₁} + ···) = −3^{−1}2^{d₀} − 3^{−2}2^{d₁} − ···`
  (`0 ≤ d₀ < d₁ < ···`). The 2-adic digit strings of `−3^{−k}` are LITERALLY
  the alphabet in which the inverse parity-vector map is written. So the
  demand's object (windows of `3^{−d}` digits) is not exotic to the Collatz
  literature — it is the conjugacy's native coordinate — but no print
  extracts digit-window lower bounds from it: the conjugacy is exact
  bookkeeping (the corpus's cylinder identity in another dress), and the
  PRE-KILL box on the door (cylinder-coordinate test) explains why no one
  ever got blood from it alone.
- Lagarias, "Ternary expansions of powers of 2" (primary-read, above) is
  the mirror's state of the art: count bounds `X^{α₀}` per seed, dimension
  of exceptional seeds, tower-sparse full-avoidance constructions,
  intersections-of-Cantor-translates bounds (`≤ ½`, with one exact value
  `log₃((1+√5)/2)` for `C(1,7)`). Nothing per-exponent.
- Tao, "Almost all orbits of the Collatz map attain almost bounded values"
  (Forum Math. Pi, 2022). MEMORY-RECALL (not re-opened this run; would be
  verified by reading its Syracuse-random-variable section): the
  quantitative engine is Fourier decay ("fine-scale mixing") of Syracuse
  random variables on `Z/3^nZ` — a 3-adic equidistribution-on-average
  statement about the offset sums `Σ 3^{a}2^{−(...)}`-type constants, dual
  to our object, achieved by AVERAGING over orbits/seeds. It is the
  strongest Collatz-adjacent p-adic-distribution print in existence and
  still delivers only almost-all-seeds conclusions — consistent with the
  corpus's almost-all/all wall; nothing per-word.
- Sinai / Kontorovich–Sinai statistical `(3x+1)` theory. MEMORY-RECALL:
  Structure-theorem statistics are uniform-measure-over-seeds statements;
  no per-orbit digit content. (Would be verified from Kontorovich–Sinai
  "Structure theorem" and Sinai's 2003 papers.)

**Unconditional statements about initial segments of `{3^{−d}}` in `Z_2`.**
The complete list, as far as this sweep found: (i) the orbit closure — the
index-2 clopen subgroup `{u ≡ 1,3 (mod 8)}` — and exact full-period
equidistribution at every modulus (elementary; the sequence
`3^{−d} mod 2^κ` visits each element of its coset of `⟨3⟩ mod 2^κ` exactly
once per period `2^{κ−2}`); (ii) FULL-PERIOD censuses of digit events, exact
and elementary — e.g. (computed and machine-checked this run)
`#{d mod 2^{κ−2} : (−3^{−d} mod 2^κ) < 2^A} = #{x < 2^A : x ≡ 5,7 (mod 8)}
= 2^{A−2}` exactly (probe: `κ = 22`, `A = 9` gives exactly 128); (iii)
nothing else — no discrepancy bound for segments shorter than the full
period is in print for this family (consistent with (d)). The mirror of
Narkiewicz's `X^{α₀}` count DOES transfer to fixed 2-adic targets (the same
entropy/period argument), but our target family shrinks with `d`
(measure `2^{−Θ(d)}`), where the period argument only says: expected
failures in `[1, D]` are `D·2^{A−κ} ≪ 1` — a heuristic, not a theorem,
because localization below the period is exactly the open part.

**Design-freedom verdict for (e).** Same as (b): the field supplies exact
global structure (period, census) and nothing local; design cannot buy
localization from equidistribution that does not exist. What design CAN
buy — the finding of this survey — is a change of the demanded statement's
type: from per-`d` localization (open, hard, priced by the door as
digit-correlation-or-Lang) to PAIR rigidity at chosen spacings, which is
elementary. That is field (f).

---

## (f) Invention corner: gap principles / determinant eliminations across blocks

Assigned scope: two failure events (*) at nearby blocks; eliminate the
3-power (resultant/determinant style, the classical two-close-solutions
trick); price the result without linear forms; state the lemma or the
obstruction. Executed in full below; angle 2's `d_i`-keyed sign-site not
touched (the congruences here are keyed to `d_{i+1}`-sized moduli exactly as
L604's law hands them over; nothing below introduces a modulus growing with
`d_i` in place of `d_{i+1}`).

### f.1 Same-`d`, two-gap elimination (the determinant in the toll constants)

Fix a block with depth `d`, successor `d'`, gap window `{g, g+1}`
(the L605-style adjacent selector, tier 0 pattern), threshold `j`. Suppose
the saturation demand fails at BOTH gaps:

    E_g   :  m₁·2^{g+d'}   = ρ₁·3^d + (2^g − 1),    odd ρ₁ < 2^{g+j}
    E_g+1 :  m₂·2^{g+1+d'} = ρ₂·3^d + (2^{g+1} − 1), odd ρ₂ < 2^{g+1+j}

(the `ρ`'s are L604's least toll residues, tier 0, read live). Eliminate
`3^d`: `ρ₂·E_g − ρ₁·E_{g+1}` gives

    ρ₂m₁·2^{g+d'} − ρ₁m₂·2^{g+1+d'} = ρ₂(2^g − 1) − ρ₁(2^{g+1} − 1) =: Δ'

so `2^{g+d'} | Δ'` while `|Δ'| < 2^{2g+j+1}`. Hence if `j ≤ d' − g − 1`
then `Δ' = 0` is FORCED. Since `gcd(2^g−1, 2^{g+1}−1) = 1`, `Δ' = 0` forces

    ρ₁ = (2^g − 1)·a,   ρ₂ = (2^{g+1} − 1)·a,   same odd a,
    1 ≤ a < 2^{j+1}    (using (2^{g+j}−1)/(2^g−1) < 2^{j+1} for g ≥ 1),

and back-substitution into `E_{g+1}` gives `m₂·2^{g+1+d'} =
(2^{g+1}−1)(a·3^d + 1)`, whence, the first factor being odd, the PURE FORM

    (PF)  a·3^d ≡ −1 (mod 2^{g+1+d'}),   odd 1 ≤ a < 2^{j+1}.

Consistency anchor: at `j = 0` this forces `a = 1`, i.e.
`2^{g+1+d'} | 3^d + 1`, impossible for `d' ≥ 2` since `v₂(3^d + 1) ≤ 2` —
which recovers (and slightly strengthens the modulus of) L604's
adjacent-gap lemma, the demand's `c = 0` case, by a different route. The
same-`d` elimination is therefore the exact `j > 0` generalization of the
tier-0 mod-8 kill; the door's adjacency-variant size law could not extend
it sub-critically because it tried to keep a single-block CONCLUSION — the
pure form instead trades the impossible single-block conclusion for a
transportable congruence.

**Machine leg (this run, exact integers).** Scanning `d ≤ 35`, `g ≤ 10`,
`d' ≤ 43` at the relaxed threshold `j = d'−g−3` (chosen large so that real
double failures exist at toy scale): 28 double-failure instances found,
28/28 satisfy the full forced chain — `(2^g−1) | ρ₁`, `ρ₂ = a(2^{g+1}−1)`,
`a` odd `< 2^{j+1}`, and `2^{g+1+d'} | a·3^d + 1`. Zero exceptions.
(Code in the appendix; run from `/tmp`, nothing written in-repo.)

### f.2 Cross-`d` elimination (the two-close-blocks gap principle)

Now take two depths `d < e = d + s` BOTH carrying pure forms
(each from its own double failure), with moduli `2^{κ_d}`, `2^{κ_e}`,
`κ = g + 1 + d'` per block, `κ_e > κ_d`:

    a·3^d ≡ −1 (mod 2^{κ_d}),   b·3^e ≡ −1 (mod 2^{κ_e}).

Reduce the second mod `2^{κ_d}` and divide (3 is a unit):
`a ≡ 3^s·b (mod 2^{κ_d})`. Both sides are POSITIVE INTEGERS, and if both
are `< 2^{κ_d}` (no wrap) the congruence is an EQUALITY `a = 3^s·b`, which
forces `3^s ≤ a < 2^{j_d+1}`, i.e.

    s ≤ (j_d + 1)/log₂3.

If instead the no-wrap bound fails one needs
`s·log₂3 + log₂b ≥ κ_d − O(1)`. Together (heights: `j = ⌈cd'⌉`,
`g ≈ βd`, `d' ≈ Rd`, `κ_d ≈ (β+R)d`):

> **FORBIDDEN-ANNULUS PRINCIPLE (candidate).** Two doubly-failing depths
> `d < e` satisfy either `e − d ≤ (cR/α)·d + O(1)` (and then their pure
> residues are exactly 3-power related, `a_d = 3^{e−d}a_e`) or
> `e − d ≥ ((β + R − cR)/(α + cR))·d − O(1)`. Gaps in the open annulus
> between are IMPOSSIBLE. (`α = log₂3`.)

The two branch constants at the `w_R` shape `(R, β) = (6/5, 3/10)` with
`c = 3/20` (`cR = 0.18`): inner radius `≈ 0.114d`, outer `≈ 0.75d` (exact
inner-branch kill computed below uses only the no-wrap + equality path, and
needs just `(R−1)α > cR`). The DESIGNED consecutive spacing
`s_i = ⌈Rd_i⌉ − d_i ≈ (R−1)d_i = 0.2·d_i` sits INSIDE the annulus.

**Machine leg (this run, exact integers).** At fixed `κ = 22`, `A = 9`:
the full period `2^{20}` of `d ↦ (−3^{−d} mod 2^κ)` contains exactly
`128 = 2^{A−2}` pure-form depths (the census identity of field (e),
confirmed exactly); among them, all 61 close pairs in the no-wrap range
satisfy the exact 3-power relation `a_d = 3^{e−d}a_e` — zero violations.
The rigidity branch is real and exhaustive at machine scale.

### f.3 The candidate lemma, composed onto the schedule

> **CANDIDATE LEMMA (pair-rigidity saturation; tier 0 lead, NOT a claim of
> record).** Let `α = log₂3`, fix `(R, β) = (6/5, 3/10)` and `c = 3/20`,
> and define the designed word by `d_{i+1} = ⌈R·d_i⌉`, `G_i = ⌈β·d_i⌉`,
> `d₀ ≥ 24`, with `g_i ∈ {G_i, G_i+1}` chosen saturation-first (take a gap
> with `r ≥ 2^{g+⌈c·d_{i+1}⌉}` if one exists, else `g_i = G_i`). Call block
> `i` SATURATED if the taken gap has `r_i ≥ 2^{g_i+⌈c·d_{i+1}⌉}`. Then:
> **no two consecutive blocks are unsaturated** once `d_i` exceeds an
> explicit threshold (`d_i ≥ 24` suffices on the bookkeeping below). Hence
> `ρ_i ≥ g_i + c·d_{i+1}` holds at at least every other block — the
> saturation demand with `c = 3/20 > 0` at infinitely many `i`, on a
> designed sub-critical schedule, with all constants effective.

Proof skeleton (all steps above): unsaturated block `i` ⟹ both gaps fail ⟹
(f.1) pure form `a_i·3^{d_i} ≡ −1 (mod 2^{G_i+1+d_{i+1}})`,
`a_i < 2^{⌈cd_{i+1}⌉+1}`; two consecutive unsaturated blocks ⟹ (f.2) with
`s_i = ⌈Rd_i⌉ − d_i`: no-wrap holds since
`s_iα + cRd_{i+1} + O(1) ≈ 0.53·d_i < 1.5·d_i ≈ κ_i` (`d_i ≥ 4`), so
`a_i = 3^{s_i}a_{i+1}` exactly, so `3^{s_i} ≤ a_i`, i.e.
`(R−1)α·d_i ≤ cR·d_i + c + 2` — false for `d_i ≥ 16` at these constants
(`0.317·d_i` vs `0.18·d_i + 2.15`). ∎ (candidate)

Numerical margins at the shape: `(R−1)α = 0.317 > cR = 0.18` (inner-branch
kill), `β + cR = 0.48 < R = 1.2` (Δ'-forcing), `(R−1)α + cR² = 0.53 <
β + R = 1.5` (no-wrap) — all three strict with room.

**Composition (why this constant `c` and shape).** The toll-corrected
deficit criterion (route page
`math/spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/_index.md`,
candidate proof) fires when `δ̂_i ≥ 0` i.o. and `ρ_i − δ_i → ∞` along those
`i`. At `(6/5, 3/10)`: `δ̂_i/d_i → (α−1−β)/(R−1) − 1 ≈ 0.4248 ≥ 0` (all
large `i`), and on saturated blocks `ρ_i − δ_i ≥ (β + cR − 0.4248)d_i −
O(1) = (0.48 − 0.4248)d_i − O(1) → ∞` — the door's own per-word ledger
("`w_R` needs `j/d = 0.125`") is met by `cR = 0.18` with margin. The carry
bound `δ_i ≤ δ̂_i + O(1)` follows the L605 display-(6) contraction
(`2^{(1+β)d}/3^d < ½` needs only `β < α − 1`, true at `0.3 < 0.585`). The
two bookkeeping gaps of the route page's parametric wedge (effective `d₀`;
early-block DIV*) are inherited verbatim and are checkable for this one
fixed rational shape exactly as L605 checked `(4/3, 1/4)`.

**Sign-site (mandatory answer).** The `+1` of `3x+1` enters this instrument
three times, and the mechanism SPENDS at it twice. (1) The raw material:
the toll constants `2^g − 1 = K₀(0^g)` are the map's odd carry (L604's
sign-site, tier 0); delete the `+1` and the events become
`m·2^{g+d'} = ρ·3^d` — impossible outright (parity), so the instrument's
input class is empty and the elimination has nothing to eliminate. (2) The
determinant: `Δ' = ρ₂(2^g−1) − ρ₁(2^{g+1}−1)` is a bilinear form IN the
toll constants; its forced vanishing and the coprimality
`gcd(2^g−1, 2^{g+1}−1) = 1` — a fact about the `+1`-carries at adjacent
gaps — is what pins the shared factor `a`. (3) The residue: the pure form's
right side `−1` is the descendant of `2^g − 1` after the odd part is
factored out; at `a = 3^u` it is what makes `v₂(3^{d+u} + 1) ≤ 2` bite (the
mod-8 anchor of the `c = 0` case). Twin/covariance note: at `3x − 1` the
carries become `1 − 2^g`-signed and the same elimination runs — but the
conclusion here is a designed-WORD kill (divergence-side, no cycle-kill, no
all-orbits-home), which per `wiki/approach_vetting.md` is not
twin-refutable; it must instead answer the ghost, and it does not claim to:
the lead kills words, not orbits (fence 6 respected below).

**What the lemma does NOT do (fences).** It proves nothing about realized
orbits (fence 6: like L605, the conclusion is that designed words have no
realizer; the clearance-rate gap on realized divergent orbits is untouched).
It does not reach `w*` (the standing enemy pays `g_i = 1`, i.e. `β → 0`,
where the criterion's own algebra fails and the fixed-look-ahead ceiling
wall stands — consistent, not competing). It is not a per-block exclusion —
the door's escape-(ii) wall (single (*) events are digit-correlation or
Lang-quality territory) STANDS; the lemma excludes PAIRS at designed
spacings, which is a 2-adic two-point digit-correlation input for `3^{−d}` —
i.e., it lands exactly inside the class the door named as the proven path,
and shows that class has an elementary member when the schedule is ours.
Quantifier honesty: the annulus has an inner branch — 3-power TOWERS of
failures at spacings `≤ (cR/α)d` are NOT excluded (a cluster of unsaturated
depths riding `a, 3a, 9a, …` of span up to `≈ 0.11d` is consistent with
everything above); the lemma wins because the designed spacing `0.2d`
exceeds the tower span, NOT because failures are rare. Any verifier should
attack exactly here: (i) the `O(1)`s in the three strict inequalities;
(ii) whether both-gap failure is really forced to share one `a` when
`j` is at its ceiling; (iii) whether the criterion's consumption needs
saturation at the TAKEN gap (it does; the selector takes the saturated gap
by construction).

**Relation to published gap principles (novelty scan, outward half).**
The elimination is the classical two-close-solutions determinant trick —
the pattern of gap principles for Pillai/S-unit equations (two solutions of
`|2^x − 3^y| ≤ B` force exponential separation; Stroeker–Tijdeman-class,
Bennett "On some exponential equations of S. S. Pillai" — MEMORY-RECALL,
named as pattern only), of Beukers' hypergeometric-method solution counts
for generalized Ramanujan–Nagell equations (MEMORY-RECALL), and of the
convergent-isolation lemma in continued fractions. This survey found no
print applying it to windows of `3^{−d} mod 2^k` or to any Collatz
boundary-word object; the two-gap SAME-`d` elimination (f.1), which
manufactures the pure form by cancelling the toll constants, appears to be
new in substance (it is what the corpus's adjacent-gap lemma becomes when
the demand is `j > 0`). Novelty risk: low for the composition, medium for
f.2 alone (the fixed-`κ` rigidity `a_d = 3^s a_e` is elementary enough that
it may exist in print in another costume, e.g. in the theory of the
multiplicative order of 3 mod 2^k or in Ramanujan–Nagell-adjacent work; a
literature pass keyed to "`3^n ≡ −a (mod 2^k)` small `a`" is owed at mint
time).

---

## Map-lead (numbered; held links carry live tiers from `math/lemmas.md`)

Sighted path from this angle to a strict extension of the killed region —
NOT to L527 itself (fence 6 forbids reading word-kills as orbit movement;
L527 stays open):

1. **L604 toll-transfer seed-lift law** — held, tier 0 (candidate proof,
   verification owed). Carries the least-residue floor, the exact seed
   lift, and the `c = 0` adjacent-gap lemma this lead generalizes.
2. **Pair-rigidity saturation lemma (f.3)** — NEW, unowned; the gap named
   in this report. Owner: whoever mints on the census route. Elementary,
   effective; machine legs green at toy scale this run; needs a real proof
   pass on the `O(1)` bookkeeping and the both-gap forcing at threshold.
3. **Toll-corrected deficit criterion** — held at Candidate proof on the
   census route page (tier 0 material; its four-line proof consumes L604).
   With (2) supplying its one open input at `(6/5, 3/10)`, `c = 3/20`, the
   criterion fires analytically (not just measured) on the designed word.
4. **Schedule bookkeeping at the fixed shape** — the L605 pattern (tier 0):
   DIV*, sub-criticality, anchor-pd with L577 (tier 1) TENDING clearances
   `Q_i = 3d_{i+1} − 2g_i → ∞` (fence 1 respected: the TENDING horn, never
   merely-unbounded), carry contraction. Two inherited named gaps
   (effective `d₀`, early-block DIV*) — same status as the route page's
   parametric wedge, checkable exactly for this one rational shape.
5. **Conclusion if 1–4 land:** the designed `(6/5, 3/10)` word — the `w_R`
   SHAPE, explicitly outside the parametric wedge (`R(1+β) = 1.56 < α`),
   where L605, THEOREM R2, and N1 are all provably silent — has NO
   nonnegative realizer; the first kill on sub-critical ground beyond the
   wedge, upgrading the census route's measured firing (25 indices,
   computational) to a theorem-shaped rung. The kill region generalizes to
   all shapes with `(α−1−β)/(R−1) − 1 − β < cR < α(R−1)` for some
   `c ∈ (0,1)` (a computable open region containing `(6/5, 3/10)` and
   `(3/2, 1/20)`); the slow-schedule corner (`R → 1`, e.g. `(9/8, 1/10)`)
   remains out — consistent with the criterion's own measured boundary and
   with `w*`'s ceiling wall.

---

## STRONGEST LEAD

**The forbidden-annulus pair-rigidity lemma (f.3): two consecutive blocks
of the designed `(6/5, 3/10)` schedule cannot both fail the saturation
threshold `r ≥ 2^{g+⌈0.15·d_{i+1}⌉}`, because double-gap failure at one
block forces the pure form `a·3^d ≡ −1 (mod 2^{g+1+d'})` with
`a < 2^{0.18d+O(1)}` (a determinant identity in the toll constants
`2^g − 1` — the sign-site), and two pure forms at the schedule's own
spacing `s ≈ 0.2d` force the exact integer equation `a_i = 3^{s}a_{i+1}`,
killed by size since `0.2d·log₂3 > 0.18d`. This supplies the saturation
demand — the route page's named one open input — with `c = 3/20` at
infinitely many blocks, elementarily and effectively, without touching the
escape-(ii) wall (it excludes pairs, never single events).**

What it would take to test it: (1) a fresh-context adversarial pass on the
three strict inequalities with exact `⌈⌉` bookkeeping (half a page each;
the margins are `0.317 vs 0.18`, `0.48 vs 1.2`, `0.53 vs 1.5` — none is
tight); (2) re-run and extend the two machine legs (f.1: 28/28 forced
factorizations on real residues at relaxed thresholds; f.2: 61/61 exact
3-power rigidity on the full-period census at `κ = 22` — appendix code,
minutes of compute), plus a third leg asserting the composed inequality
chain symbolically at the shape constants; (3) a mint-time literature pass
keyed to `3^n ≡ −a (mod 2^k)` with small `a` (Ramanujan–Nagell-adjacent)
to discharge the outward novelty audit; (4) composition review against the
deficit criterion's hypotheses (`δ̂_i ≥ 0` at the saturated blocks — holds
at all large `i` at this shape) and the two inherited L605-style
bookkeeping gaps. If (1)–(4) survive, mint as a claim row feeding the
census route: the first sub-critical kill outside the wedge, and the
demonstration that the saturation demand's true class ("2-adic
digit-correlation input for `3^{−d}`", per the door) contains an elementary
member when the schedule is designed.

---

## Appendix: machine legs run this survey (exact integers; run from /tmp, nothing written in-repo)

Probe output (this run):

    TEST1: 28/28 double-failures obey factorization+pure-form; fails=[]
    TEST2: |S|=128, no-wrap close pairs=61, violations=0
    TEST2 gaps: min=1, count(gaps<=smax)=42
    TEST3: 35 blocks from d0=20: totally-failing blocks=0,
           min best-margin rho-(g+j)=19, final d=12629

TEST3 confirms (consistent with the door's measured `j/d ≈ 1.2`
saturation) that the designed schedule never actually fails at toy scale —
the lemma's role is to close the analytic gap, not to change the data.
Reproduction:

```python
def toll_r(d, g, dp):
    M = 1 << (g + dp)
    return (pow(3, -d, M) * (1 - (1 << g))) % M

# TEST1: two-g elimination on real residues, relaxed threshold j = d'-g-3
for d in range(1, 36):
    for G in range(1, 11):
        for dp in range(G + 5, 44):
            j = dp - G - 3
            if j < 1: continue
            r1, r2 = toll_r(d, G, dp), toll_r(d, G + 1, dp)
            if r1 < 1 << (G + j) and r2 < 1 << (G + 1 + j):
                assert r1 % ((1 << G) - 1) == 0
                a = r1 // ((1 << G) - 1)
                assert r2 == a * ((1 << (G + 1)) - 1)
                assert (a * 3**d + 1) % (1 << (G + 1 + dp)) == 0
                assert a & 1 and a < 1 << (j + 1)

# TEST2: full-period census + rigidity of close pure forms, kappa=22, A=9
kappa, A = 22, 9
Mk, inv3, x, S = 1 << kappa, pow(3, -1, 1 << kappa), (1 << kappa) - 1, []
for d in range(1 << (kappa - 2)):
    if x < 1 << A: S.append((d, x))
    x = (x * inv3) % Mk
assert len(S) == 1 << (A - 2)              # exact census: 128
for i in range(len(S)):
    for k in range(i + 1, len(S)):
        s = S[k][0] - S[i][0]
        if s > 15: break
        t = 3**s * S[k][1]
        if t < Mk: assert S[i][1] == t     # exact 3-power rigidity
```

## Source list (retrieval classes marked in text)

- Corpus (all read from disk this run): L604 card
  `math/g1_tower/L604_toll_transfer_seed_lift/_index.md`; L605 card
  `math/g1_tower/L605_toll_selected_subcritical_family/_index.md`; census
  route page (seed-lift section, deficit criterion, saturation demand);
  break_ledger_rate door (fixed-look-ahead ceiling; saturation-demand
  obstruction record with the (*) reduction and escape-(ii) pricing wall);
  `wiki/approach_vetting.md`; `math/lemmas.md` rows L527/L577/L604/L605/
  L328/L568.
- PRIMARY-READ: [Lagarias, Ternary expansions of powers of 2, arXiv:math/0512006](https://arxiv.org/abs/math/0512006v3)
  (pp. 1–6 of v4 PDF read: Thms 1.1–1.7, Conjectures A/B, Narkiewicz bound);
  [Shmerkin, arXiv:1609.07802](https://arxiv.org/pdf/1609.07802) (pp. 2–5
  read: Thm 1.2, Conjecture 1.1 framing, non-effective `δ` remark);
  [Bernstein–Lagarias, The 3x+1 conjugacy map (retypeset)](https://cr.yp.to/papers/3x1conjmap-19960215-retypeset20220326.pdf)
  (formula `Φ(2^{d₀}+2^{d₁}+···) = −3^{−1}2^{d₀} − 3^{−2}2^{d₁} − ···`
  confirmed from paper text surfaced in retrieval).
- REVIEW-LEVEL: [Stewart 1980, J. reine angew. Math. 319](https://www.degruyterbrill.com/document/doi/10.1515/crll.1980.319.63/html?lang=en)
  (statement via secondary descriptions incl.
  [products of integers with few nonzero digits](https://arxiv.org/pdf/2112.03077)
  and [Bugeaud–Kaneko](https://arxiv.org/pdf/1704.00432));
  [Drmota–Mauduit–Rivat, sum-of-digits of polynomial sequences](https://www.dmg.tuwien.ac.at/drmota/dmr6.pdf)
  and [Rivat, Gelfond survey talk](https://www.math.u-bordeaux.fr/emnt2007/talks/rivat.pdf)
  (cubes-open status); Bourgain-class subgroup bounds via
  [Bourgain, C. R. Acad. Sci. note](http://www.numdam.org/articles/10.1016/j.crma.2007.01.019/),
  [medium-size subgroups](https://arxiv.org/pdf/1311.5726),
  [fixed-cardinality averages](https://arxiv.org/pdf/2112.05441),
  [Shparlinski open problems](https://web.maths.unsw.edu.au/~igorshparlinski/CharSumProjects.pdf);
  [Wu's slicing theorem](https://www.researchgate.net/publication/308646394_A_proof_of_Furstenberg's_conjecture_on_the_intersections_of_times_p_and_times_q-invariant_sets);
  [Han Yu, improvement on Furstenberg's intersection problem](https://www.repository.cam.ac.uk/bitstreams/7d3bf57d-f3a3-4435-b51b-7fbcd58f6a6e/download).
- MEMORY-RECALL (marked; verification path named in text): Tao 2022
  Syracuse-random-variable Fourier decay; Kontorovich–Sinai structure
  theorem; Stroeker–Tijdeman / Bennett Pillai gap principles; Beukers
  generalized Ramanujan–Nagell solution counts.

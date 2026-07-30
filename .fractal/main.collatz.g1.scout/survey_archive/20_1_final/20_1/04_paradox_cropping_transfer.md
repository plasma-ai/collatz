# Survey 20.1 / angle 04 — the paradox cropping/transfer lemma: construction run, artifact traces, verdicts

Tier-0 survey lead throughout. Nothing here is a claim of record; every
"proved" below means candidate-proof rung, author-recorded, with the
machine face named. Date of record for all listing/status remarks:
2026-07-30.

## 0. Executive verdict

1. **The gate lemma as posed is dead — structurally, not merely
   unproved.** Any consecutive-anchor subwindow that contains the
   anchor the paradox inequality certifies small has `x_min <= h`,
   and every altitude-priced ceiling on the hop-ceiling route is
   force-empty at `x_min <= h` by an arithmetic identity (Section 4).
   The two killing artifacts confirm every clause by hand
   (Section 3); the argmin crop destroys the paradox inequality on
   BOTH halves on **593/593** census windows (Section 2).
2. **The reason is a completion-pair mismatch, named exactly:** the
   harmonic cap is an R-side (archimedean, value-and-parity-count)
   instrument; endpoint banks are Z_2-side data (`m = (x+1)/2^{v_2(x+1)}`);
   the only channel between them is `m <= (x+1)/2`, which transfers
   value smallness only — and value smallness is exactly what empties
   the ceilings. No crop can conjure the missing `2^d` separation.
3. **A true transfer lemma does exist and is proved here (LEMMA B, the
   dip crop):** every paradoxical window contains a one-hop
   consecutive-anchor window with BOTH endpoint banks
   `<= (x*+1)^{log2 3}/2 <= (h+1)^{log2 3}/2` (dip anchor + successor;
   per-hop integer law `2m' <= 3^d m`, a theorem for every anchor hop).
   Machine face 578/578 in-chain (+15 needing one hop of extension),
   worst ratio 0.131. It composes with nothing on the route — its
   `x_min` is the dip.
4. **The route's step-2 sentence is closed WITHOUT the gate:** an
   elementary, import-free, computation-free finiteness theorem
   (THEOREM C) — every paradoxical window with harmonic mean `h <= M`
   and pairwise-distinct values lies in the explicit box
   `q <= M(1 + ln 2M)`, `j <= 2q`, `n <= 2^j·M`. The
   new ingredient is a distinctness majorization of the harmonic sum;
   the rest is Rozier–Terracol's own Corollary 4.3 line plus backward
   doubling. Corollary D then proves the route's composed step-3
   sentence verbatim ("on every divergent orbit the paradoxical
   windows' harmonic banks tend to infinity"), with the explicit rate
   `h >= j/(2 + ln j)`.
5. **That closure simultaneously reveals the composed sentence's
   weakness:** it is distinctness bookkeeping in the harmonic (value)
   currency and says nothing about mantissa banks — the `2^N − 1`
   skeleton (banks all 1, values huge, h huge) sails through it. The
   route's live residue is the mantissa-bank face, which this supplier
   cannot reach and which already has an owner (the hop-ceiling
   route's link 7, the churn conversion). Recommended grading: gate =
   dead-as-posed with the obstruction named; step 2 = discharged
   elementarily at the harmonic reading; route re-pointed or parked.

## 1. Ground, conventions, independent reproduction

Objects per the 19.5 harness (`.fractal/main.collatz.g1.scout/tmp/experiment/paradox_window_dictionary/probe.py`),
re-implemented independently for this survey at
`/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.scout/.fractal/main.collatz.g1.scout/tmp/survey/20_1/crop_analysis.py`
(exact integers and `Fraction`s; source text
`tmp/survey_archive/pre19_4/19_3/fetch_04/rt_v5.txt`, arXiv
2502.00948v5 = Discrete Mathematics 349 (2026) 115167):

- Paradoxical window `Ω_j(n)`: `n > 2`, `q` odd terms among iterates
  `x_0..x_{j−1}` of the shortcut map, `3^q < 2^j`, `T^j(n) >= n`.
  Exact form: `x_j = (3^q n + C_j)/2^j` with the cylinder carry
  `C_{N+1} = 3^{ω_N} C_N + ω_N 2^N`; paradox ⟺
  `C_j >= (2^j − 3^q)·n` — the `+1`'s sign-site (ghost `E ≡ 0` has no
  paradoxical window; 19.5 control 0/593, reconfirmed by construction
  here).
- `h` = harmonic mean of the `q` odd terms; RT Cor 4.4:
  `h <= 1/(2^{j/q} − 3)` unconditionally on paradoxical windows.
- Anchors: maximal-odd-run starts; anchor `x = 2^d m − 1`,
  `d = v_2(x+1)`, bank `m`. Chain conventions as in the 19.5 record:
  wholly-contained active anchors (`r < j`) and the minimal enclosing
  chain (active + first anchor at `r >= j`).
- **Import fence, carried:** exhaustiveness of the 593-window census
  for starts `n <= 10^9` is imported from the paper (its Appendix C);
  the `3 <= n <= 4614, j <= 92` rectangle is what the corpus
  re-enumerates. Everything below built on "all 593" inherits that
  import obligation.

Independent reproduction of the 19.5 falsification record (this
survey's own harness, exact rationals): `h+1` fails to bound either
endpoint bank on **10/593** windows (contained convention) and
**163/593** (enclosing) — byte-for-byte the route page's numbers; the
internal-minimum direction `min_active m <= min_odd + 1 <= h+1` holds
593/593. The record is reproduced, not trusted.

## 2. Attack (a): the argmin crop, exactly

Let the chain anchors be `a_0 < … < a_K` (contained + terminal) and
`a_* ` the argmin-VALUE anchor (the run-start of the minimal odd
iterate; runs increase, so `x_{a_*} <= x*_odd <= h`). Note the
guaranteed-small-bank anchor and the argmin-bank anchor coincide on
both artifacts but differ on 205/593 windows generally; both carry
`m <= h+1`, so both crops were run — identical verdicts.

**What survives of the paradox inequality on the cropped halves,
computed exactly.** For an anchor-aligned cut at time `r`, the exact
multiplicative split is

    [3^{q_L} Π_L / 2^{j_L}] · [3^{q_R} Π_R / 2^{j_R}] >= 1,
    Π_H = Π_{odd i in H} (1 + 1/(3 x_i)),

i.e. the product of the two halves' growth factors is `>= 1` — the
paradox never localizes: cropping converts the inequality into a
constraint on the PRODUCT that neither half need satisfy. What always
survives per half: sub-carry positivity `C' >= 0` (unconditional) and
carry positivity `Λ > 0` on every sub-chain (the sign-site) — but the
paradox DIRECTION (`C' >= (2^{j'} − 3^{q'})·x_start`, equivalently
coefficient-below-one AND non-descent together) is lost.

**Census-universal kill (this survey's run, exact integers):** at the
argmin crop, the LEFT half is paradoxical on **0/593** windows and the
RIGHT half on **0/593** — both halves dead on **593/593**. The
mechanism is visible in the traces: the left half descends into the
dip (coefficient below one but growth fails), the right half is the
recovery climb (growth holds but the climb is odd-heavy, so
`3^{q'} > 2^{j'}`). The dip anchor is the FIRST chain anchor (left
crop empty, first endpoint bank automatically `<= (h+1)/2`) on only
16/593 windows.

**Endpoint banks after the crop:** one endpoint becomes the certified
anchor (`m <= h+1`); the other endpoint remains an original chain
endpoint, whose bank the 19.5 record already falsified as
`h+1`-bounded. The crop halves the problem; it never closes it.

## 3. Attack (b): the two killing artifacts, by hand (exact integers)

### Artifact 1: `(n, j, q) = (661, 27, 17)`

`h = 2839147260537647759620056535474075 / 24663118712342506875325715921007
≈ 115.1171`, `h+1 ≈ 116.1171`. Endpoint `T^27(661) = 668 >= 661`.
Chain (`r, x, d, m`); `*` contained, `T` terminal:

| | r | x | d | m | `m <= h+1`? |
|---|---|---|---|---|---|
| * | 0 | 661 | 1 | **331** | no |
| * | 6 | **31** | **5** | **1** | yes (the dip; Mersenne anchor) |
| * | 12 | 121 | 1 | 61 | yes |
| * | 14 | 91 | 2 | 23 | yes |
| * | 17 | 103 | 3 | 13 | yes |
| * | 21 | 175 | 4 | 11 | yes |
| * | 26 | 445 | 1 | **223** | no |
| T | 29 | 167 | 3 | 21 | yes |

Min odd iterate 31 at time 6; argmin-value = argmin-bank anchor =
`(r=6, x=31, d=5, m=1)`. Both original contained endpoints (331, 223)
exceed `h+1` — the 19.5 kill, reproduced.

Argmin crop: LEFT `[0..6]`: 6 steps, 1 odd, `3^1 < 2^6` (coeff < 1)
but `x_6 = 31 < 661` (growth fails) — NOT paradoxical; endpoint banks
`(331, 1)`, `x_min = 31`. RIGHT `[6..29]`: 23 steps, 16 odd, growth
holds (`167 >= 31` — indeed the core endpoint `668 >= 31`) but
`3^16 > 2^23` (coeff fails) — NOT paradoxical; endpoint banks
`(1, 21)`, `x_min = 31`. **Verdict: the crop kills the paradox on both
halves; the left half still carries the unbounded endpoint bank 331;
every half has `x_min = 31 <= h` — no ceiling force anywhere.**

Running-min prefix fallback: maximal prefix with running bank minimum
at an endpoint is `t = 1` (chain `[331, 1]`), endpoint banks
`(331, 1)` — the unbounded side persists. Dead the same way.

Dip-crop lemma instance (Section 6): one-hop window
`(x=31, d=5, m=1) → (x=121, d=1, m=61)`, `g = 1`; THEOREM U:
`61·2^{1+1} = 244 = 3^5·1 + 2^1 − 1` exact. Both endpoint banks
`(1, 61)`; bound `(x*+1)^{log2 3}/2 = 32^{log2 3}/2 = 3^5/2 = 121.5`;
`61 <= 121.5` with the exact certificate `2·61 = 122 <= 243 = 3^5·1`.
Its `x_min = 31`: no force.

### Artifact 2: `(n, j, q) = (4325, 65, 41)`

`h ≈ 178.0598` (exact fraction printed in the harness log),
`h+1 ≈ 179.0598`. Endpoint `T^65(4325) = 4616 >= 4325`. Chain: 20
anchors; endpoints of the contained chain carry banks `(2163, …)` with
last contained bank 223 and terminal bank 289 — the enclosing pair
`(2163, 289)` is the 19.5 kill, reproduced. Fourteen of the twenty
anchors have `m <= h+1`; the dip is again
`(r=23, x=31, d=5, m=1)` — the same Mersenne anchor 31 (661's orbit
and 4325's merge upstream of it). Sorted banks:
`[1, 5, 11, 13, 21, 21, 23, 55, 57, 61, 71, 73, 97, 129, 203, 223,
289, 343, 457, 2163]`.

Argmin crop: LEFT `[0..23]`: 23 steps, 10 odd, coeff < 1 holds,
growth fails (`31 < 4325`) — NOT paradoxical; endpoint banks
`(2163, 1)`, `x_min = 31`. RIGHT `[23..68]`: 45 steps, 31 odd, growth
holds, `3^31 > 2^45` — NOT paradoxical; endpoint banks `(1, 289)`,
`x_min = 31`. **Same verdict in every clause.**

Note for the diagonal face: this chain contains a repeated bank
(`m = 21` at `r = 21` and `r = 46`, hop distance 7) — equal-mantissa
pairs exist empirically (210/593 windows have some repeat) but are not
forced (383/593 lack one, artifact 1's chain has none), and at census
altitude the diagonal ceiling is force-empty regardless (below).

## 4. The no-go, as arithmetic: why NO crop can feed the ceiling

**(i) The certificate is a value certificate.** The only surviving
h-to-bank channel (19.5 split verdict, reproduced here) is
`m <= x + 1` inside the dip run: `min_active m <= x*_odd + 1 <= h+1`.
Its smallness is inherited from the VALUE `x_{a_*} <= h`. Any
subwindow containing `a_*` therefore has `x_min <= h`.

**(ii) The ceilings are force-empty at `x_min <= h` — identically.**
The endpoint-bank window ceiling (hop-ceiling route, referee-green)
excludes nothing unless `x_min > W·(2eW)^{C_M}`,
`C_M = C_A·ln3·ln2·H > 2.81·10^12·H, H = max(ln M̃, 0.16)`. A crop
sourced from the harmonic cap supplies endpoint banks `M = F(h)` with
`F(h) >= 1`, so force would need
`h >= x_min > (2e)^{2.81·10^12·0.16}` — an absolute constant
`> 10^{10^{11}}`-scale; and if instead one lets `M` ride `h` (the
divergent-tail regime, where `h >= V`), the threshold
`(2eW)^{C·ln(h+1)} = (h+1)^{C·ln(2eW)}` grows faster than any
polynomial in `h` while `x_min <= h` — **the force region of the
composed statement is empty at every altitude, as an identity, for
every `F(h)` of polynomial size.** The reachable diagonal face
(import-free, L328, bites at `x_min > 520` for `W = 1`) needs
`h > 520`; the census has exactly ONE window with `h > 520`
(`(3591, 65, 41)`, `h ≈ 522.93`) and even it dips to 103; the maximal
dip over all 593 windows is **103** — a 5x margin below the softest
threshold. And the diagonal consumes mantissa EQUALITY, which the
crop cannot manufacture (it transfers a bound, not an identity).

**(iii) The depth-blindness principle (design finding, tier 0).** The
paradox predicate and `h` are functions of the value sequence and the
parity totals `(j, q)` alone; banks live at
`m = (x+1)/2^{v_2(x+1)}` — the depth coordinate. Depths ARE parity
data (run lengths), but the paradox constrains the word only through
the totals and the values; deep runs at high value are unforced. The
unique available crossing is `m <= (x+1)/2`, which converts value
bounds to bank bounds and nothing else. Hence any endpoint-bank bound
sourced from (paradox + harmonic cap) factors through an endpoint
VALUE bound — and endpoint-value smallness caps `x_min`, emptying
every altitude-priced consumer. The killing artifacts are this
principle made flesh: their bad endpoints are depth-1 anchors
(`661 = 2·331 − 1`, `445 = 2·223 − 1`, `4325 = 2·2163 − 1`,
`577 = 2·289 − 1`) — bank ≈ value/2 at shallow depth, invisible
to `h`.

**Lens (posed as charged).** Completion pair: the two-log `q/j` pinch
and the harmonic cap are R-side; banks and depths are the Z_2 side;
the route tried to buy a Z_2-side conclusion with an R-side-only
instrument, and the transfer identity `m <= (x+1)/2` is the entire
intersection — already priced into the 19.5 split verdict. The `+1`
enters exactly twice: as `C_j >= (2^j − 3^q)n` defining the paradox
direction (creating the dip), and as the Mersenne carry in THEOREM U
propagating the dip's small bank one hop forward (LEMMA B). The L34
ghost has no paradoxical windows at all (`E ≡ 0`), so every statement
here names carry positivity as the input the ghost lacks — but note
which SIDE consumes it: the windows' existence (RT Thm 3.2) is
carry-positive; the bank conclusion (Corollary D) consumes only value
distinctness. That asymmetry is the weakness finding of Section 7.

## 5. Attack (d): the fallbacks, graded

1. **Crop to the maximal prefix/suffix with the running bank minimum
   at an endpoint.** Traced on both artifacts: prefix stops at
   `t = 1` (661) and `t = 9` (4325), endpoint banks `(331, 1)` and
   `(2163, 1)` — the original unbounded endpoint is always one of the
   two (the running-min endpoint condition only ever trims the far
   side). Dead by the artifacts, and by (i)–(ii) regardless.
2. **Two-sided crop between the two smallest banks.** Empirically the
   second-smallest chain bank is `<= h+1` on **593/593** windows
   (and `>= 2` anchors have `m <= h+1` on 593/593), so a two-endpoint
   crop at `F = h+1` EXISTS on the whole census. But (a) no mechanism
   forces a second small bank — the only proved second-small anchor is
   the dip's successor (LEMMA B), which is adjacent; a one-dip window
   with all other anchors shallow would break the `m_(2) <= h+1` law,
   and nothing in the paradox forbids it (realizability open); (b)
   even granted, the subwindow between two dips contains dips —
   `x_min` small — or, if the two small banks sit at depth on a high
   excursion, the harmonic cap was never the source of their
   smallness. Force-empty by (ii) in either case. Graded: empirical
   curiosity, not a lemma; do not build on it.
3. **Pigeonhole over internal minima of nested subwindows.** Subsumed:
   every nested subwindow's certified minimum is again
   value-certified; the recursion never leaves the dip's value scale.
   Dead by (i).

**Iteration terminus:** the construction sequence (a)→(d) terminates
at the obstruction named in Section 4; no further crop family evades
it, because every candidate's bank bound is h-sourced and every
h-sourced bound is value-sourced. The gate is not a missing lemma; it
is a force-region disjunction.

## 6. What survives, stated and proved (tier-0 candidate proofs + machine faces)

**LEMMA A (dip law; essentially Rozier–Terracol's own weakening).**
Every paradoxical window contains an odd iterate
`x* <= h <= 1/(2^{j/q} − 3)`, hence an anchor with VALUE
`x_{a_*} <= x* <= h` and BANK `m_* <= (x_{a_*}+1)/2 <= (h+1)/2`.
(Harmonic mean >= min; run-starts minimize their runs; RT's text
already remarks the `h → min` weakening and their §5 uses the dip
against max-excursion records.) Machine face: 0 failures /593.
Altitude corollary: an orbit segment with all values `> V` admits
paradoxical windows only with `2^{j/q} < 3 + 1/V` — at altitude the
paradox pinches to the critical ratio at rate `1/V`, and the h-sourced
bank bound degrades to `> V`: **on the divergent tail the harmonic
pipeline supplies no bounded bank at all.** (This is clause (ii)'s
other blade: the census regime has banks without altitude; the tail
regime has altitude without banks.)

**LEMMA B (the dip crop — the transfer that does exist).** For every
anchor hop, `2m' <= 3^d m` (integer proof: THEOREM U gives
`m'·2^{d'+g} = 3^d m + 2^g − 1`, and `2^g − 1 <= 3^d m(2^{d'+g−1}−1)`
since `d' >= 1, g >= 1`). Rooted at the dip anchor:
`3^{d_*} m_* = (3/2)^{d_*}(x_{a_*}+1) <= (x_{a_*}+1)^{log2 3}`, so the
one-hop window `[a_*, a_*']` has BOTH endpoint banks
`<= (x*+1)^{log2 3}/2 <= (h+1)^{log2 3}/2`, retains carry positivity
(`Λ_1 = ln f_0 > 0`), and has `W = 1`, `x_min = x_{a_*} <= h`.
Inductively `s` hops from the dip: banks and values BOTH propagate at
rate `(3/2)^{accumulated depth}` — the transfer moves the bank bound
exactly as far as it moves the value bound; the `2^d` bank/value
separation the ceilings price is created never. Machine face: integer
certificate `(2m')^5 <= (x_*+1)^8` (valid since `8/5 > log2 3`):
578/578 where the successor lies in the recorded chain, 15 windows
need one hop of extension (the law is per-hop and unconditional);
worst ratio against the real-exponent bound 0.131. **This is the
honest answer to the gate: the strongest provable cropping/transfer
lemma lands at the dip, and at the dip every consumer is force-empty.**

**THEOREM C (bounded-harmonic paradox finiteness — elementary,
import-free, computation-free; candidate proof).** Let `Ω_j(n)` be
paradoxical with the window's values pairwise distinct (automatic
unless the window meets a nontrivial cycle: a paradoxical window with
`n > 2` never touches `{1, 2}`, since touching forces all later
values `<= 2 < n <= T^j(n)`). If `h <= M` then:

1. `q <= M(1 + ln 2M)`. *Proof:* the `q` odd terms are distinct odd
   positive integers, so
   `q/M <= q/h = Σ 1/x_i <= Σ_{t=1..q} 1/(2t−1) <= 1 + (1/2)ln(2q−1)`,
   and `q > M(1 + ln 2M)` contradicts this (monotone in `q`; checked
   at the boundary; the majorization is the new step — pure
   distinctness, no orbit data).
2. `j <= 2q`. *Proof:* RT's own Corollary 4.3 proof line
   `2^j <= (3 + 1/h)^q`, with `h >= min odd term >= 1`, gives
   `2^j <= 4^q`. (Sharper forms substitute step 1's display
   `h >= q/(1 + (1/2)ln(2q−1))` into the same line; the constant is
   not load-bearing for finiteness.)
3. `n <= 2^{r*}·x* <= 2^j·M`. *Proof:* backward doubling
   `x_i <= 2 x_{i+1}` (even step: equality; odd step:
   `2x_{i+1} = 3x_i + 1 > x_i`), applied from the dip time `r*`.

Hence for every `M`, all paradoxical windows with `h <= M` and
distinct values lie in an explicit finite box — the route's step-2
sentence ("only finitely many paradoxical windows with harmonic-mean
bank `<= M`, no Conjecture 6.2 anywhere"), with no linear-forms
import, no endpoint-bank ceiling, no excursion table. Machine face
(this survey's run, exact rationals): the distinctness majorization,
the dip law, and backward doubling each 0 failures on 593/593; box
slack `q` vs `M(1+ln 2M)` minimal at `(n,j,q) = (7,8,5)` (slack
28.94). Named faces: (cycles) a window wrapping a nontrivial positive
cycle evades distinctness — that face is the cycles problem and is
stated, not smuggled; (n > 2) RT's own convention walls the trivial
cycle.

**COROLLARY D (the route's composed step-3 sentence, proved; explicit
rate).** On a divergent T-orbit all values are distinct (no cycle),
and `2^j <= (3 + 1/h)^q <= 4^q` gives `q >= j/2`, so every paradoxical
window of length `j` on it has

    h >= q/(1 + (1/2)ln(2q−1)) >= j/(2 + ln j).

RT Theorem 3.2 supplies infinitely many paradoxical windows from the
padded comb `{2^k n}` (carry-positive input: the ghost has none), of
unbounded lengths (fixed-length windows are finitely many, RT (3)).
Therefore **on every divergent orbit the paradoxical windows'
harmonic banks tend to infinity**, at rate `>= j/(2 + ln j)` — the
route's composed sentence, verbatim, elementary. Sanity: artifact 1
(`j = 27`): bound 5.1 vs actual 115.1; the h-max census window
(`j = 65`): bound 10.5 vs 522.9.

## 7. Attack (c): the composed statement, its H2 flag, and its honest worth

**Composed statement (as delivered by C + D, replacing the
ceiling composition):** per-window SIZE displays (the box of THEOREM
C; the dip law; the altitude pinch `2^{j/q} < 3 + 1/V`) — H2 flags on
every one: no TENDING quantifier is consumed or produced except in
Corollary D, whose tending runs along the WINDOW sequence in the
harmonic (value) currency and carries no clearance/pd-anchor demand
structure — **no L527 horn contact; serves gap g2's bounded face
only, in the harmonic currency; independent of gap g1** (no churning
input anywhere). Killed-lane compliance: the assembly prices RETURNS
(a paradoxical window is a return event `T^j(n) >= n`), never run
lengths; no per-hop L328; no adaptive congruences; no score-ledger
accounting.

**What it excludes that the uncropped falsified dictionary could
not:** the falsified dictionary attempted a per-window endpoint-bank
bound (false, 10/593 and 163/593); the box theorem instead excludes
entire `(n, j, q)` ranges per `M` — unconditionally and with
data-free constants, where the paper's own §5 mechanism needs the
max-excursion table (convergence data for all seeds up to `m(M)`;
their `m_0 = 113,383` argument covers only `M < 113,383` and only
below the verified range) and their §6 needs Conjecture 6.2. On the
divergent side — where excursion records do not exist — Corollary D
still runs; nothing published or in-corpus states it (grep of the
fetched primary: the distinctness majorization and the
`h >= j/(2 + ln j)` rate appear nowhere; their text's global
finiteness is conditional).

**And what it does NOT do, said loudly:** it excludes nothing in the
mantissa-bank currency. The `2^N − 3`/`2^N − 1` top-boundary families
(banks 1 at depth `N`, values huge) have enormous `h`; the composed
sentence is satisfied by them trivially. The pleasing symmetry of the
artifacts — both dips land on the Mersenne anchor `31 = 2^5 − 1`,
bank 1 — is the whole story in miniature: the paradox certifies the
skeleton shape only at LOW altitude, where it prices nothing; the
standing enemy is the same shape at HIGH altitude, where the paradox
is silent. The L427(b) service the route wanted in corpus currency
reduces, after this survey, to exactly the hop-ceiling route's link 7
(the churn conversion) — this supplier adds nothing to it.

## 8. Recommended route grading (for the front to adopt or strike)

1. Sub-problem 1 (the cropping/transfer lemma): **dead as posed** —
   obstruction record: value-sourced certificate + force-region
   emptiness identity + depth-blindness (Section 4); killing artifacts
   hand-traced; census-universal argmin-crop kill 593/593.
2. Sub-problem 2 (bounded-bank paradox finiteness): **discharged
   elementarily at the harmonic reading** (THEOREM C; no import row
   consumed — strictly cheaper than posed).
3. Sub-problem 3 (the composition display): **proved as Corollary D**
   — and thereby exposed as distinctness bookkeeping; recommend the
   route page print it with the weakness verdict and re-point its open
   content at the mantissa face (owner: bounded_type_hop_ceiling
   link 7), or park the route.
4. Empirical notes for whoever re-opens: second-smallest chain bank
   `<= h+1` on 593/593 (no mechanism, realizability of a
   counterexample open); repeated in-chain banks on 210/593 (diagonal
   raw material, unforced); argmin-value ≠ argmin-bank on 205/593.

## 9. Primary-source and novelty record (statement-vs-statement, 2026-07-30)

- Rozier–Terracol, "Paradoxical behavior in Collatz sequences",
  Discrete Mathematics 349 (2026) 115167; arXiv 2502.00948v5; local
  primary `tmp/survey_archive/pre19_4/19_3/fetch_04/rt_v5.txt` (+ PDF
  beside it), the same source the 19.5 probe hashed. Read against the
  fetched text: Theorem 4.2 = display (10); Corollary 4.3 = (11) with
  proof line `2^j <= (3 + h^{−1})^q`; Corollary 4.4 = (12); the
  `h → min` weakening is their own remark (their line 568); §5 proves
  the beyond-census constraints via the dip + the max-excursion record
  table (`[16, p198]`, `m_0 = 113,383`, `j_0 = 1539`, `q_0 = 971`) —
  convergence data; §6 derives finiteness only under their Conjecture
  6.2 (`d_T(n) <= α log n`, and `M_T(n) <= n^β` from it).
- NOT found in the fetched primary: any distinctness-based lower bound
  on `h` (the majorization `q/h <= Σ 1/(2t−1)`), any unconditional
  bounded-h finiteness for all `M`, any divergent-side
  `h >= j/(2 + ln j)` display. Novelty language if minted:
  "elementary, data-free, all-`M`" — never bare first-ness (their §5
  owns the mechanism below `M < 113,383` with computational input).
- Corpus-side: the route page's 19.5 record is the only prior corpus
  contact; nothing on the hop-ceiling or diagonal pages states these
  displays.

## 10. EXPERIMENT spec (the exact finite check, if the front wants an independent pass)

On the parsed Appendix C (593 windows; import fence as in Section 1),
integer/rational arithmetic only, one pass per window:

- E1 (dip law): `min contained-anchor value <= h` (Fractions).
  Expect 593/593.
- E2 (distinctness majorization): `q/h <= Σ_{t=1..q} 1/(2t−1)` exact.
  Expect 593/593 — but with large slack everywhere (this survey
  measured min slack 1.2178 at `(7,8,5)`: census windows dip to
  single-digit values, so `q/h` is small), so the census cannot
  stress the majorization; its check is harness sanity only and the
  proof carries the step. The control with teeth is abstract-side:
  evaluate the checker on the distinctness-VIOLATING multiset of `q`
  copies of `x = 1` (then `q/h = q > Σ 1/(2t−1)` for `q >= 2`) — must
  fire for every `q >= 2`; a `2t−1 → 2t+1` mutation does NOT fire on
  census data (0/593, measured) and must not be used as the control.
- E3 (backward doubling): `x_i <= 2x_{i+1}` for all `i < j`. Expect
  593/593. Mutation: `x_i <= 2x_{i+1} − 1` must fire at every even
  step.
- E4 (per-hop bank halving): `2m' <= 3^d m` on every chain hop (not
  only at the dip). Expect all hops green. Mutation: `m' <= 3^d m/4`
  should fail somewhere (the law is tight at `d' = 1, g = 1`-ish
  hops).
- E5 (dip-crop certificate): at the dip anchor, extend the chain one
  hop if needed; check `(2m')^5 <= (x_*+1)^8`. Expect 593/593
  (this survey: 578/578 in-chain; 15 truncated by the harness, law
  per-hop regardless).
- E6 (argmin-crop kill): LEFT and RIGHT halves at the argmin-value
  anchor each fail the joint paradox predicate. Expect 593/593 both
  dead (this survey's result); report the two failure reasons
  separately (expected pattern: left fails growth, right fails
  coefficient — verify the pattern is universal or report the split).
- E7 (force emptiness): max over windows of the dip value (expect
  103); count `h > 520` (expect 1: `(3591, 65, 41)`); assert every
  window's `x_min <= h` (theorem; expect 593/593).
- E8 (ghost): `E ≡ 0` re-run of the 593 parity words yields 0
  paradoxical windows (19.5 control, keep it riding).

A reference implementation with E1–E4, E6–E7 already run green is at
`/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.scout/.fractal/main.collatz.g1.scout/tmp/survey/20_1/crop_analysis.py`
(plus the two tally drivers inlined in this survey's shell log); an
independent pass should re-derive from `rt_v5.txt` without reading it.

## 11. Fence compliance

Tier honesty: all products above are tier-0 leads (candidate proofs +
machine faces); nothing promoted. Do-not-weaken: every display H2
per-window; Corollary D's tending is harmonic-currency only and says
so. L34 ghost: named at every no-divergence-flavored statement (the
windows' existence is the carry-positive input). Walled lanes: no run
lengths priced, no per-hop L328, no adaptive congruences, no
score-ledger; dead batch untouched. (S)/L527: this angle produced no
(S)-finitisation candidate; the paradox supplier never touches the
Q-recursion/financing laws, so by the pre-kill rule it could not have
been one — stated so no consumer tries. Import: the `n <= 10^9`
exhaustiveness rides every "all 593" and "beyond the rectangle"
statement; THEOREM C and Corollary D are proofs and inherit no
import; the box's census check does.

## 12. Map-lead statement

No end-to-end L527 path sighted from this angle, and the reason is
structural: the paradox-window supplier is altitude-inverted for the
horn (its certificates live at low altitude; L527's kill needs
demand-side structure at unbounded altitude) and depth-blind (no
clearance/pd content — `Q`, pd anchors, and the financing laws never
appear in its hypotheses). Filed as a negative so the front does not
re-walk it.

## STRONGEST LEAD

**THEOREM C + COROLLARY D close the paradox-window route's steps 2–3
elementarily and import-free** — "finitely many paradoxical windows
with harmonic bank `<= M`" via the distinctness majorization
`q/h <= Σ_{t<=q} 1/(2t−1)` (explicit box `q <= M(1+ln 2M)`,
`j <= 2q`, `n <= 2^j M`; cycles face named), and "on every divergent
orbit the paradoxical windows' banks tend to infinity" with the
explicit rate `h >= j/(2 + ln j)` — while the gate lemma the route
was waiting on is dead-as-posed by a force-region identity (the
harmonic cap's bank certificate is value-sourced, so any subwindow
containing it has `x_min <= h`, and every ceiling's force needs
`x_min` beyond `(h+1)^{2.81·10^12·ln(2e)}`; census dips max out at
103 vs the softest threshold 520). To test: (1) run the Section-10
EXPERIMENT battery (reference implementation already green on E1–E4,
E6–E7 in this survey's run); (2) fresh-context adversarial walk of the
four-line proofs of C and D (the majorization step, RT's Cor-4.3
line, backward doubling, distinctness-on-divergent-orbits); (3)
statement-vs-statement recheck against RT v5 §5–6 (their finiteness
is excursion-table-bound below `M < 113,383` and Conjecture-6.2-bound
globally; the fetched text contains neither the majorization nor the
rate display). If all three hold, update the route page: step 1
graded dead with the obstruction record, steps 2–3 discharged, open
content re-pointed at the mantissa face (hop-ceiling link 7).

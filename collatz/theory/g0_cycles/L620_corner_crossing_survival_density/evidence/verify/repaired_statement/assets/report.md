# L620 repaired statement — independent whole-statement audit (V3)

## Subject

- **Reviewer.** Surveyor V3: Claude Fable 5.1 (`claude-fable-5-1`, effort
  xhigh), a fresh isolated session on Fractal node
  `main.rehearsal3_corner_programme.l620_repaired_audit` (blind, sealed, no
  sync, no descendants). Not an author of, or collaborator on, L620, L2, or
  L369. No grader role is taken here; grading belongs to the separate G3 seat.
- **Frozen subject.** Revision `345444af43d907a6f5046a83cb12d469b1a6ff90`,
  repository-relative paths
  `collatz/theory/g0_cycles/L620_corner_crossing_survival_density/` —
  `_index.md` (16214 bytes, sha256
  `28ae524f1cdc91875c97a47e2f5f320e3d8baec054e8915693d46871e9b85323`),
  `_proof.md` (8241,
  `9f9d62805a05824e6cd05061167c8ea40a7d89e18aa90a4465c591e053e17f5f`),
  `evidence/main.py` (7932,
  `5ff5932f5560bb2ebd8ea33c8af28cbd90df33e818d6620805fc7f60ca361019`),
  `evidence/sigma3_exact.py` (9925,
  `419de0f01a2c0e4a159f5349d734d8a90a54f47d1d87e6b1777bf89e6a41a5b1`),
  `evidence/bracket_check.py` (10650,
  `09a318f836e790889b7c6924c157d6152d1017ee1fbcf74bd77da29166d88245`);
  supporting frozen cards/proofs `L2_cycle_equation_admissibility/_index.md`
  (`2810e0ab4f84e92b444c774477b45c325bbd783a4543cff306d9129f3c52a26d`),
  `…/_proof.md` (`c556301a4eb6cd30d39ff867f87526a28e658106b2fa6138da32e45d152e9bc9`),
  `L369_corner_slice_2e58/_index.md`
  (`928da2733c30d239f93563effca9d5d33ad24553c8324e13bc8c6f962fdd7053`),
  `…/_proof.md` (`62701a1cf17d3d6933f4f26f00c708ae2c5143daa7c7851284f49136c5b0f3d1`).
  The same hashes are in `subject/V3_INPUTS.json` and `INVENTORY.sha256`. Extraction was `git archive` at the pin into private
  scratch; every byte count and hash was verified before reading.
- **Claim scope.** The complete four-part frontmatter statement (A)–(D) of
  L620 including its "Moreover" band-population and census-growth sentences,
  together with every claim-bearing sentence of the frozen card body and
  proof page (Lemmas A–E, Theorem D, the band law, the closing Scope
  paragraph) and every numerical or reproduction assertion of the card and
  the three programs. Map convention: shortcut `T(x) = x/2` (x even),
  `(3x+1)/2` (x odd); on odd x the odd map `x -> (3x+1)/2^{v_2(3x+1)}` with
  letters `a = v_2(3x+1) >= 1`.
- **Independent reasoning and code.** Hand derivations are in sections (c),
  (d) and Findings below. Reviewer code: `keepers/v3_keeper.py` (stdlib only,
  deterministic, exit 0 iff all legs pass; `--negative` runs discriminating
  mutations that must each fail; `--quick` skips the depth-3 legs). Captured
  outputs of the author's programs and of the keeper are under
  `author_runs/` and `keeper_runs/`. Rerun instructions: section "Rerun".

## Independence

- Separation: the reviewer had no part in constructing L620, its repair, its
  evidence, or L2/L369. The commission excluded author plans, private
  motivation, sibling verdicts and prior reports.
- Allowed and actually read: the nine frozen mathematical files; the seven
  frozen rule files (`AGENTS.md` via the harness, `README.md`,
  `wiki/anatomy.md`, `wiki/verification.md`, `wiki/approach_vetting.md`,
  `campaign/AGENTS.md`, `campaign/guides/verification.md`); the pinned
  operating files (charter, steps, config, skill docs, `fractal radio subs`
  help) whose hashes matched `OPERATING_INPUTS_V3.json`; and, at verdict
  filing only, the three rows L2, L369, L620 of `collatz/lemmas.md` at the
  resolved revision of branch `main.rehearsal3_corner_programme`.
- Not read: the `verification_record` page linked from the card, the
  `conditional_certificate/` report, any research door page, L718, L719,
  L371, any inbox, parent plan or sibling product. No repository-wide search
  was run; all `grep`/`cat` calls were confined to the extraction, the node's
  own scratch, and the single ledger read above.
- Subscription table (`fractal radio subs --json --path=<worktree>`) was
  empty at startup. The frozen subject was unchanged throughout (hashes
  re-verified at the start of WORK). No excluded communication or search
  exposure occurred.
- Author programs were executed from the frozen extraction with
  `python3 -I -S` (isolated path, no site packages); they import only the
  standard library, so no live author module was imported.

## (a) Restatement in the reviewer's words

Fix the corner cell: `K = 205632218873398596256` odd steps and
`A = 325919355854421968365` halvings, `Delta = 2^A - 3^K > 0`,
`N := 3^K - 2^K`, rational floor `F = N/Delta`, `q = 2/3`, and
`G(j) = 2^j 3^{K-j} - 2^K` (positive for `j < K`). Band edges are
`b_r = floor(F(1+q^r))` and band `r` is the integer interval
`B_r = (b_{r+1}, b_r]`. The first-order candidates of band `r` are the
integers `x` in `B_r` with `x == -1 (mod 2^{r+1})` (L369's pinch class). For
such `x` write `x + 1 = 2^{r+1} v`, `g = v_2(v)`, `s = r+1+g`. Along the
odd-map orbit of `x` the excess `d_j = c_j - j` (cumulative letters minus
position) is nondecreasing; its `i`-th strict increase happens at position
`j_i` by `delta_i >= 1` (the crossing jumps), with `j_1 = s`,
`D_i = delta_1 + … + delta_i` (`D_0 = 0`), `E_i = j_i - r`,
`E_1 = 1+g`, `E_{i+1} = E_i + h_i` where `h_i` is the ones-run after the
`i`-th jump, and

    alpha_nu = sum_{i<=nu} 2^{D_{i-1}} (2^{delta_i} - 1) q^{E_i},
    beta_nu  = sum_{i<=nu} 2^{D_{i-1}} (2^{delta_i} - 1),
    P_nu     = sum_{i<=nu} 2^{D_{i-1}} (2^{delta_i} - 1) G(j_i).

(A) `beta_nu = 2^{D_nu} - 1` for every profile.

(B) For every `nu`, `P_nu - N q^r = 2^K ( (3/2)^{K-r} (alpha_nu - 1) -
(beta_nu - q^r) )`; consequently, if `alpha_nu > 1` **and** the threshold
event `H_nu: (3/2)^{K-r} >= (2^{D_nu} - 1) 3^{E_nu}` holds (equivalently
`K - r >= log_{3/2}((2^{D_nu}-1) 3^{E_nu})`), then `x` is not the minimum of
a T-cycle with exactly `K` odd steps and `A` halvings. The certificate is
conditional on `H_nu`; `alpha_nu > 1` alone is not asserted to exclude `x`.

(C) On the 2-adic class `-1 + 2^{r+1} Z_2` with normalized Haar measure, the
delay `g`, the jumps `delta_1, delta_2, …` and the runs `h_1, h_2, …` are
mutually independent with `P(g = k) = 2^{-(k+1)}` (`k >= 0`) and
`P(delta = k) = P(h = k) = 2^{-k}` (`k >= 1`); the law does not depend on `r`.

(D) Under that law, `tau_nu := Pr[alpha_nu <= 1 or not H_nu]` (a quantity
depending on `r` through `K - r`), the certificate of (B) fires exactly on
`{alpha_nu > 1} ∩ H_nu`, of Haar mass `1 - tau_nu`;
`sigma_nu := Pr[alpha_nu <= 1]` is the alpha-test survival probability and
`1 - sigma_nu >= 1 - tau_nu` is only an upper bound for the firing mass. No
identification of any Haar mass with an exact proportion of a finite band is
asserted without a finite-cylinder truncation and endpoint accounting.
Numerically: with `shat_1` the exact `g <= 90` partial sum of
`Pr[alpha_1 <= 1]` and `shat_2` the exact `(g <= 90, h <= 140)` partial sum
of `Pr[alpha_2 <= 1]`,
`shat_1 + 2^-93 <= sigma_1 <= shat_1 + 2^-91` and
`shat_2 + 2^-95 <= sigma_2 <= shat_2 + 2^-91 + 2^-140`, so that
`sigma_1 = 0.571430752324108…`, `sigma_2 = 0.157216648326405…` (15-digit
truncations valid across the brackets) and `1 - sigma_2 =
0.842783351673594…`; with `S_3` the exact `(g, h_1, h_2) <= (50, 50, 50)`
six-fold truncation of `Pr[alpha_3 <= 1]`, `S_3 <= sigma_3 <= S_3 + 5/2^51`,
this bracket lying inside `[0.066220417180682, 0.066220417180685]` (width
exactly `3e-15`, tail allowance `5/2^51 = 2.220446049250313…e-15`), hence the
depth-3 alpha-test pass mass exceeds `0.933779582819315`. Moreover
`N_r := #{x in B_r : x == -1 (mod 2^{r+1})} = F/(2·3^{r+1}) + O(1)`, so the
first-order census to height `H` above the floor grows like
`H^{log_{3/2} 3} = H^{2.7095…}` with smooth-law constant
`3^{log_{3/2} 4} = 4^{log_{3/2} 3} = 42.7847…` per fourfold height step.

The statement is unconditional at the cell (no window hypotheses) and
`m`-free; it consumes L2 (cycle equation, minimum normalization) and L369
(crossing expansion, ones-run lemma, band form / first-order class).

## (b) Checklist verdicts

Canonical failure modes (each: verdict on the statement (A)–(D); then on the
other page surfaces where different):

1. *"almost all" quietly upgraded to "all"* — Statement: **clear**; (D)
   explicitly refuses the Haar-to-finite identification. Proof-page Scope
   paragraph: **found** — "bounded-depth crossing families eventually kill
   every phase" is a universal sentence whose truth is only Haar-a.e.; exact
   witness in Finding F1. The frontmatter statement is not affected.
2. *induction that presupposes termination* — **not applicable**; no
   induction on orbit termination appears (Lemma E's induction is on the
   number of remaining crossings).
3. *probabilistic or averaging heuristics presented as proofs* — **clear**.
   (C)/(D) are exact statements about a Haar measure and are labelled as
   such; the decay-rate and bits-per-crossing readings are explicitly
   excluded from the claim.
4. *circular use of a statement equivalent to Collatz* — **not applicable /
   clear**; the inputs are L2 and L369 and pure algebra.
5. *exceptional sets dropped from density arguments* — **clear** for the
   statement; the card and Theorem D state that a finite-band statement needs
   a cylinder union and per-cylinder endpoint charges. Scope paragraph: see
   item 1.
6. *2-adic conjugacy misuse* — **clear**; the Haar law is used only for Haar
   masses, never transported to integer counts.
7. *finite verification cited as more than base-case coverage* — **clear**;
   the card cites the L718 count only as one finite instance and draws no
   wider conclusion from it (L718 itself is outside the read set, so its
   count is not examined here, see Limits).
8. *convergence of a relaxed/averaged system standing in for the orbit* —
   **clear**; the certificate in (B) is exact integer arithmetic on the
   actual orbit prefix.

Named patterns:

- *Model-class transport instead of entailment* — **not applicable**.
- *Uniformity over an infinite family from finitely many instances* —
  **clear** with a note: the `O(1)` in `N_r` is uniform in `r` (reviewer
  bound `|N_r - F/(2·3^{r+1})| <= 2`, derivation in (c)); (C) is proved for
  all `r` at once; the census exponent is derived, not extrapolated.
- *Extremal claims audited in the claim's own units* — **clear with a
  precision note** (Finding F5): the words "exact per-4x-rung constant"
  describe the smooth law's constant `42.7847…`; the certified census ratios
  per fourfold step are `45.04, 39.82, 45.98, 42.29` (main.py, from L369's
  ladder), i.e. the constant is not an exact census ratio. The card's own
  gloss ("46 is one ladder step") reads it correctly.
- *Consequence sentences are claim surfaces* — attacked one by one:
  (B)'s "hence" — **holds** (derivation (c)); (D)'s "hence sigma_1 = …,
  sigma_2 = …" — **holds** (keeper L6); "hence the depth-3 pass mass exceeds
  0.933779582819315" — **holds** (keeper L3); "so the census grows as
  H^{log_{3/2}3}" — **holds** as leading-order asymptotics (derivation (c),
  F5); card "1/sigma_3 < 15.11" — **holds** (`1/S_3 = 15.1011…`); card
  "product with 46 or 42.78 is greater than one" — **holds**; card "the
  first-jump survival fraction 4/7 + 2.18e-6 is sigma_1" — **holds**
  (`shat_1 - 4/7 = 2.180895…e-6`); Scope "sigma_inf = 0" — **true but not
  proved on the page** (reviewer proof in F1); Scope "kill every phase" —
  **refuted as a universal sentence** (F1).
- *Carry hypotheses actually used by a quantified argument* — **clear** for
  (A)–(D). Lemma B silently uses two hypotheses that are recoverable from
  context but unstated on the page (F4): `E(x) := x·Delta - N <= N q^r`
  (from `x <= b_r`) and `j_nu < K` (implied by `H_nu`).
- *A composition inherits its unproved premises* — **clear**; (B) is
  conditional on `H_nu` and says so; L2 and L369 are cited at their actual
  content (see (e)).
- *Reproducibility notes are claims* — **mostly reproduced, two mismatches**
  (F6): all three expected terminal lines reproduce from frozen bytes;
  `19,530` profiles, `37` instances, `6.4e-13` relative, `20/20` reproduce;
  `--mutate` and both `--control` modes exit 1 as stated. The runtime notes
  "~2 min" (sigma3_exact.py) and "~30 s" (bracket_check.py) did not
  reproduce: 6.6 s and 4.0 s here (overestimates; harmless).
- *Verifier quotations are claims* — **not examined** (Limits): the frozen
  report and keeper legs of "verify pool 10, lot 4" are outside the read set.
  The *mathematics* of the quoted witness type (`r = 2`, `E = K-3`,
  `alpha_1 in (1,2)`, `P_1 - N q^2 < 0`) is independently confirmed in
  Finding F3, so the quotation is at least mathematically consistent.
- *Verdict words spelled in full* — **clear**; the card writes
  "REFUTED-AS-STATED" / "refuted-as-stated" in full.
- *Certified-bracket functions fail loudly* — **clear with a note**:
  sigma3_exact.py's truncation caps are declared and charged to the tail; a
  negative shift in its dyadic accumulators would raise. bracket_check.py's
  `for d in range(1, 200)` is a silent cap, but it is provably unreachable
  for `g <= 120` (`d <= 0.585 (g+1) + 1 < 72`). The reviewer keeper raises
  on inner-scale exhaustion.
- *A harness leg with no failing input is decoration* — **partly found**
  (F7): several author legs are arithmetic identities that cannot fail
  (`2^-93 = 2^-92·2^-1`, the geometric tail sums, `2^-51+2^-50+2^-50 =
  5/2^51`, `display width == 3e-15`, main.py's `46·shat_2 > 1` and
  `327/1024` comparisons). The substantive legs do have failing inputs: the
  author's `thresh_ok` leg applies to 33 of its 37 instances (reviewer
  instrumentation), and the reviewer's `--negative` mode shows a failing
  input for every keeper leg used here.
- *A gate that reads caches instead of re-running* — **clear with one
  gap**: bracket_check.py hard-codes `S_3` and never recomputes it; the link
  "printed `S_3` of sigma3_exact.py equals the hard-coded `S_3`" is not
  checked by any author program. The reviewer checked it (byte-equal
  rationals) and recomputed `S_3` independently (keeper L3).

Two neighbouring disciplines (checked under their home pages):
*overlapping orbits before statistical inference* — **not applicable**: no
sampled orbit statistics enter the statement; (C)/(D) are exact Haar
computations and the Monte-Carlo readings are excluded from the claim.
*Match each check to its actual coverage* — **applied throughout**: the
computational legs cover exactly the finite truncations plus proved tails;
Lemma E's numerical values have no admitted source (F2).

## (c) Weakest steps, re-derived

**W1 — Lemma B's kill inequality and its two silent hypotheses.** From
`2^{j} 3^{K-j} = 3^K q^j = 3^K q^r q^{E}` with `E = j - r`, and
`3^K q^r = 2^K (3/2)^{K-r}`,
`P_nu = 2^K (3/2)^{K-r} alpha_nu - 2^K beta_nu` and
`N q^r = 2^K (3/2)^{K-r} - 2^K q^r`, whence the displayed identity. If
`alpha_nu > 1`: all `E_i <= E_nu`, so `alpha_nu` has denominator dividing
`3^{E_nu}` and `alpha_nu - 1 >= 3^{-E_nu}`; `H_nu` gives
`(3/2)^{K-r} 3^{-E_nu} >= 2^{D_nu} - 1 = beta_nu > beta_nu - q^r`, so
`P_nu - N q^r > 0` (strict). For this to exclude `x` one needs (i)
`S(w) - N >= P_nu` where `S(w) = x·Delta` is the L2 cycle sum of a cycle
minimum `x` with word `w`, and (ii) `x·Delta - N <= N q^r`. (ii) follows from
`x <= b_r <= F(1+q^r)`. (i) follows from L369's crossing-time expansion:
`S(w) - N = sum_{t>=1, s_t<K} 2^{t-1} G(s_t)`, and grouping the levels
`t in (D_{i-1}, D_i]` at the same crossing position `j_i` gives
`sum_i (2^{D_i} - 2^{D_{i-1}}) G(j_i)`, all terms positive for `j_i < K`;
`P_nu` is its first `nu` terms, and `H_nu` forces
`3^{E_nu} <= (3/2)^{K-r}`, hence `E_nu < K - r`, hence `j_nu < K`. The
ones-run lemma (`x = 2^s u - 1`, `u` odd, gives `x_j = 2^{s-j} 3^j u - 1` for
`j < s` and `a_s = 1 + v_2(3^s u - 1)`) fixes `j_1 = s`,
`delta_1 = v_2(3^s u - 1)`. Neither `N` (used in (B)) nor `E(x)` (used in
the proof) is defined where it is used (F4); both are recoverable.

**W2 — the phase law (C).** `v` Haar on `Z_2` gives `g = v_2(v) ~ Geom_0`
and, conditionally on `g`, `u = v/2^g` Haar on the units `1 + 2Z_2`.
Multiplication by the unit `3^s` is a Haar-preserving bijection of the
units, so `3^s u - 1` is Haar on `2Z_2`, whence `delta_1 = v_2(3^s u - 1)
~ Geom_1` and `y_1 = (3^s u - 1)/2^{delta_1}` is again Haar on the units,
independent of `(g, delta_1)`; `h_1 = v_2(y_1 + 1) ~ Geom_1` with the
quotient Haar on the units; iterate. Independence holds because each new
variable is a function of a fresh Haar unit independent of all earlier
valuations. The law is `r`-free because `3^s` is a unit for every `s`.
Reviewer census check: on `v in [1, 2^16)` with `r = 3` the exact count of
each determined triple `(g, delta_1, h_1) = (a, b, c)` equals
`2^{16-(a+1)-b-c}` (455 triples; keeper L12).

**W3 — the truncation tails of (D) and the band law.** Depth 1: the omitted
mass is `sum_{g>=91} 2^{-(g+1)} · Pr[·|g] <= 2^-91`, and the single omitted
cylinder `(g,d) = (91,1)` survives (`q^92 <= 1`) with mass `2^-93`. Depth 2:
omitted mass `<= P(g >= 91) + P(h_1 >= 141) = 2^-91 + 2^-140`; the cylinder
`(91,1,1,1)` survives (`alpha_2 = q^92 + 2 q^93 < 1`) with mass `2^-95`.
Depth 3 at caps `(50,50,50)`: `P(g>50) + P(h_1>50) + P(h_2>50) = 2^-51 +
2^-50 + 2^-50 = 5/2^51`, and the truncated sum is a lower bound since all
terms are nonnegative. Ties `alpha_nu = 1` never occur (the integer
residuals `3^{E_i}(1 - alpha_i)` are odd), so `<=` versus `<` is immaterial
— which also means such a mutation is *not* a discriminating negative case;
the keeper uses other mutations. Band law: `b_r - b_{r+1} = F q^r (1-q) +
theta`, `|theta| < 1`, and a residue class mod `2^{r+1}` meets an interval
of length `l` in `l/2^{r+1} + theta'`, `|theta'| <= 1`, so
`|N_r - F/(2·3^{r+1})| < 1 + 2^{-(r+1)} <= 2` uniformly. Summing bands
with `F q^r <= H` gives the leading term `(F/4)(H/F)^{log_{3/2} 3}`; the
partial top band and the `O(1)` per band explain why the certified ladder
ratios fluctuate around `42.78`.

## (d) Strongest attack

The most consequential hypothesis is the threshold event `H_nu` in (B): the
pre-repair page asserted the kill from `alpha_nu > 1` alone, and the repaired
statement's value rests on `H_nu` being exactly the missing hypothesis —
neither too weak (a false kill) nor vacuous. The attack was two-sided.

*Falsify the kill.* Reviewer code walked real odd-map orbits of first-order
candidates at 58 small cells `(k, a = bitlength(3^k))`, bands `r = 1..k-9`,
depths `nu = 1, 2, 3` (72 exact instances; the author tests depth 2 only),
verifying the identity, the telescope, and `alpha_nu > 1 & H_nu => P_nu >
N q^r >= x·Delta - N` on all 50 applicable instances. Analytically the
inequality chain is strict with margin at least
`2^K [ (3/2)^{K-r} 3^{-E_nu} - (2^{D_nu} - 1) + q^r ] > 2^K q^r`, so no
instance can fail it; the search found none. Attack failed.

*Show `H_nu` is not vacuous and is needed.* If `H_nu` were dropped the
statement would be false: at every cell, the depth-one cylinder `r = 2`,
`j_1 = K-1` (`E_1 = K-3`), `delta_1 = d` with `d` the least integer such
that `(2^d - 1) 2^{K-3} > 3^{K-3}` has `alpha_1 in (1, 2)` and, by the
identity, `P_1 - N q^2 = 2^K [ (2^d - 1)/2 + 4/9 - (3/2)^{K-2} ] < 0`
because `2^d <= 2 (3/2)^{K-3}`. Exact check at `k = 6..59`; at the corner
cell `d = floor((K-3) log_2(3/2)) + 1 = 120287136981023372108` with
`frac((K-3) log_2 (3/2)) = 0.245112…` (80-digit `Decimal`), so both
inequalities hold with astronomically large margins (keeper L9c). This
cylinder has positive Haar mass `2^{-(K-2)} 2^{-d}` in the class
`-1 mod 8` but contains no integer of band 2 (its modulus `2^{K-1}` dwarfs
the band), which is exactly why (D) refuses to identify Haar mass with a
finite count. The repaired conditional form therefore survives: the
hypothesis is necessary in general and, on the instances where it holds,
the kill is proved. Attack failed.

## (e) Dependencies

Derived from the frozen statement and proof, including consequence prose:

| row | how consumed | frozen card | ledger at verdict filing |
| --- | --- | --- | --- |
| L2 | cycle equation `x·Delta = S(w)`, minimum normalization (odd minimum, `q_1 = 0`), used in W1 (i)–(ii) | status proved, tier 2, `Collatz.L2.claim` | proved, tier 2, no `standing: stale` |
| L369 | crossing-time expansion (proof §2), ones-run lemma (§3), first-order class and band form (§4), `floor(F) = 11235001691093021257301` (§7), census ladder `332 … 85728330448803` (§4, consumed by main.py) | status proved, tier 1 | proved, tier 1, no `standing: stale` |

Ledger read: branch `main.rehearsal3_corner_programme` resolved to
`345444af43d907a6f5046a83cb12d469b1a6ff90` (identical to the pin); only the
rows `L2`, `L369`, `L620` of `collatz/lemmas.md` at that revision were read
(`git show 345444af…:collatz/lemmas.md | grep '^| L2 |'`, etc.). Those rows carry
no `standing: stale` mark and the admitted material records no pending grade
for them, so current and prospective readings coincide. Both load-bearing dependencies stand at tier >= 1 without a stale
mark. **(e) is satisfied for (A)–(D).**

Rows mentioned on the page but not consumed as premises: L718 and L719
(context sentences; outside the read set, not examined), L371 (convention
remark in L369). Not an (e) dependency, but a provenance defect: the count
`537,027,836,109` used by main.py as "L369 band form, r = 20" and by the
card as "L369's certified r = 20 count" does not occur in the frozen L369
card or proof (Finding F8); the value itself is confirmed independently.

## Findings

**F1 — Scope paragraph: universal gloss of an almost-everywhere fact
(canonical mode 1; consequence sentence).** The proof page ends: "In
particular `sigma_inf = 0`: bounded-depth crossing families eventually kill
every phase". (i) `sigma_inf := lim_nu Pr[alpha_nu <= 1] = 0` is *true* but
*not proved on the page*. Reviewer proof: `log_2 alpha_nu >= log_2` of the
last term `>= D_{nu-1} - E_nu log_2(3/2)`; with `h_0 := 1+g`, the sequence
`(h_0, delta_1, h_1, delta_2, …)` is i.i.d. `Geom_1` by (C), so by the
strong law `D_{nu-1}/nu -> 2` and `E_nu/nu -> 2`, giving
`D_{nu-1} - 0.585 E_nu -> +infinity` a.s.; hence `alpha_nu -> infinity`
a.s. and `Pr[alpha_nu <= 1 for all nu] = 0`. (ii) "kill every phase" is
*false* as a universal statement. Exact witness: in the class
`-1 mod 2^6` (`r = 5`) the 2-adic phase with `g = 3` and letter word
`1^8 2 (1 1 2)^infinity` (every `delta_i = 1`, every `h_i = 3`) has
`alpha_nu = q^4 sum_{i<nu} (2 q^3)^i < q^4 · 27/11 = 16/33` for all `nu`,
so no depth ever kills it. The keeper constructs its residue mod `2^300`,

    x = 683330437253992713812460269587383371147081927791665857863975284794024902901032016415181311  (mod 2^300)

and verifies `alpha_70 = 0.48484848…` with all 70
determined crossings of the stated form. (A second witness is `x = -1 in
Z_2`, which has no crossing at all.) The set of such phases has Haar
measure zero, so the a.e. reading — which the author's own next clause "a
density statement, never a genre closure" intends — is correct. Status of
the surface: **refuted-as-stated** as a universal sentence, **true** in the
a.e. reading; the frontmatter statement (A)–(D) is unaffected.

**F2 — Lemma E's numerical values have no admitted source (missing
source; reproducibility claim not reproducible).** The proof page's
corollary reports `sigma_3 >= 0.066215276111`, `sigma_4 >= 0.033544503758`,
`sigma_10 >= 0.002481310878`, `sigma_20 >= 0.000090280088` and "grid slack
<= 3.9e-11" as outputs of a monotone bucketing DP; the card's Standing and
Roadmap repeat `sigma_4 >= 0.033544504`, `sigma_20 >= 9.028e-5` and tick
the item as done. None of the three admitted programs computes this DP;
sigma3_exact.py only hard-codes `dp3 = 0.066215276111` and checks
`dp3 <= s3_hi`. The monotonicity lemma itself is correct (induction on the
remaining crossings: raising `S` only switches indicators on and raises the
next `S`; raising `M` only switches them off, lowers the next `S` and raises
the next `M`), and the rounding directions (term and `M` up, `S` down,
pruned mass dropped) do yield a lower bound. The inequality
`sigma_3 >= 0.066215276111` is *true* (it follows from `S_3 =
0.066220417180682… > 0.066215276111`), but as "the DP's value" it and the
`nu >= 4` bounds are **unverified: source missing**. These numbers are not
part of the frontmatter statement; the card says so. The Roadmap's ticked
item and Standing's "rigorous lower bounds … exist by Lemma E" are
unsupported by the admitted bytes. The commission did not authorize a new
sigma_4 computation; none was attempted.

**F3 — The described historic witness type is mathematically sound
(independently re-derived).** Without reading the pool-10 report, the
reviewer derived that at `r = 2`, `E_1 = K-3`, the least `d` with
`alpha_1 > 1` gives `alpha_1 in (1, 2)` and `P_1 - N q^2 < 0` (section (d)),
matching the card's description "`r = 2`, `E = K-3`, `alpha_1 in (1,2)` with
`P_1 - N q^2 < 0`" and the proof page's "`E ≈ 2.06·10^20`"
(`K - 3 = 2.056…·10^20`). This confirms the mathematical content of that
sentence; the *quotation* of the verdict itself remains unexamined (Limits).

**F4 — Notational gaps in the statement and proof (presentation, not
error).** (i) The symbol `N` is used in (B) but defined only on the proof
page (`N = 3^K - 2^K`, the numerator of `F`). (ii) The proof's kill line
"`P_nu > N q^r >= E(x)`" uses an undefined `E(x)`; the intended quantity is
`x·Delta - N = S(w) - N`, bounded by `N q^r` via `x <= b_r`. (iii) `tau_nu`
depends on `r` through `H_nu` but carries no `r` index; the card body notes
the dependence. (iv) The statement's `S_3` is "the direct six-fold
truncation" without naming its caps `(50, 50, 50)`; the caps are recoverable
only from the tail `5/2^51` or the code. None affects truth.

**F5 — "exact per-4x-rung constant" (extremal claim in own units).** The
constant `3^{log_{3/2} 4} = 42.7847…` is exact for the smooth law
`(F/4)(H/F)^{log_{3/2} 3}`; the actual certified census ratios per fourfold
height step are `45.04, 39.82, 45.98` and `42.29` (geometric mean over two
steps), so no *census* ratio equals the constant. The sentence is true of
the law and misleading if read of the counts; the card's gloss is correct.
No refutation.

**F6 — Reproduction assertions.** Reproduced from frozen bytes: main.py
`ALL CHECKS PASSED` (0.70 s), `19530` profiles, `37` instances, `6.36e-13`
relative agreement (card: `6.4e-13`); sigma3_exact.py `RESULT: ALL CHECKS
PASSED` and `--mutate` exit 1 (`ANCHOR-dmax`, `ANCHOR-sigma1` flip);
bracket_check.py `RESULT: PASS (20/20 checks)`, `--control skip-survivor`
and `--control unsafe-width` exit 1 with `CONTROL_FLIPPED`. The printed
rationals `shat_1`, `shat_2` are byte-identical across main.py and
sigma3_exact.py and equal bracket_check.py's constants; sigma3_exact.py's
printed `S_3` equals bracket_check.py's hard-coded `S_3`. Not reproduced:
"~2 min" (6.6 s) and "~30 s" (4.0 s) — overestimates.

**F7 — Decorative harness legs.** bracket_check.py legs 4 (`2^-93 =
2^-92·2^-1`), 5 (`g_tail_exact`), 8, 9 (`h_tail_exact`), 17 (`5/2^51`
identity), 18 (`width == 3e-15`) and main.py's `46·shat_2 > 1` and
`1 - shat_2 > 1 - shat_1 + 327/1024` cannot fail on any wrong mathematics;
they are arithmetic identities or arbitrary comparisons. The count "20/20"
therefore overstates substantive coverage (about 13 substantive legs). The
substantive legs (re-derivations of `shat_1`, `shat_2`, survivors, finer
truncations inside brackets, displays, `S_3` containment) do carry content.

**F8 — Provenance of the r = 20 count.** The card ("L369's certified r = 20
count") and main.py (`BAND20_COUNT = 537_027_836_109  # L369 band form,
r = 20`) attribute the count to L369, but the frozen L369 card and proof
contain no band-20 count (their ladder is per slice height). The card
elsewhere attributes the same number to L718. Reviewer check from
`floor(F) = 11235001691093021257301` alone: for every `F` in
`[floor F, floor F + 1)` the edges `b_20`, `b_21` and the class count give
`N_20 = 537027836109` uniquely (keeper L8). The number is right; the
attribution is unsupported by the admitted bytes (boundary finding for the
operator).

**F9 — Unchecked programmatic link (harness gap, closed by the reviewer).**
No author program compares sigma3_exact.py's computed `S_3` with
bracket_check.py's hard-coded `S_3`; the display containment in
bracket_check.py therefore rested on a manual diff. The reviewer confirmed
the equality and recomputed `S_3` by a different route (keeper L3).

## Reviewer computations (keeper legs) and their failing inputs

Route differences from the author's engines are listed in the keeper's
docstring. Legs and results (`keeper_runs/keeper_full.stdout`):

| leg | content | result | input that makes it fail (`--negative`) |
| --- | --- | --- | --- |
| L1, L2 | `shat_1` (g<=90), `shat_2` (90,140) by exact `Fraction` slack/multiplier, explicit `d` loop and doubling caps — equal to author rationals | PASS (exact equality) | `P(h=k) = 2^-(k+1)` law (flips) |
| L3 | `S_3` at (50,50,50) by integer route with cap `(R + 2^sh).bit_length() - 1 - sh`; tail `5/2^51`; display containment; `1/S_3 < 15.11`; pass mass `>= 0.933779582819315`; `S_3 - 0.066215276111 in (5.141e-6, 5.142e-6)`; `S_3 + tail < shat_2 < shat_1` | PASS: `S_3` byte-equal to the author's rational; `1/S_3 = 15.101083`; `S_3 - 0.066215276111 = 5.1411e-6` | `R.bit_length()` cap (flips); width `2.2e-15` (flips) |
| L4 | nested bracket: `S_3(40,40,40) <= S_3 <= S_3(40,40,40) + tail(40)` | PASS: gap `1.116e-12 <= 2.274e-12` | `g`-only tail (flips) |
| L5 | pure-`Fraction` explicit-`f` six-fold sum at (20,20,20) equals the integer route; nested inside the (50,50,50) bracket | PASS: exact equality; gap to `S_3` `1.167e-6` within `tail(20) = 2^-21 + 2^-19` | `R.bit_length()` cap (flips) |
| L6 | 15-digit truncations across both brackets; `1 - sigma_2` display; `shat_1 - 4/7 in (2.180895e-6, 2.180896e-6)`; old displays `…109`/`…406` rejected | PASS | (displays are two-sided; the old displays are the failing inputs) |
| L7 | survivors `(91,1)`, `(91,1,1,1)`, masses; finer truncations `g<=105`, `(100,150)` inside brackets | PASS | dead cylinder `(0,2)` as "survivor" (flips) |
| L8 | `N_20` from `floor(F)` alone over all `F` in `[floor F, floor F+1)` | PASS, `{537027836109}` | — (a different `floor(F)` changes it) |
| L9a–c | part (B) on 72 real orbit instances, depths 1–3; 50 applicable kills; `H`-necessity cylinders exact at k=6..59 and at the corner cell | PASS | `H`-free kill claim on the cylinders (flips) |
| L10 | Scope witness phase (F1), residue mod `2^300`, 70 crossings | PASS | — (constructive) |
| L11 | telescope on 2000 random profiles, jumps < 40 | PASS | — |
| L12 | exact residue census of `(g, delta_1, h_1)` mod `2^16` | PASS (455 triples) | wrong joint law (flips) |

Author-leg instrumentation (scratch, not a keeper): of main.py's 37
instances, 35 have `alpha_2 > 1` and 33 satisfy the threshold antecedent, so
the `thresh_ok` leg is not decorative.

## Limits

- Not examined (outside the commissioned read set): the card's
  characterizations of the pool-10 lot-4 verdict as *quotations* of that
  report; the sentences about L718 (`452598119648 of 537027836109` fire) and
  L719; the `verification_record` page; all research-door measurements
  (`4.39` bits, `c in [0.21, 0.47]`, `rho = 0.863744`) which the card
  excludes from the claim.
- Lemma E's numerical bounds: unverifiable here (F2); no DP source among the
  admitted files, and no new sigma_4 computation was authorized.
- `sigma_3` was reproduced by two integer routes with different cap
  primitives and by a pure-`Fraction` explicit route at reduced caps; a
  pure-`Fraction` route at the full caps was not run (cost).
- The keeper reached its delivered form after two reviewer-side bug fixes
  (documented in `keeper_runs/README.md`); no subject-facing result changed.
- Nothing here is a tier assertion; the verdict below is the reviewer's,
  grading is G3's.

## Verdict

- **Frontmatter statement (A)–(D), including the band-population and
  census-growth sentences: refutation-failed.** Every attack on the
  algebra, the phase law, the brackets, the displays, the census law and
  the consequence sentences failed; the conditional certificate's
  hypothesis `H_nu` (with `alpha_nu > 1`) is proved sufficient for the kill
  and cannot be dropped (section (d)): kills without it do occur on
  instances, but the unconditional form is false on exhibited cylinders.
  Presentation gaps F4 and the precision note F5 are recorded; they do not
  falsify any clause.
- **Proof page, Scope paragraph, sentence "eventually kill every phase":
  refuted-as-stated** as a universal sentence (witness in F1); the intended
  almost-everywhere statement and `sigma_inf = 0` are true, the latter
  unproved on the page (reviewer proof supplied).
- **Proof page, Lemma E corollary values and the card's Standing/Roadmap
  repetitions of them: unverified — source missing.** Not a disproof; the
  depth-3 inequality is true by the reviewer's `S_3`; the `nu >= 4` values
  have no admitted evidence. Under the standard this leaves those numerical
  sentences as author-recorded assertions without reproducible support.
- **Card reproduction sentences:** reproduced except the two runtime notes
  (F6); the r = 20 count is correct but misattributed to L369 (F8).

## Rerun

From an ordinary clone at `345444af43d907a6f5046a83cb12d469b1a6ff90`:

```sh
cd collatz/theory/g0_cycles/L620_corner_crossing_survival_density/evidence
python3 -I -S main.py                       # ALL CHECKS PASSED, ~1 s
python3 -I -S sigma3_exact.py               # RESULT: ALL CHECKS PASSED, ~7 s
python3 -I -S sigma3_exact.py --mutate      # exit 1
python3 -I -S bracket_check.py              # RESULT: PASS (20/20 checks), ~4 s
python3 -I -S bracket_check.py --control skip-survivor   # exit 1
python3 -I -S bracket_check.py --control unsafe-width    # exit 1
```

Reviewer keeper (any directory; stdlib only; Python >= 3.9):

```sh
python3 -I -S keepers/v3_keeper.py             # V3 KEEPER RESULT: ALL LEGS PASSED
python3 -I -S keepers/v3_keeper.py --negative  # NEGATIVE RESULT: ALL MUTATIONS FLIPPED
python3 -I -S keepers/v3_keeper.py --quick     # skips depth-3 legs, ~5 s
```

Expected wall time for the full keeper is recorded in
`keeper_runs/keeper_full.time`. Every constant the keeper compares against
is copied from the frozen bytes and named in its source.

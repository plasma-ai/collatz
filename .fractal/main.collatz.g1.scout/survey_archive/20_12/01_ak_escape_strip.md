# 20.12 deep survey 01 — the Amou–Katsurada retrieval and the escape-strip verdict

Tier-0 language law: everything below is a LEAD, never a claim of record. No
tier is asserted except by citing a live row of `math/lemmas.md` (rows read
this run: L527 open; L577 proved tier 1; L601 proved tier 0; L591 proved
tier 0). Frozen pages (`tschakaloff_ramp_seed_irrationality`,
`vw_measure_dividend`, etc.) are cited, never edited. This file is the
survey's only output.

**One-line verdict (task item 4): (c) NO printed coverage of any sub-region
of the escape strip** `1 ≤ h, h/c ≤ θ* = 0.2375013…` — with the nearest miss
identified exactly (three independent prints whose windows terminate ON the
strip's boundary), the blocking hypothesis of every candidate lane named
verbatim, and two live repair lanes extracted from the method residue (task
item 5), one of which rests on a printed archimedean window that already
overlaps the strip's parameter band in the raw coordinate.

---

## 0. Conventions and the strip in three coordinates

Corridor modulus (frozen ramp lead, growing-gap extension): `q = 3^c/2^{c+h}`,
integers `c ≥ 1, h ≥ 1`; value completion `Q₂` (`|q|₂ = 2^{c+h} > 1`); pair of
points `α₁ = ρ = 2^{d₀+g₀}/3^{d₀}`, `α₂ = ρ·2^{−h}` (`α₁/α₂ = 2^h ∉ q^Z`);
target linear form = R1(a)'s 3-term integer form in `1, f_q(α₁), f_q(α₂)`.
Throughout the corridor (`h/c < log₂3 − 1`) the height is `H(q) = 3^c` and
`|q|_∞ > 1` — **q is big at TWO places (2 and ∞) at once**; this fact turns
out to be load-bearing (§5.4).

Coordinate dictionary (all equivalent, used by different papers):

| coordinate | definition | strip `1 ≤ h, h/c ≤ θ*` |
|---|---|---|
| VW-γ (VW 1989/1991) | `γ = 1 + log|s|₂/log H(q) = 1 − (c+h)log2/(c·log3)` | `γ ∈ (Γ(2,0), 0.36907)`, `Γ(2,0) = (5−√17)/4 = 0.219224…` |
| λ (AMV 2007, AKV 2001) | `λ = log H(q)/log‖q‖_v`, `‖q_AMV‖₂ < 1` convention; `γ = 1 − 1/|λ|` | `|λ| ∈ [(√17+1)/4, log₂3) = [1.280776…, 1.584962…)` |
| raw leak `logσ/logρ` (`q = ρ/σ` coprime, ρ = 3^c, σ = 2^{c+h}) | `(1+h/c)/log₂3` | `∈ (0.630930, 0.780776]` |

The strip's h/c-infimum 0 (approached by `h = 1, c → ∞`) maps to the
constant-gap value `γ = 1 − 1/log₂3 = 0.36907…`, strictly BELOW the one-point
threshold `Γ(1,0) = (3−√5)/2 = 0.381966…`: **the entire strip lies inside the
one-point window; its whole cost is the second point.** This is why every
verdict below turns on the two-point (m = 2) instantiation.

---

## 1. Retrieval ledger (what was obtained, what was not, with trails)

### Obtained in full text this run

- **AMV 2007** — M. Amou, T. Matala-aho, K. Väänänen, *On
  Siegel–Shidlovskii's theory for q-difference equations*, Acta Arith. 127.4
  (2007) 309–335, DOI 10.4064/aa127-4-2. Fetched as PDF (27 pp) from the
  IMPAN bronze-OA URL
  `https://www.impan.pl/shop/publication/transaction/download/product/83675?download.pdf`
  (the `/shop/en/...` variant recorded on the frozen ramp lead's literature
  page returned HTTP 502 this run; the variant without `/en/` returned 200).
  Text extracted with `pdftotext -layout`; theorem transcriptions below are
  from this extraction.
- **Rochev, arXiv:1102.2014v1** (*Linear independence measures for values of
  certain q-series*, 11 pp; journal companion of the Izvestiya line). arXiv
  PDF fetched, 200.
- **Rochev, arXiv:1006.5413v1** (*New linear independence measures for values
  of q-hypergeometric series*, 8 pp). arXiv PDF fetched, 200.
- **KRVZ 2009** — C. Krattenthaler, I. Rochev, K. Väänänen, W. Zudilin, *On
  the non-quadraticity of values of the q-exponential function and related
  q-series*, arXiv:0812.2921v1 (25 pp; = Acta Arith. 136 (2009) 243–269 per
  Zbl 1232.11080 lineage). arXiv PDF fetched, 200.
- **Väänänen 2009 survey** (RIMS Kokyuroku 1665, 47–59) — already an in-tree
  asset of the frozen ramp lead
  (`.../tschakaloff_ramp_seed_irrationality/evidence/assets/literature/vaananen_2009_survey.txt`);
  read in full. Used as the cluster map; two sentences from it are quoted
  below as survey-provenance evidence.

### UNOBTAINED, with attempt trails

- **Amou–Katsurada I** — *Irrationality Results for Values of Generalized
  Tschakaloff Series*, J. Number Theory **77**, No. 1 (1999) 155–169, DOI
  10.1006/jnth.1999.2376 (exact title/volume/pages confirmed via zbMATH
  0929.11020 and the Keio Research Portal). Full text UNOBTAINED. Trail:
  (1) ScienceDirect article page and the `/pdfft?isDTMRedir=true&download=true`
  PDF URL: HTTP 403 both (bot-blocked; the returned body is the block page);
  (2) OpenAlex `works/doi:10.1006/jnth.1999.2376`: `oa_status: closed`, no OA
  location; (3) Semantic Scholar API: DOI not indexed ("Paper ... not
  found"); (4) Keio `elsevierpure` publication page: fetched 200, abstract
  only, no repository file; (5) `scholar.archive.org` search: 200 but a 4 KB
  JS shell, no results surfaced; (6) Gunma University repository
  (`gair.media.gunma-u.ac.jp`): connection failed (HTTP 000); (7) CiNii
  OpenSearch: metadata records only. Statement coverage below therefore
  rests on Loxton's zbMATH review (Zbl 0929.11020, fetched via the open
  zbMATH REST API `api.zbmath.org`) plus the Keio-hosted author abstract —
  both transcribed verbatim in §2.1 with provenance flags.
- **Amou–Katsurada II** — *Irrationality results for values of generalized
  Tschakaloff series II*, J. Number Theory **104**, No. 1 (2004) 132–155,
  DOI 10.1016/S0022-314X(03)00143-4. Full text UNOBTAINED. Trail: same
  ScienceDirect 403 (article page and pdfft); OpenAlex: closed; Semantic
  Scholar: indexed, `openAccessPdf.status: BRONZE` but the URL is the
  publisher DOI, i.e. the same blocked ScienceDirect endpoint. Statement
  coverage rests on Hančl's zbMATH review (Zbl 1077.11053), which carries
  Theorems 1–3 with full hypothesis sets; transcribed verbatim in §2.2 with
  the review's two visible typos flagged.
- **Rochev, Izv. Math. 75:1 (2011) 177–221** (*On linear independence of
  values of certain q-series*; Zbl 1220.11089). UNOBTAINED. Trail: not on
  arXiv (arXiv API sweep of all Rochev math.NT items returns only
  0811.1547, 0812.2921, 1006.5413, 1102.2014); mathnet.ru person page and
  the Izvestiya 75:1 TOC page fetched (200) but the TOC HTML surfaced no
  Rochev entry under either encoding (windows-1251 decoded and searched);
  the Turpion/IOP DOI 10.1070/IM2011v075n01ABEH002531 is paywalled.
  Review-scoped only (§2.7). **This is the one unresolved retrieval with
  genuine strip potential — named as lead L-2.**
- **Sankilampi–Väänänen 2007** — *On the values of Heine series at algebraic
  points*, Result. Math. 50 (2007) 141–153, DOI 10.1007/s00025-006-0240-2.
  Full text not fetched (Springer paywall; no OA location on OpenAlex).
  Wallisser's zbMATH review (Zbl 1206.11089) carries the complete threshold
  formula (the M/M̃ display) — transcribed and instantiated in §3.3; this is
  enough for the strip verdict because the instantiated threshold agrees
  exactly with two independently obtained prints.
- **Koivula–Sankilampi–Väänänen 2006** (JP J. Algebra Number Theory Appl. 6,
  85–101). UNOBTAINED (the frozen literature page already recorded the same
  outcome; the pphmj abstract page carries a summary only). Scoped by the
  2009 survey sentence quoted in §2.8: it sits in the "nearly an integer"
  window family.
- **VW 1991** (J. Number Theory 39, 225–236, DOI
  10.1016/0022-314X(91)90045-D): full text not fetched (same Elsevier
  block; not re-attempted beyond the ledger above since the threshold
  question is settled by Philippon's review, §2.4 — the vw_measure_dividend
  route's named debt of fetching it for the D = 2 measure EXPONENT remains
  open and untouched by this survey, per scope bound).

zbMATH note: the zbMATH website is Cloudflare-blocked for this agent, but
the documented REST API (`api.zbmath.org/v1/document/_search`) is open and
returned full review texts; all "review" quotations below came through it.

---

## 2. Verbatim transcriptions (task item 2), with the four kill-checks per theorem

Kill-check key: **[COEF]** coefficient class, **[Q]** class of q, **[PLACE]**
completion of the values, **[STR]** measure strength.

### 2.1 Amou–Katsurada I (JNT 77 (1999) 155–169) — via Loxton's review (Zbl 0929.11020) + Keio abstract

Review, verbatim: "The series of the title takes the shape
`f(x) = Σ_{n≥0} (s_n u_0 u_1…u_n)/(t_n v_0 v_1…v_n) · x^n/q^{n(n+1)/2}`,
where `s_n, t_n, u_n, v_n` are sequences of non-zero integers restricted in
absolute value by `exp(c n^δ)` with `0 < δ < 1/4` and `c > 0`. The main
result states that if `α` is a non-zero real number and `q` is an integer
with `|q| ≥ 2`, then `f(α)` is irrational and has a measure of irrationality
satisfying `|f(α) − M/N| > exp{−c₁(log N)^{8/5}}` ... The proof follows
closely Mahler's method in transcendental number theory. It exploits the
functional equations connecting `f(qx)` and `f(x)`."

Keio author abstract, verbatim fragment: "prove the irrationality results
for the values of (1.3) at rational points … One of the essential tools in
the proof is a variant of Mahler's transcendence method, due to J. H. Loxton
and A. J. van der Poorten (1977…)."

**[COEF]** four integer sequences bounded by `exp(cn^δ)`, `δ < 1/4` —
genuinely beyond constant coefficients. **[Q]** `q ∈ Z, |q| ≥ 2` — printed
in the theorem. **[PLACE]** archimedean (`α` real, `M/N` rational
approximation of a real value); no place-transfer stated anywhere in the
review or abstract. **[STR]** effective, but sub-polynomial:
`exp{−c₁(log N)^{8/5}}` (no finite irrationality exponent μ).

### 2.2 Amou–Katsurada II (JNT 104 (2004) 132–155) — via Hančl's review (Zbl 1077.11053)

Verbatim (review typos flagged inline):

- "**Theorem 1:** Let `q` be an integer with `|q| ≥ 2`. Assume that
  `δ, η, c₀` are constants with `0 < δ < 1`, `0 ≤ η < min(1/2, 1−δ)`,
  `0 < c₀`. Suppose that `{s_n}, {t_n}, {u_n}, {v_n}` are sequences of
  positive integers such that `|s_n|, |t_n|, |v_n| ≤ exp(c₀ n^δ)`,
  `|u_n| ≤ exp(c₀ n^n)` [reviewer's typo; by symmetry with the lcm line the
  intended bound is `exp(c₀ n^η)` — full-text check owed],
  `lcm(t₀, t₁, …, t_n) ≤ exp(c₀ n^{1+η})`. Then for every `α ∈ Q` the number
  `f(α) = Σ (s_n u₀…u_n)/(t_n v₀…v_n) · α^n/q^{n(n+1)/2}` is irrational."
- "**Theorem 2:** Let `q` be an integer with `|q| ≥ 2` and `c₀ > 0`. Suppose
  `{s_n}, {t_n}, {u_n}, {v_n}` are sequences of nonzero integers such that
  `|s_n|, |t_n|, |v_n| ≤ exp(0(n))` [the review prints `0(n)`; whether this
  is `o(n)` or `O(n)` is an unresolved seam — decisive for §5.2 — and is the
  first thing the full text must settle], `|u_n| ≤ exp(c₀)`,
  `lcm(t₀,…,t_n) ≤ exp(c₀ n)`. Then for every `α ∈ Q` the number `f(α)` is
  irrational."
- "**Theorem 3:** Let `m ≥ 2`, `q ∈ Z, |q| ≥ 2` … sequences
  `{s_{n,j}}, {t_{n,j}} (j = 1…m), {u_n}, {v_n}` of nonzero integers with
  `|s_{n,j}|, |t_{n,j}|, |v_n| ≤ exp(c₀ n^γ)`, `|u_n| ≤ exp(c₀)`,
  `lcm(t₀,…,t_n) ≤ exp(c₀ n)`. Let `α_j` be rational numbers such that
  `|α_i|/|α_j| ≠ |q|^k` for `i ≠ j`, `k ∈ Z`. Then the numbers `f(α_j)`
  `(j = 1…m)` are linearly independent over the rational numbers."
- "Theorems 1 and 3 include also lower estimations. The proofs … are based
  on the Padé-type approximation." (Abstract, via the search snippet: Thm 2
  is the "'limiting' situation, at the cost of losing a quantitative
  aspect".)

**[COEF]** up to `exp(c₀n^δ), δ < 1` quantitatively, and a linear-exponent
"limiting" class in Thm 2 — the widest printed coefficient class in the
entire cluster. **[Q]** `q ∈ Z, |q| ≥ 2` in all three theorems. **[PLACE]**
archimedean (values of the real series at rational points; linear
independence over Q inside R). **[STR]** Thm 1/3 quantitative (form not
visible in the review), Thm 2 qualitative.

### 2.3 AMV 2007 (obtained; Acta Arith. 127) — Theorem 5.1, verbatim from the fetched PDF

Setting (5.1): "`z^s y(qz) = a(z)Cy(z) + b(z)`, where `s ∈ Z₊`,
`C ∈ GL(m,K)`, `a(z) ∈ K[z]` satisfies `a(0) ≠ 0` and `t := deg a(z) ≤ s`."
Place data: "From now on we assume that `v` is a place of `K` and `q ∈ K*`
is such that `‖q‖_v < 1` (implying λ ≤ −1)" with
`l = l_q = log H(q)/log ‖q‖_v` [the text's `l`; Theorem 5.1's `λ`].
Window machinery: "we choose `0 < δ < 1`, and define
`A(τ) = sτ²/2 + mτ + K`, `B(τ) = sτ²/2 + (m+1−δ)τ`, where
`K = m²/2 + ((m+1−δ)³ − m³)/(6δ)`. Let `μ = μ(̺₀) = B(̺₀)/(B(̺₀) + λA(̺₀))`
(5.2), where `̺₀` is the positive solution of (5.3)
`s(1−δ)̺² + (s(1−δ)δm − 2sK)̺ − (sδm + 2(m+1−δ))K = 0`."

"**Theorem 5.1.** Assume that the functions `1, f₁(z), …, f_m(z)` are
linearly independent over `K(z)`, and let `α ∈ K*` satisfy `a(αq^k) ≠ 0`,
`k = 0, 1, …`. If (5.4) `−B(̺₀)/A(̺₀) < λ ≤ −1`, then the numbers
`1, f₁(α), …, f_m(α)` belonging to `K_v` are linearly independent over `K`.
Further, there exist positive constants `C, D, H₀` … such that for all
`l ∈ K^{m+1} \ {0}` we have (5.5)
`|l₀ + l₁f₁(α) + … + l_m f_m(α)|_v > C/(H^{μκ/κ_v} H^{D(log H)^{−1/2}})`."

Post-theorem remark, verbatim: "Clearly the condition (5.4) restricts the
choice of q, but already λ = −1 contains several interesting cases, for
example: 1. K = Q or an imaginary quadratic field, v is the infinite place …
`q = 1/r … r ∈ Z_K`; 2. `K = Q, v = p, q = p^l, l ∈ Z₊`; 3. q is a negative
power of a PV-number…". And: "In the special case
`a(z) = (1−b₁z)…(1−b_tz), t < s` … this corollary follows from Theorem 1 of
[SV] which generalizes earlier results of Stihl [Sti] and Katsurada [Kat].
There the explicit Padé approximation construction is used and the
dependence on H in the measure is better than in our more general result."

**[COEF]** polynomial `a(z)`, power factors `n^ν` (Cor 5.1) — polynomial
class only. **[Q]** any `q ∈ K*` with `‖q‖_v < 1` — rational non-integer q
allowed. **[PLACE]** ANY place v of K, p-adic included — the value lives in
`K_v`. **[STR]** effective exponent `μκ/κ_v` (5.6): at `λ = −1, δ = 1/2`,
`μ ≤ (8m/(8m−1))(8sm² + (s+4)m + s/3 + 2)`.

### 2.4 VW 1991 (JNT 39, 225–236) — via Philippon's review (Zbl 0747.11030), verbatim

"La série `Σ q^{n(n−1)/2} z^n` définit une fonction analytique `f` dès que
`q ∈ Q, |q|_p < 1` … Les AA. donnent une nouvelle mesure d'indépendance
linéaire sur Q de `f(γ₁), …, f(γ_D)` lorsque `γ₁,…,γ_D ∈ Q*` satisfont
`γ_i/γ_j ≠ q^n` pour tout `i ≠ j, n ∈ Z` et
**`1 + (log|q|_p)/log max H(q) < (2D + 1 − (1+4D²)^{1/2})/(2D)`**
… La méthode … utilise les approximants de Padé (de seconde espèce) du
système `(f(γ₁z), …, f(γ_Dz))` déterminés par T. Stihl."

**[COEF]** constant (pure Tschakaloff). **[Q]** rational, `|q|_p < 1`
(small-q convention). **[PLACE]** p-adic. **[STR]** a measure (the review
calls it "rather sharp"; the printed exponent is the vw_measure_dividend
route's open fetch). Threshold at D = 2: `(5−√17)/4` — **identical to VW
1989's `Γ(2,0)`**, so the 1991 print moves the strip boundary by exactly
zero.

### 2.5 Rochev arXiv:1102.2014 (obtained) — Theorem 1, hypotheses verbatim

"Suppose `q ∈ K` and `w ∈ M_K` satisfy `|q|_w > 1` and **`|q|_v ≤ 1` for all
`v ∈ M_K \ {w}`**. Further assume that polynomials `P(x,y) ∈ K[x,y]`,
`Q(x) ∈ K[x]` satisfy `d := deg_y P ≥ 1` and `P(n, q^n)Q(n) ≠ 0` for all
`n ∈ Z_{>0}`. Put `Π_n(z) = Π_{k=1}^n P(k, z^k)/Q(k)` and consider
`f(z) = Σ z^n/Π_n(q)`, `z ∈ C_w`."

"**Theorem 1.** Assume (a) `p_d(x)` does not depend on x, or (b) `p₀(x)` and
`Q(x)` do not depend on x. Let `m ∈ Z_{>0}`, `d₀ ∈ Z_{≥d}` … (i)
`α_i α_j^{−1} ∉ q^Z` for `i ≠ j` … Then the numbers `1, f^{(σ)}(α_j q^k)`
are linearly independent over K. Moreover … `|A₀ + Σ A_{j,k,σ}
f^{(σ)}(α_j q^k)|_w ≥ |A⃗|_w exp(−C₀ m^{2/3}(log H)^{4/3})`."

**[COEF]** `P(x,y)/Q(x)` products — polynomial-in-n times `q^n`-polynomial
class. **[Q]** the S-unit condition: q large at exactly ONE place, ≤ 1 at
every other. **[PLACE]** ANY single place w (finite included); values in
`C_w`. **[STR]** `exp(−C₀ m^{2/3}(log H)^{4/3})` — sub-polynomial. **NO
γ/λ-window at all** — the S-unit condition replaces it.

### 2.6 Rochev arXiv:1006.5413 (obtained) — Theorem 1, verbatim

"Let `q = q₁/q₂ ∈ Q`, `q₁, q₂ ∈ Z \ {0}`, `gcd(q₁,q₂) = 1`, `|q₁| > |q₂|`.
Put `γ = log|q₂|/log|q₁|` (1.1). Let `P(z) ∈ Q[z]`, `d := deg P ≥ 1`,
`P(q^n) ≠ 0` … `f(z) = Σ_n z^n/Π_{k≤n}P(q^k)`. **Theorem 1.** Let
`α₁,…,α_m ∈ Q*` with `α_jα_k^{−1} ∉ q^Z` … `s₁,…,s_m ∈ Z_{>0}`,
`S = s₁+…+s_m`, `M = dS + 1/2 + √(d²S² + 1/4)` if `P(z) = p_d z^d`, else
`dS + 1 + √(dS(dS+1))`. Suppose `γ < 1/M`; then the numbers …" [linear
independence with a measure polynomial in H; "for simplicity only the case
`K = Q, |·|_w = |·|` was considered but extension to the general case is
straightforward"].

**[Q]** rational, two-place-big allowed. **[PLACE]** archimedean as printed.
**[STR]** polynomial in H. Window: at the pure-power (Tschakaloff) case,
`1/M` at `dS = 2` is `2/(5+√17) = (5−√17)/4` — **the Γ(2,0) wall yet again**
(and `dS = 1` gives `(3−√5)/2 = Γ(1,0)`): the M-formula IS the Γ(D,0) family.

### 2.7 KRVZ 2009 (obtained) — Theorems 1–2, verbatim

Object: `F(z) = F_q(z;λ) = Σ_n z^n/Π_{j=1}^n(q^j − λ)`, `|q| > 1`,
`λ ∉ q^{Z_{>0}}` — Tschakaloff is `λ = 0`, q-exponential is `λ = 1`.

"**Theorem 1.** Let `q = ρ/σ ∈ Q` with `|q| > 1`, and let `α, λ` satisfy
`α ≠ 0`, `λ ∉ q^{Z_{>0}}`, `α ∉ −λq^{Z_{>0}}`. If
`γ = log|ρ|/log|σ| > 126π²/(47π² − 72√3 Im Li₂(e^{2π√−1/3})) = 3.27694460…`
if `λ = 0` [`> 9.43194241…` if `λ ≠ 0`], then `α, λ, μ = F_q(α;λ)` cannot
all belong to a quadratic extension of Q."

"**Theorem 2.** Under the hypotheses of Theorem 1, if
`γ = log|ρ|/log|σ| > 252π²/(173π² − 72√3 Im Li₂(e^{2π√−1/3})) =
1.53237645…` if `λ = 0` [`> 1.80828115…` if `λ ≠ 0`], then `α, λ, μ`
cannot all be rational."

Method sentence, verbatim: "we use a more direct method than the p-adic
approach used in [1] and [6]" (Bézivin, Choulet); the machinery is Bézivin's
`v_n` construction, a Hankel determinant "polynomial in q and two other
variables", its q-power content (Props 1–2), an asymptotic bound (Prop 3),
and — the engine of the big window — "large amounts of cyclotomic factors
(in q) in the Hankel determinant" (Prop 4). Also, verbatim: "the
irrationality of the values of `F_q(z;λ)` at non-zero rational points …
follows from [17] if … `γ > 7/3` for `λ ∈ q^{Z≤0}` and `γ > 2+√2`
otherwise."

**[COEF]** constant (but a `λ`-parameter family of denominators). **[Q]**
rational, two-place-big allowed; `|q| > 1` archimedean. **[PLACE]**
archimedean — μ is the real value; rationality/quadraticity refuted in R.
**[STR]** qualitative (non-rationality/non-quadraticity); the Izvestiya
companion carries measures. **The window is beyond-Γ:** leak
`logσ/logρ < 1/1.53237645 = 0.652581…` at ONE point vs the Padé lane's
`Γ(1,0) = 0.381966`.

### 2.8 Cluster items scoped by review/survey only (place or q already fatal)

- **Rochev, Izv. Math. 75 (2011)** (Zbl 1220.11089, Wallisser's review):
  class `f(x) = Σ z^n/Π_n(q)` with polynomial data; "Corollary 1.1: Let
  `q = ρ/σ` … `γ = log|σ|/log|ρ|`. If `γ < 7/12`, then `E_q(α)` is
  irrational … `|E_q(α) − r/s| ≥ exp(−((C₁+ε)log S)^{3/2})`" — rational
  two-place-big q, **archimedean value**, leak window 7/12 = 0.5833 for
  the q-exponential at one point. Full text UNOBTAINED (trail in §1);
  whether it contains any finite-place theorem beyond Γ is the open
  retrieval question (lead L-2).
- **Stihl 1984** (Math. Ann. 268, 21–41) and **Katsurada 1989** (Math. Ann.
  284, 449–460): the archimedean origin of the explicit second-kind Padé
  thresholds, `K = Q` or imaginary quadratic (survey §3, verbatim: "Stihl
  [St] proved Theorem 4 in the archimedean case without the derivatives …
  Katsurada [Ka2] did the same with derivatives, and the case of general K
  and v is studied in [SV]").
- **KSV 2006 / BS 1984 / Katsurada 1988 / VW 1989–1991**, survey verbatim:
  "In these results the measures are rather sharp … We note that in all
  these results Q is assumed to be nearly an integer, but one naturally
  conjectures that this assumption should not be needed." And AMV's own
  Remark 3 (survey form): "Generally the condition −Λ < λ ≤ −1 corresponds
  [to] the condition 'Q is nearly an integer' of the rational case. It
  restricts the possible values of q and an improvement removing this would
  be important." **The strip is an instance of the field's own named open
  problem.**
- **Bézivin 1988** (Manuscripta Math. 61, 103–129; survey Theorem 5):
  coefficient recurrences `A(n) = λ₁θ₁^n + … + λ_hθ_h^n` with `θ_i` nonzero
  **algebraic integers**, values over imaginary quadratic `I`,
  archimedean/all-infinite-places conclusion.
- **André 2000** (Ann. of Math. 151, 741–756) and **Amou–Väänänen 2005**
  (Ramanujan J. 9, 317–339): Borel–Dwork rationality criterion; conclusion =
  linear independence **with respect to the full place set
  `M = {w : |q|_w < 1}`** (survey §4's "generalized linear independence"
  definition: vanishing at ALL `w ∈ M` implies triviality).
- **Väänänen–Zudilin 2005** (Can. Math. Bull. 48; Zbl 1064.11054): Baker-type
  bounds, `q ∈ O_K`, `|q| > 1`, K = Q or imaginary quadratic — integer q,
  archimedean.
- **Amou–Väänänen 2005** (Monatsh. Math. 144; Zbl 1066.11031) and
  **VZ3-type** results (different moduli `q^{s_i}`): `q ∈ Z, |q| > 1`.
- **Väänänen 2013** (Ramanujan J. 30; Zbl 1264.11061): quantitative
  `1, T_q(α), E_q(α)` independence with exponent `2+√6`, `q ∈ Z \ {0,±1}`
  (the review's general-number-field remark rides AMV 2007 + Rochev, i.e.
  the windows already tabulated).
- **Väänänen 2003** (Math. Ann. 325; Zbl 1025.11023): diagonal Poincaré
  systems, "both the Archimedean and the p-adic case" — subsumed: AMV 2007
  states Theorem 5.1 "generalizes and improves Theorem 1 of [Vää]".
- **AKV 2001** (Acta Arith. 99, 389–407; Zbl 0984.11037, Bundschuh's review,
  statement transcribed in full into §3.4's computation): ONE-value
  irrationality for solutions of `z^s f(z) = P(z)f(qz) + Q(z)` at any place
  v with `|q|_v > 1`, window `(∗) ψ > (λ−1)Λ + η̃λ` over `η ∈ (1,2), ρ > 0`
  — the strongest single-value any-place print in the cluster.

---

## 3. Instantiation at `q = 3^c/2^{c+h}` (task item 3)

### 3.1 The two structural fits that make the strip demand exactly (m = 2, s = 1)

The R1(a) identity (frozen ramp lead) writes the seed as
`ν = −1 − ρ·f_q(ρ) + ρ·2^{−g₀}·f_q(ρ2^{−h})`; rationality of ν produces the
integer 3-term form `(a+b)3^{d₀}·1 + b·2^{d₀+g₀}f_q(α₁) − b·2^{d₀}f_q(α₂) = 0`
in `Q₂`. Checked this run: the pair `(f_q(α₁z), f_q(α₂z))` is
q-difference-rank 2 — the folded single series
`F(z) = f_q(z) − 2^{−g₀}f_q(2^{−h}z)` does NOT close under `z ↦ qz`
(`F(qz) = 1 − 2^{−g₀} + zf_q(z) − 2^{−g₀−h}zf_q(2^{−h}z)` mixes the pair
with unequal weights unless `h = 0`), so no first-order Poincaré print
(AKV 2001) applies, and every system-print must be fed `m = 2`.

### 3.2 The hypothesis checks, one lane at a time

**VW 1989 (frozen lead's own import) / VW 1991.** Both land on
`γ < Γ(2,0) = (5−√17)/4` at two points (1991's threshold transcribed §2.4;
at D = 2 it evaluates to `(5−√17)/4` exactly). The strip is BY DEFINITION
`γ ≥ Γ(2,0)`: zero coverage; the blocking line is the inequality itself.

**SV 2007** (general place, explicit Padé; review formula §1). Instantiate
Tschakaloff: `P(x) = x^d` with `d = 1`, `Q ≡ 1` (`n = N = 0`), no
derivatives (`U = 1`), `D = 2` points. Then
`M̃ = (n + n²DU − N − d)² + 4(d−n)(1+dDU)(n²DU−N) + 4d²D²U²(d−n)²
= 1 + 16 = 17`, `M = (5+√17)/2`, threshold `γ_SV < M/(M−1) = (√17+1)/4 =
1.280776…` in the `|λ|` coordinate. The strip is
`|λ| ∈ [1.280776…, 1.584962…)`: **SV's window terminates exactly ON the
strip's lower boundary** — it re-proves the corridor `h/c > θ*` at a general
place and adds not one strip point. (Sanity: `D = 1` gives
`M/(M−1) = (√5+1)/2 = φ`, the golden one-point window; and derivatives enter
only through the product `DU`, so `U > 1` strictly shrinks the window.)

**Three-print boundary agreement.** VW 1989 (Satz, ℓ = 2), VW 1991 (D = 2)
and SV 2007 (d = 1, DU = 2) — three separately printed theorems, two of
them place-general — all terminate at `γ = Γ(2,0) ⟺ |λ| = (√17+1)/4 ⟺
h/c = θ*`. Together with the frozen lead's R2 (regrouping invariance) this
says the strip is not one paper's bookkeeping artifact: **it is the
two-point wall of the entire second-kind-Padé method**, and the strip's
lower edge is that wall's exact trace in `(c,h)`.

**AMV 2007 Theorem 5.1** (general place, Siegel-style). Our data: `K = Q`
(`κ = κ_v = 1`), `v = 2`, `q_AMV = 2^{c+h}/3^c` (`‖q_AMV‖₂ = 2^{−(c+h)} < 1`
✓), `H(q_AMV) = 3^c` in the corridor, so
`λ = −(c/(c+h))·log₂3 = −log₂3/(1+h/c)`; the strip is
`λ ∈ (−1.584963, −1.280776]`, and `λ ≤ −1` holds throughout the corridor ✓.
Functions: the Tschakaloff pair, `s = 1, a(z) ≡ 1, m = 2` (Cor 5.1 shape,
`α₁/α₂ = 2^h ∉ q^Z` ✓ since `v₃(q^n) = cn`). Window endpoint `B(̺₀)/A(̺₀)`
computed exactly from (5.2)–(5.4) this run, sweeping `δ ∈ (0,1)` in steps of
10^{−3}:

| (s, m) | max_δ B(̺₀)/A(̺₀) | at δ |
|---|---|---|
| (1, 1) | 1.072519 | 0.386 |
| (1, 2) | **1.024926** | 0.359 |
| (2, 2) | 1.013595 | 0.369 |

(Sanity: `δ = 1/2, s = m = 1` reproduces 1.067664 — the "about −1.068"
endpoint the frozen literature page recorded for the constant-gap instance.)
The strip needs `|λ| > 1.280776`: **AMV Theorem 5.1 misses the whole strip
by a factor ≈ 1.25 in the λ coordinate, at its own optimal δ**. Blocking
hypothesis, verbatim: "(5.4) `−B(̺₀)/A(̺₀) < λ ≤ −1`". This settles the
question the frozen literature page left open ("No proof that some other
admissible parameter choice does or does not cover −log₂3 was obtained") —
answered here for the strip's `m = 2` and for `m = 1`: **no admissible
`δ` reaches even the strip's near edge**; and since Cor 5.1 consumes m
through `M = msl`, larger systems only shrink the window.

**AKV 2001** (one value, any place). Window computed this run by direct
optimization of the review's `(∗)` over `(η, ρ) ∈ (1,2) × R₊` at `s = 1`:
max λ ≈ 1.068 (reading `η̃ = η³/(12−6η)`) or ≈ 1.176 (reading the review's
literal `12−6λ` denominator) — under the strip's 1.2808 in either reading,
and one-value anyway (3.1: the pair is rank 2). No coverage.

**Rochev 1102.2014** (any place, NO window). At `w = 2`: `|q|₂ > 1` ✓,
class ✓ (`P(x,y) = y`), points ✓. The remaining hypothesis, verbatim:
"`|q|_v ≤ 1` for all `v ∈ M_K \ {w}`" — at `v = ∞`,
`|q|_∞ = 3^c/2^{c+h} > 1` throughout the corridor. **Fails, and fails
exactly on DIV\*:** `|q|_∞ ≤ 1 ⟺ 2^{c+h} ≥ 3^c ⟺ h/c ≥ log₂3 − 1`, which
is precisely where the theta word leaves DIV\* (L601's display, tier 0 read
live) — see §5.4. Zero strip coverage; full no-window coverage of the
DIV\*-dead half-line, where TIF\*'s hypothesis is empty.

**Rochev 1006.5413.** Archimedean as printed; and its window is the Γ(D,0)
family (§2.6), so even the "straightforward general-place extension" the
note itself advertises would reproduce the Γ(2,0) wall at our data. No
coverage.

**AK I (1999).** Two independent fatal failures: `q ∈ Z, |q| ≥ 2` (our q is
rational non-integer for every `(c,h)` — `2^{c+h} ∤ 3^c`), and **[PLACE]**
archimedean with no stated transfer. (Caution against overclaiming: at
integer q the 2-adic series does converge for `|α|₂ < 1, q` odd, as a
geometric-type limit; but no AK statement concerns those values — the
theorems are about the real number `f(α)`.) The coefficient class
(`exp(cn^δ), δ < 1/4`) also fails the Mersenne fold (which needs `Θ(n)`
exponents, §5.2). No coverage.

**AK II (2004).** Same two fatal failures (`q ∈ Z` printed in Theorems 1, 2
and 3; archimedean values). The coefficient class is the interesting part —
§5.2. No coverage.

**KRVZ 2009.** Class ✓ (`λ = 0` IS Tschakaloff), q ✓ (rational,
`|q|_∞ > 1` ✓ in the corridor), window: Theorem 2 needs
`γ_KRVZ = logρ/logσ = log₂3/(1+h/c) > 1.53237645 ⟺ h/c < 0.0343166…` —
**a nonempty sliver of the strip's `(c,h)` band** (`h = 1, c ≥ 30`; e.g.
`(c,h) = (30,1)`). Blocking hypothesis: **[PLACE]** — the conclusion is
about the ARCHIMEDEAN value `μ = F_q^∞(α)`, a different real number
unrelated to the 2-adic seed. Zero strip coverage as printed; the window
size is the whole reason for lead L-1.

### 3.3 Coverage summary (the strip: `1 ≤ h, h/c ≤ θ*`, two 2-adic Tschakaloff points at `q = 3^c/2^{c+h}`)

| print | COEF fit | Q fit | PLACE fit | window vs strip | verdict |
|---|---|---|---|---|---|
| VW 1989 Satz (ℓ=2,σ=0) | ✓ | ✓ | ✓ (p-adic) | `γ < Γ(2,0)` — strip is the complement | NO (defines strip) |
| VW 1991 (D=2) | ✓ | ✓ | ✓ | identical `Γ(2,0)` | NO |
| Stihl 84 / Katsurada 89 | ✓ | ✓ | ✗ archimedean | Γ family | NO |
| SV 2007 (d=1, D=2, U=1) | ✓ | ✓ | ✓ any place | `|λ| < (√17+1)/4` = strip's exact infimum | NO — nearest miss |
| KSV 2006 | ✓ | ✓ | (K general) | "nearly an integer" family (survey) | NO (unfetched; window family) |
| AKV 2001 (m=1) | ✗ rank-2 pair | ✓ | ✓ any place | max λ ≈ 1.07–1.18 < 1.28 | NO |
| AMV 2007 Thm 5.1 (m=2,s=1) | ✓ | ✓ | ✓ any place | max endpoint 1.0249 < 1.28 | NO |
| Rochev 1006.5413 | ✓ | ✓ | ✗ archimedean | `1/M` = Γ family anyway | NO |
| Rochev 1102.2014 | ✓ | ✗ S-unit (`|q|_∞>1`) | ✓ any place | none needed | NO — blocked exactly by DIV\* |
| AK I 1999 | ✗ (δ<1/4) | ✗ `q ∈ Z` | ✗ archimedean | n/a | NO |
| AK II 2004 Thm 2 | ✓? (o/O seam) | ✗ `q ∈ Z` | ✗ archimedean | n/a | NO |
| KRVZ 2009 Thm 2 (λ=0) | ✓ | ✓ | ✗ archimedean | `γ > 1.5324` covers `h/c < 0.03434` — overlaps strip band | NO as printed — lead L-1 |
| Bézivin 88 / André 00 / AV3 05 | ✓ | (θ_i / place-set) | all-places conclusion | none | NO — one place unpaid (§5.5) |

**VERDICT (task item 4): (c).** No printed theorem covers any `(c,h)`
sub-region of the escape strip. Nearest misses, precisely: (i) SV 2007 —
right completion, right class, window terminating exactly at the strip's
infimum `|λ| = (√17+1)/4` (blocking hypothesis: `γ < M/(M−1)` at
`d = 1, DU = 2`); (ii) KRVZ 2009 Theorem 2 — right modulus class and a
window that in the raw coordinate `logσ/logρ` (< 0.652581) overlaps the
strip's band (0.630930, 0.780776], blocked solely by the completion of its
conclusion (archimedean). No import-row candidate can be drafted, because
there is nothing to import — the correct output of task item 4's "if
coverage is real" branch is empty, and the residue goes to leads.

---

## 4. Adjacent findings worth carrying back (not strip coverage, still currency)

1. **VW 1991 threshold identity.** The D-point p-adic threshold is exactly
   `Γ(D,0)` (§2.4, verbatim transcription now on record — sharper than the
   route page's "identical Γ(2,0)" which rode Philippon's review without the
   formula). The vw_measure_dividend route's posed sub-problem (fetch 1991
   for the D = 2 measure exponent) remains open; nothing here touches it.
2. **The Γ(D,0) family is tri-derived.** `Γ(D,0) = (2D+1−√(1+4D²))/(2D)`
   appears independently as VW's threshold, SV's `M/(M−1)` (converted), and
   Rochev's `1/M` — three methodologically distinct writings of the same
   wall. Any strip attack inside second-kind Padé is pre-killed; R2's
   regrouping invariance (frozen lead) is confirmed method-externally.
3. **The DIV\*/S-unit coincidence** (§5.4) — a wall-map fact the front's
   fence records should carry: the entire no-window (Borel–Dwork/Bézivin)
   lane is unusable on the horn NOT by accident but because its q-hypothesis
   is the exact negation of DIV\* on theta rays.
4. **Beyond-corridor mint opportunity (vacuous for L527, real as math):**
   Rochev 1102.2014 Theorem 1 applies verbatim at `w = 2` to every
   growing-gap theta word with `h/c > log₂3 − 1` (where `|q|_∞ < 1`), giving
   unconditional linear independence of `1, f_q(α₁), f_q(α₂)` in `Q₂` —
   hence seed-irrationality for those words — with no window. Those words
   fail DIV\* (hence H1, by L601's card note), so this buys nothing for the
   kill; recorded to prevent anyone re-deriving it as if it were progress.

---

## 5. Method residue (task item 5): what exactly breaks in the strip, and the repair lanes

### 5.1 Where the two-point Padé loss comes from

In every second-kind-Padé proof the window is a gain-vs-cost quadratic-form
inequality: vanishing order at 0 is a budget split across the D points
(cost side: heights `H(q)^{(deg)²}`-type; gain side: `‖q‖_v^{(order)²}`-type
smallness at the value place). Splitting the budget two ways degrades the
exponent ratio from `Γ(1,0) = 0.382` to `Γ(2,0) = 0.219`; the strip is the
region between. The three-print agreement (§3.3) says this is the method's
true constant, not slack.

### 5.2 The Mersenne fold and the AK coefficient classes — the exact near-fit and the exact miss

Fold the R1(a) pair into ONE generalized Tschakaloff series:
`−ν = 1 + Σ_{n≥0} a_n ρ^{n+1} q^{−n(n+1)/2}` with
**`a_n = 1 − 2^{−(g₀+hn)} = s_n/t_n`, `s_n = 2^{g₀+hn} − 1` (Mersenne
numerators — the +1's address), `t_n = 2^{g₀+hn}`,** `u_n = v_n ≡ 1`. In
AK II Theorem 2's normal form: `|s_n|, |t_n| = exp(Θ(n))`;
`lcm(t₀,…,t_n) = t_n = exp((g₀+hn)log2) ≤ exp(c₀n)` ✓ with
`c₀ = h·log2 + g₀`; `|u_n| ≤ exp(c₀)` ✓. So the fold sits exactly in AK II
Thm 2's coefficient class IF the review's `exp(0(n))` means `exp(O(n))`
(the "limiting situation" reading); it exceeds Thm 1's `exp(c₀n^δ), δ < 1`,
and exceeds AK I's `δ < 1/4` outright. The two unconditional misses stand
regardless: `q ∈ Z` and the archimedean conclusion. **The AK contribution is
orthogonal to the strip's axis:** integer q is the zero-leak point
(`H(q) = |q|` = the gain place's whole size), and AK push the COEFFICIENT
axis at leak 0, while the strip needs leak up to 0.369 at constant
coefficients — no print combines the axes. Also structural: the fold's
coefficient is exponential-in-n (`2^{−hn}`), which is outside every
derivative/power class in the cluster (`n^ν` in AMV Cor 5.1, `f^{(u)}` in
SV, σ-derivatives in VW89) — **derivative tricks cannot absorb the second
point; geometric ≠ polynomial.** The pair is irreducibly two-point in all
printed frames (and rank 2 by §3.1).

### 5.3 What the Mahler-method residue (AK I) would need

AK I's engine is the Loxton–van der Poorten variant of Mahler's method on
`f(qx)` vs `f(x)`. At integer q the iteration `x ↦ qx` respects `Z` and
denominators never appear; at rational q every iterate multiplies
denominator mass `2^{(c+h)k}`, and the method's final divisibility step
becomes a leak-window fight again. Nothing in the AK I review indicates any
tool for two-place-big q; expected outcome of a transposition is another
Γ-type window, now with the `8/5`-exponent measure loss on top. Priced as
NOT the lane to push (dominated by 5.6 below in both window and measure).

### 5.4 The DIV\*/S-unit coincidence (the no-window lane's exact reach)

Rochev 1102.2014's hypothesis "`|q|_v ≤ 1 ∀v ≠ w`" at `w = 2, K = Q` forces
`|q|_∞ ≤ 1`, i.e. `2^{c+h} ≥ 3^c`. On the theta rays this is **exactly the
negation of the DIV\* growth** (`P_N → ∞` needs `3^{O_N}` to beat `2^N`
along the ladder, which at linear ramps is `3^c > 2^{c+h}` blockwise —
L601's display, read live at tier 0). So: the no-window lane fires exactly
off the horn; the horn's defining inequality is the lane's defining
obstruction. Lens reading: the archimedean mass `3^{O_N}/2^N → ∞` that makes
an orbit divergent is the same mass that makes q two-place-big and breaks
every Borel–Dwork/product-formula argument, and the `+1` sits where it
always sits — the inhomogeneity `f(qz) = 1 + zf(z)` that seeds the `v_n`
construction, and the Mersenne numerators `2^{g₀+hn} − 1` of the fold. This
is the theta-flank recurrence of the cut_criterion_wall's shape ("the
vanishing quantity is the archimedean deficit times the funding mass").

### 5.5 Borel–Dwork with the archimedean leg unpaid (why André/AV3 don't fire, quantified)

André/AV3 conclude only "no simultaneous vanishing at ALL `w ∈ M`",
`M = {w : |q_small|_w < 1} = {2, ∞}` for corridor q. Our hypothesis
(ν rational) pays vanishing at `w = 2` only; the archimedean companion form
`(a+b)3^{d₀} + b·2^{d₀+g₀}f^∞(α₁) − b·2^{d₀}f^∞(α₂)` is a real number with
no forced vanishing. Feeding Borel–Dwork one radius short converts the
rationality criterion's product condition `Π R_w > 1` into — again — a
leak-window inequality (this is exactly how Bertrand-style rederivations of
the Γ windows go). Expected value: low (reproduces Γ-family numbers);
recorded as pre-priced unless someone computes the exact one-leg window and
finds it anomalously large (lead L-5, rank last).

### 5.6 The cyclotomic-Hankel transposition (the live residue)

KRVZ's mechanism, re-read for place-portability: (i) Bézivin's `v_n`
construction and the Hankel determinant `D_n` are ALGEBRA over `Q(q, α, μ)`
— place-free; (ii) Prop 4's cyclotomic content `Φ_j(q)`-factors of `D_n` is
algebra in q — place-free; (iii) only §5's size fight picks completions. The
contradiction template is the fundamental inequality for a nonzero integer
`N`: `|N|₂ · |N|_∞ ≥ 1`. Transposed to our demand (μ := the 2-ADIC value,
assumed rational — rationality makes μ bi-completion, which is exactly what
the method needs): `D_n` cleared to an integer is (a) 2-adically small
because the assumed-vanishing linear form and the 2-adic series tails are
small at `w = 2` (`|q|₂ > 1` gives the convergence — same shape as the
printed archimedean smallness), (b) archimedean-bounded via heights, and (c)
divisible by the detected cyclotomic factors `C_n` — which at
`q = 3^c/2^{c+h}` homogenize to integers `Φ_j(3^c, 2^{c+h})` that are
**2-adic units** (`Φ_j(a,b) ≡ a^{φ(j)} ≢ 0 mod 2` for odd a, even b) of full
archimedean size. Then `N = D_n/C_n` and `|D_n|₂ = |N|₂ ≥ 1/|N|_∞ ≥
|C_n|/|D_n|_∞`: **the cyclotomic dividend transposes to the 2-adic fight
undiminished** — it pays archimedean size, which is precisely the 2-adic
fight's cost side. What is NOT known: the transposed window constant. The
naive role-swap guess lands outside the corridor (mirror of 1.532 in the
swapped coordinate needs `h/c > 1.43`), but the naive swap ignores the
dividend's asymmetry (2-adically free, archimedean-full), which shifts the
window toward the 2-adic side by an amount only the redone §5 arithmetic can
give. The printed archimedean window ALREADY overlaps the strip band in the
raw coordinate (`logσ/logρ < 0.6526` vs strip ⊂ `(0.6309, 0.7808]`); full
strip coverage needs the transposed window to reach 0.7808, i.e. to retain
factor ≈ 0.84 of the printed reach — a concrete, checkable target.

---

## 6. Leads

### L-1 (designed; strongest — see final section): the 2-adic cyclotomic-Hankel window

- **Idea.** Transpose the KRVZ/Bézivin Hankel-determinant method (§5.6) to
  the value place `w = 2` at `q = 3^c/2^{c+h}`, in its m-point/linear-form
  version (Rochev's Izvestiya line), and compute the transposed window. If
  the window's reach in `logσ/logρ` exceeds 0.7808, the WHOLE strip's seeds
  are irrational and the corridor `0 < h/c < log₂3 − 1` closes end to end
  (θ\*-half by VW89 via the frozen lead's R1(b), sub-θ\* half by this); any
  reach in `(0.6309, 0.7808)` closes a named sub-strip
  `h/c < log₂3/reach − 1`.
- **Rests on.** KRVZ 2009 (obtained, §2.7): printed beyond-Γ window 0.6526
  at one point, rational two-place-big q, Tschakaloff included at `λ = 0`;
  the place-portability audit of §5.6 (algebraic core place-free; dividend
  transposes via `|N|₂|N|_∞ ≥ 1`; the rationality hypothesis makes the value
  bi-completion). Not on any unpublished claim.
- **Lens.** Sign-site: the `+1` enters three times — the q-inhomogeneity
  `f(qz) = zf(z) + 1` seeding the `v_n`; the Mersenne numerators
  `2^{g₀+hn} − 1` if run on the folded form; and the cyclotomic units
  `Φ_j(3^c, 2^{c+h})` whose 2-adic unit-ness (≡ odd) is itself a `+1`-mod-2
  fact. Ghost: irrationality of ν consumes integer realization —
  ghost-immune by construction. Twin: `ν⁻ = −ν` transports verbatim.
  Horn: family kill inside the cell (H1-BLIND grade class, same as the
  frozen lead's R1(b)); TENDING-form membership stays with L577(E) (tier 1
  read live) exactly as on the frozen page — no H2 overlap (fence 1
  respected: nothing here quantifies against merely-unbounded depths).
- **Test (first construction step).** Re-run KRVZ §§2–5 with completions
  swapped: (1) reproduce their Prop 1–4 verbatim (algebra, no change); (2)
  redo the §5 size fight with `|·|₂` smallness from the 2-adic tails and
  archimedean height bounds on `D_n`; (3) extract the window constant as an
  explicit function of `(logρ, logσ)` and evaluate on the ten strip pairs
  the frozen checker already certifies (e.g. `(c,h) = (5,1)`, the recorded
  escape example). A one-file exact-arithmetic checker in the style of
  `growing_gap_theta_check.py` decides pass/fail per `(c,h)`. Day-one
  falsifier: if the transposed §5 inequality at `(30,1)` (the KRVZ-window
  sliver) already fails, the dividend asymmetry is not enough and the lead
  dies cleanly.
- **Fringe caution.** No consumption of arXiv:2101.12747 anywhere in this
  lane (fence 5); the lane is disjoint from the correlation lane (fence 4).

### L-2 (retrieval): finish the Rochev-Izvestiya retrieval — the second deferral ends here

- **Idea.** Izv. Math. 75 (2011) 177–221 is the m-point quantitative form of
  the Bézivin/Hankel method (the review's `E_q` corollary shows a 7/12-leak
  one-point window). Determine by transcription: (a) its place scope
  (archimedean-only or general w); (b) its Tschakaloff (`λ = 0` /
  pure-power) m-point windows; (c) whether any theorem is already the
  transposed instrument L-1 designs. If (c), instantiate and the strip
  verdict upgrades from (c)-no-coverage to whatever the print gives.
- **Rests on.** Zbl 1220.11089 (review obtained); the trail of §1 (no arXiv;
  mathnet TOC opaque to this agent; Turpion paywall).
- **Lens.** Pure retrieval; inherits L-1's lens on success.
- **Test.** Library/interlibrary access or an author copy (`rochev` at MSU
  lineage); mathnet.ru interactive access from a browser (the block here
  looks agent-specific, not a paywall on the Russian original). One page —
  the theorem list — decides.

### L-3 (designed, gated on L-1's frame): the folded one-value route through the coefficient classes

- **Idea.** Run the L-1 machinery on the FOLDED series
  `Σ (1 − 2^{−(g₀+hn)}) z^n q^{−n(n+1)/2}` (one value, m = 1, coefficient
  class = AK II Thm 2's) instead of the two-point form — Bézivin's frame
  tolerates coefficient sequences (`a_{n−1}/a_n` rational-function shape)
  that Padé's does not, and one-point windows are systematically wider
  (printed archimedean: 0.6526 vs two-point unknown).
- **Rests on.** §5.2's exact class fit (pending the `o(n)/O(n)` seam — the
  one substantive reason left to want AK II's full text); the KRVZ `λ ≠ 0`
  windows (1.808…) showing the method tolerates non-pure denominators.
  Obstruction, stated honestly: the fold's ratio
  `a_{n−1}/a_n = q^n(1 − 2^{−g₀−h(n−1)})/(1 − 2^{−g₀−hn})` is NOT
  `b(q^n)`-shaped (two independent exponentials `q^n, 2^{−hn}`), so
  Bézivin's `(2.1)` fails as printed — the lead needs the two-variable
  extension (`A(n) = λ₁θ₁^n + λ₂θ₂^n` recurrences — exactly Bézivin 1988's
  ORIGINAL class, with `θ = (q, 2^{−h}·…)`), i.e. Bézivin-1988-class Hankel
  determinants with the KRVZ cyclotomic counting. Bigger build than L-1.
- **Lens.** Same as L-1; the `+1` is the fold's Mersenne numerator itself.
- **Test.** First check: does Bézivin 1988's own Hankel nonvanishing
  argument survive `θ₂ = 2^{−h}` non-integral (his `θ_i` are algebraic
  integers)? AV3 (Ramanujan J. 9 (2005) 317–339) removed integrality via
  Borel–Dwork — but that is the all-places conclusion (§5.5). The test is
  whether integrality is load-bearing in the DETERMINANT half (usable) or
  only in the size half (replaceable).

### L-4 (reformulation): the DIV\*≡S-unit-failure wall, recorded as a fence

- **Idea.** State on the front's wall records: any instrument whose q-side
  hypothesis implies `|q|_∞ ≤ 1` (S-unit/one-big-place conditions: Bézivin
  1988, André 2000, AV3 2005, Rochev 1102.2014, and every "q integer" print
  — AK I/II, VZ 2005, AV 2005, Väänänen 2013) is unusable on ANY theta ray
  inside DIV\*, because DIV\* forces `|q|_∞ > 1` blockwise. One sentence,
  saves every future surveyor the same discovery.
- **Implication direction.** Weaker-but-informative (a wall map, not a kill
  path). Bridge obligation: none — it is a fence, priced at zero new
  mathematics (the equivalence is L601's display plus the hypothesis line of
  each print, both already transcribed here).
- **Lens.** The archimedean deficit/funding-mass shape of the
  cut_criterion_wall, recurring on the theta flank; sign-site as in §5.4.
- **Test.** None needed beyond the transcriptions above; a reviewer checks
  two inequalities.

### L-5 (designed, rank last): the one-leg Borel–Dwork window

- **Idea.** Quantify §5.5: compute the exact window that Borel–Dwork yields
  when only the 2-adic vanishing is paid, on the corridor data.
- **Rests on.** André 2000 / AV3 2005 machinery (review-scoped); standard
  radius bookkeeping.
- **Lens.** Same family; ghost-immune (integrality-consuming).
- **Test.** A one-page radius computation; expected outcome Γ-family
  numbers (pre-priced low), upside only if the `G*`-coefficient structure
  at theta data beats the generic bound.

---

## 7. Map-lead (sighted path, for the front to adopt, rank, or grade dead)

Grammar per `wiki/anatomy.md`; held links carry live tiers read from
`math/lemmas.md` this run; gaps carry owners.

1. HELD — [[g1_tower/L601_tape_infinitude_form/_index|L601]] (proved, tier 0
   read live): L527 ⟺ TIF\*; the kill currency is non-integrality of ν on
   the DIV\*∧H1 class, and per-family irrationality overshoots it legally.
2. HELD — [[g1_tower/L577_anchor_clearance_reduction/_index|L577]] (proved,
   tier 1 read live): word-level positional criteria placing the corridor
   family inside DIV\*∧H1 in TENDING form (the frozen ramp lead's R1(c)
   consumes exactly this; fence 1 respected).
3. HELD (frozen, cite-only) — the ramp lead's R1(a)/(b): corridor half
   `θ* < h/c < log₂3 − 1` seed-irrational conditional on VW 1989 as
   imported; the strip named as the residue. (Candidate-level; its
   fresh-context audit is the front's standing gate — nothing below leans
   on it.)
4. GAP (owner: the L527 front; this survey's L-1/L-2) — the strip
   instrument: the 2-adic cyclotomic-Hankel window at
   `q = 3^c/2^{c+h}`, m ≤ 2, reach ≥ 0.7808 in `logσ/logρ`. What must
   exist: the transposed KRVZ §5 inequality with the cyclotomic dividend
   verified 2-adically unit (one congruence) and the window evaluated per
   `(c,h)` in exact arithmetic. What it delivers: every linear-ramp theta
   word `0 < h/c < log₂3 − 1` seed-irrational — the corridor family closed
   END TO END, the first infinite two-parameter DIV\*∧H1 sub-family with no
   escape band. First construction step: L-1's step (1)–(3);
   deferral-breaker: L-2's one-page theorem-list check.
5. GAP (owner: the L527 front; unchanged) — the frozen lead's link-4
   transfer from theta families to arbitrary DIV\*∧H1 words. This map-lead
   narrows nothing about it and says so: closing the strip closes the
   corridor family, never the cell. The honest total: this path kills a
   (larger) slice, and the cell-level fight stays where L600/L614 left it.

Fence compliance: no leaf posed on the correlation lane (fence 4);
arXiv:2101.12747 not consumed (fence 5); no cut-criterion/score-ledger/
L305/L328 content (fence 6); the instruments here are word-side
seed-irrationality objects, so the anchor free-zone test (fence 3 — a
fixed-orbit `d_r/O_r` gate, per its own scope fence) does not price them,
and nothing above approximates `log₂3` against `d_r/O_r`; construction-data
pricing (fence 7) is inherited from the theta family's explicit `(c,h,d₀,g₀)`
data as on the frozen route pages — these are not storage instruments.

---

## Strongest lead

**L-1: the 2-adic cyclotomic-Hankel window.** The escape strip is provably
outside every printed window in the Padé/Siegel lanes (three-print wall at
`(5−√17)/4`, AMV endpoint 1.025 vs needed 1.281 — both computed exactly this
run), and the only printed beyond-Γ window in existence (KRVZ 2009, Theorem
2, `λ = 0`: leak < 0.6526, rational two-place-big q, Tschakaloff exactly)
already overlaps the strip's parameter band and is blocked ONLY by the
completion of its conclusion. The method audit (§5.6) shows its algebraic
core is place-free and its cyclotomic dividend transposes to the 2-adic
fight as odd integers of full archimedean size via `|N|₂|N|_∞ ≥ 1`. To test
it: re-derive KRVZ §5 with the size fight at `w = 2` (2-adic tail smallness
+ archimedean height + cyclotomic division), extract the window constant in
`(logρ, logσ)`, and evaluate it in exact arithmetic on the strip pairs the
frozen checker already carries — day-one falsifier at `(c,h) = (30,1)`, the
sliver where the printed archimedean window already fires; full-strip
success criterion: transposed reach ≥ 0.780776 in `logσ/logρ`. Unblocking
retrieval (L-2, one page): the theorem list of Rochev, Izv. Math. 75 (2011)
177–221, which may already print the m-point form this lead would otherwise
have to build.

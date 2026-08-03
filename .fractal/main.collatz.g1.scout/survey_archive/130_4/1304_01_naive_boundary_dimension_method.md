# 1304_01 — naive_boundary_dimension_method (queue row 6, TIF-lane retrieval sweep)

Survey agent report, iteration 130.4, angle 1 of 4. Tier-0 law: everything
below is facts and graded-lead input, never a claim of record; no tier is
asserted for anything produced here; every tier mentioned cites its live
`math/lemmas.md` row as read this session. TENDING flag: L527's horn is the
eventually-always form; nothing below quantifies against merely-unbounded
depths (no H2-overlap statement is posed). Shadow fence honored: L600–L603
were READ and are cited below as shadowed rows (pending refutation-shadow
ruling, per the 130.4 plan's SENTINEL block); no lead posed here consumes
them; the one would-be consumption is marked CONDITIONAL-PENDING-RULING.
L604/L605 read live (`math/lemmas.md` rows, proved tier 0, candidate proofs,
unshadowed); L577 read live (proved, tier 1); L601 read live (proved tier 0,
SHADOWED — cite-only here). Part (a) below is statement-level arithmetic on
the ray and its approximants (legitimate under the fence; TIF* as a
statement); the ray's seed series is defined self-containedly.

Report contract sections: (1) Findings; (2) Applicability audit incl.
sign-site; (3) Priced bridge obligations; (4) Absence documentation;
(5) Strongest lead.

---

## 1. FINDINGS

### 1.A — Part (a): the naive-approximant boundary, derived exactly (statement-level; machine-checked)

**Object.** The exactly-linear ray at parameters `d0 ≥ 1` (runs `d_i = d0 + i`,
gaps `g = 1`): the parity word `w = 1^{d0} 0 1^{d0+1} 0 1^{d0+2} 0 ⋯`.
Cumulative depth `D_i = Σ_{j<i} d_j = i·d0 + i(i−1)/2` — exactly the depth
schedule named in the survey question. Block `i`'s ones occupy tape positions
`t_i + j`, `0 ≤ j < d_i`, with `t_i = D_i + i` (depths plus `i` gap zeros).
The 2-adic seed value is the statement-level series (self-contained
definition; it coincides with L601's `ν(w)` — L601 read live, proved tier 0,
SHADOWED, cite-only):

    ν := − Σ_{k: w_k = 1} 2^k 3^{−O_{k+1}},   O_{k+1} = #{ones through position k},

2-adically convergent since the term at the `(j+1)`-th one of block `i` has
`v_2 = t_i + j → ∞`.

**Closed form (derived, all steps).** Summing block `i`'s inner geometric run:

    Σ_{j=0}^{d_i−1} 2^{t_i+j} 3^{−(D_i+j+1)} = 2^{t_i} 3^{−D_i} (1 − (2/3)^{d_i}),

so with `X_i := 2^{t_i} 3^{−D_i} = 2^i (2/3)^{D_i}`, and noting
`2^{t_i + d_i} 3^{−D_{i+1}} = X_{i+1}/2` (because `t_{i+1} = t_i + d_i + 1`),

    ν = − Σ_{i≥0} (X_i − X_{i+1}/2) = − (X_0 + (1/2) Σ_{i≥1} X_i)
      = − (1/2) (1 + Σ_{i≥0} X_i).

With `q := 2/3`: `X_i = 2^i q^{D_i} = q^{i(i−1)/2} (2 q^{d0})^i`, hence exactly

>   **ν = − (1 + Θ_q(2 q^{d0})) / 2,  Θ_q(z) = Σ_{i≥0} q^{i(i−1)/2} z^i,  q = 2/3, z = 2(2/3)^{d0} ∈ Q_2**

— the survey question's display, re-derived rather than quoted. Valuations:
`v_2(X_i) = D_i + i`, strictly increasing. The `+1` of `3x+1` sits in this
display exactly twice: as the leading `1 +` (the q-difference inhomogeneity —
the affine constant the telescope leaves; `Θ_q` satisfies the inhomogeneous
merge law `Θ_q(z) = 1 + z·Θ_q(qz)`), and in the target-selection `−1/2`
normalization. MACHINE CHECK 1 (exact rationals, this session): closed form ≡
direct per-'1' series 2-adically to ≥ 900 bits at `d0 ∈ {1,2,3,5}`
(measured agreement valuations 945/943/940/931).

**The naive approximants, with the normalization LOUD.** The naive
approximant of order `i ≥ 1` is the partial sum

    P_i := −(1/2)(1 + Σ_{j=0}^{i−1} X_j).

Clearing denominators: `1 + X_0 = 2`, and every `j ≥ 1` term
`X_j = 2^{D_j+j}/3^{D_j}` has even numerator, so the factor 2 cancels and

    P_i = − M_i / 3^{D_{i−1}},   M_i = 3^{D_{i−1}} + Σ_{j=1}^{i−1} 2^{D_j+j−1} 3^{D_{i−1}−D_j} ∈ Z_{>0},

with `M_i` odd (every `j ≥ 1` summand even) and `3 ∤ M_i` (the `j = i−1`
summand is the unique one prime to 3). So **the denominator is exactly
`3^{D_{i−1}}` in lowest terms** — powers of 3 from the `q = 2/3` powers, as
the charge states. Archimedean size: the same series converges archimedean
(`X_j → 0` since `D_j ~ j²/2` beats `2^j`), so `|P_i| ≤ C(d0)` uniformly;
measured suprema `C(1) = 2.7930…`, `C(2) = 1.8447…`, `C(3) = 1.4503…`
(exact-rational maxima over `i ≤ 30`; the sequence `|P_i|` is increasing in
`i`, bounded by the archimedean sum). Hence the height

    H(P_i) := max(|M_i|, 3^{D_{i−1}}) = Θ(3^{D_{i−1}}),   3^{D_{i−1}} ≤ H(P_i) ≤ C(d0)·3^{D_{i−1}}.

**Normalization (fixed for this whole report).** For a rational approximant
`P = ±M/3^D` (lowest terms) to a 2-adic target `ν`, the approximation
exponent is

    μ(P) := v_2(ν − P) / log_2 H(P),

2-adic error valuation over archimedean log-height. (Denominator-height
`log_2 3^D = D·log_2 3` and full height `log_2 H` differ by the additive
constant `≤ log_2 C(d0)` — both normalizations give the same limit exponent;
displays below use denominator-height with the constant carried explicitly.)

**The error valuation, exact.** `ν − P_i = −(1/2) Σ_{j≥i} X_j`, and the
valuations `v_2(X_j) = D_j + j` are strictly increasing, so ultrametrically

>   **v_2(ν − P_i) = v_2(X_i) − 1 = D_i + i − 1,  exactly, for every i ≥ 1.**

MACHINE CHECK 2: exact match at all tested `(d0, i)`, `d0 ∈ {1,2,3}`,
`i ≤ 40` (high-index partial sums as 2-adic proxy; zero mismatches).
MACHINE CHECK 3: denominators exactly `3^{D_{i−1}}`, `M_i` odd and prime to
3, at all tested `(d0, i)`.

**The exponent, exact.** With `L3 := log_2 3 = 1.5849625007…`:

    μ_i = (D_i + i − 1) / (D_{i−1}·L3 + O(1))
        = (1/L3) · [ 1 + (d0 + 2(i−1))/D_{i−1} ] + O(1/D_{i−1})
        →  1/L3 = log_3 2 = 0.6309297535714574…

since `D_i − D_{i−1} = d_{i−1} = d0 + i − 1` and `D_{i−1} ~ i²/2`. The
convergence is **from above**, with excess `(d0 + 2i)/D_{i−1}·(1/L3) ~ (4/L3)/i`
(measured: `μ_10 = 0.8973`, `μ_80 = 0.6627`, `μ_320 = 0.6388` at `d0 = 1`).

>   **VERDICT (a): the recorded figure is CORRECT. The naive approximants of
>   the ray value achieve 2-adic approximation exponent exactly
>   `1/log_2 3 = log_3 2 = 0.63092975… `, as a limit approached from above;
>   no finite `i` changes the asymptotic class.**

**The crossover display (what integer exclusion requires).** Suppose
`ν = m ∈ Z_{≥0}`. For every `i`, `m − P_i = (3^{D_{i−1}} m + M_i)/3^{D_{i−1}}`
with numerator a NONZERO integer (the tail is 2-adically nonzero), and
`|3^{D_{i−1}} m + M_i| ≤ 3^{D_{i−1}} (m + C(d0))`. Since `3^{D_{i−1}}` is a
2-adic unit, the fundamental collision inequality `v_2(N) ≤ log_2|N|` for
`0 ≠ N ∈ Z` gives, for every `i`,

    v_2(ν − P_i) ≤ D_{i−1}·L3 + log_2(m + C(d0)).            (CROSSOVER)

So an exclusion of `ν` from `Z_{≥0}` by approximant supply demands, per
candidate `m`, ONE index `i` with `v_2(ν − P_i) > D_{i−1}·L3 + log_2(m + C)`
— i.e. **exponent > 1 in this normalization** (asymptotically, to kill all
`m` at once: `v_2` must exceed `log_2 H` by an unbounded margin infinitely
often). The naive supply is `v_2 = D_i + i − 1 = D_{i−1} + d0 + 2(i−1)`,
so the deficit is

    needed − supplied = (L3 − 1)·D_{i−1} − (d0 + 2i − 2) + log_2(m + C)
                      ~ 0.5849625·D_{i−1} → ∞.

**The gap between 0.63093 and the requirement, as a theorem-shaped display:**

>   supplied/required → `1/L3 = 0.63092975…` < 1 = required exponent;
>   multiplicative gap factor exactly `L3 = log_2 3 = 1.58496250…`;
>   additive deficit `(L3 − 1)·D_{i−1} + O(i) = 0.58496250…·D_{i−1} + O(√D)` bits.

(Measured, `d0 = 1`: deficit −3.15 bits at `i = 5`, +72.14 at `i = 20`,
+1689.48 at `i = 80` — MACHINE CHECK 5.)

**What the naive boundary actually buys, sharpened (new, exact).** Because
the deficit is briefly negative at small `i` (the `+i` bonus beats
`(L3−1)·D` while `D` is small), the naive data does exclude a FINITE integer
ball and nothing more: `ν = m` is refuted iff
`log_2(m + C(d0)) < B(d0) := max_{i≥1} [D_i + i − 1 − D_{i−1}·L3]`, and
`B(d0)` is attained in the first few blocks — computed exactly:
`B(1) = 3.4902` (at `i = 4`), `B(2) = 3.0752` (i = 3), `B(3) = 3.2451`
(i = 2), `B(d0) = d0` (at `i = 1`) for `d0 ≥ 4`. I.e. **the naive
approximants are exactly prefix-cylinder strength** — they exclude the
integers whose binary digits disagree with the computed prefix of `ν`
(`B(d0) ≈ d0 + O(1)` bits of it) and no others: the tautology reading of the
boundary, now with its constant. TIF*'s demand (every `m`, i.e. infinitely
many nonzero digits) is exactly the `exponent > 1` asymptotic regime; the
constant-factor `L3` gap is the whole distance. This is the exact content
behind the memory row `quality_calculus` (20.10)'s "trivial cut → 1/L3 =
0.631 quasi-linear" on this ray.

**What beats it (recorded, for contrast; no new consumption).** The
two-form Padé constructions (Väänänen–Wallisser 1989/1991 as imported on the
ramp lead `spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality`;
Rochev 2011 as imported on `routes/cyclotomic_hankel_2adic_window`) achieve
`n²`-gain forms whose 2-adic vanishing exceeds their archimedean height —
supra-crossover supply on exactly this ray (`γ = 1 − log2/log3 = 0.36907…
< Γ(1,0) = (3−√5)/2 = 0.38196…`, certificates `3^89 < 2^144`,
`199² < 5·89²`, as recorded there). Those closures are lead-level and
conditional on their imports; they are cited here as the existing
above-boundary supply, not consumed.

### 1.B — Part (b): the dimension-method shelf — located prints, exact transcriptions

The shelf splits into a CRITERIA layer (Nesterenko-type: converts a supply of
small integer linear forms into a dimension floor) and a CONSTRUCTION layer
(q-series-specific approximant machines feeding the criteria). Both were
hunted from primary sources; every transcription below is labeled PRIMARY
(read from the print itself this session), IN-REPO PRIMARY (read from a
fetched primary preserved in the corpus), or SECONDARY (zbMATH review
transcription — labeled per the charge; never a primary sighting).

#### 1.B.1 The criteria layer (place-split by design; published, multiple forms)

**(P1) Nesterenko 1985 (archimedean baseline).** Yu. V. Nesterenko, *On the
linear independence of numbers*, Mosc. Univ. Math. Bull. 40 (1985) no. 1,
69–74 (transl. of Vestn. Mosk. Univ. Ser. I 1985 no. 1, 46–49); Zbl
0572.10027. Statement as formulated in Lai (PRIMARY, read this session from
arXiv:2407.14236v2, Theorem 2.1): ξ_1…ξ_s ∈ R; integer forms
`L_n = Σ l_{n,i} X_i`; if `|L_n(1, ξ)| = exp(−αn + o(n))` (two-sided — an
exact rate) and `max_i |l_{n,i}| ≤ exp(βn + o(n))`, then
`dim_Q Span_Q(1, ξ_1…ξ_s) ≥ 1 + α/β`.

**(P2) Nesterenko 2012 — the p-adic criterion (THE p-adic dimension
estimate).** Yu. V. Nesterenko, *On a criterion of linear independence of
p-adic numbers*, Manuscripta Math. 139 (2012) no. 3–4, 405–414, DOI
10.1007/s00229-011-0521-2; Zbl 1270.11070. Formulation as used in print
(PRIMARY, read this session from Lai arXiv:2407.14236v2 Theorem 2.3, which
states it is the formulation of Sprang, Duke Math. J. 169 (2020), Theorem
1.4): ξ_1…ξ_s ∈ Q_p; integer forms `L_n`; α_1, α_2, β > 0 with

    exp(−α_1 n + o(n)) ≤ |L_n(1, ξ)|_p ≤ exp(−α_2 n + o(n)),
    max_i |l_{n,i}| ≤ exp(βn + o(n))                     (ARCHIMEDEAN height)

⟹  `dim_Q Span_Q(1, ξ_1…ξ_s) ≥ α_1 / (β + α_1 − α_2)`.

Two structural facts, both load-bearing for the audit: (i) the criterion is
**completion-split by construction** — smallness at the p-adic place, height
at the archimedean place (that is not the missing object; it is published,
since 2012); (ii) relative to (P1) it **loses the `+1`** (no renormalization
of the p-adic norm of the form — a p-adic number cannot be rescaled to size
≍ 1 by an integer unit): with a clean rate `α_1 = α_2 = α` the floor is
`α/β`, so **single-value irrationality (`s = 1`, floor > 1) demands
`α > β` — exactly the exponent-1 crossover of Part (a), in the criterion's
own currency.** The naive supply of Part (a) feeds (P2) with
`α/β = 1/L3 = 0.63093`: floor `0.63 < 1` — vacuous, and the two halves of
this report state one fact twice.

zbMATH review of the Manuscripta paper (SECONDARY, retrieved this session):
"The present article provides a p-adic analogue of the results in [the 1985
paper]… the proof there was highly based on certain geometric arguments that
could not be automatically carried over to the p-adic case. A recent
application of the new p-adic criterion is due to K. Väänänen and the
reviewer [= P. Bundschuh] [Int. J. Number Theory 7, No. 2, 431–447 (2011;
Zbl 1242.11048)]."

**(P3) Fischler–Zudilin 2010 (the divisor-split refinement, archimedean).**
S. Fischler, W. Zudilin, *A refinement of Nesterenko's linear independence
criterion with applications to zeta values*, Math. Ann. 347 (2010) 739–763.
Statement (PRIMARY via Lai Theorem 2.2): under (P1)'s hypotheses, if each
coefficient `l_{n,i}` has a positive divisor `d_{n,i}` with the divisibility
chain conditions and `d_{n,i} = exp(γ_i n + o(n))`, then
`d = dim ≥ 1 + (α + γ_1 + … + γ_{d−1})/β`. This is the published
"height hypotheses split between coefficients" shape (the Zudilin `Φ_n`
common-divisor dividend formalized per-coefficient). **No p-adic analogue of
(P3) is in print** (checked: Lai 2024/25 uses FZ only in the archimedean
half and plain (P2) p-adically, pulling the `Φ_n` divisor out globally —
which needs no refinement; Chantanasiri's ultrametric criteria (P4) are
Nesterenko-method and FZ-method for sequences, without the per-coefficient
divisor floor display; documented as an absence in §4).

**(P4) Chantanasiri 2010/2012 — the ultrametric criteria (C_p).**
A. Chantanasiri, *On the criteria for linear independence of Nesterenko,
Fischler and Zudilin*, Chamchuri J. Math. 2 (2010) no. 1, 31–46 (Zbl
1282.11080); *Généralisation des critères pour l'indépendance linéaire de
Nesterenko, Amoroso, Colmez, Fischler et Zudilin*, Ann. Math. Blaise Pascal
19 (2012) no. 1, 75–105 (Zbl 1252.11056). PRIMARY (AMBP PDF fetched from
Numdam and read this session). Théorème 1.3 (r = 1) / Théorème 1.7 (general
r), transcribed: ξ = (ξ_0,…,ξ_r) ∈ C_p^{r+1}; positive sequences A_n, B_n,
Q_n with `A_n → ∞`, `B_n Q_{n−1} → ∞`, `(B_n Q_{n−1})` nondecreasing;
integer forms L_n with

    H(L_n) ≤ Q_n  (archimedean height),   0 < |L_n(ξ)|_p ≤ 1/A_n,
    |L_{n−1}(ξ)|_p / |L_n(ξ)|_p ≤ B_n

⟹  `|ξ|_p · A_n < (r+1)! · (B_n Q_{n−1})^r · Q_n` for all large n —
a measure/transference display from which dimension floors and p-adic
irrationality measures are derived; her §2.2 gives the ultrametric criteria
for SEQUENCES (FZ-method), with the stated scope restriction (intro, p. 1):
in the ultrametric case the FZ method treats only elements of FINITE
extensions of Q_p (not all of C_p). Height: archimedean; smallness: |·|_p.
Again completion-split by design.

**(P5) The p-adic dimension method APPLIED — the zeta-value exemplars
(place-split, no q).** J. Sprang, *Linear independence result for p-adic
L-values*, Duke Math. J. 169 (2020) no. 18, 3439–3476 — the p-adic
Ball–Rivoal: `dim_Q Span_Q(1, ζ_p(3), ζ_p(5), …, ζ_p(s−1)) ≥
(1−o(1))·log s/(2(1+log 2))` (statement PRIMARY via Lai's intro, which also
records Sprang had removed the extra 1/2 in unpublished work). L. Lai,
*Small improvements on the Ball–Rivoal theorem and its p-adic variant*,
arXiv:2407.14236v2 (read whole this session): Theorem 1.2 raises the p-adic
constant to `1.009/(1+log 2)`, Claim 1.3 to `1.119356/(1+log 2)`; the proof
applies (P2) to forms `Φ_n^{−s/2} D_{6n}^s S_n` — the Zudilin cyclotomic
dividend entering numerator AND denominator of the Nesterenko ratio.
Also of record: L. Lai, J. Sprang, *Many p-adic zeta values are irrational*,
to appear Michigan Math. J., arXiv:2306.10393; P. Bel, *Fonctions L
p-adiques et irrationalité*, Ann. Sc. Norm. Super. Pisa (5) 9 (2010)
189–227; F. Calegari, *Irrationality of certain p-adic periods for small p*,
IMRN 2005 no. 20, 1235–1249 (the pre-criterion p-adic dimension-2 prints for
L-values); E. Bedulev, *On the linear independence of numbers over number
fields*, Math. Notes 64 (1998) 440–449 (Nesterenko method over number
fields); S. Dauguet, *Généralisations du critère d'indépendance linéaire de
Nesterenko*, thèse Paris-Sud 2014, tel-01084492 (PRIMARY, read: the criteria
census used to cross-check this inventory — its intro names exactly [Nes12],
[Cha12], [Bed98], [BV11], [Bel10] as the p-adic/number-field branch).
None of these touches a q-series at split-height q; they are the genre's
place-split exemplars.

#### 1.B.2 The construction layer at q — the Bundschuh–Väänänen series, and THE split-height print

**(P6) Bundschuh part I (the B3 shape; archimedean, INTEGER base).**
P. Bundschuh, *Arithmetical results on certain q-series, I*, Int. J. Number
Theory 4 (2008) no. 1, 25–43, DOI 10.1142/S1793042108001201; Zbl 1187.11021.
(The corpus's `[B3]` pointer "IJNT 4 (2008) 1–19" carries the survey's page
typo; Crossref + zbMATH pin pages 25–43. Identity of [B3] with part I is
fixed by the survey's own description matching the review.) zbMATH review
transcription (SECONDARY): K = Q or imaginary quadratic, `q ∈ O_K`,
`|q| > 1`; `P ∈ K[X]`, `deg P = l > 0`, `P(0) = 1`, `P(q^{−k}) ≠ 0`;
`A := dim_K ( K + Σ_{s=0}^{m−1} K·Σ_{j≥0} q^{−jhm} Π_{i<j} P(q^{−s−im}) )`.
Then for every h ≥ 0:

    A ≥ ((m+1)² − lm) / (l(m+2))          for m ≥ 2l,
    A ≥ ((m+1)² + l(m+2)) / (l(lm+m+2))   for m ≥ l² − 2.

IN-REPO PRIMARY corroboration (Väänänen, RIMS Kôkyûroku 1665 (2009) 47–59,
preserved at
`math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/evidence/assets/literature/vaananen_2009_survey.txt`):
the [B3]/[BV4] genre statement (Theorem 6 there, = part II's shape):
`q ∈ O_I` imaginary-quadratic INTEGER, G entire transcendental solving
`G(Q^m z) = R_0(z) G(z) + R_1(z)`, `l = deg R_0`, dimension estimate

    dim_I { I + Σ_{μ=0}^{m−1} I·G(αq^μ) } ≥ ((m+1)² + l(m+2) − 2(1−δ)l(m+1)) / (l(m+2+δ²lm))

for any δ ∈ [0,1] with `(m+1)² > (1−δ)2l(m+1) + δ²l²m`; "The proof of
Theorem 6 uses explicit approximation constructions and Nesterenko's
dimension estimate"; nontrivial iff `m ≥ 2l − 2`; at `l = 1` the survey adds:
[B3] gives "nearly the best possible value m", while full maximality `m+1`
at `l = 1` needs the AMV machinery ([V2] = Väänänen, Oulu preprint 2007).

**(P7) Bundschuh–Väänänen part II (archimedean, integer base).**
P. Bundschuh, K. Väänänen, *Arithmetical results on certain q-series, II*,
Int. J. Number Theory 5 (2009) no. 7, 1231–1245, DOI 10.1142/S1793042109002663;
Zbl 1290.11107. zbMATH summary (SECONDARY): more general polynomial
coefficients; K-vector space over Q or imaginary quadratic; "a new feature…
simultaneously positive and negative powers of q as interpolation points
leading to an extra parameter". Parts III and IV continue in Mosc. J. Comb.
Number Theory 1 (2011) no. 2, 3–26 (Zbl 1287.11089) and 2 (2012) no. 2, 3–21
(Zbl 1337.11045) — reviews API-blocked ("conflicting licenses"), journal
site down this session (mjcnt.phystech.edu, ECONNREFUSED; documented in §4).

**(P8) THE SPLIT-HEIGHT PRINT — Bundschuh–Väänänen 2011 (p-adic, RATIONAL
q).** P. Bundschuh, K. Väänänen, *An application of Nesterenko's dimension
estimate to p-adic q-series*, Int. J. Number Theory 7 (2011) no. 2, 431–447,
DOI 10.1142/S1793042111004071; Zbl 1242.11048. **PAYWALLED — documented
precisely:** https://www.worldscientific.com/doi/10.1142/S1793042111004071
returns HTTP 403 to this session (no page content visible, not even the
abstract); Unpaywall API checked live
(https://api.unpaywall.org/v2/10.1142/s1793042111004071) reports `is_oa:
false, oa_status: closed`, no OA location; Semantic Scholar lists no OA PDF;
no arXiv version exists; Bundschuh's old Cologne pages are dead. What IS on
record, zbMATH review transcription (SECONDARY, retrieved in full this
session):

> "Let p be a prime number and let q = u/v [with u, v] rational integers
> with v > 0, gcd(u,v) = 1 and **|q|_p > 1**. Let m be a positive integer and
> R_0, R_1 two polynomials in Q[z]. Denote by ℓ the degree of R_0. Let f be
> an entire transcendental p-adic function satisfying
> **f(q^m z) = R_0(z) f(z) + R_1(z)**. Assume f(0) = 1 if R_1(0) = 0 and
> R_0(0) ∈ q^{−N} otherwise. Let α ∈ Q^× satisfy R_0(αq^{−k}) ≠ 0 for all
> k ≥ m. Assume m ≥ ℓ. The main result… is a lower bound for the dimension
> of the Q-vector space spanned by the m+1 numbers 1 and f(αq^{−μ}),
> μ = 0, 1, …, m−1. This is a p-adic analog of [part II]. The proof involves
> p-adic considerations, including a p-adic criterion for linear independence
> due to [Nesterenko, Manuscripta Math., DOI 10.1007/s00229-011-0521-2]."

**Reading, exact.** In Q_p, `|q|_p > 1` forces `p | v` — the hypothesis
CANNOT be met by an integer q; the p-adic member of the genre is
**inherently rational-base**: numerator height `|u|` and p-adic gauge
`|q|_p = p^{v_p(v)}` split, i.e. the school's `γ = 1 + log|s|_p/log h(q) > 0`
is admitted BY THE HYPOTHESIS SHAPE. At our pair: `q = 3/2` (m = 1 Tschakaloff
frame: `T_q(qz) = 1 + qz·T_q(z)`, so `R_0(z) = qz`, `ℓ = 1`, `R_1 = 1`,
`m ≥ ℓ = 1` — hypothesis-legal), or `q = 3^c/2^{c+h}` on corridor cells.
**The dimension-bound FORMULA (the window arithmetic — whether the printed
floor is nontrivial at `λ = log h(q)/log|q|_p = L3`, and what it yields at
`(u, v) = (3, 2)`) is exactly the paywalled content**; the review does not
transcribe it. The 130.4 queue already routes the decide to angle 2's BV
IJNT 2011 pull (one of the two named R1-closure pulls); this report supplies
the bibliographic pin, the paywall documentation, and the structural cap
(§1.C) that bounds what any answer can buy.

**(P9) The adjacent full-independence prints (for the perimeter, recorded
in-corpus; cited not re-fetched).** Väänänen–Wallisser, Manuscripta Math. 65
(1989) 199–212 (p-adic, split-height, `Γ(ℓ,σ)` window: `Γ(1,0) = (3−√5)/2`,
`Γ(2,0) = (5−√17)/4`; page-image fidelity recorded on the ramp lead);
Väänänen–Wallisser, J. Number Theory 39 (1991) 225–236 (measure strength
`θ ≈ 48.93` at `(2/3, 2, D = 1)`; primary-read on the ramp lead); Rochev,
Izv. Math. 75:1 (2011) 177–221, Theorem 1.1 (p-adic, m-point,
cyclotomic-Hankel; threshold `T(m; s_1…s_m) > log_2 3` iff `s ≤ 2`;
statement primary-verified on `routes/cyclotomic_hankel_2adic_window`, with
the period-perimeter measured on `leads/hankel_window_period_perimeter`:
period 1 whole-corridor, period 2 costs factor 2.2239 in the
cyclotomic-dividend exponent at m = 4). Väänänen–Zudilin ("VZ3"),
*Linear independence of values of Tschakaloff functions with different
parameters*, J. Number Theory 128 (2008) no. 9, 2549–2558 (Zbl 1173.11044;
review API-blocked; the corpus's 20.13 school_frontier_facts row records it
as multi-modulus at INTEGER base — carried at that recorded standing, one
unread trail).

**(P10) Nearest-print periphery (checked, one line each).** Merilä, *On
arithmetical properties of certain q-series*, Results Math. 53 (2009)
129–151 (Zbl 1192.11041; SECONDARY review read): Padé-2nd-kind measures for
RESTRICTED linear forms (`h_2 h_3 = 0`-type constraints — partial-independence
shape) in values of Heine series `f_s(z) = Σ z^n/(1−q^{sn+1})`, over ANY
number field K with `q ∈ K^*`, `|q|_v < 1` for a suitable valuation v, form
estimated in that SAME `|·|_v` — place-general but SAME-place smallness
(no completion split; and q-log class, no inhomogeneity of our shape).
Katsurada, Results Math. 14 (1988) 318–329 and Math. Ann. 284 (1989)
449–460 (survey pointers [Ka1]/[Ka2]; archimedean measure prints of the
same lineage). Stihl, Math. Ann. 268 (1984) 21–41 (archimedean multi-point
Heine independence; its Hilfssatz 4 is the integrality engine VW 1991 uses —
already recorded on the ramp lead's measure-companion section). Amou–
Matala-aho–Väänänen, Acta Arith. 127 (2007) 309–335: window tops at 1.0725 <
L3 at every m (recorded in-corpus, `leads/qdifference_window_correction`,
D2 retired negative). Töpfer's and Bedulev's criteria: archimedean/number-
field, no q-arithmetic. Bertrand's multiplicity estimates for q-difference
operators (survey ref [Be], Pisa volume): zero-estimate infrastructure, no
arithmetic window — nearest tool for any future variable-modulus attempt.

### 1.C — The structural cap: what ANY dimension floor can buy on multi-point cells (exact; statement-level)

Let a cell's seed collapse be `ν = r_0 + Σ_{j=1}^{m} r_j θ_j` with rational
`r_j`, not all zero for `j ≥ 1`, θ_j the theta values at the cell's m points
(for the exactly-linear ray, `m = 1`, `θ_1 = Θ_q(2q^{d0})`, `r_1 = −1/2`;
for period-p quasi-affine cells, `m = 2p` — the collapse display is the
reach package's, SHADOWED, see the flag below). If `ν ∈ Q`, then
`Σ r_j θ_j ∈ Q` is ONE nontrivial rational relation among `{1, θ_1, …, θ_m}`,
hence

    dim_Q Span_Q(1, θ_1, …, θ_m) ≤ m.

>   **A dimension floor kills rational ν on an m-point cell iff the floor
>   EXCEEDS m** (then dim ≥ m+1 > m, contradiction). A floor of 2 — the
>   memory row's "floor dim ≥ 2" — kills rational ν **only at m = 1**, where
>   "dim ≥ 2" IS irrationality of the single value. For m ≥ 2, "dim ≥ 2" is
>   consistent with `ν ∈ Q` (it excludes only all-θ_j-rational) and kills
>   nothing.

Against the printed floors (part I's, the genre's recorded exemplar — the
only member with its floor formulas transcribed): at `l = 1`,

    floor_1(m) = (m² + m + 1)/(m + 2):   m=2: 7/4;  m=3: 13/5 = 2.6;  m=4: 7/2 = 3.5
    floor_2(m) = ((m+1)² + m + 2)/(2m + 2):  m=1: 7/4;  m=2: 13/6 = 2.1667;  m=3: 21/8;  m=4: 31/10 = 3.1

`floor_2(m) > m ⟺ m² − m − 3 < 0 ⟺ m ≤ 2`. So **at integer base and
`l = 1` the printed B3 floors exceed m only at m ≤ 2** (m = 1: 7/4 > 1 —
single-value irrationality; m = 2: 13/6 > 2 — full 2-point independence),
and are strictly below m for every m ≥ 3 — in particular
`floor(4) = 3.5 < 4` at the reach demand's `m = 4` (period 2). Split-height
degradation (the λ = L3 price the p-adic version must pay in the Nesterenko
ratio) can only lower these. **Conclusion: the dimension method's published
floors are structurally capped below the m-threshold that a multi-point
rationality kill demands, for every m ≥ 3, ALREADY at integer base; its
m ≤ 2 successes coincide with the full-independence perimeter that
VW/AMV/Rochev already measure at this pair.** (Scope honesty: the cap is
exact for part I's printed floors; parts II–IV's and P8's floor formulas are
unread — parts II–IV reviews license-blocked/site-down, P8 paywalled — but
all are stated by their own authors/reviewers as the same genre "nearly m at
best" (survey, l = 1 comment), and no located member prints a floor > m for
m ≥ 3.)

A second, independent mismatch: **orbit geometry.** P6–P8's m points are
SUCCESSIVE q-power points `αq^{−μ}` of ONE `q^Z`-orbit (P7 adds negative
powers — still one orbit). The multi-point cells' points sit in DISTINCT
`q^Z`-orbits (ratios `σ^k 2^{eH} ∉ q^Z` — the reach package's
hypothesis-(i) check; SHADOWED, cite-only). Within one orbit the merge law
aggregates the points into one value plus rationals, so single-orbit
multi-point floors do not even pose the cells' question. The dimension
genre's frame and the cells' demand are disjoint at the input.

---

## 2. APPLICABILITY AUDIT against the exact target (with the sign-site answer per print)

Exact target restated: a p-adic q-difference/Mahler-type irrationality or
integer-exclusion print applying at `q = 2/3`, `z = 2(2/3)^{d0}` in Q_2,
excluding nonnegative-integer values of `ν = −(1 + Θ_q(2q^{d0}))/2`, ray
depth schedule `D_i = i·d0 + i(i−1)/2` (exactly linear), beating the
naive-approximant boundary `1/log_2 3 ≈ 0.63093 < 1`.

| Print | Place / q-hypothesis at target | Ladder hypothesis on the ray | Beats 1/L3? | WHERE its arithmetic sees the +1 (the q-difference inhomogeneity) |
|---|---|---|---|---|
| (P1) Nesterenko 1985 | R only | n/a (criterion) | n/a — converts supply, adds none | NOWHERE — pure criterion, homogeneous in the abstract forms; the +1 can enter only through the forms fed to it |
| (P2) Nesterenko 2012 | Q_p ✓ (criterion; height archimedean, smallness p-adic — completion-split by design) | n/a (criterion) | n/a — with naive supply the floor is exactly `1/L3 = 0.63093 < 1`: vacuous; demands supply with `α > β` (exponent > 1) | NOWHERE — same; note it also DROPS the archimedean criterion's `+1` in the floor (no renormalization), so the crossover it demands is exactly Part (a)'s |
| (P3) FZ 2010 | R only | n/a | n/a (divisor-split dividend; archimedean only) | NOWHERE — criterion |
| (P4) Chantanasiri 2010/2012 | C_p ✓ (heights archimedean) | n/a | n/a — measure-shaped conclusions from given supply | NOWHERE — criterion |
| (P5) Sprang/Lai/Bel/Calegari | Q_p ✓ but L-values, no q | ladder N/A — not a q-ladder object | their supply is zeta-specific (Volkenborn/Hurwitz interpolation) — does not transpose | the p-adic Hurwitz interpolation replaces the telescope; no `v_2(x+1)`-shaped site; not this lane's object |
| (P6) Bundschuh 2008 (part I) | ARCHIMEDEAN, `q ∈ O_K` integer — target q = 2/3 EXCLUDED by hypothesis (γ = 0 only) | ladder shape MET on the ray in form (exact q-power ladder) but at the wrong place/base | NO at target (place+base fail) | the equation class `G(Q^m z) = R_0 G + R_1` carries the inhomogeneous slot `R_1` (for Tschakaloff `R_1 = 1` — literally the `1 +` of `1 + Θ_q`); the PROOF's arithmetic (per the transcribed statements) reads only degrees/heights of `R_0` and the carriers `P(q^{−k})` — at our pair those homogeneous carriers are 2-adic units (the recorded cut_criterion_wall objection transposes verbatim); the +1 sits in the equation, never in the valuation fight |
| (P7) BV 2009 (part II) | same as P6 | same | NO at target | same as P6 |
| (P8) **BV 2011 (p-adic)** | **Q_p ✓, q = u/v RATIONAL, |q|_p > 1 ✓ — the hypothesis fits `q = 3/2` and every corridor modulus; the ONLY located dimension print whose hypotheses admit the split-height pair** | MET on the ray: `(m, ℓ) = (1, 1)` Tschakaloff frame `R_0 = qz`, `R_1 = 1`; exactly-linear schedule = exact ladder ✓ | **UNDECIDED — the floor/window formula is the paywalled content.** Structurally capped (§1.C): at m = 1 a floor > 1 would be single-value irrationality = a qualitative SECOND citation beside VW 1989/1991 and Rochev (no new reach); at m ≥ 3 the genre's floors sit below m (no multi-point kill); m = 2 coincides with the known perimeter | as P6: the inhomogeneity is admitted in the hypothesis (`R_1(0) ≠ 0` case explicitly allowed, with `R_0(0) ∈ q^{−N}`), i.e. the `1 +` of `1 + Θ_q` enters as the equation's affine constant and as target selection; no `v_2`-site in the size arithmetic (the carriers are `R_0(αq^{−k})` products — 2-adic units at our pair) |
| (P9) VW 89/91, Rochev, VZ3 | recorded in-corpus: VW/Rochev cover the ray (full independence, split-height, in-window); VZ3 integer-base multi-modulus | MET (recorded) | VW/Rochev YES (the existing above-boundary supply, conditional imports on their leads); VZ3 NO (base) | VW: the +1 consumed in the integer coordinate `H_0` (the n = 0 rung — recorded at the ramp lead's measure section); Rochev: the merge law `f(qx) = xf(x) + 1` seeds the `v_n` construction (recorded on the hankel route) |
| (P10) Merilä/Katsurada/Stihl | same-place smallness (|q|_v < 1 at the measuring place) or archimedean; q-log/Heine class | not our ladder class | NO | q-log class: denominators `1 − q^{sn+1}`, no inhomogeneity of our shape — PRE-KILLED for direct consumption against ν by the sign-site test |

**Sign-site summary (the mandatory answer).** The criteria layer sees the +1
NOWHERE — an acceptable, informative answer: criteria are homogeneous
machines; all Collatz-signal must ride the supplied forms. The construction
layer (P6–P8) admits the +1 exactly once, as the q-difference inhomogeneity
`R_1` — the same site as the corpus's `1 + Θ_q` display — but its
size/valuation arithmetic runs entirely on homogeneous carriers
(`3^i − 2^i`-type q-factorial content, 2-adic units at (3,2)); no located
print's smallness accounting contains a `v_2(x+1)`, `2^g − 1`, or window-
factor site. The recorded cut_criterion_wall objection (fence, cited not
re-argued) holds across the whole dimension shelf; nothing here reopens the
walled lane (no type-(19) one-form criterion is proposed; the reopening
events R1/R2/R3 of `leads/qdifference_window_correction` are untouched —
this report's P8/P9 facts land on the R1-letter's territory already marked
ANSWERED-for-the-ray there, and add the dimension-genre wing).

**Serve-verdicts demanded by the charge (part b(ii)):**

1. **The digit_forcing door's bar (live shape (i)** — a 2-adic finiteness
   principle on the lacunary series for `ν(w*)`, bar = unbounded `ν(w)` digit
   support on a stated SUB-critical sub-class): **NOT SERVED.** Two exact
   reasons. (α) Ladder-exactness fails at the bar's concentrated instance:
   the tower word `w*` (THEOREM T's; deficit slope 1/4, one-density → 1,
   `t/L → 4` — read from `leads/digit_forcing_alignment_bridge`) has
   geometrically growing blocks — no fixed-q theta ladder; every print on
   this shelf requires the fixed-modulus ladder (`f(q^m z) = …`). The
   would-be object is a VARIABLE-MODULUS dimension print — located: NONE
   (this is entry-5's named missing object, restated in the dimension
   currency). (β) On the sub-class the shelf CAN reach — quasi-affine
   corridor words, which ARE sub-critical in L605's exact sense
   (`⌊O_i·L3⌋ − t_i − d_i ~ (c·L3 − c − h)·i²/2 → +∞` on the corridor;
   L605 read live, proved tier 0, unshadowed) — the dimension floors add
   nothing beyond the full-independence prints already recorded (P9), and
   family kills there do not touch the door's standing obstruction (packet
   nonvanishing on general sub-critical ground). Independence statement:
   these facts serve the TIF shelf's ledger; no L604/L605 consumption is
   posed; the demand-rate door (map gap g1) is not fed by this angle beyond
   the negative pricing above.
2. **Entry-5 general-word-transfer demands** (variable-modulus /
   infinite-point / higher-dimensional Mahler prints with non-quasi-affine
   second differences; ≥ 2.2239× Rochev dividend at m = 4): **NOT SERVED.**
   No variable-modulus or infinite-point dimension print exists (§4); at
   m = 4 the genre's printed floors (3.5 / 3.1 < 4) sit below the kill
   threshold BEFORE the 2.2239× dividend question is even posed — the
   dimension route is not a candidate supplier for the period-2 successor
   demand.
3. **The rank-1 door's low-sub-corridor rate gap** (polynomial-measure
   prints for two-point 2-adic theta values on the low sub-corridor): **NOT
   SERVED.** The criteria layer (P2/P4) yields measures only as good as the
   supplied construction; no located construction print supplies
   supra-crossover forms at period ≥ 2 moduli (that is the same perimeter
   wall); Rochev's own measure is weaker than every polynomial bound
   (recorded on the hankel route). The rate gap stands.
4. **Therefore (charge part b(iii)): the `dimension_method_split_height`
   row stays a ledger-only placeholder** — with two corrections/sharpenings
   to enter on the row (facts, not leads): (i) the row's operative clause
   "a floor dim ≥ 2 at γ > 0 would kill rational ν on multi-point cells" is
   FALSE AS WORDED for m ≥ 2 points (the §1.C cap: a kill needs floor > m;
   dim ≥ 2 kills only at m = 1, where it is single-value irrationality —
   duplicate coverage); (ii) the split-height question is now pinned to one
   named paywalled print (P8) whose hypotheses DO admit the pair and whose
   window formula is the single unread datum — the decide is angle 2's BV
   IJNT 2011 pull, and §1.C caps its possible yield at "qualitative second
   citation (m ≤ 2)" regardless of outcome.

**CONDITIONAL-PENDING-RULING (the one would-be lead touching L600–L603).**
The 20.13 row's staged first increment — "run the B3 construction shape at
the reach card's ℓ = 3 family; kill test: same Γ(ℓ,0) window → DIES" —
consumes the reach package's collapse classification and cells (L602, with
L603's no-cancellation fixing ℓ) — SHADOWED. It is NOT posed as a lead here.
Recorded as a conditional note only: IF the parent's ruling clears the reach
package, §1.C already answers the staged kill test in the negative direction
without any probe spend — the ℓ = 3 (m ≥ 3) family sits beyond the genre's
printed floor cap, so the increment would DIE at the cap before reaching its
named window test; the probe should not be funded even then. If the ruling
refutes the package, the multi-point cells dissolve and the placeholder row
loses its only multi-point consumer.

---

## 3. PRICED BRIDGE OBLIGATIONS (for anything proposed here)

Nothing in this report is proposed for consumption; the three would-be
bridges are priced for the record:

1. **Angle 2's P8 pull (already queued; not this angle's spend):** obtain
   BV IJNT 7:2 (2011) 431–447 (library/ILL-shaped — no OA path exists per
   §1.B.2's documentation) and transcribe Theorem 1's floor formula +
   window; decision value per §1.C: bounded at "qualitative second citation
   for single-value irrationality at (3,2)" (m ≤ 2), or a clean negative.
   Zero reach beyond the known perimeter either way.
2. **A p-adic Fischler–Zudilin divisor-split criterion** (the absent object
   in §4, item 3): pricing = new criterion mathematics (the FZ divisibility-
   chain argument re-run against Nesterenko 2012's p-adic geometry — the
   Manuscripta paper's own point is that the 1985 geometric argument does
   NOT transfer automatically), THEN a construction whose per-coefficient
   divisors at split-height q are large enough to close the `(L3 − 1)`
   deficit — i.e. a cyclotomic-dividend supply ≥ the hankel route's
   2.2239× bar at m = 4. Both halves are genuinely new mathematics, not
   retrieval; neither is proposed.
3. **A variable-modulus dimension print** (entry-5's object in this
   currency): absent from the record (§4, item 2); pricing recorded on the
   93.4 staging (map entry-5) — new mathematics; the nearest printed
   infrastructure is Bertrand's multiplicity estimates for q-difference
   operators (zero estimates only, no arithmetic window).

---

## 4. ABSENCE DOCUMENTATION (clean absences, with nearest prints and exact gaps)

1. **A computed split-height dimension WINDOW at (3,2) — ABSENT from the
   open record.** Nearest print: P8 (BV 2011) — hypotheses verified to admit
   the pair (rational `q = u/v`, `|q|_p > 1`, SECONDARY transcription of the
   full hypothesis block); the floor/window formula itself is behind
   WorldScientific's paywall (403 at
   https://www.worldscientific.com/doi/10.1142/S1793042111004071; Unpaywall:
   closed, no OA location; no arXiv version; author pages dead; MJCNT
   mirrors down). Exact gap: the printed lower-bound formula's value at
   `(u, v, m, ℓ) = (3, 2, 1, 1)` and its `λ = L3` dependence.
2. **Any variable-modulus / infinite-point / non-ladder dimension print
   (entry-5's object) — ABSENT.** Searched: the Nesterenko-criterion
   application literature (q-series wing: B3 lineage I–IV, P8; zeta wing:
   Ball–Rivoal/Sprang/Lai; L-value wing: Bel/Calegari), the criteria
   literature (Nesterenko 1985/2012, FZ 2010, Fischler 2012/2013 vector and
   oscillating variants, Chantanasiri 2010/2012, Bedulev 1998, Dauguet
   2014). Every q-series member requires a FIXED modulus ladder
   `f(q^m z) = R_0 f + R_1`. Nearest miss: BV part II's "positive and
   negative powers" extension — still one orbit, one modulus. Exact gap:
   any dimension floor for values of a q-series whose exponent word has
   non-quasi-affine second differences (the tower word `w*`'s class).
3. **A p-adic analogue of the Fischler–Zudilin divisor-split refinement —
   ABSENT.** Nearest prints: FZ 2010 (archimedean, transcribed at P3);
   Chantanasiri 2012 (ultrametric criteria for sequences by the FZ method,
   PRIMARY-read — but without the per-coefficient divisor floor display);
   Lai 2024/25 (p-adic dimension floors — pulls the cyclotomic divisor out
   GLOBALLY, needing no per-coefficient split; his archimedean half uses FZ,
   his p-adic half uses plain Nesterenko 2012). Exact gap: a criterion
   giving `dim ≥ α_1/(β + α_1 − α_2) + Σγ_i/(…)`-type credit for
   per-coefficient divisors, valid with p-adic smallness. (Flagged because
   the corpus's cyclotomic-dividend supply — `Φ_j(3^c, 2^{c+h})` 2-adic
   units of full archimedean size — is exactly per-coefficient-divisor
   shaped; if the reach ruling clears the theta flank, this absent object
   is the natural criterion-side complement. No lead posed; the
   consumption home would be shadow-adjacent.)
4. **Parts III/IV floor formulas — UNREAD.** Mosc. J. Comb. Number Theory 1
   (2011) no. 2, 3–26 and 2 (2012) no. 2, 3–21; zbMATH review bodies
   API-blocked ("conflicting licenses"); journal host mjcnt.phystech.edu
   unreachable this session (TLS connect refused). Both are archimedean
   continuations per their series position; carried as unread trails, not
   candidates (place fails at target regardless).
5. **What was NOT found anywhere (the headline absence, confirming the
   memory row's core):** no published dimension-method print, at any base
   class, whose floor exceeds the point count m for m ≥ 3 — the multi-point
   rationality-kill threshold. The genre's own survey states the l = 1
   ceiling as "nearly… m" (IN-REPO PRIMARY, Väänänen 2009). This absence is
   structural (§1.C), not a retrieval gap.

---

## 5. STRONGEST LEAD (one line)

The split-height dimension question is now a single paywalled formula —
Bundschuh–Väänänen, IJNT 7:2 (2011) 431–447, hypotheses verified to admit
`q = 3/2` in Q_2 — and the exact §1.C cap (a rationality kill on an m-point
cell needs floor > m; printed floors top out below m for m ≥ 3, and at
m ≤ 2 duplicate the VW/Rochev perimeter) bounds its best possible yield at
"qualitative second citation," so the row stays ledger-only and the staged
ℓ = 3 probe should be cancelled-at-cap even if the reach shadow lifts
[CONDITIONAL-PENDING-RULING for that last clause].

---

### Sources

Primary sightings this session: [Lai, arXiv:2407.14236v2 PDF](https://arxiv.org/pdf/2407.14236) (read whole: Theorems 2.1/2.2/2.3 with the Nesterenko 1985/2012 and FZ 2010 statements, Sprang/Lai p-adic floors, bibliography); [Chantanasiri, AMBP 19 (2012), Numdam PDF](http://www.numdam.org/article/AMBP_2012__19_1_75_0.pdf) (Théorèmes 1.3/1.7 transcribed); [Dauguet thesis, HAL tel-01084492](https://theses.hal.science/tel-01084492/document) (criteria census + bibliography); in-repo primary asset `vaananen_2009_survey.txt` (RIMS 1665 (2009) 47–59: Theorem 6, B3/BV4 genre statement, reference list). Bibliographic pins: [Crossref BV series records](https://api.crossref.org/works?query.bibliographic=Arithmetical+results+on+certain+q-series+Bundschuh) (part I 4:1 25–43; part II 5:7 1231–1245; IJNT 2011 TOC row "An application of Nesterenko's dimension estimate to p-adic q-series" 7:2 431–447). SECONDARY (labeled): zbMATH Open API reviews Zbl 1242.11048 (BV 2011 — full hypothesis block quoted in §1.B.2), Zbl 1187.11021 (part I floors), Zbl 1290.11107 (part II summary), Zbl 1270.11070 (Nesterenko 2012), Zbl 1192.11041 (Merilä), Zbl 1173.11044 (VZ3 — bibliographic only), Zbl 1282.11080/1252.11056 (Chantanasiri). Paywall documentation: [WorldScientific DOI page](https://www.worldscientific.com/doi/10.1142/S1793042111004071) (HTTP 403, no content visible), [Unpaywall record](https://api.unpaywall.org/v2/10.1142/s1793042111004071) (`is_oa: false`, `oa_status: closed`). Corpus pages read live: `math/lemmas.md` rows L577, L600–L605 (L600–L603 SHADOWED), `leads/qdifference_window_correction`, `doors/digit_forcing`, `leads/tschakaloff_ramp_seed_irrationality`, `leads/hankel_window_period_perimeter`, `routes/cyclotomic_hankel_2adic_window`, `leads/digit_forcing_alignment_bridge`, `leads/qdiff_tschakaloff_transposition`. Machine checks: exact-rational Python (fractions), five checks, all green, this session (script inline in the transcript; constants reproduced in §1.A).

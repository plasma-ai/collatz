# 20.14 retrieval — angle 2: qseries_measure_exponent

**Everything below is tier-0 lead language (author-recorded retrieval scratch). No tier is
asserted for any statement; no verification of any proof was performed or is claimed.
"Transcribed" means: read from the named source and copied; "scout arithmetic" means: my
evaluation of a printed formula at the target parameters, part of the applicability audit,
not a print.**

**The exact target audited against, verbatim from the pose:** with `q = 2/3` and
`z = 2·q^{d0}` in `Q_2` (integer `d0 ≥ 1`), the value `Θ_q(z) = Σ_{i≥0} q^{i(i−1)/2} z^i`;
`|q|_2 = |2/3|_2 = 1/2 < 1` so the series converges 2-adically; working place `p = 2`;
term exponents ride the exactly linear-plus-triangular ladder `D_i = i·d0 + i(i−1)/2`.
Exclusion target: `ν = −(1 + Θ_q(2q^{d0}))/2 ∉ Z_{≥0}` (excluding nonnegative integers
suffices; full irrationality over `Q` inside `Q_2` is stronger and also fine). Equivalent
reduction used throughout the audits: `ν ∈ Z_{≥0} ⟺ Θ_q(2q^{d0}) ∈ {−1, −3, −5, …}`, so
any 2-adic irrationality (or rational-value exclusion) print for `Θ_q(2q^{d0})` kills the
integer completion. Strength bar: beat the naive-approximant boundary exponent
`1/log₂3 ≈ 0.63093 < 1` (truncation approximants only achieve it; exclusion needs
exponent `> 1`-strength or a finiteness principle).

**Lens (grading pose):** completion pair = word-side series completion (`Θ_q` on the
exactly-linear ray) vs realizer-side completion (`M ∈ Z_{≥0}` through the cylinder
identity, claim L601: `x_r = P_r(M + S_r)`, `ν(w) = −S_∞`). Pinch: a print bounding
2-adic approximability (or excluding integrality) of the series value excludes the
integer completion — realization dies on the stratum. Sign-site: the `+1` is the
telescope constant, the q-difference inhomogeneity (the leading `1 +` in `1 + Θ_q`).
Standing objection answered print-by-print below: the q-factorial carriers `3^i − 2^i`
are 2-adic units, never a `v_2(x+1)` site — each section says where (if anywhere) the
print's arithmetic sees the inhomogeneity; a print with no locatable `+1` entry is
flagged pre-killed at grading.

**Named consumer:** `spine_potential/L527_g1_tower_kill/doors/digit_forcing` — live shape
(i) is a 2-adic finiteness principle (Strassmann/Mahler) on the explicit lacunary series
`ν(w) = −1 − Σ_J 2^{z_J}/3^{k_J}`; its bar: force unbounded `ν(w)` digit support on a
stated SUB-critical sub-class (slope 1/4 vs critical ≈ 0.585; super-critical is banked by
THEOREM R2). Each section prices whether/how the print could serve that bar.

**Window dictionary used below (scout normalization):** for `K = Q`, working place
`v = 2`, base pair `(3,2)`: in the `|q|_v > 1` normalization (`q = 3/2`),
`λ = log h(q)/log|q|_v = log 3/log 2 = log₂3 ≈ 1.5849625`; in the `‖q‖_v < 1`
normalization (`q = 2/3`, AMV 2007), the same ratio appears as `λ = −log₂3`. The
recorded in-window certificate of the corpus: `L3 = log₂3 < 144/89 < φ`
(`144/89 = 1.6179775…`, `φ = 1.6180339…`). Scout arithmetic used repeatedly:
`log₂3 = 1.5849625…`.

---

## VERDICT IN ONE PARAGRAPH (details per print below)

No retrieved published print gives a p-adic-place window covering `ω₂ = log₂3` **for the
triangular-ladder (theta/Tschakaloff) class** — the corpus's minted 2-adic transposition
(window up to `φ`) remains the only theta-class instrument covering `(3,2)`, still
unpublished and R2-gated. However the sweep found a **published, in-window, 2-adic
exponent at exactly `(3,2)`** on the *neighboring* q-series class:
Bundschuh–Väänänen, Compositio Math. 91 (1994), Theorem 2, special point `α = −1`:
window `λ < (1/2 + π^{−2})^{−1} = 1.6630… ⊃ log₂3`, printed exponent evaluating to
`≈ 21.31` at the target — for the pair `(E_q(−1), E_q′(−1))`, `q = 3/2`, place `v = 2`
(the q-exponential product / q-logarithm ladder: linear exponents, homogeneous
q-difference equation, **no +1 site** — pre-killed for direct consumption, decisive as
window precedent). D2 (AMV Acta Arith. 127 (2007)) is **retrieved in full (primary, CC-BY)
and retired with a negative verdict at `(3,2)`**: right ladder class, place-general
including `p = 2`, has the `+1` coordinate — but its printed window tops out at
`B/A ≈ 1.0725 < log₂3` at the Tschakaloff parameters. The R1 gap now hangs on two
newly-priced retrieval debts on the right ladder at the right places:
Sankilampi–Väänänen 2007 (v-adic window `γ < M/(M−1)`, `M` unpinned) and
Väänänen–Wallisser 1989 (p-adic theta measure for the exact inhomogeneous equation
`f(qx) = 1 + x·f(x)`, exponent `L(q,p,J,K)` explicit in the paper, unread).

---

## PRINT 1 — Zudilin, arXiv math/0506086 (the theta-class archimedean window; primary, read whole)

**Citation.** Wadim Zudilin, *An elementary proof of the irrationality of Tschakaloff
series*, arXiv:math/0506086 [math.NT] (5 June 2005); published: Fundam. Prikl. Mat. 11
(2005), no. 6, 59–64; English transl. J. Math. Sci. (N.Y.) 146 (2007), no. 2, 5669–5673
(Zbl 1204.11112). Sole theorem (unnumbered, "Theorem"). Primary PDF read whole this sweep.

**Transcribed statement.** `T_q(z) = Σ_{n=0}^∞ z^n q^{−n(n−1)/2}` (display (1)),
convergent in the whole complex z-plane whenever `|q| > 1` (archimedean absolute value —
the place is fixed by this convergence sentence and by the closing Lemma, which is stated
for "an irrational real number").

> **Theorem.** Let `q = q₁/q₂` and `z` be non-zero rational numbers, where `|q| > 1` and
> `q₁, q₂ ∈ Z`. Suppose that the non-negative number `γ = log|q₂|/log|q₁|` satisfies
> `γ < γ₀ = (3−√5)/2`. Then the value `T_q(z)` is irrational. Moreover, for any `ε > 0`
> there exists a positive constant `b₀(ε)` such that
> `|T_q(z) − a/b| > |b|^{−1−(√5−1)/(2(γ₀−γ))−ε}`  (2)
> for all integers `a` and `b` with `|b| ≥ b₀(ε)`.

Printed exponent: `μ(γ) = 1 + (√5−1)/(2(γ₀−γ)) (+ε)`; scout arithmetic: at `γ = 0`
(integer base) `μ = 1 + (√5+1)/2 = φ² = 2.618…`; `μ → ∞` as `γ → γ₀^− = 0.381966…`.
Construction (transcribed): `R_n(T;q) = (1−qT)⋯(1−q^nT) = Σ_k C_k(q)T^k`, `C_k ∈ Z[q]`,
`deg C_k ≤ n(n+1)/2` (5), clearing `q₂^{n(n+1)/2} C_k(q₁/q₂) ∈ Z` (6); `m = ⌊βn⌋` with
`β = (√5−1)/2` the positive root of `x² + x − 1`; series (7)
`I_n = Σ_{t≥1} R_n(q^{−t};q) z^{t+m} q^{−(t+m)(t+m−1)/2}`; integer form (9)–(10)
`Ĩ_n = z₁^n z₂^m q₁^{m(m−1)/2} q₂^{n(n+1)/2+n(n−1)/2+nm} I_n = B_n·T_q(z) − A_n`,
`A_n, B_n ∈ Z`; heights (13) `lim log|B_n|/(n² log|q₁|) = √5(√5+1)/4 = 1.809…`; smallness
(14) `lim log|Ĩ_n|/(n² log|q₁|) = −√5(√5+1)(γ₀−γ)/(2(√5−1)) < 0`. Provenance sentences
(transcribed): the aim is an elementary proof of Tschakaloff's theorem [10] "and also its
quantitative form given by P. Bundschuh in [3, Satz 2]"; "The rational approximations …
are actually the same as those in [10] and [3]"; the earlier method [9] (O. Szász)
requires `γ < 1/3`, corresponding to `β = 0`. The q-difference inhomogeneity is printed on
p. 5: "functional equations (such as `T_q(z) = 1 + z·T_q(z/q)` for the function (1))".
[10] = L. Tschakaloff, Math. Ann. 80 (1919), 62–74; [3] = P. Bundschuh, Portugal. Math. 33
(1974), no. 1, 1–17; [9] = O. Szász, Math. Ann. 76 (1915), 485–487.

**Applicability audit at the exact target.** The target value is `Θ_q(z) = T_Q(z)` with
`Q = 1/q = 3/2` (`Θ_q(z) = Σ z^n Q^{−n(n−1)/2}`), so the print's shape matches the ladder
exactly (ladder-exactness (a): MET — the print's own ladder is exactly triangular, and the
target ray adds the exactly-linear part through `z = 2q^{d0}`, which the print handles as
the `z`-argument). Hypotheses at the print's own (archimedean) place with
`(q₁,q₂) = (3,2)`: `γ = log 2/log 3 = 1/log₂3 = 0.63093 > γ₀ = 0.381966` — **window
FAILS**, and independently the print measures the REAL value `T_{3/2}(z)`, not the 2-adic
one — **place mismatch**. Both failures are exactly what the corpus's
`qdiff_tschakaloff_transposition` mint repairs (its transposed window
`ω₂ < F(β) ≤ φ` covers `ω₂ = log₂3` at `β = 3/5`). Note the structural echo: the print's
`γ`-boundary quantity at `(3,2)` *is* the task's naive boundary `1/log₂3`.

**Sign-site.** Present and printed: the equation `T_q(z) = 1 + z·T_q(z/q)` (p. 5), and
the two-form `Ĩ_n = B_n·T_q(z) − A_n` carries the constant coordinate `A_n`; for the
target, the `+1` of `1 + Θ_q` is consumed at the affine reduction
(`ν ∈ Z_{≥0} ⟺ Θ ∈` odd negatives), i.e. it rides the `A_n`/`l₀` coordinate. Not
pre-killed on the sign-site — killed at `(3,2)` by window + place.

**Priced bridge obligation.** To consume: prove the 2-adic transposition of exactly this
construction (the corpus's ~10-line mint over the published algebra) and pass its R2
fresh-context audit — that is already the filed consumption condition of
`g1_tower/L601_tape_infinitude_form/leads/qdiff_tschakaloff_transposition`; nothing
cheaper was found in print this sweep (see the ABSENCE section).

**Consumer note (L527 digit_forcing).** Serves the door only through the L601
designed-family stratum (exactly-linear rays), never the general sub-critical class;
per-`d0` exclusions give a depths-tending-to-infinity family of single-value kills only
if the designed family itself is cofinal — H2-overlap flag carried explicitly here.

---

## PRINT 2 — Bundschuh 1974 (the quantitative ancestor; review-level, primary unopened)

**Citation.** Peter Bundschuh, *Verschärfung eines arithmetischen Satzes von Tschakaloff*,
Portugaliae Mathematica 33 (1974), no. 1, 1–17. Zbl 0276.10020 (review by R. Güting;
classification 11J72, 11J91).

**Transcribed facts (from Zudilin's primary attributions + the zbMATH review; the
Portugaliae primary itself was NOT opened this sweep — purl.pt/EuDML route not found).**
Two theorems refining Tschakaloff (1921) in two directions: Satz 1 (qualitative): under
explicit inequality conditions on `q₁, q₂` over an imaginary quadratic field `K`, "either
`a ∉ K` or `f_q(a) ∉ K`"; Satz 2 (quantitative): a Diophantine-approximation statement —
linear approximations to `f_q(a)` admit only finitely many solutions of a stated height
inequality, with an explicit bound depending on parameters `γ` and `ε`. Zudilin's primary
text pins: his estimate (2) *is* Bundschuh's Satz 2 form (same approximants), so the
Satz 2 exponent at the archimedean place is the `1 + (√5−1)/(2(γ₀−γ))` family.

**Applicability audit.** Same verdict as Print 1: archimedean place only (per both
sources); `(3,2)` fails the `γ`-window there; no p-adic statement attributed anywhere.
Sign-site: as in Print 1 (same construction). **Debt D1 (fetch the 1974 primary) stands,
low priority** — Zudilin re-proves both forms with the same approximants, so the only
content D1 could add is Bundschuh's exact Satz-2 constants over imaginary quadratic
fields.

---

## PRINT 3 — Amou–Matala-aho–Väänänen 2007 = debt D2, RETRIEVED IN FULL (primary, CC-BY) and RETIRED

**Citation.** Masaaki Amou, Tapani Matala-aho, Keijo Väänänen, *On Siegel–Shidlovskii's
theory for q-difference equations*, Acta Arithmetica 127 (2007), no. 4, 309–335.
Zbl 1113.11042. Free CC-BY PDF: impan.pl product 83675 (read whole this sweep — all 27
pages). This closes the corpus's T5/D2 row ("secondary snippets attribute archimedean AND
p-adic linear-independence measures; UNVERIFIED"): **confirmed p-adic-capable, and now
audited**.

**Transcribed setting (§5, pp. 318–319).** `K` an algebraic number field of degree `κ`;
places normalized `|p|_v = p^{−1}` if `v|p`, `|x|_v = |x|` if `v|∞`;
`‖α‖_v = |α|_v^{κ_v/κ}`, `κ_v = [K_v : Q_v]`; height `H(α) = Π_v max{1, ‖α‖_v}`. For a
place `v` and `q ∈ K^*` with `‖q‖_v ≠ 1`: `λ = l_q = log H(q)/log ‖q‖_v`. Standing
assumption: `‖q‖_v < 1` (implying `λ ≤ −1`). Equation (5.1):
`z^s ȳ(qz) = a(z) C ȳ(z) + b̄(z)`, `s ∈ Z^+`, `C ∈ GL(m,K)`, `a(z) ∈ K[z]`, `a(0) ≠ 0`,
`t = deg a ≤ s`, `u = deg b̄ ≤ s` — **inhomogeneous** (the `b̄(z)` term). With
`0 < δ < 1`: `A(τ) = sτ²/2 + mτ + K`, `B(τ) = sτ²/2 + (m+1−δ)τ`,
`K = m²/2 + ((m+1−δ)³ − m³)/(6δ)`; `ρ₀` = the positive solution of (5.3)
`s(1−δ)ρ² + (s(1−δ)δm − 2sK)ρ − (sδm + 2(m+1−δ))K = 0`; (5.2)
`μ = μ(ρ₀) = B(ρ₀)/(B(ρ₀) + λA(ρ₀))`.

> **Theorem 5.1 (transcribed).** Assume the functions `1, f₁(z), …, f_m(z)` are linearly
> independent over `K(z)`, and let `α ∈ K^*` satisfy `a(αq^k) ≠ 0`, `k = 0, 1, …`. If
> (5.4) `−B(ρ₀)/A(ρ₀) < λ ≤ −1`,
> then the numbers `1, f₁(α), …, f_m(α)` belonging to `K_v` are linearly independent over
> `K`. Further, there exist positive constants `C, D, H₀` depending on (5.1), `α` and `δ`
> such that for all `l̄ = (l₀, l₁, …, l_m) ∈ K^{m+1} \ {0̄}`:
> (5.5) `|l₀ + l₁f₁(α) + ⋯ + l_m f_m(α)|_v > C / (H^{μκ/κ_v} · H^{D(log H)^{−1/2}})`,
> where `H = max(H(l̄), H₀)` and `μ` is given in (5.2).

Printed cases at `λ = −1` (p. 320): (1) `K = Q` or imaginary quadratic, `v` infinite,
`q = 1/r`, `r ∈ Z_K`; (2) **`K = Q`, `v = p`, `q = p^l`, `l ∈ Z^+`** (the explicitly
p-adic example — integer prime-power base, `λ = −1` exactly); (3) `q` a negative power of
a PV-number. Printed simplified bound (5.6) at `λ = −1`, `δ = 1/2`:
`μ ≤ (8m/(8m−1))(8sm² + (s+4)m + s/3 + 2)`. Corollaries 5.1/5.2: the class includes
`φ_{μν}(z) = Σ_{n≥0} [q^{s·n(n+1)/2} n^ν / ([a(q)]_n)] (q^μ z)^n` (with
`[a(q)]_n = a(q)a(q²)⋯a(q^n)`), `M = msl` replacing `m` in (5.4); with `a ≡ 1`, `s = 1`,
`ν = 0`, `μ = 0` this is `Σ q^{n(n+1)/2} z^n` — **exactly the Tschakaloff/theta shape**
(`Θ_q(z) = φ(z/q)`), so ladder-exactness (a): MET. §7 constructs the Padé-type second-kind
approximations by Siegel's lemma; §8 nonvanishing via the q-Chudnovsky duality
(Corollary 2.2); the solution's value form (p. 324) is
`f̄(z) = −Σ_{n≥0} q^{s·n(n−1)/2} z^{sn} / [a(z)]_{n+1} · (C^{−1})^{n+1} b̄(q^n z)` — the
inhomogeneity `b̄` generates the series. Note added in proof: D. Bertrand independently
obtained a result analogous to their Theorem 2.1 (*Multiplicity estimates for
q-difference operators*, Pisa volume). References pin the school: [Mat] = Print 8 below;
[AV2] Monatsh. Math. 144 (2005) 1–11; [SV] = Print 7 below; [Vää] Math. Ann. 325 (2003)
123–136; [Kat] Math. Ann. 284 (1989) 449–460; [Sti] Math. Ann. 268 (1984) 21–41.

**Applicability audit at the exact target.** Take `K = Q`, `v = 2`, `q = 2/3`
(`‖q‖_2 = 1/2 < 1` — hypothesis met, and the value lives in `K_v = Q_2` — place MET),
equation parameters for `Θ`: `m = 1`, `s = 1`, `a ≡ 1`, `b̄ = const` (from
`z·Θ(qz)`-form; `t = 0 ≤ s`, `u = 0 ≤ s` — met). `λ = log H(2/3)/log‖2/3‖_2 = log 3 /
(−log 2) = −log₂3 = −1.5849625`. **Window (5.4) FAILS**: scout arithmetic on the printed
formulas at `(m,s) = (1,1)` gives `max_{δ∈(0,1)} B(ρ₀)/A(ρ₀) = 1.0725` (attained near
`δ = 0.386`; `ρ₀ = 7.2738`, `A = 35.612`, `B = 38.194`), so (5.4) admits only
`−1.0725 < λ ≤ −1`, i.e. window `1 ≤ ω₂ < 1.0725` in `ω₂ = −λ` language — the target's
`ω₂ = 1.58496` is far outside. For reference, inside the window at `λ = −1` the measure
exponent is `μ = B/(B−A) ≈ 14.79` (δ-optimized; printed simplified bound 17.52). So: the
ONLY print retrieved this sweep that has simultaneously the right ladder class, a
genuinely p-adic place, and a printed measure — and it misses `(3,2)` by the window, in
exactly the same `H(q)`-vs-`‖q‖_v` ratio that defines the naive boundary.

**Sign-site.** Present: the `b̄(z)` inhomogeneity of (2.4)/(5.1) is structural (the
Chudnovsky-dual linear forms `L̃ = Bỹ + Ã` carry the constant coordinate `−A_{i,0}`), and
the measure (5.5) is over the affine form `l₀ + Σ l_i f_i(α)` — the target's `+1` rides
`l₀`. Not pre-killed on the sign-site; killed at `(3,2)` by the window.

**Priced bridge obligation.** To consume at `(3,2)` one must widen the printed window from
`≈ 1.0725` to `> log₂3 = 1.58496` at `(m,s) = (1,1)` — a new proof (their Siegel-lemma
construction loses against the explicit-Padé one; their own footnote to Cor. 5.2 says the
[SV] explicit construction beats their `H`-dependence). No cheap bridge exists on this
print itself. **D2 debt state: RETIRED by this retrieval; verdict for the R1 reopening
event: negative** (this print is NOT a published p-adic window covering `ω₂ = log₂3`).

**Consumer note.** Same stratum-restriction and H2-overlap flag as Print 1.

---

## PRINT 4 — Matala-aho 2002 = debt D3, PARTIALLY RETIRED (abstract + review; primary paywalled)

**Citation.** Tapani Matala-aho, *On Diophantine approximations of the solutions of
q-functional equations*, Proc. Roy. Soc. Edinburgh Sect. A 132 (2002), no. 3, 639–659.
DOI 10.1017/S0308210500001827 (per zbMATH; the Cambridge page shows the article). Zbl
1007.39019 (review by C. Alsina).

**Transcribed abstract (from the Cambridge Core article page, fetched this sweep).**
"Given a sequence of linear forms […] in `m ≥ 2` complex or p-adic numbers
`α₁, …, α_m ∈ K_v` with appropriate growth conditions, Nesterenko proved a lower bound for
the dimension `d` of the vector space `Kα₁ + ⋯ + Kα_m` over `K`, when `K = Q` and `v` is
the infinite place. We shall generalize Nesterenko's dimension estimate over number fields
`K` with appropriate places `v`, if the lower bound condition for `|R_n|` is replaced by
the determinant condition. For the q-series approximations also a linear independence
measure is given for the `d` linearly independent numbers. As an application we prove that
the initial values `F(t), F(qt), …, F(q^{m−1}t)` of the linear homogeneous q-functional
equation […] where `N = N(q,t)`, `P_i = P_i(q,t) ∈ K[q,t]`, generate a vector space of
dimension `d ≥ 2` over `K` under some conditions […]." The independent zbMATH review
confirms: `v` "not necessarily infinite".

**Applicability audit.** Place-generality CONFIRMED at the abstract/review level
(`v` may be finite — the framework admits `Q_2`); the covered class is linear HOMOGENEOUS
q-functional equations (`Σ P_i F(q^i t) = 0`) — the Tschakaloff equation is inhomogeneous,
but homogenizes into this class the standard way (adjoin the constant function), so
ladder-exactness is plausibly available; **the exponent formula and the q-window of the
measure were NOT retrieved** (Cambridge paywall; no open mirror found: OuluREPO/Jultika,
ResearchGate not accessible). AMV 2007 cites it as the measure engine ("we proceed in the
usual way (see e.g. [Mat, formulae (3.22)–(3.28)])") — i.e., the D3 measure machinery is
the same family as Print 3's, whose window at the Tschakaloff parameters was just computed
to miss `(3,2)`; there is no indication in any citing text that D3's own window is wider.

**Sign-site.** Homogeneous class as stated; the `+1` would enter only through the
homogenization coordinate. Not audit-completable without the primary.

**Debt state.** **D3 partially retired**: place-generality and the
determinant-condition Nesterenko generalization + existence of a measure are now
confirmed from two independent sources (journal abstract, zbMATH review); the exponent
and window remain UNVERIFIED-IMPORT. Price to finish: institutional access or ILL for
PRSE A 132:3 (or author copy); read Theorem-level `(3.22)–(3.28)` and the measure
theorem; expected yield LOW for the `(3,2)` window (same school, same loss profile as
Print 3).

---

## PRINT 5 — Bundschuh–Väänänen 1994 (THE published in-window 2-adic exponent at (3,2); primary, read whole)

**Citation.** Peter Bundschuh, Keijo Väänänen, *Arithmetical investigations of a certain
infinite product*, Compositio Mathematica 91 (1994), no. 2, 175–199. Zbl 0802.11027,
MR 1273648. Free full text: Numdam, item CM_1994__91_2_175_0 (read whole this sweep).

**Transcribed setting.** `K` a number field of degree `d`; places normalized as in
Print 3 (`d_v = [K_v:Q_v]`); absolute height `h(α) = Π_v max(1,|α|_v)^{d_v/d}`; standing
hypotheses: `q ∈ K` fixed with `|q|_v > 1` **for some fixed valuation `v` of `K`** ("`C_P`
where `P` is either `∞` … or a prime number `p`" — finite places explicitly allowed), and
`|q|_w ≠ 1` for all `w | ∞`. `λ := d·log h(q)/(d_v·log|q|_v)`. Object:
`E_q(z) = Π_{j=1}^∞ (1 + z q^{−j}) = Σ_{n≥0} z^n Π_{ν=1}^n (q^ν − 1)^{−1}` (the
q-exponential), and `L_q(z) := E_q′(z)/E_q(z) = Σ_{j=1}^∞ (q^j + z)^{−1}`.

> **Theorem 1 (transcribed).** Suppose `v` is a place of `K` and `q` satisfies the above
> conditions, and let `λ` denote the positive real number `(d log h(q))/(d_v log|q|_v)`.
> Suppose further `α ∈ K^×` such that `α ≠ −q^j` for all `j ∈ N`. Then for each `k ∈ N`,
> `k ≥ 3`, the dimension of the vector space `K E_q(α) + ⋯ + K E_q^{(k−1)}(α)` over `K` is
> at least `k(k−1)/[λ(k + 6π^{−2}(k−1))]` (*). [Special case `K = Q`, `v|∞`,
> `q ∈ Z\{0,±1}` (`λ = 1`), `α = −1`: `k(k+1)/(k+1+6π^{−2}(k−1))` (**); and for
> `α ∈ Q^×`, `α ≠ −q^j`: `k·max{(k−1)/(k+6π^{−2}(k−1)), (k+1)/(2k+6π^{−2}(k−1))}`.]

> **Theorem 2 (transcribed).** Let `v, q, λ` and `α` be as in Theorem 1, and suppose
> further `λ < 3/(2 + 3π^{−2})`. Then there exists an effectively computable `γ ∈ R_+`,
> independent of `a`, such that for each `a = (a₀, a₁) ∈ K²` with `h(a)` sufficiently
> large we have
> `|a₀E_q(α) + a₁E_q′(α)|_v ≥ |a|_v · h(a)^{−3d/((3−λ(2+3π^{−2}))d_v) − γ(log h(a))^{−1/2} log log h(a)}`.
> In the special case `α = −1` we may even allow `λ < (1/2 + 1/π²)^{−1}`, and then
> `|a₀E_q(−1) + a₁E_q′(−1)|_v ≥ |a|_v · h(a)^{−d/((1−λ(2^{−1}+π^{−2}))d_v) − γ*(log h(a))^{−1/2} log log h(a)}`
> with some `γ*` having the same properties as `γ`.

Printed numeric corollaries at `K = Q`, `v|∞`, `q ∈ Z`: exponent
`(2π²+3)/(π²−3) = 3.3101…`; `α = −1`: `(π²+2)/(π²−2) = 1.5082…`; irrationality measure
`< 4.311` for `L_q(α)`, `< 2.509` for `L_q(−1)` ("quite near to its best possible value
2"), against Borwein's announced `26/3 = 8.666…`. Corollary 2 (via `K = Q(√5)`,
`q = −(3+√5)/2`, `λ = 1`): `|Σ_{n≥1} 1/F_n − θ| > h(θ)^{−6/(1−3π^{−2})−…} > h(θ)^{−8.621}`.
Machinery (transcribed): for `v|p` the **Schnirelman integral**
`I_v(k,n) = ∫_{0,R} z f(z) Π_{ν=0}^n ((z − αq^ν)^k (z + q^{ν+1}))^{−1} dz` (display
(1_p); provenance [1] Adams, *Transcendental numbers in the p-adic domain*, Amer. J. Math.
88 (1966) 279–308, and Popov's trick [12],[13]); Lemma 1:
`log|I_v(k,n)|_v = −(1/2)(k+1)² n² log|q|_v + O(n)` **for both types of valuations**;
cyclotomic clearing `R_n(q) = Π_{ν≤n} Π_{d|ν} (q^{ν/d} − 1)^{μ(d)}` with
`deg_q R_n = (3/π²)n² + O(n log n)` (the source of every `6π^{−2}` in the exponents);
Lemma 2: `Ω(k,n) I_v(k,n) = Σ_{τ=0}^{k−1} P_τ(α,q)(−α)^τ f^{(τ)}(α)`, `P_τ ∈ Z[α,q]`;
asymptotics (18)/(19) give, at the two-form level `k = 2`: `B = 1 − 3π^{−2}`,
`A = 2 + 3π^{−2}` (general `α`), and (18*)/(19*): `B* = 3/2 − 3π^{−2}`,
`A* = 3/2 + 3π^{−2}` (`α = −1`), with `A + B = 3` in both; proof of Theorem 2 via the
product formula yields exponent `μ = (d/d_v)(A+B)/(A+B−λA)` and window `λ < (A+B)/A` —
the printed windows above.

**Applicability audit at the exact target.** `K = Q` (`d = 1`), `v = 2` (`d_v = 1`),
`q = 3/2`: `|3/2|_2 = 2 > 1` ✓; `|3/2|_∞ = 1.5 ≠ 1` ✓; `α = −1 ≠ −(3/2)^j` ✓;
`h(3/2) = 3`, so `λ = log 3/log 2 = log₂3 = 1.5849625`. General-`α` window
`3/(2+3π^{−2}) = 1.3021039` — fails; **`α = −1` window
`(1/2 + 1/π²)^{−1} = 1.6630048` — HOLDS** (`log₂3 < 1.6630`; note this published window is
even wider than the mint's `φ = 1.6180`). Scout arithmetic on the printed exponent at the
target: `μ* = 1/(1 − log₂3·(1/2 + π^{−2})) = 21.309`. So the print delivers, verbatim and
in-window at `(3,2)`, the published 2-adic statement: for all `(a₀,a₁) ∈ Q²` of large
height, `|a₀E_q(−1) + a₁E_q′(−1)|_2 ≥ |a|_2·h(a)^{−21.31−o(1)}` with
`E_{3/2}(−1) = Π_{j≥1}(1 − (2/3)^j) ∈ Q_2` (the 2-adic Euler-function value at 2/3) and
`E_q′` its derivative — equivalently a 2-adic irrationality measure `≈ 21.31` for
`L_{3/2}(−1) = Σ_{ν≥1} 1/((3/2)^ν − 1) = Σ_{ν≥1} 2^ν/(3^ν − 2^ν)`. **This beats the
naive-approximant boundary in the task's sense — a published exclusion-strength exponent
(`> 1`) under window arithmetic containing `(3,2)` at the 2-adic place — and it is the
only such print found.** But: the value class is the q-product/q-log ladder
(`v_2`-exponents linear: `|1/(q^ν−1)|_2 = 2^{−ν}`), NOT the target's
linear-plus-triangular theta ladder — fence term (a) ladder-exactness: NOT MET for the
target value; the print says nothing about `Θ_q(2q^{d0})`.

**Sign-site.** ABSENT: `E_q` satisfies the homogeneous first-order equation
`E_q(qz) = (1+z)E_q(z)` (display (10) is its iterate), and Theorem 2's form
`a₀E_q + a₁E_q′` is homogeneous in the pair — there is no inhomogeneity constant anywhere
in the arithmetic; the arithmetic sites are the carriers `q^ν − 1` and `q^ν + α` (at
`α = −1` and `(3,2)`: `(3^ν − 2^ν)/2^ν` — numerators exactly the 2-adic-unit q-factorial
carriers of the standing objection, all 2-adic gain coming from the `2^ν` denominators,
i.e. from `|q|_2^{−ν}` smallness, none from the carriers). Per the standing objection this
print is therefore **pre-killed for direct consumption against `ν`** — stated explicitly,
not hidden. Its value to the campaign is as the **window precedent**: a published
two-form Schnirelman-integral construction whose in-print window arithmetic covers
`ω₂ = log₂3` at `p = 2` on a unit-carrier landscape — the exact feasibility fact the
`qdifference_window_correction` fence says the published record previously lacked at any
p-adic place.

**Priced bridge obligation.** Direct consumption would need an identity carrying
`1 + Θ_q(2q^{d0})` (or `ν(w)`) into the `E_q/E_q′` class at `(3,2)` — no such identity
exists in the corpus and none is suggested by the print (Euler's identity
`E_q(z) = Σ q^{−n(n+1)/2}z^n/Π(1−q^{−ν})` changes the coefficient carriers, not the
missing `+1`). Alternative consumption: transpose the print's *method* (Schnirelman
two-form + cyclotomic clearing) onto the inhomogeneous theta equation — that is
materially the V–W 1989 program (Print 6), which makes Print 6's retrieval the cheaper
bridge.

**Consumer note (L527 digit_forcing).** Not directly usable for the door bar (wrong
series class, no `+1` site); as method-precedent it prices the door's live shape (i):
the p-adic Schnirelman-integral evaluation lemma (Lemma 1, both valuation types) is a
finiteness-adjacent instrument with genuinely arithmetic input (cyclotomic clearing = a
global cofactor law over `Z[q]`), so it clears the break_ledger_rate pre-kill test as a
method (not as an accounting law).

---

## PRINT 6 — Väänänen–Wallisser 1989 (the inhomogeneous-theta p-adic measure; review-level; NEW top retrieval debt)

**Citation.** Keijo Väänänen, Rolf Wallisser, *Zu einem Satz von Skolem über lineare
Unabhängigkeit von Werten gewisser Thetareihen*, Manuscripta Mathematica 65 (1989), no. 2,
199–212. Zbl 0685.10025 (review by P. Bundschuh). Primary NOT opened this sweep (Springer
paywall; GDZ/DigiZeitschriften routes dead) — all facts below are transcribed from the
zbMATH review plus one search-layer abstract rendering; **primary-text confirmation is the
debt**.

**Transcribed facts (review-level).**
- Series: `f(x) = Σ_{n≥0} q^{−n(n+1)/2} x^n`, `q ∈ Q^×` — the exact triangular ladder;
  equivalently (search-layer rendering, consistent by direct check of the series) the
  solution of the functional equation `f(qx) = 1 + x·f(x)` — **the inhomogeneous theta
  equation, with the `+1` printed in the equation itself.**
- Places: the series converges in `Q_p` "where `p` is a prime number or `p = ∞`" — finite
  places explicitly included; at `(3,2)`: `q = 3/2`, `|3/2|_2 = 2 > 1`, convergence in
  `Q_2` holds.
- Points: `α₁, …, α_J ∈ Q^×` with `α_i/α_j ≠ q^m` for all `m ∈ Z` (`i ≠ j`).
- Result: a linear independence measure, quantifying Skolem's method:
  `|h₀ + Σ_{j=1}^J Σ_{k=0}^K h_{jk} f^{(k)}(α_j)|_p ≫ (max(|h₀|, |h_{jk}|))^{−L−ε}`
  for integer coefficients, any `ε > 0`; `L ∈ R_+` "kann in Abhängigkeit von q, p, J, K
  explizit angegeben werden" (explicitly computable from `q, p, J, K`); **J and K must not
  be too large, in explicitly stated dependence on `q` and `p`** (the review does not
  reproduce the inequalities or the `L` formula).

**Applicability audit at the exact target.** Ladder-exactness (a): MET (exact triangular
ladder; the target's linear part rides the argument `x`, and the minimal case `J = 1`,
`K = 0` — one point, no derivatives — is precisely the target shape
`|h₀ + h₁ f(α)|_2`). Place: MET (`p = 2` allowed). Sign-site (b): MET **in the print
itself** — the equation `f(qx) = 1 + x·f(x)` carries the inhomogeneity, and the measured
form has the constant coordinate `h₀`; the target's `+1` rides `h₀` after the affine
reduction. What is NOT known: whether the print's conditions on `q` (any window on
numerator/denominator of `q = a/b` at the place `p`) admit `q = 3/2` at `p = 2`, whether
`J = 1, K = 0` is admissible there, and the value of `L` (the exponent) at those
parameters — Skolem's p-adic method typically constrains parameters by p-adic convergence
radii rather than by a height window, which is exactly why this print could evade the
`log₂3` wall that kills Prints 1–3; but that is a hope, not a retrieved fact. **This is
the single print found this sweep that could, by itself, fire the R1 reopening event on
the correct ladder with the correct sign-site — pending one retrieval.**

**Priced bridge obligation / debt.** (i) Retrieve Manuscripta Math. 65 (1989) 199–212
(Springer subscription or library ILL; DOI not pinned this sweep) and transcribe: the
conditions on `q`, the `(J,K)` admissibility inequalities, the explicit `L(q,p,J,K)`, and
the Skolem ancestor citation (the Skolem source itself was not identified this sweep —
part of the same debt; any guess at it would be UNVERIFIED-IMPORT and is withheld).
(ii) Evaluate `L(3/2, 2, 1, 0)` against the bar `> 1`. (iii) If in-window: the consumption
is the same affine reduction as Print 1, with no transposition mint needed — a pure
citation kill for the designed-family stratum. Everything in (i)–(iii) is retrieval and
evaluation, not new mathematics, except that (ii) may reveal a window that excludes
`(3,2)` — in which case this print joins Print 3's negative verdict and the mint remains
alone.

**Consumer note.** Same stratum restriction and H2-overlap flag as Print 1: per-`d0`
exclusions; serves the L527 door only through the L601 designed-ray stratum.

---

## PRINT 7 — Sankilampi–Väänänen 2007 (v-adic Heine-class window `γ < M/(M−1)`; review-level; second new debt)

**Citation.** Olli Sankilampi, Keijo Väänänen, *On the values of Heine series at algebraic
points*, Results in Mathematics 50 (2007), no. 1–2, 141–153. DOI 10.1007/s00025-006-0240-2
(Crossref-confirmed). zbMATH record retrieved (internal DE 5272507; review present).
Primary NOT opened (Springer paywall; Crossref carries no abstract; no open mirror found).

**Transcribed facts (review-level; the review-fetch's formula renderings carry a
transcription-noise caveat).** Series
`f(z) = Σ_{k≥0} [Π_{j=0}^{k−1} P(q^j) / Π_{j=0}^{k−1} Q(q^j)] z^k`, `P, Q` polynomials
over an algebraic number field `K`; `v` a **fixed place of `K`** with `|q|_v < 1`, values
in the completion `K_v` — finite places included at the review level; side conditions
`b_j ≠ q^k` (`k = 0, −1, −2, …`); the linear independence (with a quantitative measure)
of `1, f^{(u)}(α_t q^p), …` holds under the window `γ < M/(M−1)`, where `γ` is the
height-to-place log-ratio of `1/q` (review rendering:
`γ = s·log h(1/q) / (s_v·log|1/q|_v)`-type) and `M` is a composite expression in the
parameters (review rendering names `d, n, N, D, U` and a term `M̃` — NOT resolved this
sweep). AMV 2007 (Print 3, p. 321, transcribed from the primary) pins the relationship:
"In the special case `a(z) = (1−b₁z)⋯(1−b_tz)`, `t < s` … this corollary follows from
Theorem 1 of [SV] which generalizes earlier results of Stihl [Sti] and Katsurada [Kat].
There the explicit Padé approximation construction is used and the dependence on `H` in
the measure is better than in our more general result." — i.e., **the class includes the
Tschakaloff shape (`t = 0 < s = 1`), at v-adic places, with a measure whose
`H`-dependence beats Print 3's.**

**Applicability audit at the exact target.** Ladder-exactness (a): MET (Tschakaloff
sub-case per AMV's own footnote). Place: MET at review level (`v` fixed place, `|q|_v <
1`; `q = 2/3` at `v = 2` fits the normalization). Window: `γ(3,2) = log₂3 = 1.58496`;
the printed window `γ < M/(M−1)` covers it **iff `M < log₂3/(log₂3 − 1) = 2.7095`,
i.e. iff `M = 2`** in the minimal case (scout arithmetic) — and `M`'s definition is
exactly what was not retrievable. Sign-site (b): the school's machinery runs on the
inhomogeneous Poincaré equation `α z^s f(z) = P(z) f(qz) + Q(z)` (see Print 11's
transcription of the same school's setup), whose `Q(z)` coordinate carries the
inhomogeneity — expected MET, unconfirmed on this print's primary.

**Priced bridge obligation / debt.** Retrieve Results Math. 50 (2007) 141–153 (Springer);
transcribe Theorem 1: the exact `γ` definition, the exact `M`, the measure exponent; then
evaluate at (`K = Q`, `v = 2`, `q = 2/3`, one function, no derivatives). Two outcomes:
`M = 2`-type minimal case ⇒ **a published v-adic window containing `(3,2)` on the right
ladder — R1 fires by citation**; `M ≥ 3` ⇒ negative verdict, same profile as Print 3.
This and Print 6 are the two cheapest possible closures of the R1 question in either
direction.

---

## PRINT 8 — Väänänen 2003 (the school's first Heine-class measure, both places; review-level)

**Citation.** Keijo Väänänen, *On linear independence of the values of generalized Heine
series*, Mathematische Annalen 325 (2003), no. 1, 123–136. Zbl 1025.11023.

**Transcribed review (verbatim, zbMATH).** "Lower bounds in both the Archimedean and the
p-adic case are given for linear forms in the values `1, f₁(α), …, f_m(α)` of functions
satisfying functional equations of the form `α_i z^s f_i(z) = p(z) f_i(qz) + q_i(z)`,
`i = 1, …, m`. Here, `s` is a positive integer, `K` an algebraic number field,
`q, α, α_i ∈ K^*` and `p(z), q_i(z) ∈ K[z]`. Interesting applications concern q-analogues
of the Lindemann–Weierstraß theorem and Bessel functions. The proof follows the lines of
the method of Siegel–Shidlovskii […]."

**Audit.** Right equation class (inhomogeneous — `q_i(z)` present: sign-site coordinate
exists), both places — but no exponent or window retrievable from the review, and the
print is superseded within its own school by Print 3 (which states it "generalizes and
improves Theorem 1 of [Vää]") and by Print 7 (better `H`-dependence). Audit outcome:
subsumed; its `(3,2)` verdict is expected to match Print 3's negative one. Debt priority:
below Prints 6–7; retrieve only if both of those die.

---

## PRINT 9 — Rochev 2011 (quantitative Bézivin; any single dominant place incl. finite; primary, read)

**Citation.** Igor Rochev, *Linear independence measures for values of certain q-series*,
arXiv:1102.2014 [math.NT] (10 Feb 2011); the companion/prior print is I. P. Rochev, *On
linear independence of values of certain q-series*, Izv. RAN Ser. Mat. / Izvestiya:
Mathematics 75 (2011), no. 1, 177–221 (Zbl 1220.11089). Primary arXiv PDF read (pp. 1–8)
this sweep.

**Transcribed statement (arXiv:1102.2014, Theorem 1 and setting).** `K` a number field,
`M_K` its places, standard normalizations and heights. **Hypotheses on `q`:** `q ∈ K` and
`w ∈ M_K` satisfy `|q|_w > 1` and `|q|_v ≤ 1` for ALL `v ∈ M_K \ {w}`. Polynomials
`P(x,y) ∈ K[x,y]`, `Q(x) ∈ K[x]` with `d := deg_y P ≥ 1` and `P(n, q^n)Q(n) ≠ 0` for all
`n > 0`; `Π_n(z) = Π_{k=1}^n P(k, z^k)/Q(k)`; `f(z) = Σ_{n≥0} z^n/Π_n(q)`, entire on
`C_w`. Under conditions (a) or (b) on `P, Q` and (i)–(iii) on the points (in particular
`α_i α_j^{−1} ∉ q^Z`), the numbers `1, f^{(σ)}(α_j q^k)` are linearly independent over
`K`, with the measure: for any `Ā = (A₀, A_{j,k,σ}) ∈ K^{1+Σs_{j,k}} \ {0̄}`,
`|A₀ + Σ_j Σ_k Σ_σ A_{j,k,σ} f^{(σ)}(α_j q^k)|_w ≥ |Ā|_w · exp(−C₀ m^{2/3} (log H)^{4/3})`,
`H = max{H(Ā), H₀}` — sub-power in `H` (weaker than any fixed exponent, in exchange for
the enormous class). The functional equation (1.2), transcribed:
`P(z d/dz, D_q)(f(z)) = P(0,1) + Q(z d/dz)(z f(z))`, `D_q f := f(qz)` — inhomogeneity
constant `P(0,1)` present. Attribution: qualitative case `K = Q`, `Q(x) = 1` "essentially
proved by Bézivin [1]"; the quantitative variant of Bézivin's method is the author's [2].

**Applicability audit.** The class swallows the Tschakaloff shape and far more
(ladder-exactness (a): MET), the place `w` may be finite (`p = 2` allowed), and the
sign-site (b) is MET (`P(0,1)` + the `A₀` coordinate). **But the global side condition
kills `(3,2)`:** `q = 3/2` has `|3/2|_∞ = 1.5 > 1` at the archimedean place ≠ `w = v_2` —
hypothesis violated. In λ-language the condition forces `H(q) = |q|_w^{κ_w/κ}`, i.e.
`λ = 1` exactly ("nearly integer" bases only). Verdict: right shape, right place-type,
right sign-site, wrong window — the same `λ = 1` wall as AMV's printed example case (2).

**Bridge price.** Widening Bézivin's method beyond one dominant place is a research
program, not a citation (the method sums over auxiliary places; the `(3,2)` mass at `∞`
breaks its balance). Related quantitative variant: Rochev–Väänänen, *On a quantitative
form of Bézivin's method for q-series*, Mosc. J. Comb. Number Theory 3 (2013), no. 3–4,
169–188 (Zbl 1368.11069) — metadata pinned; review license-blocked; no arXiv found;
UNVERIFIED-IMPORT beyond metadata; retrieve only if the one-dominant-place condition is
ever relaxed in print.

---

## PRINT 10 — Bundschuh–Väänänen 2011 (genuinely p-adic q-series, Nesterenko dimension route; review + Crossref level)

**Citation.** Peter Bundschuh, Keijo Väänänen, *An application of Nesterenko's dimension
estimate to p-adic q-series*, International Journal of Number Theory 7 (2011), no. 2,
431–447. DOI 10.1142/s1793042111004071 (Crossref-confirmed). Zbl 1242.11048.

**Transcribed facts.** zbMATH review (fetched near-verbatim): "Let `p` be a prime number
and let `q = u/v` be rational integers with `v > 0`, `gcd(u,v) = 1` and `|q|_p > 1`. Let
`m` be a positive integer and `R₀, R₁` two polynomials in `Q[z]`. Denote by `ℓ` the degree
of `R₀`. Let `f` be an entire transcendental p-adic function satisfying
`f(q^m z) = R₀(z) f(z) + R₁(z)`. Assume `f(0) = 1` if `R₁(0) = 0` and `R₀(0) ∈ q^{−N}`
otherwise. Let `α ∈ Q^×` satisfy `R₀(α q^{−k}) ≠ 0` for all `k ≥ m`. Assume `m ≥ ℓ`. The
main result … is a lower bound for the dimension of the `Q`-vector space spanned by the
`m+1` numbers `1` and `f(α q^{−μ})`, `μ = 0, 1, …, m−1`." Crossref abstract (paraphrase
layer): the proof needs "p-adic extensions of Töpfer's functional equation results and
precise p-adic Schnirelman integral evaluations".

**Applicability audit.** Genuinely p-adic (values of entire p-adic solutions; `p = 2`
allowed); `q` RATIONAL `u/v` with only `|q|_p > 1` quoted at review level — i.e. no
one-dominant-place condition visible, so `q = 3/2` at `p = 2` is not visibly excluded
(unlike Print 9); the equation is inhomogeneous (`R₁` — sign-site coordinate exists);
the Tschakaloff equation fits with `m = 1`, `R₀ = const`… BUT the class hypothesis is
`f` ENTIRE p-adic — `Θ_{2/3}` in the `|q|_2 < 1` normalization is entire on `Q_2`
(coefficients `q^{n(n−1)/2} → 0`), consistent. **The dimension lower bound formula itself
was not retrievable** (review omits it; journal paywalled; no arXiv) — so whether the
bound gives `≥ 2` for `m = 1`-type instances at `(3,2)` (i.e. irrationality-strength) is
open; Nesterenko-dimension bounds of this genre usually need a `λ`-window that would have
to be checked. Also note: a DIMENSION estimate is qualitative — for the exclusion target
that is enough (`dim_Q span{1, Θ} ≥ 2` kills `ν ∈ Z_{≥0}`), which makes this print the
cheapest possible p-adic *qualitative* candidate after Prints 6–7.

**Debt.** Retrieve IJNT 7:2 (2011) 431–447 (WorldScientific); transcribe the main
theorem's bound and any window; evaluate at `q` with `|q|_2 = 2`, `m = 1`. Third-priority
debt behind Prints 6 and 7.

---

## PRINT 11 — Leinonen 2013 (archimedean Baker-type; corpus row T3 corroborated; primary, read)

**Citation.** Leena Leinonen, *Baker-type estimates for linear forms in the values of
q-series*, arXiv:1312.3819 [math.NT] (13 Dec 2013); published version: Canad. Math. Bull.
(the arXiv v-dated 2018 copy read this sweep, pp. 1–8).

**Transcribed statement.** `K = Q` or an imaginary quadratic field, `Z_K` its integers;
`q = a/b ∈ K` (`a, b ∈ Z_K`), `|q| > 1` — **the ordinary (archimedean/complex) absolute
value throughout; no non-archimedean place appears anywhere in the paper**. Generalized
Heine series `φ(z) = 1 + Σ_{n≥1} [q^{−sn(n−1)/2} / (P(1)P(q^{−1})⋯P(q^{−(n−1)}))] z^n`,
`deg P ≤ s`, `P(0) ≠ 0`, `P(q^{−k}) ≠ 0`; Tschakaloff = (`s = 1, P ≡ q`); q-exponential
= (`s = 1, P = q − z`). Theorem 1: if `γ := log|b|/log|a| < Γ(m,s)` then for any `ε > 0`
there is `C = C(ε) > 0` with `|l₀ + l₁φ(α₁) + ⋯ + l_mφ(α_m)| > C·H^{−μ−ε}` for all
`(l₀, …, l_m) ∈ Z_K^{m+1} \ {0̄}`, `H = Π_i max{1, |l_i|}` (Baker-type: individual
coefficients), with the fully printed exponent
`μ = (4sρ₀² + 4(s+2)ρ₀ + (s+17)) / (4ρ₀ − 13m − γ(4msρ₀² + 4(ms+2m+1)ρ₀ + ms + 4m + 2))`,
`ρ₀ = 13m/4 + γ/(2(1−γ)) + √((13m/4 + γ/(2(1−γ)))² + (13m(s+2)+s+17)/(4s) + (s+2)γ/(2s(1−γ)))`,
and window `Γ(m,s) = min{τ | f(τ) = 0, 0 < τ < 1}` for the printed `f`. Historical
transcriptions in the same text: the first measure for the generalized Heine class is
[Vää] (Print 8); the first Baker-type q-series measure is Väänänen–Zudilin [18] with
`q ∈ Z_K` (Canad. Math. Bull. 48 (2005), 147–160, Zbl 1064.11054 — archimedean, `γ = 0`);
Bézivin treated `t = s` qualitatively; Stihl's class transcribed. The machinery runs on
the inhomogeneous Poincaré equation `α z^s f(z) = P(z)f(qz) + Q(z)` (7), with the value
form (10) generated by the `Q`-inhomogeneity — sign-site coordinate present in the
school's machinery.

**Audit.** Archimedean-only (place fails); windows `Γ(m,s) < 1` are far below `(3,2)`'s
archimedean `γ = 0.63093` in any case (corpus row T3's `Γ(1,1) ≈ 0.0486` stands
consistent with the printed formulas; not re-evaluated numerically this sweep). Corpus T3
row: corroborated against the primary. No change.

---

## PRINT 12 — Matala-aho–Zudilin 2018 (p-adic factorial series, global relations; abstract-level primary)

**Citation.** Tapani Matala-aho, Wadim Zudilin, *Euler's factorial series and global
relations*, Journal of Number Theory 186 (2018), 202–210; arXiv:1703.02633 [math.NT].
Zbl 7003389 (review license-blocked).

**Transcribed abstract (arXiv, exact):** "Using Padé approximations to the series
`E(z) = Σ_{k=0}^∞ k!(−z)^k`, we address arithmetic and analytical questions related to
its values in both `p`-adic and Archimedean valuations."

**Audit.** Genre print only: two-form Padé at p-adic places on the FACTORIAL ladder —
`v_p(k!) = (k − s_p(k))/(p−1)` is exactly linear, so ladder-exactness (a) FAILS for the
theta target; no `q`-window arithmetic at all. Its campaign value is the *global
relation* shape (exclusion statements quantified over several places at once) — named
here because the break_ledger_rate fence demands instruments that inject a GLOBAL
arithmetic law; this is the exemplar in the p-adic Padé genre of exactly that shape (the
main theorems were not transcribed this sweep — the full text is open at arXiv:1703.02633
and is a cheap follow-up if the door ever wants the global-relation template; sequels in
the same lane: L. Seppälä's factorial-series papers, not chased this sweep). No bridge to
`Θ` is claimed or plausible without new mathematics.

---

## ANNEX — census rows (metadata + review-level; none changes the verdict)

- **Tschakaloff, L.**, *Arithmetische Eigenschaften der unendlichen Reihe
  `Σ x^ν a^{−ν(ν−1)/2}`*, Math. Ann. 80 (1919), 62–74 (part II: Math. Ann. 84 (1921),
  100–114 — the II-part citation is carried from standard bibliography and is
  UNVERIFIED-IMPORT this sweep). Ancestor; archimedean. Primary unopened (D1).
- **Szász, O.**, Math. Ann. 76 (1915), 485–487 — the `β = 0` slice (`γ < 1/3`), per
  Zudilin's [9]; archimedean.
- **Bernstein, F., Szász, O.**, Math. Ann. 76 (1915), 295–300 — continued-fraction
  irrationality for `Θ_q`-values (per Zudilin's introduction); archimedean.
- **Bundschuh, P.**, *Arithmetische Untersuchungen unendlicher Produkte*, Invent. Math. 6
  (1969), 275–295 — the quantitative ancestor of Print 5 (per its [5]); place status
  unretrieved.
- **Adams, W. W.**, *Transcendental numbers in the p-adic domain*, Amer. J. Math. 88
  (1966), 279–308 — provenance of the p-adic Schnirelman integral used by Print 5/10.
- **Stihl, Th.**, *Arithmetische Eigenschaften spezieller Heinescher Reihen*, Math. Ann.
  268 (1984), 21–41; and **Stihl, T.**, *Irrationalitätsmaße für Werte der Lösungen einer
  Funktionalgleichung von Poincaré*, Arch. Math. 41 (1983), 531–537 (DOI
  10.1007/BF01198582, Semantic-Scholar-confirmed metadata) — the Siegel-method
  archimedean ancestors of the Heine-class measures.
- **Katsurada, M.**, *Linear independence measures for values of Heine series*, Math.
  Ann. 284 (1989), 449–460. Zbl 0653.10031. Review-level: series
  `Σ_k q^{dk(k−1)/2} z^k /(Q(q⁰)⋯Q(q^{k−1}))` with `0 < |q| < 1`, `b_j ≠ q^{0,±1,…}`;
  measures for values and derivatives; place: archimedean expected, not explicit in the
  review — UNVERIFIED-IMPORT on the place.
- **Katsurada, M.**, *Linear independence measures for certain numbers*, Results Math. 14
  (1988), 318–329. Zbl 0659.10039. Metadata only.
- **Amou, M., Katsurada, M.**, *Irrationality results for values of generalized
  Tschakaloff series*, J. Number Theory 77 (1999), 155–169. Zbl 0929.11020. Metadata
  (ScienceDirect 403); a sequel "II" (J. Number Theory 104 (2004), 132–155, with
  Väänänen) is remembered but NOT located this sweep — UNVERIFIED-IMPORT, do not cite
  further without retrieval.
- **Amou, M., Väänänen, K.**, *On linear independence of theta values*, Monatsh. Math.
  144 (2005), 1–11 (= AMV 2007's [AV2]). Review-level: Tschakaloff functions, `q` an
  INTEGER with `|q| > 1`, linear independence over `Q` with effective bounds — archimedean
  integer-base lane; `(3,2)` excluded by base shape.
- **Amou, M., Väänänen, K.**, *An analogue of Shidlovskii's lemma for certain q-difference
  equations*, Aequationes Math. 65 (2003), 93–101 (= [AV1]); **Amou, M., Väänänen, K.**,
  *Linear independence of the values of q-hypergeometric series and related functions*,
  Ramanujan J. 9 (2005), 317–339 (= [AV3]). Metadata from Print 3's reference list.
- **Amou, M., Matala-aho, T.**, *On Diophantine approximations of the solutions of
  q-functional equations II* — cited "submitted" in Print 3 (2007); its publication venue
  was NOT located this sweep (zbMATH search returned 404 on the crafted query) —
  UNVERIFIED-IMPORT; part of the D3 follow-up if pursued.
- **Väänänen, K., Zudilin, W.**, *Baker-type estimates for linear forms in the values of
  q-series*, Canad. Math. Bull. 48 (2005), no. 1, 147–160. Zbl 1064.11054. Review/
  Leinonen-level: `q ∈ Z_K` (`γ = 0`), `K = Q` or imaginary quadratic, archimedean;
  the first Baker-type q-measure.
- **Väänänen, K., Zudilin, W.**, *Linear independence of values of Tschakaloff series*,
  Russ. Math. Surv. 62 (2007), no. 1, 196–198 (announcement; Zbl 1173.11043); and
  *Linear independence of values of Tschakaloff functions with different parameters*,
  J. Number Theory 128 (2008), no. 9, 2549–2558 (Zbl 1173.11044). Archimedean lane
  (integer-type bases per the school's pattern); primaries unopened — UNVERIFIED-IMPORT
  beyond metadata.
- **Väänänen, K.**, *On Tschakaloff, q-exponential and related functions*, Ramanujan J.
  30 (2013), 117–123. Zbl 1264.11061. Metadata only.
- **Bundschuh, P., Wallisser, R.**, *Maße für die lineare Unabhängigkeit von Werten ganz
  transzendenter Lösungen gewisser Funktionalgleichungen*, Abh. Math. Semin. Univ. Hamb.
  73 (2003), 1–12. Zbl 1041.11050. Metadata only.
- **Bézivin, J.-P.**, *Indépendance linéaire des valeurs des solutions transcendantes de
  certaines équations fonctionnelles*, Manuscripta Math. 61 (1988), 103–129
  (Zbl 0644.10025); II: Acta Arith. 55 (1990), 233–240 (Zbl 0712.11038). Review-level:
  qualitative linear independence for `f(z) = Σ_n (A(0)⋯A(n))^{−1} z^n`-type solutions,
  `K = Q` or imaginary quadratic, **"He also gives a p-adic version of his most general
  result"** — qualitative only, no measure in the review; the quantitative descendants
  are Prints 9 and the Rochev–Väänänen 2013 row.
- **Krattenthaler, C., Rochev, I., Väänänen, K., Zudilin, W.**, *On the non-quadraticity
  of values of the q-exponential function and related q-series*, Acta Arith. 136 (2009),
  243–269; arXiv:0812.2921. Not opened this sweep; expected archimedean; UNVERIFIED-IMPORT
  beyond metadata.
- **Duverney, D.**, *Sur les propriétés arithmétiques de la fonction de Tschakaloff*,
  Period. Math. Hungar. 35 (1997), 149–157. DOI 10.1023/A:1004509314381
  (Semantic-Scholar-confirmed metadata; abstract elided). Archimedean expected;
  UNVERIFIED-IMPORT beyond metadata.
- **Matala-aho, T., Väänänen, K.**, *On approximation measures of q-logarithms*, Bull.
  Austral. Math. Soc. 58 (1998), 15–31. Zbl 0930.11053. Review-level (review by
  Bundschuh): `ℓ_q(z) = Σ_{n≥1} z^n/(1 − q^n)`, `q, z ∈ K^*` with a place `v`,
  `|q|_v < 1`, `|z|_v < 1`; improved irrationality measures **in both the archimedean and
  p-adic cases** via refined Padé approximation; applications to `Σ 1/u_{kn}` for binary
  recurrences. Exponents not in the review. LINEAR ladder (q-log class) — ladder mismatch
  for the target; the natural p-adic companion of Print 5's lane; retrieval is cheap (BAMS
  open archive) if the door ever wants the q-log-class p-adic exponents.

---

## DOCUMENTED ABSENCE (the exact gap, stated against the exact target)

**No print retrieved in this sweep states a p-adic-place irrationality/linear-independence
measure whose window arithmetic at `(3,2)` covers `ω₂ = log₂3` for a series on the
exactly linear-plus-triangular ladder.** The published record decomposes into four
near-misses, each missing exactly one coordinate:

1. **Right ladder + right exponent shape, wrong place & wrong window:** Prints 1–2
   (Tschakaloff/Bundschuh/Zudilin): archimedean only; window `γ < γ₀ = 0.381966` vs
   `(3,2)`'s archimedean `γ = 0.63093`.
2. **Right ladder + right place + `+1` coordinate, window short by half a unit:** Print 3
   (AMV 2007, D2 — retired this sweep): `ω₂`-window `[1, 1.0725)` at the Tschakaloff
   parameters vs needed `1.58496`.
3. **Right place + in-window at `(3,2)` + exclusion-strength exponent (`≈ 21.31`), wrong
   ladder & no `+1` site:** Print 5 (BV 1994, `α = −1`): the q-product/q-log class; the
   standing objection applies in full (its carriers at `(3,2)` are literally
   `3^ν − 2^ν` 2-adic units; the 2-adic gain is all `2^ν`-denominator).
4. **Right ladder + right place + the `+1` printed in the equation, exponent/window
   unread:** Print 6 (V–W 1989) and Print 7 ([SV] 2007) — the two unretired retrieval
   debts whose contents decide R1 by citation, in either direction. Print 10 (BV IJNT
   2011) is the qualitative third.

The corpus's minted transposition (`qdiff_tschakaloff_transposition`, window up to
`φ = 1.6180` at `β = 3/5`, certificates `3^5 < 2^8`, `3^89 < 2^144`) remains the only
theta-ladder instrument covering `(3,2)` 2-adically — and Print 5 now supplies the first
PUBLISHED precedent that a two-form p-adic construction of this genre clears `log₂3` at
`p = 2` (indeed with a window `1.6630 > φ`), on the neighboring ladder. That precedent
re-prices the mint's R2 audit as ordinary rather than exotic, exactly as the lead's
"transposed window fact re-prices any future 2-adic q-series import" sentence
anticipated.

**Debt ledger delta proposed by this report (for the captain; no filing performed):**
D1 unchanged (low). **D2 RETIRED — negative verdict at `(3,2)`** (this report, Print 3).
**D3 partially retired** (place-generality confirmed; exponent unread; low expected
yield). **New debts, R1-decisive, in priority order:** (α) V–W 1989 primary
(Manuscripta Math. 65, 199–212) — evaluate `L(3/2, 2, 1, 0)` and the `(J,K,q)`
conditions; (β) Sankilampi–Väänänen 2007 primary (Results Math. 50, 141–153) — pin `M`
and the `γ`-definition, test `γ = log₂3 < M/(M−1)`; (γ) BV IJNT 2011 primary — pin the
dimension bound and its window at `m = 1`.

## Fence compliance notes (binding checks, applied)

- **Do-not-weaken / H2-overlap:** every consumption route above operates per-`d0`
  (single-value exclusions on the designed exactly-linear rays); a class-wide forcing
  claim from such exclusions would be quantified against merely-unbounded designed depths
  unless the ray family is cofinal — every such use carries the H2-overlap flag stated in
  Prints 1, 3, 6.
- **cut_criterion_wall:** all prints above are two-form Padé/Siegel/Schnirelman-genre
  (NOT walled); each section reports the two fence terms explicitly — ladder-exactness
  (a) and the `+1` site (b); the type-(19) one-form lane was not touched.
- **break_ledger_rate:** measure prints inject arithmetic content (height/product-formula
  laws; cyclotomic clearing; global relations in Print 12) — none is a per-hop functional
  or accounting-only cost law.
- **tracking_dictionary / Perron strata:** no finite-state forecast or Sturmian/Mahler
  orbit-lane content was imported; Print 3's Remark 4.2 (Mahler variant) is noted and NOT
  routed anywhere (the corpus's one-variable-Mahler lane is truncation-dead).
- **Fenced rows untouched;** znumber not touched; no tail-law or firing-witness territory
  entered.
- **Citation honesty:** every UNVERIFIED-IMPORT is marked inline; primary-read prints:
  1, 3, 5, 9, 11 (+ 12 at abstract level); review-level prints: 2, 4, 6, 7, 8, 10 and the
  annex rows.

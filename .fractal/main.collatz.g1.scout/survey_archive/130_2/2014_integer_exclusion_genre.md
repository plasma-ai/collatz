# Survey 20.14 / angle 8 — integer_exclusion_genre

**Retrieval report (tier 0 throughout; lead language only; no tier is asserted
for anything below; nothing here is verification).** Primary-source facts on
published mechanisms that exclude integer (or nonnegative-integer) values of
p-adic analytic/series values, audited against the exact target and the
completion-pair lens.

## 0. Target, conventions, consumption path

**The exact target.** q = 2/3, z = 2·q^{d0} ∈ Q_2 (d0 ≥ 1 an integer),
Θ_q(z) = Σ_{i≥0} q^{i(i−1)/2} z^i, term exponents on the ladder
D_i = i·d0 + i(i−1)/2 (exactly linear-plus-triangular). |q|_2 = |2/3|_2 = 1/2 < 1,
so the series converges 2-adically; working place p = 2; every print below is
audited with the normalization |2|_2 = 1/2 (v_2(2) = 1) stated per print.
Exclusion target: ν = −(1 + Θ_q(2q^{d0}))/2 ∉ Z_{≥0}. Excluding nonnegative
integers suffices; full irrationality of Θ_q(2q^{d0}) inside Q_2 is stronger and
also fine, via the affine step: ν ∈ Z_{≥0} ⟹ Θ_q(2q^{d0}) = −1 − 2ν ∈ Z (an odd
negative integer) ⟹ Θ_q(2q^{d0}) ∈ Q. Strength bar: the naive truncation
approximants give valuation/height ratio → 1/log₂3 ≈ 0.63093 < 1; a usable
print must certify approximant supply with ratio > 1 (see P8's printed
criterion for exactly this bar).

**Convention dictionary (used throughout).** The literature writes the
Tschakaloff function in the large-parameter convention
T_Q(z) = Σ_{n≥0} z^n Q^{−n(n−1)/2}, convergent v-adically iff |Q|_v > 1. With
Q = 1/q = 3/2 one has Θ_{2/3}(z) = T_{3/2}(z) exactly. Places with
|3/2|_v > 1: v = ∞ (|3/2| = 1.5) and v = 2 (|3/2|_2 = 2). The school's window
parameter (AMV normalization, P2): λ = λ(v,q) = log H(q)/log‖q‖_v with
‖q‖_v < 1; for K = Q, q = 2/3, v = 2: H(2/3) = 3, ‖2/3‖_2 = 1/2, so
**λ = −log 3/log 2 = −log₂3 = −1.58496…**. The corpus fence's parameter:
ω_2 = L3 = log₂3 = |λ| = 1.58496…; golden ratio φ = 1.61803….

**Consumption path (named).** The corpus door
`math/spine_potential/L527_g1_tower_kill/doors/digit_forcing` is the named new
consumer: its live shape (i) is a 2-adic finiteness principle
(Strassmann/Mahler) on the explicit lacunary series
ν(w) = −1 − Σ 2^{z_J}/3^{k_J}; its bar is unbounded ν(w) digit support on a
stated SUB-critical sub-class (slope 1/4 vs critical ≈ 0.585; the
super-critical band is banked upstream by THEOREM R2). The lens's completion
pair: word-side series completion (Θ_q on the exactly-linear ray) vs
realizer-side completion (M ∈ Z_{≥0} via the corpus cylinder identity, claim
L601: x_r = P_r(M + S_r), ν(w) = −S_∞). The pinch: any print excluding
integrality (or bounding 2-adic approximability) of the series value kills the
integer completion — realization dies on the stratum. Each print below carries
a "door service" line pricing it against that bar.

**Sign-site discipline (answered print-by-print below; the general law
first).** The +1 enters as the telescope constant: Θ_q satisfies the
inhomogeneous q-difference equation Θ_q(z) = 1 + z·Θ_q(qz) (equivalently
z·y(qz) = y(z) − 1, the s = 1, a ≡ 1, b = −1 instance of the school's system
z^s y(qz) = a(z)C y(z) + b(z)). Prints of irrationality strength never need a
v_2(x+1) site: irrationality over Q is invariant under the rational-affine map
Θ ↦ −(1+Θ)/2, so the +1 toll is paid by the print's *strength*, and the
print's own inhomogeneity site is the constant term of its linear forms
(the "1" member of the tuple {1, f(α)} that second-kind Padé approximates).
Prints strictly weaker than irrationality (pure integer-slice) leave the +1
with the consumer. The q-factorial carriers (3^i − 2^i and 3-power
denominators) are 2-adic units in every construction below — every print's
2-adic gain rides the exact q-power ladder and nothing else; heights are
3-powers (global cofactor law). Where a print cannot say where the +1 enters,
that is stated and the print is marked pre-killed at grading.

**Fences honored (details in §4):** do-not-weaken (every lead below is
per-d0 or finitely-many-exceptions shaped — no merely-unbounded quantifier is
used, no H2-overlap flag is needed; where a lead would be finiteness-shaped it
is said); cut_criterion_wall (everything here is two-form Padé/Siegel-type or
rationality-criterion material, not type-(19) one-forms; each print is reported
against ladder-exactness and the absent-+1 site; the AMV debt D2/D3 is reported
against explicitly in P2/P3); break_ledger_rate (the arithmetic content
injected by this genre is the product formula/height budget — a global
clearance budget, never per-hop accounting); tracking_dictionary (the one
consumption shape that would need a finite-state integer forecast is marked
dead, P10); Perron strata (no Sturmian/Hecke–Mahler or one-variable
orbit-series Mahler lead is proposed; André's Mahler-function remark is fenced
in P2); automatic slice untouched; fenced rows untouched; znumber untouched;
the corrected tail law and the forced-tail witness are not touched (nothing
here is designed-chain territory).

---

## 1. Genre map (what is actually in print)

Four published mechanism families can exclude integer values of a 2-adic
series value:

1. **p-adic q-series irrationality/linear-independence measures at a place v
   with ‖q‖_v < 1** (Padé approximants of the second kind; Siegel's lemma or
   explicit Stihl-type constructions). Directly evaluates our Θ. Window
   conditions on λ decide applicability. Prints: P1 (Väänänen–Wallisser 1991 —
   window CONTAINS the target pair), P2 (AMV 2007 — window provably does NOT),
   P3 (Matala-aho 2002), P11 (the Archimedean/nearly-integer school — all off
   the place or off the window).
2. **Borel–Dwork-type rationality criteria on q-Borel/q-Laplace transforms**
   (Bézivin 1988; André 2000; Amou–Väänänen 2005; Bézivin 2009). Conclusion
   shape: a linear form cannot vanish at ALL places of M = {v : |Q|_v > 1}
   simultaneously. For Q = 3/2, M = {∞, 2} has two members and the target
   scenario provably does not vanish at ∞ — the criterion cannot fire as
   printed. Prints P4–P7; exact gap stated there.
3. **p-adic period irrationality via two-regime radius dichotomies**
   (Calegari 2005; Sprang 2020; Lai–Lupu–Sprang 2025; Bel 2010). Different
   objects (p-adic L-values), but the printed criterion (P8, Lemma 2.1/2.2) is
   the exact μ_Z-slice mechanics with the ratio-> 1 bar; mechanism anchor.
4. **p-adic zero-counting finiteness principles** (Strassmann 1928;
   Skolem–Mahler–Lech). The door's live shape (i). No approximant supply
   needed, but demands an analytic equation whose solutions are the offending
   parameters; the forecast-supply variant is fence-killed. Prints P10.

**Cheapest printed route to ν ∉ Z_{≥0} on the ray (the angle's question):**
family 1, print P1, at D = 1 (single value): a published p-adic
Tschakaloff-value irrationality measure whose window condition is satisfied by
(q, p) = (2/3, 2) with margin. It demands of the approximant supply exactly
Stihl's explicit second-kind Padé system at the golden window — already
supplied inside the print; nothing per-hop, nothing about orbits. The bridge
obligations are transcription-level (P1 below). Everything else in the genre is
either window-excluded (P2), place-structure-excluded (P4–P7, family 2), or
object-excluded (P8–P9).

---

## 2. Located prints

### P1. Väänänen–Wallisser 1991 — the p-adic Tschakaloff measure whose window contains (2/3, 2) ★ strongest lead

**Citation.** K. Väänänen, R. Wallisser, *A linear independence measure for
certain p-adic numbers*, J. Number Theory **39** (1991), no. 2, 225–236.
DOI 10.1016/0022-314X(91)90045-D. zbMATH record located via the zbMATH Open
API (reviewer Patrice Philippon; the exact Zbl number was not captured in the
API response summary — record it when the primary is pulled). Referred to as [VW2] in
Väänänen's RIMS survey (Kôkyûroku 1665 (2009), 49–59; corpus-local copy at
`math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/evidence/assets/literature/vaananen_2009_survey.txt`).

**Status of transcription.** The Elsevier full text is open-archive but
bot-blocked (HTTP 403 at sciencedirect.com and core.ac.uk in this session):
**UNVERIFIED-IMPORT at the primary level.** The statement below is transcribed
from the zbMATH review (a named, fetched source), corroborated by the survey's
prose. Pulling the primary PDF by hand is the single highest-value retrieval
act this angle leaves open.

**Transcribed statement (from the zbMATH review, verbatim clauses in
quotes).** The paper studies "values of the analytic function defined by the
series Σ_{n≥0} q^{n(n−1)/2} z^n for q ∈ Q with |q|_p < 1" — i.e., exactly our
Θ_q, small-parameter convention, at a p-adic place. It establishes "a new
linear independence measure over Q" for the values at rational points
γ_1, …, γ_D ∈ Q* satisfying γ_i/γ_j ≠ q^n (i ≠ j, n ∈ Z), under the condition

    1 + (log|q|_p)/(log H(q)) < (2D + 1 − √(1 + 4D²))/(2D),

H(q) the standard height. Method: "Padé approximants (of the second kind) for
the system (f(γ_1 z), …, f(γ_D z)), determined by T. Stihl" (Stihl's explicit
construction, Math. Ann. 268 (1984)). Caveat: the review's phrasing leaves the
tuple ambiguous between {f(γ_1), …, f(γ_D)} and {1, f(γ_1), …, f(γ_D)}; a
"linear independence measure over Q" at D = 1 is only meaningful with the 1
included, and the survey describes the school's measures in the form
|h_0 + h_1β_1 + … + h_mβ_m| > H^{−μ}; still, confirming "1 ∈ tuple" is bridge
obligation (b1) below.

**Window arithmetic at the exact target (audit).** Take D = 1, q = 2/3, p = 2:
- LHS = 1 + log|2/3|_2/log H(2/3) = 1 − log 2/log 3 = 0.3690702…;
- RHS = (2·1 + 1 − √5)/2 = (3 − √5)/2 = 0.3819660….
- **0.36907 < 0.38197 — the condition HOLDS, margin ≈ 0.0129.**
Equivalently, in the corpus fence's ω-language: the condition at D = 1 is
1 − 1/ω_2 < (3−√5)/2 ⟺ ω_2 < φ, and ω_2 = L3 = 1.58496 < φ = 1.61803 — the
golden window at the 2-adic place, the same window the corpus's own (unfiled,
tier-0) 2-adic transposition of Zudilin math/0506086 found (L3 < 144/89 < φ,
integer certificate 3^89 < 2^144). Note (3−√5)/2 is precisely Zudilin's
Archimedean γ_0 — the construction's golden threshold survives the place
change in this print. At D = 2 the RHS is (5 − √17)/4 = 0.21922 < 0.36907 —
the window FAILS; only the single-value case covers the pair. D = 1 is exactly
what the exclusion needs.

**Applicability audit against the exact target.**
- Function: the print's series IS Θ_q (small-q convention) — no translation
  loss. Parameter q = 2/3 ∈ Q, |q|_2 = 1/2 < 1 ✓.
- Evaluation point: γ = z = 2q^{d0} = 2^{d0+1}/3^{d0} ∈ Q*, one point (D = 1);
  the ratio condition is vacuous at D = 1 ✓. (Whether the print imposes any
  additional condition on γ — e.g. γ ∉ q^Z, |γ|_p bounds — is not visible in
  the review: bridge obligation (b2).)
- Conclusion consumed: 1, Θ_q(2q^{d0}) linearly independent over Q with a
  measure ⟹ Θ_q(2q^{d0}) ∉ Q ⟹ ν = −(1 + Θ)/2 ∉ Q ⊇ Z_{≥0}. **Per-d0, for
  every d0 ≥ 1, uniformly in nothing — each depth dies separately.** The
  window condition depends only on (q, p, D), not on d0. Do-not-weaken: this
  is stronger than the tending horn needs; no H2-overlap flag.
- Strength bar: the print is a measure print; its existence certifies
  approximant supply beating ratio 1 (the golden margin governs the excess).
  The printed exponent μ(D = 1) is not in the review — bridge obligation (b3).
  For the exclusion alone no exponent is needed, only the infinitude of
  nonvanishing forms, which the linear-independence conclusion already
  encodes.
- Sign-site (+1): paid by strength (irrationality is affine-invariant). Inside
  the print, the inhomogeneity of Θ(z) = 1 + zΘ(qz) is the 0th coordinate of
  Stihl's second-kind Padé system — the print's arithmetic sees the telescope
  constant as the h_0-coefficient of its linear forms. No v_2(x+1) site is
  needed anywhere.
- Carriers/cofactor law: for the theta function the q-factorial denominators
  are absent (a(z) ≡ 1); the construction's denominators are powers of
  den(q) = 3 and den(γ) = 3^{d0} — 2-adic units. The entire 2-adic gain rides
  the exact triangular ladder; the height cost is the 3-power ledger (a global
  cofactor law — break_ledger_rate satisfied; nothing per-hop).
- Ladder-exactness: met by construction — the print evaluates the theta
  function at an honest point; the target's exponents D_i = i·d0 + i(i−1)/2
  are exactly the print's own ladder with the linear part absorbed into the
  evaluation point z = 2q^{d0}. The fence's worry (Collatz words only
  approximate q-ladders) is void on this ray; it revives the moment the
  consumer leaves the exact ray (see §3(b)).

**Priced bridge obligations.** (b1) Pull the primary (open-archive; manual
download); confirm the tuple includes 1 and the theorem covers D = 1. (b2)
Confirm the admissible-point hypotheses include γ = 2q^{d0} for all d0 ≥ 1.
(b3) Transcribe the measure exponent and the effectivity of the constants.
(b4) File the affine step Θ = −1 − 2ν (one line) and the per-d0 quantifier
into the consumer claim. Nothing else: no new construction, no orbit input, no
amortization. **This is the cheapest printed route the genre contains.**

**Fence/debt bookkeeping.** This print is a candidate reopening event R1 for
`leads/qdifference_window_correction` ("D2/D3 contain a p-adic window covering
ω_2 = L3" — VW2 is a third print, older than both, doing exactly that at
D = 1). It does NOT touch the wall's own scope decision — the wall's owner
adopts or declines.

**Companion prints of the same school (located, unopened).**
- [VW1] K. Väänänen, R. Wallisser, Manuscripta Math. **65** (1989), 199–212 —
  the Archimedean companion (quantitative form of Skolem's result;
  nearly-integer hypothesis). UNVERIFIED-IMPORT.
- [KSV] L. Koivula, O. Sankilampi, K. Väänänen, *A linear independence measure
  for the values of Tschakaloff function and an application*, JP J. Algebra
  Number Theory Appl. **6** (2006), no. 1, 85–101 — the survey cites it as the
  general-K extension of the p-adic case. Metadata confirmed (publisher index,
  ResearchGate record); full text not obtainable this session.
  UNVERIFIED-IMPORT. Second-priority pull.
- Väänänen's RIMS survey (2009), p. 51 (corpus-local, lines 215–219):
  "A quantitative form of Tschakaloff's result was given in [BS], and of
  Skolem's result in [Ka1] and [VW1], see also [VW2] for p-adic case and [KSV]
  for more general K. … We note that in all these results Q is assumed to be
  nearly an integer, but one naturally conjectures that this assumption should
  not be needed." — The window in P1 is the p-adic quantification of "nearly
  an integer", and the target pair sits inside it.

### P2. Amou–Matala-aho–Väänänen 2007 — primary opened; window provably excludes the pair (debt D2 retired, negatively for the direct instance)

**Citation.** M. Amou, T. Matala-aho, K. Väänänen, *On Siegel–Shidlovskii's
theory for q-difference equations*, Acta Arith. **127** (2007), no. 4, 309–335.
DOI 10.4064/aa127-4-2. **Primary opened this session** (impan CC-BY PDF via the
publisher's product-download endpoint; local extraction verified against the
printed layout).

**Transcribed statement (verbatim from the primary).** Setting: K a number
field of degree κ; place v; ‖α‖_v = |α|_v^{κ_v/κ}; H(α) = Π_v max{1, ‖α‖_v};
for q ∈ K* with ‖q‖_v ≠ 1,

    λ = λ_q = log H(q) / log ‖q‖_v ,

and from ‖q‖_v < 1, λ ≤ −1. The q-difference system: (5.1)
z^s y(qz) = a(z)C y(z) + b(z), s ∈ Z_+, C ∈ GL(m, K), a(z) ∈ K[z], a(0) ≠ 0,
t = deg a ≤ s, deg b_i ≤ s. Choose 0 < δ < 1 and define

    A(τ) = sτ²/2 + mτ + K̃,  B(τ) = sτ²/2 + (m+1−δ)τ,
    K̃ = m²/2 + ((m+1−δ)³ − m³)/(6δ),

ϱ_0 the positive root of (5.3)
s(1−δ)ϱ² + (s(1−δ)δm − 2sK̃)ϱ − (sδm + 2(m+1−δ))K̃ = 0, and
μ = B(ϱ_0)/(B(ϱ_0) + λA(ϱ_0)).

> **Theorem 5.1.** Assume that the functions 1, f_1(z), …, f_m(z) are linearly
> independent over K(z), and let α ∈ K* satisfy a(αq^k) ≠ 0, k = 0, 1, … . If
> **−B(ϱ_0)/A(ϱ_0) < λ ≤ −1**, then the numbers 1, f_1(α), …, f_m(α) belonging
> to K_v are linearly independent over K. Further, there exist positive
> constants C, D, H_0 depending on (5.1), α and δ such that for all
> l = (l_0, …, l_m) ∈ K^{m+1} \ {0},
> |l_0 + l_1 f_1(α) + … + l_m f_m(α)|_v > C / (H^{μκ/κ_v} H^{D(log H)^{−1/2}}),
> where H = max(H(l), H_0).

Immediately after (verbatim): "Clearly the condition (5.4) restricts the
choice of q, but already λ = −1 contains several interesting cases, for
example the following: 1. K = Q or an imaginary quadratic field, v is the
infinite place of K, and q = 1/r, ‖r‖_v > 1, r ∈ Z_K; 2. K = Q, v = p, and
q = p^l, l ∈ Z_+; 3. q is a negative power of a PV-number …". At λ = −1,
δ = 1/2: μ ≤ (8m/(8m−1))(8sm² + (s+4)m + s/3 + 2). Corollaries 5.1/5.2 apply
Theorem 5.1 (with m replaced by M = msl) to the functions
ϕ_μν(z) = Σ_n q^{s·binom(n+1,2)} n^ν (q^μ z)^n / [a(q)]_n — the Tschakaloff
function is the instance s = 1, a(z) ≡ 1 (so [a(q)]_n = 1), l = 1, ν = 0.
The paper's own comparison (verbatim): "In the special case
a(z) = (1−b_1z)…(1−b_tz), t < s … this corollary follows from Theorem 1 of
[SV] which generalizes earlier results of Stihl [Sti] and Katsurada [Kat].
There the explicit Padé approximation construction is used and the dependence
on H in the measure is better than in our more general result."

**Window evaluation at the exact target (audit computation over the printed
window; reproducible).** Target instance: K = Q, v = 2, q = 2/3 ⟹
λ = −log₂3 = −1.58496…; Tschakaloff s = 1, single value m = 1 (M = 1).
Maximizing the printed lower endpoint B(ϱ_0)/A(ϱ_0) over the print's own free
parameter δ ∈ (0,1) (grid 10^{-4}, formulas exactly as displayed):

    s = 1, m = 1: sup_δ B(ϱ_0)/A(ϱ_0) = 1.07252 (attained near δ ≈ 0.386);
    δ = 1/2 gives 1.06766 (matches the corpus lead's −1.068 check);
    s = 1, m = 2: sup ≈ 1.02493;  m = 3: ≈ 1.01252;  m = 5: ≈ 1.00500
    (the window shrinks monotonically in m).

**Conclusion: no admissible δ reaches |λ| = 1.58496; the AMV window can never
contain the Collatz pair, at any m.** This settles what the corpus lead
`tschakaloff_ramp_seed_irrationality/literature.md` left open ("No proof that
some other admissible parameter choice does or does not cover −log₂3 was
obtained here"): none does. **Debt D2 is retired**: the AMV primary is opened,
its theorem transcribed, and its window shown to exclude the target — the
"directly relevant 2-adic q-difference theorem" the old fence phrasing
suggested is NOT in AMV; the p-adic window covering L3 lives in P1 (and
apparently only there among opened prints).

**Applicability audit.** All hypotheses except the window hold at the target
(the Tschakaloff system is (5.1) with s = 1, a ≡ 1, b inhomogeneous; 1, f
linearly independent over Q(z); α = 2q^{d0} admissible since a ≡ 1). The
single failing hypothesis is (5.4). Sign-site: the print's tuple {1, f_i(α)}
carries the inhomogeneity b(z) (the telescope constant) as the l_0-member —
site answered; carriers are units as always; ladder-exactness met. Door
service: none (window-excluded). Mahler-function remark (Remark 4.2: the
Shidlovskii-analogue "works also in the Mahler function case") is noted and
NOT proposed as a lead — one-variable Mahler on the orbit-series lane is
truncation-dead per the Perron strata fence.

**Residual AMV-adjacent debt.** The survey's Remark 3 (corpus-local copy,
lines 555–574): "Generally the condition −Λ < λ ≤ −1 corresponds [to] the
condition 'q is nearly an integer' of the rational case. It restricts the
possible values of q and an improvement removing this would be important." —
the field's own named open problem; the target needs no improvement of AMV,
because P1's explicit construction already covers D = 1.

### P3. Matala-aho 2002 — debt D3 identified; place-general criterion; window not yet transcribed

**Citation.** T. Matala-aho, *On Diophantine approximations of the solutions
of q-functional equations*, Proc. Roy. Soc. Edinburgh Sect. A **132** (2002),
no. 3, 639–659. zbMATH record located (API); review transcribed in part.

**What the review gives.** A Nesterenko-type linear-independence criterion for
elements α_1, …, α_m of the completion K_v "at arbitrary places v (both
archimedean and non-archimedean)", plus applications to q-functional equations
Σ_{i=0}^m P_i·F(q^i t) = 0 with P_i ∈ K[q, t], for the values
F(t), F(qt), …, F(q^{m−1}t), under "conditions on the P_i's, the solution F(t)
and the (nonzero) values q and t of K" — the review does not display the
height windows. **Content-level UNVERIFIED-IMPORT; D3 remains open at the
window level.** Cambridge-hosted full text is paywalled; no author-side copy
was located this session. Bridge: pull primary; check whether its window at
v = 2 reaches |λ| = L3 for the theta instance (if it does, it is a second
independent printed route beside P1; if not, it joins P2 as documented
absence). Priced as one manual retrieval plus one window evaluation.

### P4. André 2000 (Annals) — primary opened; Borel–Dwork family; two-place vanishing structurally required; one printed corollary class contains q = 2/3 but for the symmetrized theta only

**Citation.** Y. André, *Séries Gevrey de type arithmétique, II. Transcendance
sans transcendance*, Ann. of Math. (2) **151** (2000), 741–756. arXiv
math/0003239 (primary PDF opened and extracted this session). Part I: ibid.,
705–740, arXiv math/0003238.

**Conventions (verbatim, §4.2).** T_q = Σ_{n≥0} q^{−n(n−1)/2} z^n ("thêta
tronquée"), so our Θ_{2/3} = T_{3/2} (q_André = 3/2). q-Laplace candidates
F^# = Σ q^{n(n−1)/2} a_n z^{−n−1}, F^+ = Σ n_q! a_n z^{−n−1};
T_q^# = 1/(z−1). The mechanism applies the "critère de Borel-Dwork [Am, 5.3]"
(Am = Y. Amice, *Les nombres p-adiques*, PUF 1975, §5.3) to G^# and the
"critère de Polya-Bertrandias [Am, 5.4.6]" to G^+.

> **Théorème 4.4.1 (verbatim).** "Soient q, ξ, α_1, …, α_m, β_0, β_1, …, β_m
> des éléments d'un corps de nombres K. On suppose q, ξ, α_1, …, α_m non nuls,
> et que q n'est pas une racine de l'unité. On suppose en outre que les classes
> de α_1, …, α_m dans K*/q^Z soient deux à deux distinctes. — Si pour toute
> place v de K telle que |q|_v > 1, la fonction v-adique
> β_0 + β_1 T_q(α_1 z) + … + β_m T_q(α_m z) s'annule en ξ, alors
> β_0 = … = β_m = 0."

Proof shape (transcribed): G = (z−ξ)^{−1}F; Lemme 4.4.2: G^# is arithmetic
Gevrey of order 0 with almost-everywhere-integral coefficients, converges
w-adically wherever |q|_w ≤ 1 for free, and **the vanishing hypothesis at each
v with |q|_v > 1 is what buys v-adic convergence there**; then Borel–Dwork
gives G^# rational; simple-pole/distinct-class analysis forces F^# = 0.

**Applicability audit against the exact target.** q_André = 3/2:
M = {v : |3/2|_v > 1} = {∞, 2} — two places. Suppose ν(d0) = m* ∈ Z_{≥0}; the
form (β_0, β_1) = (1 + 2m*, 1), α_1 = 1, ξ = 2q^{d0} vanishes 2-adically. At
v = ∞ the same form evaluates on the REAL Tschakaloff value, and
1 + 2m* + T_{3/2}(2(2/3)^{d0})_∞ > 2 — **provably nonvanishing (positivity)**.
The theorem's hypothesis fails at ∞, not for lack of knowledge but provably.
So Théorème 4.4.1 cannot fire on the target as printed. This is the exact,
structural form of the Borel–Dwork family's gap: conclusions are relative to
simultaneous vanishing on all of M = {∞, p}; the target scenario is
one-place vanishing plus one-place positive nonvanishing. (The nonvanishing at
∞ is the wrong direction: the criterion needs the ∞-smallness to feed the
transform's Archimedean radius; positivity certifies the criterion's
inapplicability, not the conclusion.)

**The printed p-adic corollaries and their q-class (verbatim).**

> **Corollaire 4.4.4.** "Supposons que q soit l'inverse d'un entier naturel
> > 1 (resp. un nombre rationnel positif < 1 dont le numérateur est une
> puissance d'un nombre premier p). Soient ξ_1, …, ξ_m, γ_1, …, γ_m des
> nombres rationnels non nuls. On suppose que les ξ_1^{±1}, …, ξ_m^{±1} sont
> dans des classes distinctes dans Q*/q^Z. Alors le nombre réel (resp.
> p-adique) γ_1θ(ξ_1, q) + … + γ_mθ(ξ_m, q) est irrationnel." — where
> θ(z, q) = Σ_{n∈Z} q^{n²} z^n, via the identity γ_1θ(ξ_1,q) + … =
> Σ γ_i (T_{q^{−1}}(qξ_i) + T_{q^{−1}}(q/ξ_i) − 1), "et il n'y a qu'une place
> v à considérer."

> **Corollaire 4.5.7.** "Supposons que q soit un nombre rationnel positif < 1
> dont le numérateur est une puissance d'un nombre premier p. Soit ξ un nombre
> rationnel non nul. Alors le nombre p-adique E_q(ξ) est irrationnel ou nul.
> Pour |ξ| < 1, le nombre p-adique E_{q^{−1}}(ξ) est irrationnel."

The case-(ii) q-class **contains q = 2/3** (numerator 2 = 2^1, a power of
p = 2; 0 < 2/3 < 1): the only printed corollary class in this entire genre
that names our base verbatim. But the object is the **two-sided (symmetrized)
theta** θ(z, q) = Σ_{n∈Z} q^{n²}z^n (and E_q), NOT the one-sided T-value the
target is; a single one-sided Θ_q(2q^{d0}) is not a Q-linear combination of
two-sided θ(ξ_i, q) in any way visible in the print. **Place-count flag
(new reading debt, D-A):** for case (ii) the T-parameter in the identity is
q^{−1} = s/p^a, and {v : |s/p^a|_v > 1} = {∞, p} — two places — while the
parenthetical asserts "one place to consider"; the printed proof of 4.4.2
needs the vanishing at every member of M. This session could not reproduce the
singleton accounting for case (ii) from the fetched text (case (i), q = 1/N,
reproduces exactly: M = {∞}). Either the corollary silently uses a further
symmetrization property of the two-sided θ discharging the ∞-place, or the
place-count is subtler than the parenthetical: the door crew should resolve
D-A on the primary before any use. Under the most favorable reading, the
bridge from θ to our one-sided value is still a genuine new identity
(an inversion/completion step for the tail Σ_{n<0}), priced as a real
mathematical obligation, not a citation.

Also transcribed: Remarque 4.4.5 — against the classical school ([Ts],
[Bun]) with the Archimedean nearly-integer hypothesis, "nos résultats ne
couvrent les leurs que lorsque q est entier"; Remarque 4.5.8 — "Il est
toutefois conjecturé que pour q ∈ Q, les valeurs de ces séries [T_q, E_q] en
tout nombre algébrique non nul sont transcendantes" (the field's open
conjecture; the target needs only the D = 1 irrationality slice, which P1's
window covers quantitatively at the 2-adic place).

**Door service.** None directly (object/place-structure gaps). Mechanism
value: the q-Borel-transform + Borel–Dwork template is the only printed shape
that converts an assumed rational/integer value into a GLOBAL function-level
contradiction with no window at all — if the door ever obtains two-place
control (e.g. a stratum where the Archimedean completion is also forced), this
family fires with no exponent arithmetic. Priced: currently blocked by the
provable ∞-nonvanishing; revisit only if the consumer changes the pose.

### P5. Bézivin 1988 + Rochev 2011 — the recurrence-denominator school; single-big-place hypothesis excludes 3/2 in both orientations

**Citations.**
- J.-P. Bézivin, *Indépendance linéaire des valeurs des solutions
  transcendantes de certaines équations fonctionnelles*, Manuscripta Math.
  **61** (1988), 103–129. (Statement taken from Väänänen's survey, Theorem 5,
  corpus-local copy; primary not opened this session — UNVERIFIED-IMPORT.)
- I. P. Rochev, *Linear independence measures for values of certain
  q-series* (arXiv:1102.2014; Russian original in Izv. RAN school). **Primary
  opened this session** (arXiv PDF extracted).

**Bézivin's Theorem 5 (as displayed in the survey).** φ(z) = Σ z^n/Π_{k=0}^n
A(k), A(n) = λ_1θ_1^n + … + λ_hθ_h^n, θ_i nonzero algebraic INTEGERS with
|θ_1| > |θ_2| ≥ … ≥ |θ_h| ≥ 1, A(n) never 0: the numbers 1, φ^{(ν)}(α_j) are
linearly independent (α_i/α_j ∉ G, the group generated by the θ's). The
survey's reduction to Tschakaloff: Σ q^{s·binom(n+1,2)} z^n/(a(q)…a(q^n)) =
Σ z^n/(p(Q)…p(Q^n)) with p(x) = x^s a(1/x), giving Theorem-4-type
independence "if Q is an integer in I such that |Q| > 1". **Gap at the
target: Q = 3/2 is not an algebraic integer.** Exact and structural.

**Rochev's setting (verbatim from the primary).** "Suppose q ∈ K and w ∈ M_K
satisfy |q|_w > 1 and |q|_v ⩽ 1 for all v ∈ M_K \ {w}." Class:
f(z) = Σ z^n/Π_n, Π_n(q) = Π_{k=1}^n P(k, q^k)/Q(k), deg_y P ≥ 1; Theorem 1
(conditions (a) p_d(x) constant in x, or (b) p_0(x), Q(x) constant): the
numbers 1, f^{(σ)}(α_j q^k) are linearly independent over K with the measure
exp(−C_0 m^{2/3}(log H)^{4/3}); the functional equation displayed as (1.2)
P(z d/dz, D_q)f = **P(0,1)** + Q(z d/dz)(z f(z)) — the inhomogeneous constant
P(0,1) is this school's printed +1 site. The Tschakaloff instance is
P(x, y) = y/q, Q ≡ 1 (condition (a) holds).

**Audit at the target.** The single-big-place hypothesis fails for the
Collatz pair in both orientations: q_R = 3/2 has |q|_v > 1 at BOTH ∞ and 2;
q_R = 2/3 has its unique big place at v = 3 (|2/3|_3 = 3 > 1), which puts the
value in Q_3, the wrong completion. **Exact gap: the print's place structure
(integer-like q) is the same "nearly integer" wall as P2's window, in
qualitative form.** Ladder-exactness met; sign-site answered (P(0,1));
carriers units. Door service: none.

### P6. Amou–Väänänen 2005 — Borel–Dwork for algebraic non-integer q; conclusions relative to the set of small places; Pisot escape only

**Citation.** M. Amou, K. Väänänen, *Linear independence of the values of
q-hypergeometric series and related functions*, Ramanujan J. **9** (2005),
no. 3, 317–339. DOI 10.1007/s11139-005-1871-8. (Statement level: zbMATH review
by P. Bundschuh, fetched; primary paywalled — content-level
UNVERIFIED-IMPORT.)

**What the review gives.** Extends Bézivin's Theorem 5 to algebraic, not
necessarily integral parameters, "the rationality criterion of Borel–Dwork as
the main ingredient"; the conclusion is the generalized linear independence:
a relation a_0 + Σ a_{ij} Φ^{(i)}(α_j) = 0 holding **at all relevant places**
(the survey names M = {w : |q|_w < 1}) forces a = 0; corollary (survey):
"if Q is a Pisot number, then these numbers are linearly independent over K"
(Pisot makes the relevant place effectively unique). **Gap at the target:**
Q = 3/2 is not a Pisot number (not an algebraic integer), and for q = 2/3 the
set M = {w : |q|_w < 1} = {∞, 2} has two members — the conclusion the print
delivers is exactly "no simultaneous vanishing at ∞ and 2", and the target's
∞-component is provably nonvanishing (P4's positivity audit verbatim). Cannot
fire as printed. Door service: none. Sign-site: the a_0-member, as in P4.

### P7. Bézivin 2009 + Väänänen 2013 — located, nearest unopened prints on the one-sided rational-q lane

- J.-P. Bézivin, *Fonction de Tschakaloff et fonction q-exponentielle*, Acta
  Arith. **139** (2009), no. 4, 377–393. DOI 10.4064/aa139-4-5. Free-PDF path
  exists (impan `download/pdf/aa139-4-5`; redirect-looped for the fetcher this
  session; EuDML record 278174 confirms metadata, MSC 11J72, no abstract).
  **UNVERIFIED-IMPORT (content).** Expected content (from its citers): joint
  rationality exclusions for T_q and E_q values at rational q by the
  Borel–Dwork method — the "not both rational" two-value genre. Priority pull:
  if its theorems give one-sided T_q exclusions at q-classes containing 3/2
  with single-place conclusions, it would be a second printed route; if they
  are M-relative like P4/P6, it joins the documented absence.
- K. Väänänen, *On Tschakaloff, q-exponential and related functions*,
  Ramanujan J. **30** (2013), 117–123. DOI 10.1007/s11139-012-9375-9.
  Springer PDF bounced on cookie-gating this session. **UNVERIFIED-IMPORT
  (content).** Its introduction is the natural place the field states what
  Bézivin 2009 proved; same priority pull.
- Also located on this lane: K. Väänänen, W. Zudilin, *Linear independence of
  values of Tschakaloff series*, Russ. Math. Surveys **62** (2007), no. 1,
  196–198, DOI 10.1070/RM2007v062n01ABEH004386; and *Linear independence of
  values of Tschakaloff functions with different parameters*, J. Number
  Theory **128** (2008), 2549–2558, DOI 10.1016/j.jnt.2008.03.003 — the
  integer-Q (q = 1/Q, Q ∈ Z) multi-parameter line (André-method descendants);
  both UNVERIFIED-IMPORT at content level; the integer-Q hypothesis excludes
  the target pair in the same way as P5.

### P8. Calegari 2005 — primary opened; the printed μ_Z-slice mechanics and the ratio-> 1 bar, realized at p = 2

**Citation.** F. Calegari, *Irrationality of certain p-adic periods for small
p*, Int. Math. Res. Not. 2005, no. 20; arXiv math/0408214 (primary PDF opened
and extracted this session). Normalization: ‖p‖_p = 1/p;
ζ_p(3) = L_p(3, id) (Kubota–Leopoldt), arising as constant terms of
overconvergent Eisenstein series; ζ*_p(s) = (1 − p^{−s})ζ(s) interpolated at
negative odd integers.

**Transcribed statements (verbatim).**

> **Lemma 2.1.** Suppose that ‖a/b − c/d‖_p ≤ 1/p^n. Then
> max{|c|, |d|} ≥ p^n/(|a| + |b|).

> **Lemma 2.2 (Criterion for p-adic irrationality).** Let p_n/q_n be rational
> numbers with q_n unbounded and suppose there exists a δ > 0 such that
> 0 < ‖η − p_n/q_n‖_p ≤ 1/(max{|p_n|, |q_n|})^{1+δ} for sufficiently large n.
> Then η is irrational.

> **Theorem 3.3.** If p = 2 then ζ_p(3) ∉ Q. **Theorem 3.4.** If p = 3 then
> ζ_p(3) ∉ Q. **Theorem 4.2** [2-adic Catalan]: with
> θ = 8log2/(4log2 + 2) = 1.1618804316… > 1, L_2(2, χ) ∉ Q (χ the character of
> conductor 4).

Supply-side integrality (verbatim clauses): for H = Σ(a_n − b_n η)z^n built
from the weight-0 overconvergent limit, "b_n ∈ Z" and
"[1, 2, …, n]^{2k+1} a_n ∈ Z" (lcm denominators, growth e^{(2k+1+ε)n});
2-adic radius dichotomy (Lemma 3.1): radius ≥ 2^{12} iff η = ζ_p(1+2k)/2,
else ≤ 1 — yielding ‖a_n − b_n η‖_2 ≪ 2^{−(12−ε)n} against Archimedean growth
|a_n|, |b_n| ≪ 2^{(4+ε)n}; exponent θ = 12log2/(6log2 + 2k + 1) = 1.16188… > 1
at k = 1. Printed failure at the bar (verbatim): "If k = 2 then
θ = 0.9081638111 < 1 so we cannot establish irrationality of ζ_2(5)".

**Audit at the target.** Object gap: ζ_2(3)/L_2(2,χ) are not q-series values;
nothing transfers by citation. Mechanism value is exact, though: Lemma
2.1/2.2 is the printed form of the genre's size inequality — for pure
integer-slice exclusion (q_n = 1 forms, "denominators A_1 = 1 is all TIF*
needs", break_ledger_rate supplier 4), the same two lemmas run verbatim with
p_n ∈ Z, and the bar is the ratio (2-adic valuation gained)/(log₂ height
paid) > 1 — precisely the task's naive-boundary statement: truncations of
Θ_q(2q^{d0}) pay 3-power heights and achieve only 1/log₂3 = 0.63093 < 1; a
print must beat 1, and P1's golden-window construction is the one that does
on our object. The two-regime radius dichotomy is Borel–Dwork's operative
descendant (small at 2 to order 2^{12n} + integral coefficients + bounded
Archimedean growth ⟹ contradiction with non-overconvergence). Sign-site:
Calegari's arithmetic sites are Eisenstein constant terms and lcm
denominators; for our object this machinery would have to be rebuilt on the
q-difference module of Θ — a full new proof, not a bridge. Door service:
none directly; the criterion pair (Lemma 2.1/2.2) is citable as the
consumer-side closing step for ANY approximant supply the door produces
(including sub-critical strata, where the supply — not the criterion — is
the open part).

### P9. The p-adic L-value lane (anchors; object-excluded)

- J. Sprang, *A linear independence result for p-adic L-values*, Duke Math. J.
  **169** (2020), no. 18, 3439–3476; arXiv:1809.07714. Abstract-level
  transcription (fetched): dim_K(K + Σ_{i=2}^{s+1} L_p(i, χω^{1−i})K) ≥
  (1−ε)log s/(2[K:Q](1+log 2)) — a p-adic Ball–Rivoal analogue; also
  asymptotic results for p-adic Hurwitz zeta values. Content-level details
  UNVERIFIED-IMPORT.
- L. Lai, C. Lupu, J. Sprang, *On the irrationality of certain p-adic zeta
  values*, arXiv:2505.23088 (2025; 24 pp.): "for any prime number p ≥ 5 there
  exists an odd integer i in [3, p + p/log p + 5] such that the p-adic zeta
  value ζ_p(i) is irrational" (abstract, fetched). **Note p ≥ 5: the method's
  printed range excludes p = 2** — worth recording since the working place is
  2. Content-level details UNVERIFIED-IMPORT.
- P. Bel, *Fonctions L p-adiques et irrationalité*, Ann. Sc. Norm. Super. Pisa
  Cl. Sci. (5) **9** (2010), no. 1, 189–227 (Numdam, open): lower bound for
  the dimension spanned by p-adic Hurwitz zeta values over a cyclotomic field;
  hypergeometric constructions + a linear independence criterion.
  Content-level details UNVERIFIED-IMPORT.

Audit: same object gap as P8; these anchor the genre's state of the art at
the p-adic place (existence proofs that the ratio-> 1 bar is beatable for
p-adic periods) and nothing more for the target. Door service: none.

### P10. The finiteness-principle lane — Strassmann 1928, Skolem–Mahler–Lech (the door's live shape (i))

**Citations.**
- R. Straßmann, *Über den Wertevorrat von Potenzreihen im Gebiet der
  p-adischen Zahlen*, J. reine angew. Math. **159** (1928), 13–28.
  DOI 10.1515/crll.1928.159.13. Primary located (EuDML 149651; GDZ full scan
  PPN GDZPPN002170485 — page images, no machine text; statement below
  transcribed from a named secondary). Statement (as transcribed in the
  fetched secondary [Wikipedia s.v. Strassmann's theorem, citing M. R. Murty,
  *Introduction to p-adic Analytic Number Theory*, AMS 2002, p. 35]): K a
  field complete w.r.t. a non-archimedean absolute value, f(x) = Σ a_n x^n
  not identically zero, a_n in the valuation ring R with a_n → 0; let N be
  the largest index with |a_N| = max_n |a_n|; then f has at most N zeros
  in R. **Statement-level import via secondary: flagged; the 1928 primary is
  UNVERIFIED-IMPORT at the transcription level** (scan located, German,
  unOCRed).
- C. Lech, *A note on recurring series*, Ark. Mat. **2** (1953), 417–421,
  Zbl 0051.27801, DOI 10.1007/BF02590997. Statement as given in K. Mahler's
  zbMATH review (fetched): in characteristic 0, if a linear recurrence
  sequence c_ν vanishes for infinitely many ν, the vanishing indices are
  eventually periodic (finite union of arithmetic progressions plus a finite
  set). Antecedents: Skolem (Oslo 1934), Mahler (Proc. Akad. Wet. Amsterdam
  38 (1935)); a stating French print is J. Berstel, M. Mignotte, Bull. SMF
  **104** (1976), 175–184 (Numdam, open; text not extracted this session).
- Context print for the "p-adic analysis" framing: Y. Amice, *Analyse
  p-adique*, Séminaire Delange-Pisot-Poitou 1 (1959/60), exp. 3 (Numdam),
  and Y. Amice, *Les nombres p-adiques*, PUF 1975 — [Am 5.3] is the exact
  Borel–Dwork citation André uses (P4).

**Audit at the target — what zero-counting can and cannot buy here.**
The door's shape (i) wants a finiteness principle on the explicit lacunary
series. Available consumption shapes, priced:
- **Fixed-target shape.** For a FIXED candidate integer m, Strassmann applied
  to F(w) − (−1 − 2m), where F(w) = Θ_q(2w) is 2-adically entire in w (the
  coefficients 2^i q^{i(i−1)/2} → 0 fast), bounds the number of w ∈ Z_2 with
  ν = m. But along the ray the candidate integer is forced to move
  (ν ≡ −1 mod 2^{d0} forces m ≥ 2^{d0} − 1), so no single equation captures
  the family: the fixed-target shape kills nothing per se.
- **Parametric (Skolem) shape.** SML-style 2-adic interpolation in the depth
  parameter d0 requires the integer forecast m(d0) itself to be an
  exponential-polynomial/recurrence datum. Supplying that forecast is a
  finite-state tracking instrument — **dead by the tracking_dictionary fence
  (infinite-state proof on record; cheap-local-forecast variants
  NC¹-hard)**. This shape is pre-killed unless the corpus independently
  supplies a GLOBAL cofactor law making m(d0) recurrent, which no fence
  currently permits to assume.
- **Honest surviving shape.** Strassmann consumes only AFTER the consumer
  converts "ν(w) has finite digit support" into a single analytic equation
  with the stratum's parameters as unknowns — i.e., the finiteness principle
  is the closing step, never the opener. Where it does close, it closes with
  finitely many exceptional parameters — which covers the
  depths-TENDING-to-infinity horn cleanly (finitely many exceptions can hold
  no tending tail); do-not-weaken satisfied without an H2 flag.
Sign-site: Strassmann/SML have no arithmetic sites at all (pure ultrametric
zero-counting); the +1 must be carried entirely by the consumer's equation —
by the genre law of §0 these prints are NOT pre-killed only when used as
closing steps behind a supply that already saw the inhomogeneity (e.g. P1's
forms). Stated per the task's grading rule: as stand-alone attacks on the
target they are pre-killed at the +1 site; as closing steps they are clean.

### P11. Origin and absence anchors (Archimedean / nearly-integer / tiny-window school)

All Archimedean-place or integer-parameter prints; each with its exact gap
from the target (place p = 2; or window):
- L. Tschakaloff, *Arithmetische Eigenschaften der unendlichen Reihe
  Σ x^ν a^{−ν(ν−1)/2}*, Math. Ann. **84** (1921), 100–114 (part II; the
  survey's [Ts] — the only part-citation verified this session; part I is
  commonly cited as Math. Ann. 80 but was not confirmed here). Linear independence of
  1, T_q(α_j) for Q ∈ O_I "or more generally nearly an integer" (survey's
  phrasing), Hermite's method. Gap: place ∞; nearly-integer window; primary
  UNVERIFIED-IMPORT.
- T. Skolem, Den 11te Skand. Mat. Kongr. Trondheim (1949), 77–98 (as cited in
  the survey): same with derivatives over Q, Hilbert's method. Gap: place ∞.
  UNVERIFIED-IMPORT.
- P. Bundschuh, *Ein Satz über ganze Funktionen und Irrationalitätsaussagen*,
  Invent. Math. **9** (1970), 175–184: integer q ≥ 2, Archimedean. Gap: place,
  integrality of q. UNVERIFIED-IMPORT (not opened this session; cited by
  André's Remarque 4.4.5 as [Bun]).
- P. Bundschuh, I. Shiokawa, Results Math. **7** (1984), 130–144 ([BS]);
  M. Katsurada, Results Math. **14** (1988), 318–329 ([Ka1]); Th. Stihl,
  *Arithmetische Eigenschaften spezieller Heinescher Reihen*, Math. Ann.
  **268** (1984), 21–41 ([St], the construction P1 imports); M. Katsurada,
  Math. Ann. **284** (1989), 449–460 (Heine-series measures). Archimedean
  quantitative school. Gap: place. All UNVERIFIED-IMPORT at content level.
- W. Zudilin, *An elementary proof of the irrationality of Tschakaloff
  series*, arXiv math/0506086 (J. Math. Sci. 146 (2007)): Archimedean, window
  γ = log|q_2|/log|q_1| < (3−√5)/2; the Collatz pair fails it Archimedean-ly
  (γ = log2/log3 = 0.63093 > 0.38197). Corpus-local TeX; the corpus's 2-adic
  transposition of its algebra is the unfiled mint that P1 now backs with a
  printed p-adic window. (Also: Väänänen–Zudilin, Canad. Math. Bull. 48
  (2005) 147–160, and L. Leinonen, arXiv:1312.3819 — Baker-type q-windows
  Γ(1,1) ≈ 0.0486, far below target; Zudilin arXiv:1601.02688 — integer base
  only.)
- D. Duverney, J. Théor. Nombres Bordeaux **8** (1996), 443–447 ([D1],
  Poincaré-equation irrationality, Archimedean; Numdam-open, not extracted);
  D. Duverney, *Sur les propriétés arithmétiques de la fonction de
  Tschakaloff*, Period. Math. Hungar. (Springer, 10.1023/A:1004509314381);
  M. Amou, M. Katsurada, *Irrationality results for values of generalized
  Tschakaloff series* (J. Number Theory **77** (1999), starting p. 155; SD
  PII S0022314X99923764) and *Irrationality results for values of generalized
  Tschakaloff series II* (J. Number Theory, SD PII S0022314X03001434; volume
  and pages not confirmed this session). Archimedean; UNVERIFIED-IMPORT at
  content level.

---

## 3. Documented absences (the gaps this genre leaves)

**(a) No standalone weaker-than-irrationality print.** No published mechanism
was found whose conclusion is exactly "this p-adic q-series value is not a
(nonnegative) integer" at strength below irrationality. The literature's
minimum grain is 1, f(α) linear independence over Q (= irrationality). The
integer slice exists in print only as the mechanics inside proofs (P8's
Lemma 2.1/2.2 pair is its cleanest printed form). Consequence for pricing:
the μ_Z weakening buys the CONSUMER nothing at the print level — the same
approximant supply is required, the window conditions are unchanged; what it
buys is tolerance of ineffective constants and the dropping of measure
exponents. Nearest print: P8 (criterion form); nearest object-correct print:
P1 (full strength, window satisfied).

**(b) No print serves the door's sub-critical bar off the exact ray.** The
door bar demands unbounded digit support on a stated sub-class meeting the
SUB-critical region (slope 1/4 tower word w*). Every print in family 1 (P1,
P2, P3) evaluates a fixed q-difference solution on its exact q-power ladder.
The task's ray IS exactly the theta ladder — P1 serves it. THEOREM T's tower
word w*'s exponent stream is not (as far as the door's own prose records) an
exact theta ladder in any base 2^a/3^b; for it, family 1 has no print, and
the printed alternatives are: (i) a NON-STATIONARY construction of
Hecke–Mahler shape — exactly the fence's R3 unwall condition, with the S3
Perron stratum warning (Sturmian/Hecke–Mahler is vacuous against H1's bounded
runs) and no located print at a 2-adic place with window above L3;
(ii) the finiteness principles of P10, which are closing steps only.
**Absence, stated exactly: between the exact-ray kill (P1) and the banked
super-critical band (THEOREM R2), the sub-critical non-theta-laddered
sub-class has no printed instrument in this genre.** That is the door's
standing obstruction restated with the literature's boundary drawn through
it.

**(c) Unopened-content debts, named.** D3 (P3, Matala-aho PRSE 132: window
untranscribed); D-VW (P1 primary PDF: manual pull; tuple and point-hypothesis
checks b1/b2, exponent b3); D-A (P4, André Corollaire 4.4.4 case-(ii)
place-count reading); D-B9 (P7, Bézivin 2009 + Väänänen 2013 content);
KSV 2006 (P1 companion). Retired this session: D2 (P2: AMV primary opened,
window sup computed = 1.07252 < L3 — negative coverage, definitively).

---

## 4. Fence-compliance appendix (one line each)

1. **Do-not-weaken / H2:** the P1 route is per-d0 for every d0 ≥ 1 (no
   merely-unbounded quantifier anywhere in this report); P10 closing shapes
   are finitely-many-exceptions shaped; no H2-overlap flag required.
2. **cut_criterion_wall:** no type-(19) one-form is used or proposed; all
   material here is two-form Padé/Siegel or rationality-criterion class;
   ladder-exactness and the +1 site are answered print-by-print (P1: met /
   paid-by-strength; P2: met / paid-by-strength, window fails; P4–P6:
   two-place structure blocks; P10: +1 left to consumer — pre-killed
   standalone, clean as closing step); AMV debt D2 reported and retired,
   D3 reported and left open.
3. **break_ledger_rate:** the injected arithmetic content throughout is the
   product-formula/height budget with 3-power global cofactors (P1, P2, P5,
   P8) — global clearance budgets, never per-hop functionals; no (E, Δlog₂m)
   accounting appears.
4. **tracking_dictionary:** the parametric-Skolem consumption shape is marked
   dead (P10); no finite-state or cheap-local forecast is proposed.
5. **Perron strata:** no Sturmian/Hecke–Mahler lead is proposed (the R3 shape
   is cited only as the fence's own unwall condition, with its S3 warning);
   AMV's Mahler-function remark is noted and not consumed (P2).
6. **Automatic slice:** untouched.
7. **Fenced rows (L305/L521/L381/L379), znumber:** untouched.
8. **Tier honesty:** all statements above are transcriptions or audits of
   transcriptions; UNVERIFIED-IMPORT marks every reference not opened; no
   tier is asserted; nothing is promoted.
9. **Corrected tail law:** not touched (no designed-chain/no-hijack content
   in this report).
10. **Forced-tail witness:** not touched.

## 5. Source access table

| Print | Access this session | Status |
|---|---|---|
| VW2 1991 (P1) | zbMATH Open API review (fetched); SD/core 403 | statement via review; primary owed |
| AMV 2007 (P2) | impan CC-BY PDF (fetched, extracted) | primary opened, transcribed |
| Matala-aho 2002 (P3) | zbMATH Open API review (fetched) | partial; window owed |
| André 2000 II (P4) | arXiv math/0003239 PDF (fetched, extracted) | primary opened, transcribed |
| Bézivin 1988 (P5) | survey transcription (corpus-local) | statement via survey |
| Rochev (P5) | arXiv 1102.2014 PDF (fetched, extracted) | primary opened, transcribed |
| Amou–Väänänen 2005 (P6) | zbMATH Open API review (fetched) | statement via review |
| Bézivin 2009 / Väänänen 2013 (P7) | metadata only (EuDML/Crossref); PDFs gated | owed |
| Calegari 2005 (P8) | arXiv math/0408214 PDF (fetched, extracted) | primary opened, transcribed |
| Sprang 2020 / LLS 2025 / Bel 2010 (P9) | arXiv/Numdam abstracts (fetched) | abstract-level |
| Strassmann 1928 / Lech 1953 (P10) | GDZ scan located; zbMATH review (fetched) | statement via named secondaries |
| Archimedean school (P11) | survey + search metadata | located; content unopened |

**Headline for the caller.** The cheapest printed route to ν ∉ Z_{≥0} on the
exact ray is Väänänen–Wallisser 1991 (single-value p-adic Tschakaloff
irrationality measure): its window 1 + log|q|_p/log H(q) < (3−√5)/2 is
satisfied at (q, p, D) = (2/3, 2, 1) with margin 0.0129 (equivalently
ω_2 = log₂3 < φ, the golden window at the 2-adic place), it demands nothing
of the approximant supply beyond Stihl's construction already inside the
print, and it beats the 0.63093 naive boundary at the golden margin. Its
primary PDF is the one document the door crew must pull by hand. The AMV 2007
window is proven here to top out at 1.07252 < log₂3 (debt D2 retired,
coverage negative); the Borel–Dwork family (Bézivin/André/Amou–Väänänen)
is structurally two-place at our pair and provably cannot fire on the target
as printed; the finiteness principles (Strassmann/SML) are closing steps
only; and the sub-critical, non-theta-laddered door bar has no printed
instrument — a documented absence marking exactly where new mathematics is
required.

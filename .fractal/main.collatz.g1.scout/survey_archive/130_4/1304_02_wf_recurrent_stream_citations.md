# 130.4 survey — angle 2: `wf_recurrent_stream_citations`

**Charge.** Queue row 7: locate published treatments of uniformly recurrent
(= minimal-subshift) infinite words with factor complexity `2^{Θ(√m)}` — the
W_F stream object named as a standing obligation on
`math/spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/_index.md`
("The address is enemy-controlled" paragraph: *"bits from a uniformly recurrent
stream of factor complexity 2^{Θ(√m)}"*; standing obligations: *"the
recurrent-stream citation or construction, the two-sided in-gap factor supply,
the infinite DIV\* financing floor"*). Folded: the two cheapest R1-closure
pulls — SV 2007 (M = 2 test) and BV IJNT 2011 (dimension ≥ 2 test).

**Fence compliance, stated up front.** Everything below is FACTS and
graded-lead input, never a claim of record; no tier is asserted for anything
here (tiers cited are read live from `math/lemmas.md` rows). The W_F class
lives on a route that consumes L601 (`math/lemmas.md` row L601: status
proved, tier 0, `Collatz.L601.claim`; per the 130.4 plan the TIF-lane rows
carry a pending reach-package refutation SHADOW — cite-only, zero new
consumption). Accordingly this report poses NO new lead consuming L600–L603;
the one would-be consumption implied by Part A (feeding the citation into the
strip route's W_F paragraph) is marked **CONDITIONAL-PENDING-RULING** — the
filing decision belongs to the reviewer. TENDING flag: nothing in this report
quantifies against merely-unbounded depths; the W_F H1 obligations stay in
L577(E)'s eventually-always TENDING form exactly as the route page records
them; the stream citation itself is depth-quantifier-free combinatorics.

Fetched-primary provenance (all in session scratch, sha256):
`interm.pdf` (Cassaigne DLT 2002, via Wayback capture 20220903181006 of
`iml.univ-mrs.fr/~cassaign/publis/interm.pdf`)
`925f25a7f4cfe91393641976d058d193712ae84cb869126624cb6429c5accb61`;
`cant-chapter4.pdf` (Cassaigne–Nicolas CANT ch. 4, Wayback capture of the same
author directory) `07d69402507957823e3c942b77c3ff4acdbb3d1bd669b523b2ae280bfa2ba14a`;
`gmz.pdf` (arXiv:2408.03403v2) `89e10b88abf70e4f3211ba66d19a881bbc13ed312cf0dc844e2dfbf3104ee8f5`;
`bv3.pdf` (Moscow J. Comb. Number Theory 1:2 (2011), full open issue)
`f5cad3ca0ac168d18ca535dd7aab97181f407e8c53f83813d6faef2086a465be`;
`pmd.pdf` (Publ. Math. Debrecen 79 (2011) 367–378, bronze OA at the
publisher's DOI) `3659e87d4fc79b6dc0e22037b13abe7386ed86f760aa095d9c6559334eeb5ecb`.

---

## 1. Findings

### Part A — the recurrent-stream citation

#### A.1 The exact print (PRIMARY, read whole): Cassaigne, DLT 2002

**Julien Cassaigne, "Constructing infinite words of intermediate complexity",
in: M. Ito, M. Toyama (eds.), Developments in Language Theory (DLT 2002,
Kyoto), Lecture Notes in Computer Science 2450, Springer (2003), 173–184.**
Author-page PDF (13 pp.) read in full. Notation fixed by the paper: `log` =
base-2 logarithm; `A₂ = {0,1}`; `f ≪ g` means `f(t)/g(t) → 0`.

The paper's own framing (Introduction, verbatim): *"not many examples are
known which have intermediate complexity, i.e., for which h_top(u) = 0 but
ln p_u(n)/ln n is unbounded. Our purpose is to construct such examples. A
typical intermediate complexity function would for instance grow as 2^√n. We
were not able to achieve p_u(n) ∼ 2^√n, so instead we will take a weaker
notion of growth rate and require only that log p_u(n) ∼ √n."*

> **Theorem 1 (not uniformly recurrent).** The word `u = q₁q₂q₃⋯` with
> `q_k = c_{k−1}c_{k−2}00c_{k−3}0000…c₀0^{2k−2}` (`|q_k| = k²`, `c` the binary
> Champernowne word) satisfies `2^{⌈√n⌉} ≤ p_u(n) ≤ n²·2^{⌈√n⌉}` for all
> `n ≥ 1`, hence `log p_u(n) ∼ √n`. (Proposition 1: this `u` is not even
> recurrent — the factors `10^h 11` occur once each.)

> **Theorem 2 (recurrent, not uniformly recurrent).** The image
> `u′ = ψ(v)` of the dyadic-valuation word `v` under `j ↦ q_{j+1}` is
> recurrent with the same two-sided bounds
> `2^{⌈√n⌉} ≤ p_{u′}(n) ≤ n²·2^{⌈√n⌉}`.

> **THEOREM 3 (the target statement; uniformly recurrent, binary).** Let
> `ϕ : R⁺ → R⁺` be a function such that
> (i) `ϕ(t) ≫ log t` (i.e. `log t/ϕ(t) → 0`);
> (ii) `ϕ` is differentiable, except possibly at 0;
> (iii) `ϕ′(t) ≪ t^{−β}` for some positive constant `β`;
> (iv) `ϕ′` is decreasing.
> **Then there exists a uniformly recurrent infinite word `u ∈ A₂^N` such
> that `log p_u(n) ∼ ϕ(n)`.**
> Paper's own instantiation sentence, verbatim: *"In particular, ϕ(n) can be
> taken equal to n^α for any α with 0 < α < 1, which includes the case
> ϕ(n) = √n."* (Also printed: slower growths like `(log(n+3))²`, and
> oscillating exponents `n^{1/2+cos(ln ln(n+10))/4}`.)

Hypothesis check at `ϕ(t) = √t`, explicit: (i) `log t/√t → 0` ✓;
(ii) ✓; (iii) `ϕ′(t) = t^{−1/2}/2 ≪ t^{−β}` for any `β < 1/2`, e.g.
`β = 1/3` ✓; (iv) `ϕ′` decreasing ✓. Conclusion delivered:
**a uniformly recurrent binary word with `log₂ p_u(n)/√n → 1`, i.e.
`p_u(n) = 2^{√n(1+o(1))} ⊂ 2^{Θ(√n)}`** — with Θ-in-the-exponent constants
both 1 (sharper than the corpus display demands).

Construction (transcribed, for the specialization audit): `ψ(0) = 0,
ψ(1) = 1`; `x_k` = the longest prefix of the dyadic-valuation (Zimin/
"Infinibonacci") word `v` with `|ψ(x_k)| ≤ max(ϕ^{−1}(k+1) − ϕ^{−1}(k) − 1, 0)`;
`ψ(2j) = ψ(x_{⌊log j⌋})·0·ψ(j)`, `ψ(2j+1) = ψ(x_{⌊log j⌋})·1·ψ(j)`;
`u = ψ(v)`. Proof structure: Lemma 1 well-definedness; Lemma 2 `|x_k| ↑ ∞`;
Lemma 3 `1 + ϕ^{−1}(⌊log j⌋) − ⌊log j⌋(1+ϕ^{−1}(⌊log⌊log j⌋⌋)) ≤ |ψ(j)| ≤
1 + ϕ^{−1}(⌊log j⌋)`; **Lemma 4 uniform recurrence** (every factor of length
`L = |ψ(j₀ z_{j₀} j₀)|` contains `w`, where `ψ(x_{k₀})` contains the first
occurrence of `w` and `j₀ = 2^{k₀+1}` — a per-factor bound, no printed rate);
Lemma 5 `k(n) ∼ ϕ(n)`, `m(n) ≪ n^{1/β}`; Lemma 6 suffix count
`σ(n) = 2^{k(n)}` exactly, prefix count `π(n) ≤ 1 + m(n)2^{k(n+2)}`; Lemma 7
`p_u(n) ≤ 12n²m(n)²·2^{k(n+2)}` and `p_u(n) ≥ σ(n) = 2^{k(n)}`, giving
`log p_u(n) ∼ ϕ(n)`. The paper closes with a fully worked **Example for
`ϕ(n) = √n`** (`x_k` = longest prefix with `|ψ(x_k)| ≤ 2k`; explicit `ψ(j)`
values; the word `u = 0.1.0.01.0.1.0.11.0.1.0.01…`).

Venue status: refereed proceedings volume (LNCS 2450, 2003, pp. 173–184;
Springer DOI 10.1007/3-540-45005-X_15 — landing page checked, chapter
paywalled; the author-page PDF above is the accessible primary and carries the
full proofs). No journal successor located; the paper is the standard
reference for this statement (cited as [6] by A.2 below with the quote
"challenging and probably very difficult" for the general realization
problem).

#### A.2 The modern journal-grade second print (PRIMARY, read whole): Greenfeld–Moreira–Zelmanov

**B. Greenfeld, C. G. Moreira, E. Zelmanov, "On the complexity of subshifts
and infinite words", arXiv:2408.03403v2 (23 Sep 2025), 26 pp.** (Search-level
SECONDARY note: reported accepted at J. Eur. Math. Soc.; the PDF itself
carries a referee acknowledgment but no journal imprint.) Definitions fixed by
the paper: for non-decreasing `f, g: N → N`, `f ⪯ g` iff `f(n) ≤ Cg(Dn)` for
some constants `C, D > 0`; `f ∼ g` iff both.

> **Theorem 1.1.** Let `f : N → N` be non-decreasing, `f(n) ≥ n+1`, and
> `f(2n) ≤ f(n)²` for every `n`. Then there exists an infinite word `w` with
> `f ∼ p_w`; moreover `w` can be taken **recurrent**.

> **Proposition 1.2 (the minimal-subshift realization).** Let `f : N → N` be
> non-decreasing, unbounded, submultiplicative (`f(m+n) ≤ f(m)f(n)`). Then
> there exists a **minimal subshift** `X` such that
> `f(n) ⪯ p_X(n) ⪯ n·f(n)`.

Paper's own bridge sentence (Introduction, verbatim): *"Every infinite word in
any minimal subshift … is uniformly recurrent"* — and all words of a minimal
subshift share one language, so `p_w = p_X` for any `w ∈ X`: Proposition 1.2
yields a **uniformly recurrent word** with the stated complexity sandwich.

Proof content transcribed (Section 5): alphabet `X` of size `b := f(1)`;
Smoktunowicz–Bartholdi block system `W(1) = X`, `C(2^n) ⊆ W(2^n) ⊆ X^{2^n}`,
`W(2^{n+1}) = W(2^n)C(2^n)`, `|C(2^n)| = c_{2^n}` chosen by the dyadic rule
(14) so that (Lemma 5.3) `f(2^{n+1}) ≤ b c₁c₂c₄⋯c_{2^n} ≤ 4f(2^{n+1})`;
minimality engineered by a 'virtual memory' queue `U(2^n)` and a sparse index
sequence `µ_m` (Lemma 5.1, condition (13)) forcing every `u ∈ ∪W(2^i)` to
prefix all words of some `C(2^{µ_m})`; the printed final bounds are
`p_X(2^n) ≤ 2(2^n+1)·4f(2^{n+1})` and `p_X(2^n) ≥ |W(2^n)| ≥ f(2^n)`,
interpolated to `f ⪯ p_X ⪯ nf` (their Lemma 2.2). Uniform recurrence is
explicit in the minimality proof: every factor of length `2^{µ_m+2}` contains
the prescribed `u`.

Instantiation at `f(n) = ⌈2^{√n}⌉`: non-decreasing ✓; unbounded ✓;
submultiplicative — for reals `a, b ≥ 1`, `⌈ab⌉ ≤ ⌈a⌉⌈b⌉` and
`√(m+n) ≤ √m + √n`, so `f(m+n) ≤ f(m)f(n)` ✓ (machine-checked exhaustively
for `m, n < 200`, zero violations); **`b = f(1) = 2` — the construction's
alphabet is binary at this `f`**. Delivered: a minimal (uniformly recurrent)
binary subshift with `f(2^n) ≤ p_X(2^n) ≤ 8(2^n+1)f(2^{n+1})` — i.e.
`√K ≤ log₂ p_X(K) ≤ √2·√K·(1+o(1))` at dyadic `K`, and `2^{Θ(√K)}` at all
`K` after the printed `⪯`-interpolation. Weaker constants than A.1
(Θ-band `[1, √2]` in the exponent vs. A.1's `→ 1`), but a second, independent,
modern print of the existence statement, with the realization problem solved
wholesale (`f ∼ p` for recurrent; `f ⪯ p ⪯ nf` for minimal).

#### A.3 The entropy-scale classical print (PRIMARY at survey level): Grillenberger, via the CANT chapter

**J. Cassaigne, F. Nicolas, "Factor complexity", Chapter 4 of V. Berthé,
M. Rigo (eds.), Combinatorics, Automata and Number Theory, Encyclopedia
Math. Appl. 135, Cambridge Univ. Press (2010), 163–247** (author-page PDF, 85
pp., read at the relevant sections):

> **Theorem 4.4.4 (Grillenberger 1972).** Let `A` be an alphabet with `d ≥ 2`
> letters. For any `h ∈ [0, log d)`, there exists a uniformly recurrent
> infinite word in `A^N` with topological entropy `h`.

with the chapter's proof: `D₀ = A`, `u_k` = lex concatenation of `D_k`,
`D_{k+1} = u_k D_k^{q_k}`, `n_{k+1} = (r_k + q_k)n_k`, `r_{k+1} = r_k^{q_k}`;
the words are Toeplitz (Jacobs–Keane 1969), hence uniformly recurrent; the
complexity sandwich `r_k ≤ p(n_k) ≤ n_k r_k`; entropy
`h′ = (log d)·Π q_k/(q_k + r_k)`, tuned to `h` by the printed inductive
choice of `q_k`. Also carried: *"it is not possible to extend the theorem to
h = log d"* for uniformly recurrent words (Corollary 4.4.2 forces every
finite word to occur). Original: **C. Grillenberger, "Constructions of
strictly ergodic systems. I. Given entropy", Z. Wahrscheinlichkeitstheorie
verw. Gebiete 25 (1973), 323–334** (stronger — strictly ergodic; Springer,
not fetched; the CANT restatement above is the accessible print). Scale
note: this line prescribes the ENTROPY (the `n`-linear scale of `log p`)
only; the sandwich's checkpoints `n_k` are too sparse
(`n_{k+1}/n_k = r_k + q_k → ∞`) to pin `log p(n) ≍ √n` at all `n` without
new work — it does NOT by itself discharge the W_F obligation (this is
exactly the gap A.1/A.2 close).

#### A.4 Constraint prints (the obstruction side of the charge)

Everything known that constrains complexity functions, from the fetched
primaries: (1) **Morse–Hedlund**: `p(n) ≤ n` for some `n` forces eventual
periodicity; aperiodic floor `p(n) ≥ n+1` (CANT §4.3; GMZ Prop 2.1(iii)).
(2) **Submultiplicativity** `p(m+n) ≤ p(m)p(n)` and monotonicity (CANT
Prop 4.4.1, GMZ Prop 2.1(i)-(ii)); `2^{Θ(√n)}` satisfies both
(`√(m+n) ≤ √m+√n`). (3) **Exact-realizability failures exist at the linear
scale**: the three conditions are *"not sufficient for a function to be
realizable as the complexity function of an infinite word"* (GMZ intro,
citing Cassaigne, DLT'95, "Special factors of sequences with linear subword
complexity", pp. 25–34 — first-difference `s(n)` constraints); this is why
GMZ's characterization is up to `∼`/`⪯` only. (4) **Uniform recurrence caps
entropy strictly below `log d`** (A.3). (5) **No gap theorem at the
superpolynomial scale exists**: A.1 Theorem 3 and A.2 Proposition 1.2 are
positive realizations sweeping through `2^{Θ(√n)}`; a fortiori no print
forcing minimal-word complexity into gaps between polynomial and exponential
can exist. Documented absence of obstruction, witnessed by realization
prints — the strongest possible form.

Shelf census (negative sightings, for completeness): Cassaigne–Karhumäki
Toeplitz-word complexity prints and Cassaigne–Frid–Petrov "On possible growth
of Toeplitz languages" (arXiv:1003.1489) are polynomial-scale
(`Θ(n^α)`, arithmetical complexity) — not the target class; Mauduit–Moreira
(Acta Arith. 142 (2010)) bounds SETS of words of complexity below a given
function (dimension theory), not single uniformly recurrent realizations;
Ferenczi, "Complexity of sequences and dynamical systems", Discrete Math. 206
(1999) 145–154 is the survey both A.1 and A.2 cite for the problem statement
— full text NOT retrieved (ScienceDirect robot-blocked, 403, URL
`sciencedirect.com/science/article/pii/S0012365X98004002` checked; title,
venue, pages confirmed); nothing in the fetched primaries attributes to it a
statement stronger than A.3's for the uniformly recurrent intermediate class.

#### Part A verdict

**(v1) — the W_F stream obligation is dischargeable by citation as printed.**
Primary citation: **Cassaigne DLT 2002, Theorem 3 + the worked `ϕ(n) = √n`
example** — uniformly recurrent, binary, `log₂ p(n) ∼ √n`, hypotheses (i)–(iv)
checked at `ϕ = √n` above. Second print (independent method, minimal-subshift
form, modern venue): **GMZ arXiv:2408.03403 Proposition 1.2** at
`f = ⌈2^{√n}⌉` (binary since `b = f(1) = 2`). The corpus display
"uniformly recurrent stream of factor complexity `2^{Θ(√m)}`" is covered with
room by either print (A.1 gives exponent-constants → 1; A.2 gives Θ-band
`[1, √2]`). Caveat carried loudly: if `2^{Θ(√m)}` were ever read as
`p(m) ≍ 2^{√m}` with multiplicative constants OUTSIDE the exponent, no print
delivers that — A.1's introduction states the sharp form `p ∼ 2^{√n}` was not
achieved; the corpus's consumption (the fence's `log₂`-scale collision
arithmetic) needs only the exponent form.

### Part B — the two R1-closure pulls

#### B.1 SV 2007 — pinned, review-level DECIDED

**Identification (now exact).** O. Sankilampi, K. Väänänen, **"On the values
of Heine series at algebraic points"**, Results in Mathematics (Result.
Math.) **50** (2007), No. 1–2, 141–153. DOI `10.1007/s00025-006-0240-2`.
Zbl 1206.11089.

**Wall status.** Springer full text PAYWALLED (URL
`link.springer.com/article/10.1007/s00025-006-0240-2` checked: abstract
visible, "Access this article"/buy-marker present; Unpaywall: `is_oa: false`,
no OA location anywhere). Publisher abstract (PRIMARY, transcribed whole):
*"The paper considers linear independence measures of the values of certain
q-hypergeometric series and their derivatives at algebraic points. The
results are given both in the archimedean and p-adic case."*

**The zbMATH review (SECONDARY transcription, reviewer Rolf Wallisser,
retrieved via the zbMATH Open API; qualitative statement transcribed in
full).** The paper concerns
`f(z) := Σ_{k≥0} [Π_{j=0}^{k−1} P(q^j) / Π_{j=0}^{k−1} Q(q^j)] z^k` with
`P(x) = x^d`, `Q(x) = (1−q^{β₁}x)⋯(1−q^{β_N}x)(1−b_{N+1}x)⋯(1−b_n x)`;
`q, b_j ∈ K` (number field), `b_j ≠ q^k` for `k = 0, −1, −2, …`;
`0 ≤ N ≤ n < d`; `β_i` nonzero naturals; empty products = 1. Let `v` be a
fixed place of `K` with `|q|_v < 1`, `s = [K:Q]`, `s_v = [K_v:Q_v]`,
`h(α) = max{1, |α|_v^{s_v/s}}`, and
`γ = s·log h(1/q) / (s_v·log h|1/q|_v)` [reviewer's notation; at `K = Q`,
`v = 2`, `q = 2^{c+h}/3^c` this is `γ_SV = log H(1/q)/log|1/q|₂ =
c·log 3/((c+h)·log 2)` — exactly the corpus dictionary's `ω`; at the
constant-gap ray `ω₂ = log₂3 = L3`]. Let `α₁, …, α_D ∈ K^×` with
`α_i/α_j ∉ q^Z`, and `U ∈ N∖{0}`. **Suppose `γ < M/(M−1)`**, where

    M := d/(2(d−n)²) · { (1+2DU)(d−n) + n²DU − N + √M̃ },
    M̃ := (n + n²DU − N − d)² + 4(d−n)(1+dDU)(n²DU − N) + 4d²D²U²(d−n)².

Then `1, f^{(u)}(α_t q^p)` (`p = 0..d−1`, `t = 1..D`, `u = 0..U−1`), all in
`K_v`, are linearly independent over `K`. *"A good measure for the linear
independence is given also."* Method: Maier–Stihl–Katsurada Padé
approximation (Stihl, Math. Ann. 268 (1984); Katsurada, Math. Ann. 284
(1989)).

**The M = 2 test, decided (review-level).** The Tschakaloff instance is the
family member `d = 1, n = N = 0` (then `Π_j P(q^j) = q^{k(k−1)/2}`, i.e.
`f = T_{1/q}` at theta-modulus `1/q`, `|1/q|_v > 1` — the corpus's
two-place-big modulus, with `q_SV = 2^{c+h}/3^c` at the (3,2) rays). Exact
evaluations of the printed formula:

| case `(d,n,N,D,U)` | `M̃` | `M` | window `M/(M−1)` | covers `ω₂ = L3 = 1.58496…`? |
|---|---|---|---|---|
| minimal `(1,0,0,1,1)` | 5 | `(3+√5)/2 = φ² = 2.618033989` | `φ = 1.618033989` | **YES** (`3^89 < 2^144` and `199² < 5·89²` give `L3 < 144/89 < φ`) |
| two points `(1,0,0,2,1)` | **17** | `(5+√17)/2 = 4.561552813` | `(√17+1)/4 = 1.280776406` | NO (`2^64 < 3^41 ⟹ L3 > 64/41`, and `(4·64/41 − 1)² = 27.499 > 17 ⟹ (√17+1)/4 < L3`) |
| one point + derivative `(1,0,0,1,2)` | 17 | same | same | NO |
| `d = 2` ladder `(2,0,0,1,1)` | 68 | `(3+√17)/2 = 3.561552813` | `1.390388203` | NO |
| `n = N = 1` `(2,1,1,1,1)` | 17 | `3+√17 = 7.123105626` | `1.163315817` | NO |

- **`M = 2` is not attained anywhere in the family**: at `n = 0` the formula
  reduces to `M = (1/2){(1+2DU) + √(1+4d²D²U²)}`, minimized at
  `d = D = U = 1` with floor `M = φ² = 2.618…` — so the recorded test
  literal ("covers iff M = 2") is superseded by the pinned formula: coverage
  requires `M < L3/(L3−1) = 1 + κ = 2.7095112…`, and `φ² = 2.6180… < 2.7095`
  **passes** — the minimal case covers, with `M ≠ 2`.
- Coverage at the (3,2) pair is EXACTLY the single-value, no-derivative,
  `d = 1` Tschakaloff case — the golden window `ω < φ` a third time
  (after Tschakaloff–Bundschuh/Zudilin lineage and VW 1989/1991); every
  enlargement (`D ≥ 2`, `U ≥ 2`, `d ≥ 2`, or `n ≥ 1`) drops the window below
  `L3`. **The corpus's recorded strip rows are confirmed in exact agreement**:
  `M̃ = 17` and `M/(M−1) = (√17+1)/4 = 1.2807764064… ∈
  (1.280776250, 1.280776500)` — the strip infimum row on
  `cyclotomic_hankel_2adic_window` and the ramp lead's three-print-wall
  paragraph stand as written.
- **Lane-identity confirmation.** The review's `M` is exactly the corpus's
  `M = 1/Γ(D,0)`: `1/φ² = (3−√5)/2 = Γ(1,0)` and `2/(5+√17) = (5−√17)/4 =
  Γ(2,0)` — both matching the ramp lead's printed thresholds; and
  `θ = (M−1)/(1−Mγ)` at `M = (5+√17)/2` reproduces the corpus's certified
  enclosures to the digit: corridor flagship `(c,h) = (2,1)`:
  `θ = 4.714314571 ∈ (4.7143, 4.7144)` ✓; constant-gap `l = 1`:
  `θ = 47.92534582 ∈ (47.9253, 47.9254)` ✓. The
  VW-1989-Satz/Rochev/SV-2007 triangulation on `vw_measure_dividend` is now
  anchored to an actual review transcription instead of recall.

**Upgrade-condition status for `vw_measure_dividend`** ("the SV 2007 fetch"):
**PARTIALLY MET — review-level.** Confirmed: general `K`, general place,
D-point + derivatives, the window in the exact `M`-formula, measure EXISTS
("a good measure … is given also"; publisher abstract confirms archimedean
AND p-adic cases). NOT confirmed (behind the Springer wall): the printed
measure EXPONENT — hence the surcharge bit (`δ(v) = 1`, `μ = 1 + θ` vs
`μ = θ`) stays on the corpus's own derivation-audit YES with no page-image
confirmation. One interlibrary scan of Result. Math. 50, 141–153 remains the
confirmation target.

#### B.2 BV IJNT 2011 — located exactly; the deciding bound stays WALLED

**Identification (now exact).** P. Bundschuh, K. Väänänen, **"An application
of Nesterenko's dimension estimate to p-adic q-series"**, Int. J. Number
Theory **7** (2011), No. 2, 431–447. DOI `10.1142/S1793042111004071`.
Zbl 1242.11048.

**Publisher abstract (PRIMARY, transcribed whole, retrieved via the colab.ws
mirror of the WorldScientific metadata):** *"Very recently, Nesterenko proved
a p-adic analogue of his famous dimension estimate from 1985. The main aim of
our present paper is to use this criterion to obtain lower bounds for the
dimension of ℚ-vector spaces spanned by the values at certain rational points
of p-adic solutions of a class of linear q-difference equations. For the
application of Nesterenko's new estimate, we first need a p-adic analogue of
Töpfer's results on entire solutions of such functional equations, and
secondly, very precise evaluations of certain p-adic Schnirelman integrals."*

**The zbMATH review (SECONDARY transcription, reviewer Michel Waldschmidt,
in full):** *"Let p be a prime number and let q = u/v be rational integers
with v > 0, gcd(u,v) = 1 and `|q|_p > 1`. Let m be a positive integer and
R₀, R₁ two polynomials in Q[z]. Denote by ℓ the degree of R₀. Let f be an
entire transcendental p-adic function satisfying
`f(q^m z) = R₀(z)f(z) + R₁(z)`. Assume f(0) = 1 if R₁(0) = 0 and
R₀(0) ∈ q^{−N} otherwise. Let α ∈ Q^× satisfy R₀(αq^{−k}) ≠ 0 for all
k ≥ m. Assume m ≥ ℓ. The main result of the paper under review is a lower
bound for the dimension of the Q-vector space spanned by the m+1 numbers 1
and f(αq^{−μ}) with μ = 0, 1, …, m−1. This is a p-adic analog of a result by
the same authors ["Arithmetical results on certain q-series. II", Int. J.
Number Theory 5, No. 7, 1231–1245 (2009; Zbl 1290.11107)]. The proof involves
p-adic considerations, including a p-adic criterion for linear independence
due to [Yu. V. Nesterenko, On a criterion of linear independence of p-adic
numbers, Manuscr. Math. (to appear), doi: 10.1007/s00229-011-0521-2]."*

Setting notes for the corpus: `q = u/v` RATIONAL with `|q|_p > 1` admits the
two-place-big Collatz moduli verbatim (`q = 3^c/2^{c+h}`, `p = 2`,
`|q|₂ = 2^{c+h} > 1`); the Tschakaloff merge law `T(qz) = 1 + qz·T(z)` is the
instance `m = 1`, `ℓ = 1`, `R₁ = 1`, so the theorem's `m+1 = 2` numbers are
`{1, T(α)}` and "dimension ≥ 2" ⟺ irrationality at the 2-adic place.

**The dimension ≥ 2 test: UNDECIDED — wall documented.** Neither the review
nor the abstract prints the bound. Every open route to the bound formula was
checked and failed: WorldScientific DOI page and `toc/ijnt/07/02` — HTTP 403
robot-block (both WebFetch and browser-UA curl); Unpaywall — `is_oa: false`,
closed, no OA location; Semantic Scholar — abstract elided by publisher,
`openAccessPdf` empty; scholar.archive.org — JS shell only; OUCI aggregator —
403; ResearchGate — record only ("Request PDF"); Bundschuh's Köln page — 404;
the citing Dauguet thesis (HAL tel-01084492, a plausible restatement site) —
Anubis anti-bot 403 on all mirrors (`theses.hal.science`,
`tel.archives-ouvertes.fr`, `hal.science`); Nesterenko's criterion paper
(Manuscripta Math., DOI `10.1007/s00229-011-0521-2`) — Unpaywall closed.

**Nearest open prints, transcribed exactly (the archimedean siblings, both
fetched whole).** (a) P. Bundschuh, K. Väänänen, "Arithmetical results on
certain q-series, III", Moscow J. Comb. Number Theory 1 (2011), No. 2, 83–106
(open at `mjcnt.phystech.edu`, full issue PDF in hand):

> **Theorem 1 (archimedean).** `q ∈ K` (`K = Q` or imaginary quadratic) with
> `|q| > 1`, `q = u/v`, `u, v ∈ O_K∖{0}`, `η := log|v|/log|u|`; `f` an entire
> transcendental solution of `f(q^m z) = R₀(z)f(z) + R₁(z)`,
> `deg R₀ =: ℓ ∈ N`, `f(0) = 1` if `R₁(0) = 0`, `R₀(0) = q^t, t ∈ N` if
> `R₁(0) ≠ 0`; `α ∈ K^×` with `R₀(αq^j) ≠ 0` for all `j ≥ m`. Then
> `dim_K (K + Σ_{σ<k} Σ_{μ<m} K f^{(σ)}(αq^μ)) ≥ (1−η)·C(k, ℓ, m)`, where
> `C(1,1,1) := 7/4` and, for `(k,ℓ,m) ≠ (1,1,1)`,
> `C(k,ℓ,m) := [km((km+1)² − kℓm) + √∆] / (2kℓm(km + 2 + 6π^{−2}(k−1)m))`
> with `∆ := k²m²((km+1)² − kℓm)² + 4kℓm(km+1)²(km + 2 + 6π^{−2}(k−1)m)`.
> Also printed: `C(k,ℓ,m) > km/(ℓ(1+6π^{−2}(1−1/k))) − 1` (Remark 4);
> homogeneous variant (Theorem 2) with
> `C̃(k,ℓ,m) = [k²m − kℓ + √((k²m−kℓ)² + 4kℓ(k+6π^{−2}(k−1)))] /
> (2ℓ(k+6π^{−2}(k−1)))`; `C̃(2,1,1) = 1.339…` recovers Borwein's `L_q`
> irrationality at integer `q` (Remark 8).

(b) The PMD survey (P. Bundschuh, K. Väänänen, "q-series: dimension
estimates, linear independence", Publ. Math. Debrecen 79 (2011), 367–378,
bronze OA, in hand) restates (a)'s Theorem 1 verbatim (with `αq^{−μ}`
normalization) and cites the p-adic paper only as *"a p-adic analogue of [9]
is established in [10]"* — no p-adic statement.

**Archimedean instantiation at the (3,2) pair (decided, from the open
print).** At `q = 3/2`: `η = log2/log3 = 0.6309…`, `1−η = 0.36907…`;
`(1−η)·C(1,1,m) ≥ 2` first at `m = 6` (`C(1,1,6) = 5.5586`, product
`2.0515`); at `m ≤ 5` the bound is < 2 (Tschakaloff single-value `m = 1`:
`0.649` — vacuous). So the Nesterenko-dimension route needs SIX consecutive
q-power points at this pair archimedean-side before it certifies "some value
irrational" — far weaker per-point than the Stihl-Padé window line; and the
archimedean place is the wrong place for ν-consumption anyway (the corpus
seed lives in Z₂). Expectation for the walled p-adic bound, labeled as
INFERENCE from the corpus's own recorded mechanism law (the γ → 1−γ mirror on
`vw_measure_dividend`, machine-checked there on the 1006.5413 M-window, the
VW Γ(ℓ,0) lane identity, and the KRVZ ledger): the p-adic prefactor at
two-place-big rational `q` should mirror to a positive value on the DIV\*
rays, making `dim ≥ 2` available at moderate `m` 2-adically — CONSISTENT with
Rochev 2011 Thm 1.1's known coverage of the corridor — but the print's own
floor stays unread; this inference decides nothing.

**R1 consequence (both pulls together).** The q-lane fence's R1 letter ("a
p-adic window covering `ω₂ = L3`") gains nothing new from either print:
SV 2007's only covering case at (3,2) is the one-value golden window already
triple-held; BV IJNT 2011's per-point strength is sub-window-grade
archimedean-side and unread p-adically (where Rochev 2011 Thm 1.1 is already
the located, stronger print). The fence's recorded posture — force entirely
off-ray, R3 the only instrument-making event — is unmoved.

---

## 2. Applicability audit against the exact target

**Part A target restated** (from the strip route's W_F paragraph): a
uniformly recurrent stream `u` of factor complexity `2^{Θ(√m)}` whose bits
fill the density-1/3 spacered cell corridors (`{100, 010}` cells, `00`
spacers) in the greedy strip word's gaps, pumping `p_w(K)` to `2^{Θ(√K)}`
while leaving margin/height/DIV\*/H1 pointwise unchanged.

- **Statement fit.** Cassaigne Thm 3 delivers exactly the demanded object,
  binary, with `log₂ p_u(m)/√m → 1`; GMZ Prop 1.2 delivers it with Θ-band
  `[1, √2]`. The corpus's `2^{Θ(√m)}` (Θ inside the exponent) is covered by
  both; the route's own gap-corridor bookkeeping (its skeleton geometry
  `g_j ∼ (j−4)/β` is confirmed by `evidence/wf_skeleton_probe.py`, read) is
  what converts stream complexity into `p_{W_F}(K)` bounds, and that
  conversion consumes only: (upper) `p_u(m) ≤ 2^{C√m}`, (lower)
  `p_u(m) ≥ 2^{c√m}` together with the in-gap supply below.
- **Uniform recurrence is exactly the right property for the standing
  "two-sided in-gap factor supply" obligation.** The stream is fed
  sequentially into corridor chunks of size `g_j → ∞` (route geometry). For
  any fixed `m`, uniform recurrence gives a finite `R(m)` with every
  length-`m` factor of `u` occurring in every window of length `R(m) + m`;
  once `g_j ≥ R(m) + m` (all large `j`), EVERY length-`m` stream factor
  occurs inside single corridors, each reading off as a distinct
  `W_F`-window of length `3m + O(1)` at cell-aligned starts. Hence
  `p_{W_F}(3m + O(1)) ≥ p_u(m)` for every `m` — the lower half of the pump —
  with NO rate demanded of `R(m)`: for the `2^{Θ(√K)}` conclusion each `m`
  needs only "eventually supplied", which is qualitative uniform recurrence.
  The citation therefore discharges the recurrent-stream obligation AND
  supplies the property the in-gap obligation consumes; what remains of the
  in-gap obligation is route-side alignment bookkeeping (below), not
  literature.
- **What the prints do NOT give**: any bound on the recurrence function
  `R(m)`. Cassaigne's Lemma 4 yields an extractable but crude bound (first
  occurrence inside `ψ(x_{k₀})`, window `L = |ψ(j₀ z_{j₀} j₀)|`,
  `j₀ = 2^{k₀+1}` — doubly-exponential-in-`poly(m)` worst case); GMZ's
  minimality gives `N_u = 2^{µ_m + 2}`-scale windows with `µ_m` only
  constrained by Lemma 5.1's inequality (13) — again no stated rate. If a
  future sharpening of the route needs "all length-`m` factors present by
  stage `j(m)`" with explicit `j(m)`, that is new (small) work — priced in
  §3. The Θ-in-exponent statement as displayed needs none of it.
- **CONDITIONAL-PENDING-RULING**: the discharge target
  (`strip_zero_entropy_closure`'s W_F obligations) sits on a route consuming
  L601 (shadowed). This report supplies the citation as FACTS; whether the
  route page absorbs it is the reviewer's filing decision under the
  reach-shadow fence.

**Sign-site, answered per print (retrieval angle):**

- **Cassaigne DLT 2002 / GMZ / Grillenberger–CANT**: *nowhere — no
  arithmetic at all.* These are pure symbolic-dynamics constructions; there
  is no ladder, no valuation, and no slot where the corpus `+1` (the
  `3x+1` inhomogeneity / the toll unit `1 − 2^g` / the q-inhomogeneity)
  could enter. Informative in the expected direction: the W_F stream is
  arithmetic-free enemy material — its whole force against (F)-shaped
  instruments is combinatorial (complexity-address inflation), so no
  sign-site instrument can see it, and conversely it consumes no
  integrality. Any kill of W_F must go through ν(w)-integrality (the
  chart's terminal form), exactly as the strip route's design law records.
- **SV 2007**: the `+1` slot is the constant coordinate — the "1" of the
  linearly independent set `{1, f^{(u)}(α_t q^p)}` (the `n = 0` rung,
  `f(0) = 1`), i.e. the `H₀` coordinate of the linear form, the same slot as
  VW 1989/1991; the ladder itself (q-factorial products `Π P(q^j)/Q(q^j)`)
  is homogeneous carrier material with no second inhomogeneity site.
- **BV IJNT 2011 (and the open Part III sibling)**: the inhomogeneity slot
  is `R₁(z)` in `f(q^m z) = R₀(z)f(z) + R₁(z)` — the Tschakaloff instance
  has `R₁ ≡ 1`, the q-inhomogeneity ("the leading `1 +`" of the merge law),
  consumed in the dimension estimate through the `K·1` summand of the
  spanned space; Theorem 2 (homogeneous, `R₁ = 0`) drops both the slot and
  the `1` — homogeneous ladder only there.

**Part B audit against the recorded tests.**

- The **M = 2 test** was posed as the deciding quantity for whether SV 2007
  widens the p-adic window family at (3,2). Decided: the print's family has
  floor `M = φ²` (no `M = 2` anywhere); minimal case covers `L3` but is the
  already-triple-held one-value golden window; all multi-quantity cases fail
  with threshold ≤ `(√17+1)/4 = 1.2807764…` — the strip-infimum row
  confirmed exactly. Effect on consumers: `vw_measure_dividend`'s
  triangulation is anchored (its θ enclosures reproduced to the printed
  digit via `M = 1/Γ(D,0)`); the ramp lead's "M unpinned" clause can be
  replaced by the pinned formula; the strip's three-print wall stands.
- The **dimension ≥ 2 test** stays open at the 2-adic place: the deciding
  formula is behind the WorldScientific wall; review + abstract + both open
  archimedean siblings transcribed; archimedean instantiation at (3,2)
  decided (first nontrivial at `m = 6`). The test is R1-decisive only as a
  spare qualitative second citation beside Rochev 2011 Thm 1.1 (already
  located corpus-side), so nothing live is blocked by the wall.

---

## 3. Priced bridge obligations

For anything the reviewer may choose to file from Part A (all
CONDITIONAL-PENDING-RULING per the shadow fence):

1. **Citation absorption into the W_F paragraph** (replace "citation or
   construction" by the two prints): zero mathematics; one page edit +
   sources row. The statement fidelity is carried by this report's
   transcriptions (primary PDFs read whole; digests above).
2. **The pump arithmetic (route-side, already a standing obligation, now
   de-risked):** (a) upper half — corridor windows contribute
   `≤ poly(K)·p_u(O(K))` new factors to the skeleton's THEOREM-Q-style
   count: a THEOREM-Q-shaped case analysis with the corridor cells replacing
   the two-arc coding; ~1 page, elementary, consumes `p_u(m) ≤ 2^{C√m}`
   (print) + the skeleton geometry (route's own). (b) lower half — the
   cell-aligned injection `p_{W_F}(3m+O(1)) ≥ p_u(m)` for all large `m`,
   consuming uniform recurrence qualitatively as audited in §2; ~half page.
   Neither half touches margin/height/DIV\*/H1 (cells sit in gap interiors
   by construction — the route's `h1_derivation.md` is already
   cell-control-independent, checked).
3. **Only if a rate is ever demanded** (not demanded by the current
   display): extract `R(m)` from Cassaigne Lemma 4 (crude
   `2^{2^{poly(m)}}`-grade, extractable in ~1 page) or re-run the GMZ
   construction with explicit `µ_m` (their Lemma 5.1 permits fast-growing
   choices; pricing depends on the demand). Alternative: redesign the
   corridor schedule to spend stages waiting for `g_j ≥ R(m)+m` — absorbed
   by the existing `g_j → ∞` with no display change.
4. **Part B follow-ups:** one interlibrary scan of Result. Math. 50, 141–153
   closes the SV 2007 measure-exponent (surcharge-bit page-image) — the
   `vw_measure_dividend` confirmation target, unchanged; one interlibrary
   scan of Int. J. Number Theory 7(2), 431–447 decides the dimension ≥ 2
   test outright. Both remain cheap, decided-by-one-scan items; no
   derivation work should be spent on either (the corpus's
   derivation-audit verdict on the surcharge already exists, and Rochev
   carries the 2-adic m-point weight).

---

## 4. Absence documentation

- **No print gives `p(n) ≍ 2^{√n}` with constants outside the exponent for a
  uniformly recurrent word** — Cassaigne's introduction states the sharp form
  was not achieved; GMZ's equivalence is `⪯`-scale (argument dilation). The
  corpus display does not need it; recorded so nobody buys it later as a
  citation.
- **No print states a recurrence-function rate** for any intermediate-
  complexity uniformly recurrent construction (checked: both primaries'
  uniform-recurrence proofs are qualitative; no Toeplitz-line print reaches
  superpolynomial complexity — the located Toeplitz prints are `Θ(n^r)` /
  `Θ(n^α)`-scale: Cassaigne–Karhumäki EJC 18 (1997); Cassaigne–Frid–Petrov
  arXiv:1003.1489, abstract read).
- **No obstruction print exists at the superpolynomial scale** (the
  realization theorems A.1/A.2 sweep through it); the complete known
  constraint set is A.4's (1)–(4), all at the linear/entropy boundaries.
- **Ferenczi, Discrete Math. 206 (1999) 145–154**: full text unretrieved —
  ScienceDirect 403 robot-block at
  `sciencedirect.com/science/article/pii/S0012365X98004002` (title/venue/
  pages confirmed; both primaries cite it only as the survey of the
  realization problem). Nothing in the charge hinges on it.
- **SV 2007 full text**: Springer paywall (URL checked, abstract transcribed
  above; Unpaywall closed; no repository copy found — Oulu/Köln pages
  checked). Consequence: the measure exponent (surcharge bit) is not
  confirmable at review level; review + abstract confirm everything else the
  corpus recorded.
- **BV IJNT 2011 full text**: WorldScientific paywall — the complete
  mirror-check ledger is in B.2 (seven distinct routes checked, including
  the Anubis-blocked HAL thesis that likely restates the theorem). The
  p-adic dimension-bound formula and hence the dimension ≥ 2 decision at
  (3,2) remain genuinely unread.
- **Cassaigne's author server** (`iml.univ-mrs.fr`) is currently unreachable
  (connection timeouts/refused from two fetchers); all primaries were
  recovered via Wayback captures of 2022-09-03 — digests recorded at head
  for re-verification.

---

## 5. Strongest lead

**The W_F recurrent-stream obligation is dischargeable by citation as
printed — Cassaigne (DLT 2002, LNCS 2450, 173–184), Theorem 3 with the
worked `ϕ(n) = √n` example (uniformly recurrent, binary,
`log₂ p(n) ∼ √n`), seconded by Greenfeld–Moreira–Zelmanov
(arXiv:2408.03403, Prop. 1.2, minimal subshift, `f ⪯ p ⪯ nf` at
`f = ⌈2^{√n}⌉`, alphabet `f(1) = 2`), and the citation's uniform recurrence
is exactly the property that discharges the route's two-sided in-gap factor
supply obligation qualitatively — filing decision to the reviewer under the
L601 shadow; folded pulls: SV 2007 decided at review level (M-floor `φ²`,
minimal case = the golden window a third time, `M̃ = 17` multi-value fail
confirming the strip-infimum row exactly, lane identity `M = 1/Γ(D,0)`
anchored), BV IJNT 2011 wall documented (bound formula unread; archimedean
sibling transcribed whole, first nontrivial at `m = 6` at (3,2)).**

# Survey 20.1 / angle 02: eventually-always hitting — the foreign-tools pass on the infinitely-often -> eventually-always upgrade

**Charter.** One deep survey agent, width-4 fan-out, G1 front scout. Angle: the
dynamics literature that performs exactly the upgrade the SUST finitisation
step needs — "no infinite V-sustainable tail" (a cofinal/limsup statement)
upgraded to "uniformly bounded finite sustainable horizons" (an
eventually-always/finite-horizon statement). Everything below is **tier-0 lead
language, author-recorded**; nothing is a claim of record. (S) is cited
throughout as a SUFFICIENT condition for L527, strictly stronger unless
finitised — never a reduction. Every per-window size statement below carries
an H2 flag where it is not in TENDING form. Ground read live from disk
2026-07-30: the SUST lead
(`math/spine_potential/L527_g1_tower_kill/leads/sustainability_finitisation_gap/_index.md`),
the rank-1 door (`math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index.md`),
the ledger rows L527/L529/L577/L578/L579/L599/L600/L601 (`math/lemmas.md`),
the carry-chain lead
(`math/g1_tower/L577_anchor_clearance_reduction/leads/carry_chain_bound/_index.md`),
and the dormant tower backlog
(`math/spine_potential/L527_g1_tower_kill/doors/unexplored_leads_tower/_index.md`).

---

## 0. The finitisation step, translated exactly into the foreign vocabulary

Fix `B, V`. Per odd seed `n < 2^B`, call a pd-anchor index `i` **low** when the
sustainability condition fails at it (`Q_i <= V`, or the positional gauge
`Delta_n(k) <= V` at some clock time of its span). Then, per seed:

- **(S_tail)** = "no infinite V-sustainable tail" = **low indices are cofinal**
  (recur beyond every index) — an infinitely-often statement.
- **(S)** = "SUST_pd(B,V) finite" = **low indices are syndetic with a gap
  bound uniform over the finite seed class** — bounded gaps between
  consecutive lows.
- The **finitisation step** = the upgrade *cofinal -> uniformly syndetic*.
  Equivalently in Furstenberg-family language: the sustainable index set is
  not cofinite (that is (S_tail)) must be upgraded to: the sustainable index
  set is **not thick** (contains no arbitrarily long intervals; that is (S)).
- The **dual H2-overlap witness** on the SUST lead (`Q_i = 0` at powers of
  two, `V+1` otherwise) is exactly a **cofinal-but-not-syndetic** low set,
  i.e. a **thick-but-not-cofinite** sustainable set. It proves the upgrade
  false for abstract sequences.

The quantifier ladder the literature distinguishes, weakest to strongest, with
the SUST objects placed on it:

    cofinal (i.o.)  <  initial-window EAH  <  syndetic  <  syndetic w/ uniform gap  <  cofinite
    (S_tail)           (Kelmer's E_ah shape)  (per-seed (S))  ((S) proper)             (excluded by H1 itself)

Two distinct castings connect SUST to the printed EAH literature, and they
point in opposite directions; both are used below:

- **Casting A (the enemy as EAH point).** An H1 divergent tail must hit
  *shrinking* 2-adic targets on schedule: at a pd anchor with clearance
  `Q_i > V`, some later anchor rho has `3a_rho − 2(rho − e_i) > V`, i.e. the
  orbit hits `x ≡ −1 (mod 2^d)` with `3d > V + 2(elapsed)` — target Haar
  measure `2^{−d}`, shrinking at an exponential rate driven by the elapsed
  clock (the backward-shadow reading of L577(B); the deep-hit demand grows by
  L578(e): `d >= Q/5 -> infinity`). So *the hypothetical divergent H1 orbit
  is an eventually-always-hitting point for an exponentially shrinking
  2-adic target family*. The finitisation asks to show the integer fiber of
  that EAH set is horizon-bounded per bitlength class.
- **Casting B (the low set as the target).** For the finitisation itself the
  target is the *constant* low set and the wanted conclusion is syndeticity
  of visits — the **uniform recurrence** shape, owned by the topological
  (minimal systems / IP*) shelf, not by the measure-theoretic EAH shelf.

Pre-kill lens, stated once: any candidate upgrade mechanism that consumes only
the abstract sequence `(Q_i)` (or only word combinatorics) is sequence-level
and already falsified by the dual witness; section 6 sharpens this — even the
`Q`-recursion of L577(C) with free legal inputs realizes the dual witness
(machine-checked below), so the lawful-source boundary sits at the *financing
coupling* (THEOREM U / L578 / L599), not at the recursion.

---

## 1. The EAH shelf, catalogued

Every row: identifiers (listing status as of 2026-07-30), setting, the
hypotheses that power the upgrade, what the conclusion quantifies over,
effectivity, and the transport verdict through the completion-pair lens
(R = positional DIV\* gauge; Z_2 = clearance/depth demand). Fetched primaries
are marked "fetched"; unfetched standard references are marked "standard, not
fetched".

### 1.1 Kelmer — the founding paper

- **Identifier:** arXiv:1702.01025, "Shrinking targets for discrete time
  flows on hyperbolic manifolds," GAFA 27 (2017) 1257–1287. Abstract fetched
  2026-07-30; criterion form taken from successors' summaries (KKP intro,
  fetched).
- **Setting:** discrete-time homogeneous flows (diagonalizable and unipotent)
  on real hyperbolic manifolds; families of shrinking measurable targets
  (balls, cusp neighborhoods).
- **Hypotheses powering the upgrade:** effective (exponential) mixing of the
  flow — spectral gap; target regularity; monotone shrinking families.
- **Conclusion quantifier:** necessary and sufficient conditions for the EAH
  set to have **full measure** w.r.t. the invariant volume — a.e. points, with
  a null-or-conull dichotomy over the shrinking rate. Introduced the term
  "eventually always hitting" (attribution verified in KKP, fetched).
- **Effectivity:** the onset `m_0(x)` is a.e. finite with **no rate**; no
  per-point horizon function.
- **Transport verdict:** measure-shaped, a.e.-quantified, target family
  metric. Dead as a direct import on the one hypothetical orbit (no invariant
  measure charges the divergent set; the L34 ghost satisfies every
  volume-counting axiom while diverging). Value: the hypothesis inventory
  (section 3). Never touches carry/financing — pre-kill applies to any naive
  transport; graded DOA as an import, alive as a template.

### 1.2 Kelmer–Yu

- **Identifier:** arXiv:1708.08953, "Shrinking target problems for flows on
  homogeneous spaces," Trans. AMS 372 (2019) 6283–6314. Listing verified
  2026-07-30 (abstract page fetched via search).
- **Setting:** `Gamma\G`, `G` semisimple, `Gamma` an irreducible lattice;
  diagonalizable and unipotent flows; shrinking targets including cusp
  neighborhoods (the noncompact direction).
- **Hypotheses:** exponential mixing of all orders / spectral gap (property
  (tau) for the relevant families); target families with controlled measure
  decay.
- **Conclusion:** a.e. dichotomies for hitting and eventually-always hitting;
  logarithm laws. The cusp-excursion face is the one structurally closest to
  SUST (deep 2-adic demand = cusp excursion in the S-arithmetic picture — the
  dormant tower backlog's "S-arithmetic cusp excursion" entry already names
  exactly this import with its own wall and priced kill test; cite that entry,
  do not re-open it here).
- **Effectivity:** none per point.
- **Transport verdict:** as 1.1. The S-arithmetic transport is already a named
  dormant entry with a $200–500 pre-registered kill test; this survey adds
  only the EAH-specific note: even where the import runs, its conclusion
  quantifier is a.e.-in-`Gamma\G`, and the SUST question lives on one fiber.

### 1.3 Kleinbock–Konstantoulas–Richter (KKR) — the abstract zero-one law

- **Identifier:** arXiv:1904.08584, "Zero-one laws for eventually always
  hitting points in rapidly mixing systems," Math. Res. Lett. 30 (2023)
  765–805. Abstract and HTML full text fetched 2026-07-30.
- **Setting:** abstract shrinking target systems `(X, mu, T, {B_m})`, nested
  targets, `mu(B_m) -> 0`.
- **Hypotheses powering the upgrade, exactly (their eq. 1.7):** a
  quantitative mixing condition
  `|mu(A ∩ T^{−(n+F(m))}B) − mu(A)mu(B)| <= eta(m) mu(A) mu(B)` for `A, B` in
  the relevant window algebras, with allowed time-lag
  `F(m) <= 1/((log m)^{1+delta} mu(B_m))` and `eta(m) -> 0` — "near perfect
  mutual independence of target translates." Satisfied by product systems,
  Bernoulli schemes, the Gauss map.
- **Conclusion, exactly:** with `E_n := {x : O_n(x) ∩ B_n = emptyset}` (the
  empty-window event),
  - if `sum_n mu(E_n)^{1−eps}/n < infinity` for some `eps > 0` then
    `mu(E_ah) = 1`;
  - if `sum_n mu(E_n)/n = infinity` then `mu(E_ah) = 0`.
  For Bernoulli schemes this specializes to thresholds in
  `sum (1 − mu(B_n))^{n/2}/n`; for the Gauss map with factors `log 2`.
  Quantifier: **a.e.**; zero-one dichotomy.
- **Effectivity:** none per point (the onset is a.e. finite, no horizon
  function; the dichotomy itself is sharp up to the `eps`).
- **Transport verdict:** the criterion's *currency* is the useful part: the
  governing statistic is the measure of the **empty-window event** `E_n` —
  the exact analogue of the SUST horizon census's per-`B` maximal sustainable
  window. The hypothesis that fails in transport is not merely the measure:
  it is that translates of the SUST low set are nothing like independent —
  the low event is a *future-max* functional (Q reads the whole tail through
  D3), and the demand targets are self-referential (section 5). Graded: DOA
  as import (sequence/measure-level; the dual witness and the ghost both pass
  its hypotheses' negations untouched); adopted as **shape supplier** for the
  strongest lead (section 10): measure the empty-window statistic over the
  finite seed class, where counting measure is lawful and no a.e.-vs-all gap
  exists because (S) itself quantifies over exactly that finite class.

### 1.4 Kirsebom–Kunde–Persson — interval maps; and the Bugeaud–Liao precursor

- **Identifier:** arXiv:1903.06977, "Shrinking targets and eventually always
  hitting points for interval maps," Nonlinearity 33 (2020) 892. PDF fetched
  and pages 1–4 extracted 2026-07-30.
- **Setting:** doubling map, piecewise expanding maps, some quadratic maps,
  Manneville–Pomeau, Gauss map; nested interval targets with fixed center.
- **Hypotheses:** system-specific mixing/distortion; monotone targets.
- **Conclusion (doubling map, their Theorem 1, quoted):** for nested
  intervals with fixed center: (a) `mu(B_m) <= c/m` implies `mu(E_ah) = 0`;
  (b) `mu(B_m) >= c (log m)^2/m` (c large) implies `mu(E_ah) = 1`. For
  exponentially shrinking `B_m = B(0, 2^{−sm})`: (c) `s in (0,1)` gives
  `dim_P E_ah = 1 − s`; and via **Bugeaud–Liao** (cited as their [2];
  beta-transformations, uniform exponent `nu-hat_beta`; standard, not
  fetched beyond the KKP quotation):
  `dim_H {x : nu-hat_beta(x) >= nu} = ((1−nu)/(1+nu))^2` — **the EAH set at
  every subcritical exponential shrinking rate is null but of positive
  Hausdorff AND packing dimension**, with the two dimensions different.
- **Effectivity:** dichotomy thresholds explicit; per-point onset not.
- **Transport verdict — the load-bearing row of the shelf.** Read through
  Casting A: the symbolic model of the SUST enemy (a word sustaining
  exponentially deepening demand) is *exactly* the exponential-rate EAH set,
  and the printed result says that set is **measure-null yet
  dimension-positive**. Two consequences, both honest:
  1. The a.e. side is Terras-grade — it re-proves "almost every word fails to
     sustain," which the corpus has never lacked and which says nothing about
     the one orbit (the ghost passes).
  2. The dimension side is a **theorem-backed wall**: uncountably many words
     (positive dimension in the model) DO sustain forever. So no word-level /
     sequence-level / measure-level argument can prove the finitisation —
     the enemy exists in abundance one rung below integrality. This is the
     foreign-literature confirmation of L601's verdict that the single
     non-positional input in the problem is integrality of `nu(w)`, now with
     a printed dimension formula behind it.

### 1.5 Kelmer–Oh; KKP self-returning; Holland–Kirsebom–Kunde–Persson; successors

- **Kelmer–Oh**, arXiv:1812.05251, "Shrinking targets for the geodesic flow
  on geometrically finite hyperbolic manifolds" (abstract fetched
  2026-07-30): EAH-type hitting for cusp/tube/ball targets under exponential
  mixing of geodesic flows; a.e.; strengthens Sullivan's logarithm law.
  Transport: as 1.1/1.2.
- **Kirsebom–Kunde–Persson**, arXiv:2003.01361, "On shrinking targets and
  self-returning points," Ann. Sc. Norm. Super. Pisa 24 (2023) (listing
  verified 2026-07-30): targets centered at the moving point itself;
  improves Boshernitzan-type quantitative recurrence under extra hypotheses;
  dichotomies for the doubling map and toral endomorphisms. Transport note:
  this is the printed node nearest to the *self-referential target* feature
  of SUST (section 5) — and even there the centers move with the point, not
  with an adversarial self-written carry; a.e. only. DOA as import; named
  because its existence shows the field has begun to handle
  orbit-dependent targets, but only in measure.
- **Holland–Kirsebom–Kunde–Persson**, arXiv:2109.06314, "Dichotomy results
  for eventually always hitting time statistics and almost sure growth of
  extremes" (abstract fetched 2026-07-30): recasts EAH as extreme-value
  statistics of the maximum process `M_n`; matches Klass (1985) i.i.d.
  criteria; piecewise expanding and non-uniformly hyperbolic systems; a.e.
- **Zhang**, arXiv:2311.06014, "Hausdorff dimension of the set of eventually
  always hitting points on a self-conformal set" (listing verified
  2026-07-30): dimension of EAH sets on fractal supports — again nonempty,
  dimension-positive EAH sets.
- **Koivusalo–Liao–Persson**, arXiv:2103.01595, "Uniform random covering
  problems," IMRN 2023, 455–481 (listing verified 2026-07-30): the
  eventually-always variant of Dvoretzky covering (for all large N, the
  point is within `r_N` of one of the first N random points); zero-one and
  dimension results; **random** centers, a.s. quantifier. Transport: the
  covering face is the dual of hitting; same measure-shaped verdict.
- **He–Li–Velani**, arXiv:2511.02377, "Shrinking targets versus recurrence: a
  brief survey" (Nov 2025; PDF fetched 2026-07-30): the current field map;
  its EAH section cites Kirsebom–Kunde–Persson 2023, Kleinbock 2023, Persson
  2023/2025, Hu 2024, He–Li–Velani 2024 as the state of the art. The survey's
  own coverage confirms: the field's theorems are a.e.-quantified
  throughout; no every-point EAH statement is on its shelf; syndetic/uniform
  recurrence is not a primary topic there. Also of record: Levesley et al.,
  "Shrinking targets versus recurrence: the quantitative theory," Mathematika
  (2025) — quantitative counting versions (a.e., with error terms).

### 1.6 The uniform-Diophantine face (EAH before the name)

- **Kleinbock–Wadleigh**, "An inhomogeneous Dirichlet theorem via shrinking
  targets," Compositio Math. (2017/2019; listing seen 2026-07-30, not
  fetched): the dictionary "x is psi-Dirichlet iff the geodesic/lattice orbit
  eventually always enters shrinking targets" — the translation that put
  uniform approximation inside the EAH frame; KKP's intro (fetched) cites
  Kleinbock–Wadleigh as the higher-dimensional Diophantine EAH study.
- **Hussain–Kleinbock–Wadleigh–Wang**, arXiv:1704.03089, "Hausdorff measure
  of sets of Dirichlet non-improvable numbers" (listing verified 2026-07-30):
  zero-infinity laws for the non-improvable sets; full-dimension exceptional
  behavior.
- **Beresnevich–Guan–Marnat–Ramirez–Velani**, arXiv:2008.04043, "Dirichlet is
  not just Bad and Singular," Adv. Math. 401 (2022) (listing verified
  2026-07-30): **in dimension one, the Dirichlet-improvable numbers are
  exactly BA ∪ singular**; in higher dimensions there are continuum many
  improvable vectors that are neither. Since BA has full Hausdorff dimension,
  the dimension-one eventually-always set (improvables) is null yet
  full-dimension: the printed proof that the a.e. dichotomies of this shelf
  can NEVER be upgraded to every-point statements by softness — the
  exceptional sets are as large as dimension allows.
- **Khintchine (1926) / singular vectors** (standard; verified via the survey
  literature 2026-07-30): singular = for every `eps`, eventually-always
  hitting of `eps`-Dirichlet targets. **In dimension one, singular iff
  rational** — an every-point, measure-free eventually-always *exclusion*;
  the one genuinely per-orbit theorem on this shelf. In dimension >= 2
  singular vectors exist in abundance: **Cheung** (arXiv:0709.4534, Ann. of
  Math. (2011)): `dim_H(singular pairs) = 4/3`; **Cheung–Chevallier** (2016):
  `n^2/(n+1)` in general. So in every noncompact higher record system the
  eventually-always regime is realized by actual orbits with large
  exceptional dimension.

---

## 2. The dynamical Borel–Cantelli underlayer (why it is the wrong quantifier, precisely)

Standard rows, cited for the record (all a.e.; none fetched beyond listings;
all standard): **Chernov–Kleinbock**, Israel J. Math. 122 (2001) 1–27
(dynamical BC for Gibbs measures; the polynomial-decay quasi-independence
scheme); **Galatolo** (dimension via waiting time; hitting-time = dimension
laws); **Haydn–Nicol–Persson–Vaienti**, ETDS 33 (2013) (BC for non-uniformly
hyperbolic systems); **Sprindzuk**, Metric theory of Diophantine
approximations (1979) — the quantitative BC lemma: pairwise
quasi-independence + divergent measure sum gives a.e. `#{hits <= N} ~ sum of
measures` with error; **Kirsebom–Kunde–Persson** quote (fetched, their p.2)
the standing wall: *for any measure-preserving system there is a nested
sequence with divergent measure sum that is not Borel–Cantelli* — so even the
i.o. side needs structure (STP/MSTP), and the eventually-always side needs
strictly more (KKR's translate-independence at lag `F(m)` of order
`1/mu(B_m)`).

The quantifier arithmetic that matters for SUST: quantitative BC upgrades
"divergent measure sum" to "a.e. hits with the right count" — the i.o. side
with density. EAH upgrades further to "every late initial window has a hit" —
still a.e. The finitisation needs "every late window ANYWHERE has a hit"
(syndetic), for ONE point, with NO measure. Each of those three gaps
(window anchoring, quantifier over points, existence of a measure) is
independently fatal on this shelf; section 4 records what dies where.

---

## 3. Transport question (i): is ANY variant per-orbit / measure-free? The graveyard, walked honestly

**Answer: on the EAH shelf proper, no.** Every printed EAH statement above
concludes for a.e. point of an invariant (or quasi-invariant/random) measure.
Three independent verdicts, each with the killing witness named:

1. **The a.e.-vs-one-orbit gap.** The SUST setting has one hypothetical
   divergent orbit. Under the only canonical measure in sight (Haar on Z_2 =
   Bernoulli(1/2) on parity words, via the Bernstein–Lagarias conjugacy —
   Canad. J. Math. 48 (1996) 1154–1169, listing verified 2026-07-30, `Phi`
   conjugates the 2-adic shift `S` to `T` on Z_2), the divergent-word set
   satisfies `O_N/N -> 1/2` fails on it (DIV\* forces
   `limsup O_N/N >= log 2/log 3` at the gauge level), so it is Bernoulli-null;
   every a.e. theorem is silent on it by construction. The L34 ghost is the
   corpus's own certificate that axiom families of counting/branch-geometry/
   equidistribution type admit divergent members; the EAH hypotheses (mixing
   rates, translate independence) are axioms of exactly that family — the
   ghost ray adjoined to the genuine map changes no Bernoulli statistics and
   diverges monotonically. Any EAH import must therefore name an input the
   genuine map has and the ghost lacks; nothing on the shelf has a slot for
   such an input (their inputs are measure statistics).
2. **The exceptional sets are large, provably.** Even where the a.e. theory
   is complete, the every-point upgrade is FALSE in print: Bugeaud–Liao's
   `((1−nu)/(1+nu))^2` (via KKP, fetched), KKP's `dim_P = 1 − s`,
   Zhang's self-conformal dimension, BGMRV's dimension-one improvables
   `= BA ∪ singular` (BA full-dimension), Cheung's `4/3` and
   Cheung–Chevallier's `n^2/(n+1)` for singular vectors. In every noncompact
   record system of this shape, orbits realizing the eventually-always
   regime EXIST with positive (often full) Hausdorff dimension. The
   finitisation step is precisely a "no singular orbits in the integer
   fiber" statement, and the foreign field's own results say such statements
   are never soft.
3. **The per-orbit exceptions, and what powers each.** Exactly three
   mechanism families on or adjacent to this shelf conclude for EVERY point;
   each names the structure it consumes, and each fails here for a stated
   reason:
   - **Compact-gauge record duality (Khintchine, dim 1: no irrational is
     singular).** Mechanism: continued-fraction record structure — best
     approximations interleave, `||q_n alpha|| ~ 1/q_{n+1}` (duality), and
     the gauge `||q alpha|| * Q` is capped by a CONSTANT (Dirichlet: quality
     <= 1, the compact gauge). At every record boundary the gauge sags to
     `~1/3`: misses recur **syndetically in record time**, for every
     irrational, no measure. Transport: section 7. This is the single most
     transportable mechanism on the shelf — the verdict of this survey.
   - **Equicontinuous rigidity (rotations/odometers: three-distance,
     Denjoy–Koksma, bounded remainder).** Every point of an equicontinuous
     system is uniformly recurrent; return times to clopen sets are exactly
     syndetic (for the 2-adic odometer, exact arithmetic progressions).
     Fails here because the time-axis system of the orbit is the full shift,
     not the odometer (section 5); but the observation has a nontrivial
     residue: the CARRY-FREE model of the demand process is literally an
     odometer-grade rotation (section 6, machine-checked), so the rigidity
     shelf localizes the entire finitisation onto the carry recursion — the
     sign site.
   - **p-adic interpolation of linear recurrences (Skolem–Mahler–Lech;
     dynamical Mordell–Lang for etale maps — Bell–Ghioca–Tucker,
     arXiv:0808.3266, Amer. J. Math. 132 (2010); listing verified
     2026-07-30).** Per-orbit, measure-free, arithmetic: return sets of one
     orbit to a subvariety are finite unions of arithmetic progressions.
     Fails here twice over: (a) the mechanism needs the iterate `Phi^{Mn+r}`
     to interpolate to a p-adic analytic arc — available for etale
     (unramified, invertible-along-APs) maps only; `T` on Z_2 is everywhere
     locally 2-expanding and 2-to-1 (the shift), outside the category;
     (b) in the ramified/Frobenius category the conclusion is FALSE in the
     exact pattern of the dual witness: in positive characteristic, return
     sets are APs plus **p-arithmetic sequences `{b + a p^{kn}}`**
     (Bell–Ghioca–Tucker, arXiv:1610.00367; listing verified 2026-07-30) —
     geometric progressions, i.e. the powers-of-two low-set pattern of the
     dual H2-overlap witness occurs as a genuine return set in the nearest
     lawless category. The dual witness is not merely an abstract
     possibility; its pattern is printed as realized dynamics one category
     over. Any SML-shaped mint for Collatz must therefore consume exactly
     what kills the pattern in characteristic zero for etale maps —
     invertible p-adic interpolation — which the 2-adic shift does not have;
     restoring it from integrality is TIF\* again.

**Verdict (i), one sentence:** the shelf's a.e. results are structurally
un-upgradeable (printed full-dimension exceptional sets), the ghost and the
dual witness pass every hypothesis slot the shelf offers, and the only
per-orbit mechanisms in the neighborhood are powered by compact-gauge record
duality, equicontinuous rigidity, or p-adic interpolation — of which the
first two partially exist in the corpus already (R-A record ledger;
carry-free rigidity below) and the third is category-blocked with the dual
witness's pattern realized as a counterexample in the adjacent category.

---

## 4. Transport question (ii): the symbolic casting — can SUST be an EAH problem at all?

**Yes, cleanly — and the casting is informative in both directions.** The
pieces:

- **State space and time axis.** By L601 (tier 0) the demand data is
  positional: H1, pd, Q, and the DIV\* gauge are functions of the parity word
  `w` alone. The time evolution of the word is the one-sided full shift
  `sigma`; via Bernstein–Lagarias, `T` on Z_2 is topologically conjugate to
  the 2-adic shift, so the orbit's demand process IS a functional of a full-
  shift orbit. Casting achieved: pd-anchor clearance events are hitting
  times, in shift time, of subsets of word space.
- **Target regularity (better than expected).** `Q_r > V` at an anchor is
  "there exists a later anchor with `3a_rho − 2(rho − e) > V`" — a
  **Sigma-0-1 (open)** condition on the word; its complement, the low set,
  is **closed**; the pd predicate is **Pi-0-1 (closed)** (L577(B)'s
  positional form). So the SUST low set is a closed, non-clopen,
  infinite-depth target — outside the cylinder/ball classes every printed
  EAH theorem uses, but measurable and semicontinuous; a Borel–Cantelli
  machinery could in principle price it. Not the fatal failure.
- **The fatal failures, ranked.** (1) **No measure:** no invariant measure is
  known (or can lawfully be assumed) on the divergent-H1 word set; Haar/
  Bernoulli makes that set null, so every measure-quantified conclusion is
  vacuous there (section 3). (2) **No independence:** the low event reads
  the whole future through the attained max (D3); translates of the low set
  are maximally entangled — KKR's eq. 1.7 fails not quantitatively but in
  kind. (3) **Self-referential targets:** the deep-hit demand at time `N` is
  `3^{O_N} n ≡ −C_N − 2^N (mod 2^{N+d})` — the target's center is built from
  the same word through the cylinder carry `C_{N+1} = 3^{omega_N} C_N +
  omega_N 2^N` (the sign site). The nearest printed node is
  Kirsebom–Kunde–Persson's self-returning targets (centers moving with the
  point), and even that is a.e.-quantified with metric balls. Nothing
  printed handles adversarially self-written targets. (4) **Non-minimality,
  by theorem:** H1 forces depths `-> infinity` along pd anchors (L578(e)),
  so the parity word of any divergent H1 orbit contains arbitrarily long
  1-runs, so its shift-orbit closure contains the fixed word `1^infinity` —
  whose 2-adic seed is `nu(1^infinity) = −1`, the ghost/fixed point of `T`
  in Z_2 (`C_N = 3^N − 2^N`, `R_N ≡ −1 (mod 2^N)` — one-line check). A
  minimal subshift containing a fixed point is that fixed point; the H1
  word's orbit closure strictly contains it plus the word itself, hence is
  **never minimal**. Every uniform-recurrence-from-minimality dichotomy
  (Birkhoff; Auslander–Ellis transfer) is therefore structurally
  unavailable: the enemy word wanders toward the ghost configuration, and
  topological dynamics places no syndetic obligation on wandering points.
  This is the L34 ghost in symbolic dress, now with a precise topological
  address: **the all-ones word is an accumulation point of every enemy
  orbit, and it is exactly the ghost.**
- **The two-axis structure (where the odometer actually lives).** The brief's
  "2-adic odometer" is real but transverse: the odometer coordinates the
  SEED fiber (the inverse-cylinder tape: `R_{N+1} = R_N + eta_N 2^N`, L600),
  not the time axis. In seed direction the system is maximally rigid (exact
  APs, every-point syndeticity — the good axis); in time direction it is the
  full shift (no regularity — the bad axis); the unique lawful bridge
  between the axes is the carry recursion — the sign site again. An EAH
  theorem on the seed axis quantifies over seeds and lands back at
  Terras-grade a.e. statements. **The finitisation lives exactly on the
  mismatch of the two axes, and every axis-pure tool is blind to it.**

**Verdict (ii), one sentence:** the casting exists and is exact (full shift,
closed targets, self-written centers), an EAH theorem WOULD apply if its
measure/independence hypotheses held, and what fails is: no measure on the
enemy set, translate entanglement through the attained max, self-referential
centers, and non-minimality via ghost accumulation — so the import surface is
empty, and the failure analysis itself pins the finitisation onto the carry
recursion from a fourth independent direction.

---

## 5. The two-model sandwich (new structural framing; both walls machine-checked)

The dual witness marks one boundary of the category; this survey adds the
opposite boundary and the exact seam between them. Scratch checks were run
2026-07-30 (author-run, tier 0; script inlined below for reproducibility;
committed nowhere — zero evidentiary weight, rerun to verify).

**Model 1 — the recursion alone is still sequence combinatorics (a
refinement of the seam ruling).** The SUST page's seam ruling says any
finitisation proof "must consume pd-anchor structure — the Q-recursion and
financing laws." The first half of that disjunction is NOT sufficient: the
L577(C) one-block recursion
`Q_i = max(0, 3 d_{i+1} − 2 g_i, Q_{i+1} − 2(d_{i+1} + g_i))` with free legal
inputs `d, g >= 1` **realizes the dual witness exactly**. Construction (V=4):
at pattern sites `Q = V+1 = 5` take `(d_{i+1}, g_i) = (3, 2)` (reset attains:
`9 − 4 = 5`; carry term `<= 5 − 10 < 0`); at low sites take `(1, 2)`
(`3 − 4 <= 0`, `2(1+2) = 6 > 5` clips the carry). Machine check: 4,201
indices, pattern reproduced with 0 mismatches, max sustainable run 2,047, 13
low sites; the reset-coefficient mutation control (3 -> 2) fires on 4,188
indices. Consequence, filed as a lead-language refinement: **the lawful-source
boundary for the finitisation sits at the financing coupling — THEOREM U's
hop law tying `(d, g)` to the mantissa bank, L578's caps, L599's skeleton —
not at the Q-recursion**; an argument consuming the recursion but treating
`(d_i, g_i)` as free is sequence-level with extra steps and is pre-killed by
the same witness. (Caveat carried: the check does not verify pd-consistency
of the designated anchors; L599(f) makes all-reset positive-clearance chains
pd-consistent on the sustained stretch, and the sparse low sites are not
load-bearing for the point.)

**Model 2 — the carry-free model is odometer-rigid and satisfies (S) with
horizon <= 2.** Freeze the carry: the demand process of the multiplicative
model `k |-> 3^k u` on Z_2-units (depths `a_k = v_2(3^k u + 1)`). Since
`ord(3 mod 2^d) = 2^{d−2}` for `d >= 3` and `<3> mod 2^d` has index 2, the
deep-hit sets `{k : a_k >= d}` are, for each `d`, **empty or an exact
arithmetic progression of difference `2^{d−2}`** — the ruler/odometer
pattern; consecutive `k` with `a_k > V >= 1` never chain (a hit of depth
`> V` at `k` forces `a_{k+1} = 0` unless... — machine check: over six random
units, `2^14` steps each, AP structure exact at every `d in [3, 12]`, and the
maximal consecutive-`k` run above `V in {1, 2, 4}` was **<= 1** in every
trial). The carry-free SUST-analogue is bounded by 2 outright — the
finitisation is a two-line theorem in the rigid model. [H2 flag: these are
per-window bounded statements about a MODEL, not about orbits; the model
supplies nothing about the genuine map — it is the opposite category
boundary.]

**The sandwich, stated.** Sequence category (dual witness): SUST infinite —
finitisation FALSE. Carry-free rigid category (Model 2): SUST <= 2 —
finitisation trivially TRUE, per-point, measure-free, by equicontinuity. The
genuine orbit sits exactly between: the carry recursion
`C_{N+1} = 3^{omega_N} C_N + omega_N 2^N` is the one term separating the two
models, and both walls are machine-checked. Every fence the corpus has
erected (the seam ruling, the pre-kill rule, L600's positional universality,
the L331 FS blindness steer) is re-derived by this sandwich from the foreign
side; the sandwich additionally shows the rigidity shelf's per-point theorems
(the ONLY per-point theorems in the foreign field) sit at the carry-free
boundary — so the finitisation's entire content, measured in foreign
currency, is: **how far can the self-written carry drag the demand process
from its odometer-rigid mean-field before financing forbids it?** The
corpus's quantitative handles on exactly that question are the carry-chain
bound lead (deferral outruns its ceiling at rate `8 − 3 L3` per even step —
carried chains reset within `O(log x)` blocks, resets land depth
`> (V+2)/3`) and R-A (sustained stretches must bank `> 2/5` of clock in odd
mass plus `V/5` per anchor). Neither bounds the horizon (both cards say so);
what is missing is priced in section 7's verdict.

Scratch script of record (rerun to verify; exits via asserts):

```python
# /tmp/eah_scratch_checks.py  (author-run 2026-07-30; tier 0)
V = 4; N = 4200
powers = set(); p = 1
while p <= N: powers.add(p); p *= 2
target = [0 if i in powers else V + 1 for i in range(N + 1)]
d = [None]*(N+2); g = [None]*(N+1)
for i in range(N + 1):
    d[i+1], g[i] = (3, 2) if target[i] == V + 1 else (1, max(2, (V + 2)//2))
Q = [0]*(N+2); Q[N+1] = V + 1
for i in range(N, -1, -1):
    Q[i] = max(0, 3*d[i+1] - 2*g[i], Q[i+1] - 2*(d[i+1] + g[i]))
assert all(Q[i] == target[i] for i in range(N + 1))          # CHECK 1: 0 mismatches
import random; random.seed(0)
K = 30; KR = 1 << 14
for _ in range(6):
    u = random.randrange(1, 1 << K) | 1
    a = []; x = u % (1 << K)
    for k in range(KR):
        val = (x + 1) % (1 << K)
        v = K if val == 0 else (val & -val).bit_length() - 1
        a.append(min(v, K - 2)); x = (x * 3) % (1 << K)
    for dd in range(3, 13):
        hits = [k for k in range(KR) if a[k] >= dd]
        if hits:
            diff = 1 << (dd - 2)
            assert all(h2 - h1 == diff for h1, h2 in zip(hits, hits[1:]))  # CHECK 2: exact APs
    for V0 in (1, 2, 4):
        run = mx = 0
        for k in range(KR):
            run = run + 1 if a[k] > V0 else 0; mx = max(mx, run)
        assert mx <= 1                                        # rigid SUST-analogue <= 2
print("ALL CHECKS GREEN")
```

---

## 6. Second shelf: thick / syndetic / IP — the printed dichotomies, catalogued

The finitisation in this vocabulary: exclude demand-failure sets that are
cofinal but not syndetic — equivalently, sustainable sets that are thick but
not cofinite (section 0). Rows:

### 6.1 Furstenberg-family duality and Birkhoff

- **Statement (standard; Furstenberg, Recurrence in Ergodic Theory and
  Combinatorial Number Theory, 1981):** thick and syndetic are dual families
  (a set is syndetic iff it meets every thick set); in a **minimal** system
  every point is uniformly recurrent — return times of every point to every
  open set are syndetic. **Auslander–Ellis:** every point is proximal to a
  uniformly recurrent point.
- **What would have to be minted:** minimality of the enemy word's orbit
  closure, or uniform recurrence of the specific point. **Dead by theorem**
  (section 4): the enemy orbit closure contains `1^infinity` (the ghost
  configuration) and is never minimal; proximality to a uniformly recurrent
  point transfers no syndeticity for the target class in question (the
  uniformly recurrent companion in the closure can be the ghost fixed point
  itself, whose return structure is trivial). The dormant tower backlog's
  "pole-proximality engine" entry already prosecutes precisely the
  Auslander–Ellis idempotent lane with its own wall answer (proximality to
  −1 in Z_2, IP towers in deep-time sets, the c-swap inversion) — cite that
  entry; this survey confirms from the foreign side that its wall is the
  right one and adds the non-minimality theorem above as a second brick.

### 6.2 IP\*, central sets, Delta\* (Bergelson–Hindman)

- **Statements (verified via search 2026-07-30):** every IP\* set is
  syndetic (Furstenberg, Lemma 9.2; every thick set contains an IP set);
  IP\* is partition-stable in the relevant sense; central sets and the
  algebraic characterization via minimal idempotent ultrafilters are
  Bergelson–Hindman (Trans. AMS 320 (1990); Hindman–Strauss book). The chain
  `Delta* => IP* => syndetic` (difference sets sit inside IP sets).
- **The mint that would import it:** "the low set along pd anchors is IP\*"
  — every IP set of pd-anchor indices contains a low index; or the weaker
  and more plausibly financeable "the low set is Delta\*" — **every infinite
  set of pd-anchor indices contains a PAIR whose data forces a low index
  between/at them**. Sourced lawfully, the pair form is a
  pd-history-conditional statement about consecutive-or-nonconsecutive
  low-bank returns — which is **verbatim the rank-1 door's named missing
  input** ("pd-history-conditional, moving-threshold recurrence bound for
  nonconsecutive low-bank returns") and the pd_pair_three_log_exclusion
  route's address (consecutive low pairs, import-gated). Verdict: the
  combinatorial shelf does not open a new door; it REDISCOVERS the door's
  exact address from the foreign side — a useful confirmation that the pair
  currency is the right weakest joint, and nothing more. Bridge price: the
  Delta\*-mint is not cheaper than the pair route already priced on the
  door; grade as convergent evidence, not a new lane.
- **The additive-structure mismatch, named:** IP/central machinery acts on
  index sets with additive (finite-sums) structure; the financing laws are
  multiplicative along hops (THEOREM U); no lawful functor from financing to
  finite-sums structure on anchor indices is in the corpus, and the dual
  witness (lows at powers of two — an IP-free, Delta-poor set) shows the
  abstract sequence category contains exactly the enemy patterns these
  dichotomies cannot touch without the mint.

### 6.3 Arithmetic dynamics: return-set regularity (DML/SML)

Catalogued in section 3, verdict 3: per-orbit and arithmetic (the right
quantifier for once), but category-blocked (2-to-1 non-etale), and the
positive-characteristic counterexamples print the dual witness's
geometric-progression pattern as genuine return sets
(`{b + a p^{kn}}`; Bell–Ghioca–Tucker arXiv:1610.00367). The bridge
obligation for any SML-shaped mint — restore invertible p-adic interpolation
along the integer orbit — is integrality-powered by necessity, i.e. TIF\*
restated. Implication direction: an SML-for-Collatz return-set regularity
theorem (low sets are eventually APs-plus-finite) would be STRICTLY STRONGER
than the finitisation (APs are syndetic); price: the whole problem plus
regularity. Grade: quarry entry only; no printed path.

### 6.4 Multiplicative rigidity (times-2/times-3)

- **Furstenberg's orbit-closure theorem** (standard, 1967): every
  x2,x3-orbit closure of an irrational in R/Z is everything — a genuinely
  per-point rigidity statement; measure rigidity (Rudolph–Johnson) needs
  positive entropy — a.e.-flavored. The dormant backlog's "anti-diagonal
  dynamics" entry already names the solenoid/cocycle import list
  (Berend–Lindenstrauss–Michel–Venkatesh, Einsiedler–Katok–Lindenstrauss,
  Atkinson) with its own wall ("the +1 carry is what de-degenerates linear
  x2,x3 rigidity"); cite, do not re-open.
- **This survey's addition:** on Z_2 the x3 action is not merely rigid — it
  is **equicontinuous** (a compact group rotation on Z_2-units, index-2
  coset of `<3>`-closure), so the entire x2x3-rigidity question degenerates:
  the carry-free demand model is EXACTLY periodic (section 5, Model 2,
  machine-checked APs). The foreign field's hardest rigidity imports are
  overkill for the carry-free part and powerless against the carry — a
  category mismatch the dormant entry's wall states from the other side.
  Convergent; nothing new to open.

### 6.5 Low-complexity dichotomies (Morse–Hedlund; linear recurrence)

Morse–Hedlund (complexity `p(n) <= n` forces eventual periodicity) and
linearly-recurrent-subshift syndeticity are every-point word dichotomies —
the right quantifier, wrong hypothesis: the enemy word has unbounded 1-runs
(depths -> infinity under H1), is non-recurrent as a shift point along the
staircase families, and nothing in the corpus bounds its factor complexity;
L600's post-tape universality manufactures actual integer orbits realizing
any finite window, so no finite-window complexity bound is available at all.
Grade: DOA, walling brick L600 THEOREM 2.

---

## 7. Verdict: the single most transportable printed theorem, its missing hypothesis, and whether that hypothesis is mintable

**The nomination: the dimension-one singularity exclusion (Khintchine 1926;
modern form BGMRV, Adv. Math. 401 (2022): in dimension one the
Dirichlet-improvables are exactly BA ∪ singular, and no irrational is
singular).** It is the only theorem on either shelf that performs an
eventually-always EXCLUSION for EVERY point of a system with no measure
hypothesis — precisely the finitisation's quantifier shape ((S_tail) per
seed: every enemy has cofinal misses; and its uniform cousin: misses recur
syndetically in record time).

**Its mechanism, decomposed into three inputs, checked against the corpus:**

1. **Record duality** — the gauge between consecutive records is controlled
   by the bracketing records (best approximations interleave;
   `||q_n alpha|| ~ 1/q_{n+1}`). Collatz status: **HELD, tier 0** — R-A(i)
   on the SUST lead: for consecutive pd anchors the clearance is attained at
   the next pd anchor, giving the exact record ledger
   `Q_h = 2 d_h + 3 d_{h+1} − 2(rho_{h+1} − rho_h)`. The duality exists in
   the corpus and is machine-faced (14,727 stretches exact).
2. **No-deferral / bounded deferral** — in CF the witness of a record IS the
   next record; nothing can postpone the sag. Collatz status: **HELD in
   weakened form, tier 0** — the carry branch defers, but the carry-chain
   bound lead prices deferral exactly: carry raises clearance 2 per elapsed
   step against a ceiling rising at most `3(L3 − 1) < 2`, so chains reset
   within `O(log x)` blocks and each reset lands a fresh block of depth
   `> (V+2)/3` (reset-recurrence corollary). Deferral is log-bounded, not
   absent — a quantitative weakening, already minted as a lead.
3. **A compact gauge ceiling** — in CF the quality is capped by the CONSTANT
   1 (Dirichlet), so the sag at each record boundary reaches a fixed
   threshold (`~1/3`) independent of everything. Collatz status: **MISSING,
   and provably not free** — the corpus ceiling is `Q <= 5d <= 3 log2(x)+3`
   (L578(a), CP2), which GROWS with the value, and on the divergent side the
   value grows without bound; L578(f) states loudly that nothing bounds the
   re-anchored start value, and the rank-1 door's cost table has exactly one
   open column: **height/bank level**. The near-critical staircase saturates
   the growing ceiling forever precisely because divergence finances it.

**So the exact missing hypothesis, in SUST currency: a compactification of
the clearance gauge on the divergent side — a value-free (or
value-growth-charging) ceiling that forces the record-boundary sag to a fixed
threshold, playing the role Dirichlet's `quality <= 1` plays in CF.**

**Is it mintable from L577/L578/L599 structure?** No — and that is a
theorem-shaped no, not a shrug: L578(b)-(d) are financing caps explicitly
compatible with H1 on every divergent orbit (L578(f)); the staircase
witnesses on the door show every local/accumulated cost column except height
is closed; and the height column's own item-5 record (the four named
blockers) says the spacing law cannot be inverted into a supply law. The
compact ceiling is the door's "sign-bearing global anti-saturation /
prepayment theorem" in a foreign dress — the object L331's open row is aimed
at, with FS/TG steering it to rational-shift germs. **The missing hypothesis
is the whole problem in disguise — but the disguise is informative:** it
localizes the finitisation onto ONE inequality shape (a per-record-boundary
sag floor against a compactified gauge), names the exact two corpus rows
that already hold the other two mechanism inputs (R-A; carry_chain_bound),
and imports the CF proof skeleton for the day the ceiling exists. The
sharpest honest formulation this survey can leave behind:

> **(Compactified sag conjecture — quarry entry, tier 0.)** There is a
> positional functional `theta(word window) in [0, 1]`, computable from the
> financing skeleton (L599 currency), such that (i) on every positive orbit
> `Q_r <= theta_r * (3 log2(x_{e_r}) + 3)` refines CP2 with
> `theta_r < 1 − eps` forced at least once between consecutive resets of the
> carry chain [the sag]; and (ii) `theta_r -> 1` along a sustainable stretch
> forces the mantissa-bank/record-drop payment of the per-anchor display to
> diverge [the anti-saturation]. Either half may be false; the near-critical
> staircase and the L597 saturated flat family are the mandatory first
> harness (the staircase has `theta ~ 1` by construction — clause (ii) is
> where it must pay).

Bridge obligation priced per the reformulation contract: (Compactified sag)
implies the finitisation implies (S) implies L527 [sufficient, strictly
stronger unless finitised — never a reduction]; the implication chain's first
link is a candidate proof away (the CF skeleton), the conjecture itself is
the open content, and its clause (ii) must survive the exact witnesses that
killed clause 1 of the door's bar.

---

## 8. Reformulation quarry — filings (each with implication direction and bridge price)

1. **(Q-EAH) The enemy as EAH point (Casting A).** "Every divergent H1
   parity word is an eventually-always-hitting point of the shrinking
   2-adic family `{−1 + 2^d Z_2}` at the financing schedule." Direction:
   equivalent to the H1 tail unpacked (bookkeeping, no strength change).
   Bridge: free; value is vocabulary — it makes Bugeaud–Liao/KKP dimension
   results cite-able as the word-level wall (section 1.4). Cost of misuse:
   none if never quantified by a measure.
2. **(Q-SYN) The finitisation as uniform recurrence.** "(S) iff the low set
   is syndetic with uniform gap over the seed class." Direction: equivalent
   (section 0). Bridge: free. Opens: the topological shelf — which section
   6 then closes (non-minimality by ghost accumulation); the filing's value
   is the closure itself (anti-re-buy).
3. **(Q-SING) The finitisation as no-singular-orbits.** "(S_tail) per seed =
   the orbit is not a singular point of the pd-record system; (S) = uniform
   non-singularity over the class." Direction: equivalent per seed;
   uniformity is (S)'s extra content. Bridge: the compactified sag
   conjecture (section 7) — priced there. This is the survey's recommended
   frame: it imports the only per-orbit proof skeleton in the foreign field.
4. **(Q-DML) Return-set regularity.** "Low sets along pd anchors are
   finite-unions-of-APs up to finite sets." Direction: strictly stronger
   than (S) (APs are syndetic). Bridge: an SML-for-Collatz — blocked by
   category (non-etale) and warned against by the char-p realization of the
   dual-witness pattern; grade dead as a lane, keep as a marker of what
   over-strength looks like.
5. **(Q-PAIR) The Delta\*-germ.** "Every infinite pd-anchor index set
   contains a pair forcing a low index" — the combinatorial dichotomy's
   mintable germ. Direction: implies syndeticity of lows (via Delta\* =>
   IP\* => syndetic) hence (S)-per-seed; strictly stronger than needed.
   Bridge: identical in address to pd_pair_three_log_exclusion plus its
   named residue (single-sided returns) — already priced on the door; file
   as convergent evidence for the pair currency, not as a new route.

---

## 9. Map-lead (grammar of wiki/anatomy.md; lead language; asserts navigation, never standing)

1. **HELD — L601 (tier 0, equivalence, never a reduction).** L527 iff TIF\*:
   the horn's hypotheses are positional in full; the single non-positional
   input is integrality of `nu(w)`. This link fixes the battlefield: any
   finitisation-type exclusion must ultimately be a statement about the
   binary digits of the 2-adic seed, because the word-level enemy set is
   dimension-positive in the model (section 1.4's printed wall) and the
   sequence-level enemy is realized (dual witness; section 5 CHECK 1). What
   the link buys: it converts this survey's foreign-tools verdicts into a
   single lawful target — digit supply — and pre-kills every word-only or
   sequence-only upgrade.
2. **HELD — L577(B/E/F) + L599(b),(f),(g) + R-A record ledger (tier 0;
   R-A candidate proof with exact machine face).** The pd-record system has
   the record duality (clearance attained at the next pd anchor; the exact
   ledger identity), tie-safe reset propagation, and deferral inflation at
   exactly 2 per step. Buys: mechanism input 1 of the CF skeleton
   (section 7).
3. **HELD — carry_chain_bound lead (tier 0, candidate proof,
   census-silent; consumes CP2 = L331 LEMMA CP2, open untiered, priced).**
   Deferral is log-bounded: carry chains reset within
   `(3 log2(x_e + 1) − Q)/(8 − 3 L3)` transitions; resets land fresh depth
   `> (V+2)/3`. Buys: mechanism input 2 (bounded deferral), and turns any
   sustainable stretch into a reset-dense object — the sag, if it exists,
   must appear at reset boundaries with logarithmic frequency.
4. **GAP — the compactified sag law (owner: the SUST lead
   `sustainability_finitisation_gap`, with the rank-1 door's bar as the
   grading harness).** What must exist: the two-clause conjecture of
   section 7 — a `[0,1]`-valued saturation gauge with a forced sag per
   carry-reset cycle and an anti-saturation payment as the gauge pins to 1.
   What it delivers: per-seed non-singularity of the record system =
   (S_tail) per seed with a per-boundary quantitative floor; uniformized
   over `n < 2^B` (finite class, lawful quantifier order per the SUST
   conditional's step (2)) it delivers (S), hence L527 by the held sandwich
   link (5). First construction step: define
   `theta_r := Q_r / (3 log2(x_{e_r} + 1) + 3)` (CP2 makes it lawful in
   `[0,1]`), compute it along the exit census, the near-critical staircase,
   the L597 saturated family, and the post-tape Mersenne windows; the
   conjecture is falsified-as-posed if the staircase sustains
   `theta -> 1` with bounded per-anchor payment — which is exactly what the
   door's clause-1 witnesses will test on day one. Sign-site: the sag must
   come from the carry (`C`-recursion / the `x+1` shift), the only input
   separating the two machine-checked model walls of section 5.
5. **HELD — the strength sandwich (tier 0, candidate proof on the SUST
   lead).** `(S) => (S_tail) <=> L527`, quantifier order lawful, branch
   consumption named. Buys: the assembly; and it prices the whole map
   honestly — the contiguous held prefix warrants nothing about L527 (gap 4
   is open); the map's posed sub-problem of record is gap 4.

Falsification-first note (the cheap probe the grammar asks for): gap 4's
clause (ii) against the staircase is a one-session computation on existing
evidence drivers; if it dies, the map dies at its only gap and the death is
itself door-grade obstruction material (a `theta`-saturating,
payment-bounded family would sharpen the door's clause-1 record into the
compactified currency).

---

## 10. What this angle leaves for the front (summary of deliverables)

1. The EAH shelf catalogued with hypotheses/quantifiers/effectivity
   (sections 1–2); every row graded through the pre-kill lens; no import
   survives as a theorem; two survive as instruments (KKR's empty-window
   statistic; the CF skeleton).
2. Transport question (i) answered: no per-orbit variant exists on the
   shelf; printed dimension results (Bugeaud–Liao via KKP; BGMRV; Cheung)
   prove the a.e. statements are un-upgradeable; the three per-orbit
   mechanism families are named with their failure points; ghost and dual
   witness verdicts attached at each (sections 3, 4).
3. Transport question (ii) answered: the symbolic casting is exact (full
   shift; closed semicontinuous targets; self-written centers; the odometer
   transverse on the seed axis); the failing hypotheses are named
   (measure, independence, self-reference, non-minimality-by-ghost);
   the non-minimality wall is a new one-line theorem-shaped brick
   (`1^infinity` in every enemy orbit closure; `nu(1^infinity) = −1`).
4. The two-model sandwich with both walls machine-checked (section 5): the
   Q-recursion alone realizes the dual witness (seam-ruling refinement:
   lawful source = financing coupling, not the recursion); the carry-free
   model is odometer-rigid with SUST-analogue <= 2. The finitisation IS the
   carry seam, from a fourth independent direction.
5. The verdict (section 7): most transportable printed theorem = the
   dimension-one singularity exclusion; missing hypothesis = a compact
   (value-free) clearance-gauge ceiling on the divergent side; not mintable
   from L577/L578/L599 (they prove its negation-compatibility); it is the
   door's named missing object in foreign dress — the whole problem
   localized to one inequality shape, with two of the three CF mechanism
   inputs already held by corpus rows.
6. Quarry filings with directions and bridge prices (section 8); map-lead
   with one open gap and its day-one falsification probe (section 9).

## Sources (fetched or listing-verified 2026-07-30)

- arXiv:1702.01025 (Kelmer, GAFA 27 (2017) 1257–1287) — abstract fetched.
- arXiv:1708.08953 (Kelmer–Yu, Trans. AMS 372 (2019) 6283–6314) — listing.
- arXiv:1812.05251 (Kelmer–Oh) — abstract fetched.
- arXiv:1904.08584 (Kleinbock–Konstantoulas–Richter, Math. Res. Lett. 30
  (2023) 765–805) — abstract + HTML full text fetched; criteria quoted.
- arXiv:1903.06977 (Kirsebom–Kunde–Persson, Nonlinearity 33 (2020) 892) —
  PDF fetched, pp. 1–4 extracted; Kelmer attribution, Bugeaud–Liao
  dimension formula, doubling-map thresholds quoted.
- arXiv:2003.01361 (Kirsebom–Kunde–Persson, Ann. SNS Pisa 24 (2023)) —
  listing.
- arXiv:2109.06314 (Holland–Kirsebom–Kunde–Persson) — abstract fetched.
- arXiv:2311.06014 (Zhang) — listing.
- arXiv:2103.01595 (Koivusalo–Liao–Persson, IMRN 2023, 455–481) — listing.
- arXiv:2511.02377 (He–Li–Velani survey, Nov 2025) — PDF fetched.
- arXiv:2008.04043 (Beresnevich–Guan–Marnat–Ramirez–Velani, Adv. Math. 401
  (2022)) — listing + statement verified via search.
- arXiv:1704.03089 (Hussain–Kleinbock–Wadleigh–Wang) — listing.
- arXiv:0709.4534 (Cheung, Ann. of Math. (2011); singular pairs 4/3) —
  listing + statement verified via search; Cheung–Chevallier n^2/(n+1) via
  the same search trail.
- arXiv:0808.3266 (Bell–Ghioca–Tucker, etale DML, Amer. J. Math. 132
  (2010)) — listing; arXiv:1610.00367 (DML in positive characteristic;
  p-arithmetic return sets `{b + a p^{kn}}`) — listing + statement verified
  via search.
- Bernstein–Lagarias, "The 3x+1 conjugacy map," Canad. J. Math. 48 (1996)
  1154–1169 — listing + statement verified via search.
- Furstenberg 1981 book (thick/syndetic; Lemma 9.2 IP\* => syndetic —
  attribution verified via search); Bergelson–Hindman, Trans. AMS 320
  (1990); Hindman–Strauss book — standard, not fetched.
- Chernov–Kleinbock, Israel J. Math. 122 (2001); Haydn–Nicol–Persson–
  Vaienti, ETDS 33 (2013); Galatolo; Sprindzuk 1979; Khintchine 1926;
  Davenport–Schmidt 1969/70; Furstenberg 1967 (x2x3 orbit closures);
  Kleinbock–Wadleigh Compositio — standard references, not fetched;
  no load-bearing quotation rests on an unfetched source.

---

## STRONGEST LEAD

**The compactified sag probe (gap 4 of the map-lead, run as a measurement
first).** Define the saturation gauge `theta_r := Q_r / (3 log2(x_{e_r}+1) + 3)
in [0, 1]` (lawful by CP2/L578(a); the compact re-denomination of the
clearance that the CF-skeleton transport says the finitisation needs). The
lead is the two-clause conjecture: (i) between consecutive carry-chain resets
(the log-gapped structure already held by the carry_chain_bound lead) the
gauge is forced at least one sag `theta < 1 − eps`; (ii) sustaining
`theta -> 1` forces divergent per-anchor payment in the door's surviving
currency (height/bank level). What it would take to test it — one working
session, existing tooling: compute `theta` along (a) the exit-census corpus
(drivers already in `doors/break_ledger_rate/evidence/`), (b) the
near-critical staircase and L597 saturated-flat families (drivers exist), and
(c) the post-tape Mersenne windows of L600; measure the joint distribution of
(sag depth per reset cycle, per-anchor payment `3 M_n + (S_n − S_{n+1})`) on
maximal `Q > V` stretches. Kill condition, pre-registered: a family
sustaining `theta >= 1 − eps` over unboundedly many reset cycles with bounded
per-anchor payment kills clause (ii) and the CF-skeleton transport with it —
and that obstruction record would itself be door-grade (it would prove the
compactified gauge is as blind as the fixed-shift one, completing the L331
FS-blindness picture in the ratio currency). Survival condition: a measured
sag floor at reset boundaries turns the finitisation into the CF skeleton
(record duality R-A + log-bounded deferral + compact sag = per-seed
non-singularity, then (S) over the finite class, then L527 via the held
sandwich), with exactly one inequality left to prove and its harness already
named.

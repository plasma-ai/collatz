---
name: audits
desc: |
  The audit ledger: one entry per iteration, appended at REVIEW —
  model stamp, timestamp, iteration label, central claim, verdict
  (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with concrete reason,
  and the audited-state fingerprint addendum.
tags: []
sources: []
created: 2026-07-29T13:18:34Z
updated: 2026-07-29T13:18:34Z
---

# audits

## 5.1 — 2026-07-29T13:18:06Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Central claim audited:** the subsumption verdict — the L529 dissipative
skew-product frame's entire bridge content (both directions, the price, the
sign story) is carried at tier 1 by L31(i)–(ii), L44(v), L63(i),(ii),(v),
and L189(1)–(3); consequently L585 does not mint and the lead dies as
redundant. (CONVERGE's C5 finding, RESOLVE's Settlements 1–3.)

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the cited rows read verbatim from the
live `math/lemmas.md` — L29/L31/L44/L63/L189 all `proved` tier 1, and the
quoted clauses (L63(i) `n_p = n_0 M_p P_p`; L63(ii) `E_p <= 1/2 +
(1/6) log k_p`; L63(v) sign direction; L189(1) `sup_j R_j = +infinity`;
L189(2) `p^{5/6}` corridor with `e^{1/2}` analytic constant; L189(3) regime
consequence) all present as quoted. (2) The transport identity re-derived by
my own algebra: after m T-steps with r odd, the fiber coordinate is
log n_0 + r log(3/2) − (m−r) log 2 = log(n_0 · 3^r/2^m) = log(n_0 M_p) at
the C-cut k = m + r — L63's window multiplier exactly. (3) Both bridge
directions checked against the row statements: fiber-unbounded ⟹ divergence
via L63(i) (P_p ≥ 1) + L29's unbounded⟺divergent dichotomy; divergence ⟹
fiber-unbounded via L189(1) at Syracuse arrival cuts (each a T-cut with
R_j = M). (4) One computation re-run fresh by me with my own output path:
`tmp/resolve/promote/main.py` → printed the transport certificate (130
pairs), the L189 corridor replay, the C6 dichotomy legs (dense-return,
wandering intervals at word-length radii 2/3/4, {2,3}/{2,6} basis shear),
and the negation-conjugacy legs; `PASS C5 and C6 exact legs`, judged from
printed output. (5) The staged drafts carry honest scope: the two
fiber-escape readings split, the full-limit direction recorded open, RESOLVE's
sufficient-not-equivalent correction incorporated, no tier asserted above
the ledger.

Chain provenance: ATTACK (gpt-5.6-sol per pin + codex rollout; step row
carries no served-model field — recorded gap), CONVERGE (opus-5, matches
pin), RESOLVE (fable-5, matches pin); all three records stamped 5.1. All
five executables of the iteration re-ran byte-identical under three seats;
this pass's fresh re-run makes the fourth.

Secondary claims spot-checked: none refuted. RESOLVE's one recorded
disagreement with CONVERGE (the open-remainder bullet's "equivalently" —
actually sufficient-not-equivalent) verified correct by inspection of the
packing-cap direction: bounded D_k with sub-(1/6)-log growth of log n_k is
the counterexample shape.

**Fingerprint addendum (computed after all writes, 2026-07-29T13:32Z):**
token `a27874b15ae8eb8a1b2c44ef6c380aad77c30701`, from the worktree root,
exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.3 — 2026-07-29T17:48:15Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Central claim audited:** Theorem M with its net-flux formula — for ANY
C*-algebra B on l^2(Z) whose P_+-commutators are compact, the compression
b -> P_+ b P_+ mod compacts is a *-homomorphism into the Calkin algebra of
the positive ray, so the index pairing of F = 2P_+ - 1 with K_1(B) is ONE
group homomorphism K_1(B) -> Z, concretely the net flux
index(P_+ w P_+) = #{n>0 : w(n)<=0} - #{m>0 : w^-1(m)<=0}, every involution
pairing to zero — plus its consequence Corollary N (conditional on the
child's Theorem O': the external-index survivor shape closes into the
recorded D1-D3 obstruction). This is the fence the whole staged filing
leans on (the lens amendment: externality never buys non-commutation; the
pairing can never be the sign-consuming step).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) every leg of M re-derived by my own
algebra: multiplicativity mod compacts via (1-P)b'P = (1-P)[b',P]; K_1 of
the Calkin algebra = Z via the six-term sequence with K_*(B(H)) = 0; the
pairing = index of the compression, definitionally; the net-flux
kernel/cokernel identification for bijections with finite crossing sets
(ker = span{e_n : n>0, w(n)<=0}, coker indexed by {m>0 : w^-1(m)<=0});
involutions: the two defect sets literally coincide when w = w^-1, so
index = 0 directly. (2) The two soft spots probed adversarially: (i) rcwa
class transpositions have unbounded displacement but FINITE crossing sets
(positive-slope affine pieces), so the pairing is defined and zero on them;
a negative-slope involution like n -> -n has non-compact [P_+, W] and the
pairing is undefined-not-false there — the filed prose's scope
(compact-commutator algebras) covers this. (ii) The even/K_0 escape (ASS
pairs (P_+, q) for non-diagonal q) needs P_+ - q compact, which
[P_+, q]-compactness does not supply — and the staged prose scopes itself
to "the P_+-index reading" throughout. No overreach found. (3) One
computation re-run fresh by me from a digest-verified copy
(45a2f8a9..., byte-equal to tmp/converge/new/functional_probe.py), my own
output path, judged on printed output: M1 zero index on all 6
cut-preserving unitaries, M2 index(u^k) = -k for |k| <= 3, three products
additive, per-permutation table with the load-bearing rows — the three
crossing swaps and both crossing G_5 class transpositions at crossings=2,
index=0, stable across windows 64/128/256/512; output JSON byte-equal to
the preserved artifact (4a0f7453...8bf2173). (4) The chain beneath M
spot-checked at its sharpest points: Lemma A ([P_+,V_c] = 0, walked —
T_c preserves sign of every nonzero integer, T_c(0) = 0); Theorem H's
pairing normalization (P_+ u P_+ restricted to the positive ray is the
unilateral shift, index -1); C2's periodicity kill (clopen => periodic mod
2^a 3^b => both defect spaces infinite). (5) Both staged filings checked
against the plan's write license (aadic lead sharpening + door Frontier
honesty only; no walling, no grade change, no mint, no new entry, no
one-object-card edit) and against the live target pages' anchor text —
both anchors present verbatim; the door draft correctly strips the
node-dir mention and keeps status open.

Secondary claims spot-checked: C4's wording DOWNGRADE (Tr[P,u] = 0; the
±1 quantity is Tr(u*P_+u - P_+)) confirmed by direct computation of the
rank-one nilpotent e_1 (x) e_0*; RESOLVE's own new catch (CAPACITY §2(3)
"rank two" -> rank one, [F,u] = 2[P,u]) confirmed; the promote drafts
carry neither slip. Novelty facts: CONVERGE's corpus sweep terms verified
against its record; RESOLVE's three-query web pass closes the literature
item at web-indexed depth (MathSciNet-grade sweep named open). The
odometer_full_group_boundary convergence is disclosed in the filed prose
with the honest division (amenability message vs capacity number).

Chain provenance: ATTACK (pin gpt-5.6-sol, exit 0, $13.74 — **pin + NOT
VERIFIED**: the activity schema carries no served-model field and a
bounded search of the sanctioned rollout-file fallback (~/.codex/sessions,
worktree .codex) found no rollout in the 16:12–16:55Z ATTACK window;
recorded per root directive 9FC86043), CONVERGE (claude-opus-5, matches
pin), RESOLVE (claude-fable-5, matches pin); all three records stamped
5.3. Both attack drivers re-ran byte-equal under CONVERGE and RESOLVE;
all five drivers re-ran byte-equal under RESOLVE; this pass's fresh
functional_probe re-run makes the third independent seat on Theorem M's
evidence.

**Fingerprint addendum (computed after all writes, 2026-07-29T18:20Z):**
token `5ddabf95b197707462019484de740a7df94de562`, from the worktree root,
exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.4 — 2026-07-29T20:23:49Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Central claim audited:** the (UW)/(UT) unimodular Wronskian transport
theorem (CONVERGE's C11, RESOLVE-confirmed, staged as promote/01) — for
every unimodular pair of cells (Stern–Brocot neighbours, A_u K_v − A_v K_u
= −1), the adjacent Wronskian W(w_u, w_v) = ρ(w_u)D(w_v) − ρ(w_v)D(w_u)
is the positive {2,3}-monomial 2^x 3^b with (x,b) from an explicit
descent, and at every mediant ρ(w_m)D(w_v) ≡ +2^x 3^{b+K_v},
ρ(w_m)D(w_u) ≡ −2^{A_u+x} 3^b (mod D_m) — the hover coset of L568's
RECURSIVE DOMAIN identified constructively at every rung with the sign
resolved by parent side, plus the parent–mediant conductor coprimality
corollary. This is the result the g2p front will lean on (the
`rho_coset_identification` lead's named Upgrade), and it files as proved
at tier-0 standing.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the whole proof re-derived by my
own algebra — (L1) both cocycle laws (index split for ρ; cross-term
cancellation for D); (L2) both descent laws (four-term expansions,
factors 2^{E(x)} and 3^{|y|}); (L3) both floor identities including the
determinant computations K_u A − A_u K = +1 and A K_v − A_v K = −1, both
no-carry bounds (rK + i ≤ KK_u − K_v; sK + K_v − j ≤ KK_v − K_u − j), and
the junction letter at i = K_u + 1; the descent's three branches (base
K_u = K_v forces (1,1) by unimodularity, W = 2^{A_u}; A_v ≥ 1 always, so
the t/s cells stay in range; unimodularity and the mediant relation
re-checked for (t,v) and (u,s); termination by strict K_u + K_v
decrease); (UT) from (L2) mod D_m with the sign from the subtraction
side; D_m odd since A = A_u + A_v ≥ 1; and the coprimality corollary
(common prime divides 2^x 3^{b+K_v}, but D ≡ ±1 mod 3 and odd). No gap
found; RESOLVE's added coprimality corollary is exactly the repair the
draft needed and is correct. (2) One computation re-run fresh by me from
a digest-verified copy (sha256 b8e273bd… matching both the original and
converge/MANIFEST.sha256), my own output path, judged on printed output:
`tmp/review/rerun/ut_general.py` at the recorded bound 26 → 820/820 on
all three assertions (UW exponents vs direct factorization; both UT
congruences), AND at bound 24 → 694/694 (a sample the record never ran —
an independent instance set). (3) The RESOLUTION spot-check (movement
two's boundary check): `independent_occupancy.py` re-run fresh
(digest fb986e54… matches resolve/MANIFEST.sha256) — pooled occupancy
ALL cosets at D = 18659 (18/18), 58025 (100/100), 530417 (620+620→640/640
pooled), non-target coverage = target coverage = 100% where nonempty,
the 43/97 split reproduced as the lane tail — exactly as RESOLUTION R0
records. (4) The co-load-bearing kill (C2, the vacuity of the P1
coverage predicate) checked at its logic: a predicate satisfied by every
unit residue at all 27 witness-bearing conductors discriminates nothing;
the null control (1097/1097 non-targets covered at the identical rate)
seals it; the third-implementation confirmation is (3) above. One
honest scope note verified in the staged prose: the kill covers THIS
boolean coverage predicate — a depth-stratified least-depth comparison
(targets vs non-targets) was never run by any seat, and the staged
obstruction record correctly claims no theorem against all defect-supply
classifications (prose-judgment brick, reopening space left honest).
(5) Tier honesty in both drafts checked: proved-statement language is
tier-0 author-recorded throughout, no mint (L585–L586 untouched per the
plan fence), no door walled, no front grade touched; the novelty scoping
carries RESOLVE's bounded-search wording ("not found in a bounded
search", never "novel"), (L3) cited as classical (BLRS/Reutenauer), and
the in-tree novelty facts (C7 re-derivation ships nothing, C6's (5,3)
degenerate witness, C9 triviality) are recorded in the chain and graded
below in the post-mortem, not hidden.

Chain provenance: ATTACK (pin gpt-5.6-sol, step row 277 exit 0, $11.34,
empty metadata — **pin + NOT VERIFIED**, no served-model field, per the
standing attribution rule), CONVERGE (claude-opus-5, matches pin),
RESOLVE (claude-fable-5, matches pin); all three records stamped 5.4.
The eleven load-bearing drivers ran under three seats (ATTACK authored
four + audits, CONVERGE authored seven + reran all, RESOLVE reran all
eleven digest-matched); this pass's two fresh re-runs make the fourth
seat on ut_general and independent_occupancy.

Secondary claims spot-checked: none refuted. CONVERGE's C2 vacuity
verdict, C12/C13 rung-domain kill and indices (I = 1,1,4,4,48,112,32,
1920 with the (149,94) factorization 7^3·30809·1765553·1009273943·
353617911534038093791), and RESOLVE's R1/R4 certified surjectivity
(depth ≤ 2 everywhere) are adopted at their recorded verdicts after the
spot-checks above; the one inherited prose error (CONVERGE's "no factor
below budget" at (149,94)) was already caught and corrected by RESOLVE
(R2) — 7 | D is hand-checkable and confirms RESOLVE's reading.

**Fingerprint addendum (computed after all writes, 2026-07-29T20:52Z):**
token `8c3f82f961f3cfa089e474ea5c165f723a4c7664`, from the worktree root,
exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Central claim audited:** Theorem R (RESOLVE's finishing attack, the claim
the filing narrative leans on hardest and the only major result no other
seat touched): on the binary tube tree with B1's minimal node-gauge axioms
and P ancestor-closed, a content satisfying sub-duplication (SD_lambda) and
the tube floor (6) exists for SOME lambda > 0 iff for EVERY lambda > 0 iff
the antichain-packing bound (AC) `sum_{u in A} 2^{-theta|u|} <= 1` holds for
every finite antichain A in P — so clause (6)'s instrument question is a
lambda-free combinatorial statement about the beyond-Theta family, with R2's
one-antichain kill test and R1's conservation of difficulty.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) both proof legs walked by my own
derivation — (i)=>(iii): the gauge transform g = c/(c(rt)(lambda/2^theta)^j)
cancels lambda exactly (Sum g(children) <= 2^theta g(u)), the antichain
lemma's induction is sound with base case A = {w} forced by comparability,
and the leg uses neither ancestor-closure nor lambda, so R2's kill test is
closure-free as claimed; (iii)=>(ii): S(u) finite by (AC), the DP recursion
verified in both directions (ancestor-closure carrying the off-P cases and
Ch(u)∩P = empty consistently), S(rt) = 1 via rt in P, and the constructed
content checks (SD_lambda) on and off P and (6) with S >= 1. The three named
risks in RESOLUTION.md are exactly the right audit points and all three
pass. (2) One computation re-run fresh by me from a byte-verified copy
(sha256 ed737f5c... identical), judged on printed output:
`tmp/review/rerun/resolve_feasibility_check.py` printed T1 300/300 exact
DP=antichain-sup agreements, T2/T4 exact (SD)+(6)+counting at lambda in
{11/10, 3/2, 19/10} on two feasible families, T3's extracted 256-node
infeasibility certificate (65536/6561 > 1), T5's caterpillar separation
(indicator condition first fails j = 11 while (AC) feasible), T6's
strictness witness (level counts compliant, antichain 316/243 > 1), T7's
congruence-proxy infeasibility (S = 5344744/4782969 with a 46-node
violating antichain), `ALL EXACT ASSERTIONS PASSED`, exit 0 — matching
RESOLUTION.md's records exactly. (3) The upstream verdict map spot-checked
at its sharpest point: CONVERGE's A2 (the plan's universal wrong-sign
clause Disproved) — the oscillatory-delta counterexample construction read
from d4_rv_no_go.md §4 and the |H|/2 > C margin confirmed against the
recorded 80-digit independent re-derivation; RESOLVE's own spot-check of A2
reproduced the JSON byte-identically. (4) Honest-scope checks: no artifact
claims D4 closed (K4 grep clean per CONVERGE, banned-sentence fence
repeated in draft 04); both CONVERGE self-corrections (0.6637 = Theta not
theta; N9 deflating N5's bite to nil) are recorded in place and the staged
drafts carry the corrected instantiations; Theorem R is labeled Candidate
proof with named risks, never above.

Chain provenance: ATTACK (step row 94, exit 0, empty metadata, pin
gpt-5.6-sol — attribution off the step row per CONVERGE), CONVERGE
(claude-opus-5, matches pin), RESOLVE (claude-fable-5, matches pin); all
three records stamped 5.2. d4_rv_check.py ran byte-identical under three
seats; the feasibility certificates ran under RESOLVE and fresh under this
seat.

Secondary claims spot-checked: none refuted. B4's DOWNGRADE (numbers hold,
"calibration" framing repaired by N4's 4/3-ambient measurement) verified
consistent with the live card's own branching-factor sentence.

**Fingerprint addendum (computed after all writes, 2026-07-29T16:02Z):**
token `cd6515848ec6d945dcf0d7fde8f24c562df9a1d0`, from the worktree root,
exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.5 — 2026-07-29T23:24:45Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.5`;
`tmp/converge/CONVERGENCE.md` first line carries 5.5 with model stamp
claude-opus-5 matching the deployed `steps/04-CONVERGE.md` pin;
`tmp/resolve/RESOLUTION.md` line 1 = `5.5` with model stamp claude-fable-5
matching the `steps/05-RESOLVE.md` pin. All three records are audit subjects.

**Central claim audited:** the L586 full-interface pair-form theorem as
finalized for filing (`tmp/resolve/promote/L586_final/`) — for c in {+1,-1},
the marked recorded D1–D3 transport interface of T_c on ALL of Z is
determined by the pair (realized shift-tail itinerary classes I_c, the
global bit c): realized tail classes biject with components and reconstruct
them numerically; every component is sign-pure (contained in Z_{>0}, in
Z_{<0}, or equal to {0}) so the mark is one class-determined bit, equal to
c·sgn(2^E−3^k) on eventually periodic classes; every interface-factoring
invariant is a function of the pair; the bit is sharp (negation identifies
the twins' unmarked structures while I = c splits the marked pair) and
component-constant at interpreted sign. This is the claim the walling
condition, the a-adic conditional closure, and steward #2's lot B all lean
on — the iteration's load-bearing result.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) every load-bearing step re-derived by
my own algebra — Lemma 1's boundary arithmetic (3n+c ≥ 2 for odd n ≥ 1 needs
exactly c ≥ −1, tight at (n,c) = (1,−1); partition + forward-invariance ⇒
backward-invariance); Lemma 2's transitivity (both meeting points lie on the
middle orbit, offsets compose) and its one-cycle-per-component consequence
with NO eventual-periodicity appeal — the exact repair of CONVERGE's C1
downgrade, confirmed sound; Lemma 3's self-contained nu_2 descent
(2^j(T_c^j u − T_c^j v) = 3^{k_j}(u−v) under equal itineraries forces
opposite parities at j = nu_2(u−v); merge forces d = 0) plus the lawfulness
of the L30(ii) citation as a set-theoretic restriction; Lemma 4 both
directions; the zero-component closure (3n+c = 0 has no integer root); the
germ telescoping g = t_m∘mu_q∘t_n^{−1} and the (k,E)-from-holonomy
uniqueness; clause (iv)'s conjugacy N T_c N = T_{−c} verified on both
branches; Corollary A's two equivalences including the
bounded-positive-orbit-repeats argument. My strongest attacks — a zigzag
path joining two cycles, eventual-periodicity smuggling, shift-to-integer
transport, phase-dependence of the mark, the deleted-bit defect — all fail
against the written argument; the steward's 1f counterexample is correctly
carried as sharpness clause (iv), not patched around. (2) One computation
re-run fresh by me with my own output path, judged on printed output: the
final two-leg evidence driver (`L586_final/evidence/main.py`, full mode) →
`cyclic_pair_form: PASS` (twin inventories agree as rotation classes at
|n| ≤ 100000, I = sign(c) splits the marked pair, every found cycle mark
obeys c·sign(D), all 131070 words through E=16 decoded from (E,k,rho),
germ mutation rejected) and `full_interface: PASS` (sign purity, injectivity
through k=14, components ⟺ orbit-merge ⟺ shift-tail equivalence, mark law,
five planted mutations rejected; 870286 checks), `L586 ALL EVIDENCE LEGS
PASSED` — matching CONVERGE's and RESOLVE's recorded runs (rows 08/02–03).
(3) The chain's honesty spot-checked at its sharpest points: P2(a)'s
WITHHELD walling sentence (the classification bounds what an invariant may
read, not how it is defined — the refusal is correct and N3 explains it
structurally); C3's two qualifiers (closure conditional on tier-0 L586;
the aadic patch REPAIRS the page's overstated "any interface-fed
construction" consequent by adding the locality quantifier — checked against
the live page text read this step); the statement's scope fences (aperiodic
mark information-theoretic, no formula; no claim about which classes are
realized; external non-factoring data outside the quantifier).

Secondary claims spot-checked, none refuted: the L585 mint draft's N9
repair arithmetic re-derived by hand at RESOLVE and confirmed as recorded
(‖mu‖₁·lambda/(lambda−1) = 12285/4096 at lambda = 3/2); the ten-claim
report-contract grade (pass ×10) independently reproduced by two checkers
upstream, verdict tables read; the clause-(iii) unadjudicability
proposition's two legs (pointwise equality under K; vacuity under not-K)
walked and found exhaustive; the dead-route separation exhibit ([(100)^∞]
realized in X′ by the integer 1, outside X's window class for factors of
length ≥ 340) re-derived arithmetically. Chain provenance: ATTACK (pin
gpt-5.6-sol; codex.err activity inside the ATTACK window per CONVERGE —
pin + rollout-adjacent evidence, no served-model field), CONVERGE
(claude-opus-5, matches pin), RESOLVE (claude-fable-5, matches pin); all
three records stamped 5.5. The eleven documented attack commands re-ran
under CONVERGE; ten fresh re-runs under RESOLVE; this pass's fresh full-mode
driver run makes the third seat on the final L586 evidence.

**Verdict scope note:** SURVIVED covers the staged tier-0 filings and their
labels (both mints tier 0, no walling, no tier above 0 anywhere, quotation
law confirmed mechanically upstream). The theorem remains a tier-0 candidate
proof pending steward #2's charged pass — nothing in this audit moves a
tier.

**Fingerprint addendum (computed 2026-07-29T23:51:11Z, at the 5.5 COMMIT
seat — the REVIEW and MANAGE sessions each died at their step boundary
while the gate battery ran in background; the claim-bearing surface was
verified unchanged since REVIEW's writes before computing: the only
between-step disk activity was the battery's bare evidence-leg re-runs,
which reproduced their committed output snapshots byte-identically, plus
node-tree/memory writes the command excludes; the mid-iteration filing
commit lands immediately AFTER this token, so a later re-run of the
command hashes an emptied surface by design — the filing commit hash is
recorded in the outbox line and the iteration commit itself):**
token `135ccdb718cce7020597c07476ef3e555ec65d9a`, from the worktree root,
exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.6 — 2026-07-30T02:31:33Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.6`;
`tmp/converge/CONVERGENCE.md` line 1 = `5.6`, model stamp claude-opus-5
matching the deployed `steps/04-CONVERGE.md` pin; `tmp/resolve/RESOLUTION.md`
line 1 = `5.6`, model stamp claude-fable-5 matching the `steps/05-RESOLVE.md`
pin. All three are audit subjects. The PLAN-vs-ATTACK pose divergence
(barrier unification → L568 conductor-tower rung transfer) is AUTHORIZED:
captain steer `C7172BF5` (priority 6, 2026-07-30T00:05:31Z, landing during
PLAN and before ATTACK started), root-reinforced `6069F7E9` — verified
independently by CONVERGE and RESOLVE from the radio log, and read by this
seat too. The displaced family-(1) pose is open intake, not a defect.

**Central claim audited:** RESOLVE's finishing attack — the (PRUNE) lemma
(F1) with its 38-pair census (F2), the one major result no other seat
touched, and the piece the route-price consolidation leans on for its lane
restriction: for every divisor m | D_{k-1} with gcd(m,6)=1, a re-entry cell
of incidence equation (13) forces (3H_m)^b = s·H_m in (Z/m)^*/H_m — so the
sign-swap lane (s=−1) is certified EMPTY at 21 of 38 pairs (two mechanisms:
−H ∉ ⟨3H⟩ locally, or contradictory b₀ parity classes across divisors), the
s=+1 lane's β-mismatch is pinned mod q at 14 pairs, and the two recorded
ground-truth re-entries sit in permitted lanes — unconditional at each listed
pair, at conductors to 780k bits, no factorization.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the (PRUNE) proof re-derived by my own
algebra — reduction Z/D→Z/m descends on units (gcd(m,6)=1 keeps 2,3 units),
the 2-power factor dies into H_m; the s=−1 branch's "−H ∈ ⟨3H⟩ ⟺ −1 ∈ ⟨2,3⟩
mod m" walked in both directions (−3^b ∈ ⟨2⟩ for some b exactly when
−1 ∈ ⟨2,3⟩); the solution class is one coset of q_m·Z with b₀ ∈ {0, q_m/2}
since −H has order ≤ 2 in the cyclic quotient ⟨3H⟩. Sound and complete as
written. (2) One computation re-run fresh with my own output path
(`tmp/review/prune_census_review/`), judged on printed output: the full
census at the recorded parameters (depth 46, bounds 1e5/1e6) — output JSON
**byte-identical** to the preserved `resolve/promote/prune_census.json`;
headline numbers extracted from the raw JSON by my own reader: 38 pairs,
21 swap-lanes EMPTY (incl. `(149,94)→(233,147)` and the N3 turn's pair
`(317,200)→(401,253)`), 14 plus-lanes pinned. (3) Independent spot-check
code written from the lemma statement alone
(`tmp/review/rerun_prune_spot.py`): the mechanism-B kill at
`(149,94)→(233,147)` confirmed — m ∈ {7,49,343} give q=2, b₀=1 (b odd) while
m=30809 gives q=2, b₀=0 (b even), intersection empty — and the ground-truth
pass at `(84,53)→(149,94)` confirmed (every divisor q=1, −1 ∈ ⟨2,3⟩, b=53
permitted). Consistency, not vacuity: the fences bite at 21 lanes and pass
exactly where reality demands. (4) The staged bundle re-run in a third pair
of hands: `resolve/promote/main.py` → exit 0, all 19 `ok` lines fresh under
this seat. (5) Honest-scope checks: (PRUNE) is NOT a repulsion theorem (the
phase coordinate r is congruence-invisible inside H_m — consistent with
CONVERGE Addendum 3's congruence-invisibility fence); the spine continuation
past `(149,94)` is an inference (Stern–Brocot reconstruction, 9/9 rungs +
7/7 modes) with each pair's kill unconditional AT that pair — both caveats
carried in the record and the staged drafts.

Secondary claims spot-checked, none refuted: claim 1's canonical-carry
argument and claim 2's fan-closure case split were each independently walked
by BOTH detached seats (CONVERGE's line-by-line + RESOLVE's V1/V2) and the
key algebra re-read here; CONVERGE's B1 (BETA-CL: both twist forms are
±2^*3^*, so ⟨2,3⟩-closure is automatic and bridge item 2 dissolves as false
AND unnecessary) is a one-line consequence of (F1)/(F2) confirmed by
inspection; CONVERGE's self-retraction (B0: the "index not small"
consequence withdrawn after its own 1296-cell test) and RESOLVE's
mechanism-attribution prose repair are both the record correcting itself
with evidence — real, not cosmetic. RESOLVE acted on the captain's
double-pricing directive `6B1D4C5F` with a reasoned no-double-pricing
verdict (the Zone-I window is exponent-lattice data; the genuine R-side bank
is residue smallness = DL-POSITION) — the posing fence is in draft 03.

Chain provenance: ATTACK (pin gpt-5.6-sol; step row exit 0, $19.77, empty
metadata — **pin + NOT VERIFIED** per the standing attribution rule),
CONVERGE (claude-opus-5, matches pin), RESOLVE (claude-fable-5, matches
pin); all three records stamped 5.6. The four attack data drivers reproduced
byte-identically under CONVERGE from digest-verified copies; RESOLVE re-ran
the staged bundle from digest-verified copies plus four disjointly-coded
verifications (V4); this pass's fresh census re-run and independent
spot-checker make the third seat on the (PRUNE) evidence.

**Wrap-up record (movement two, same seat):** filings executed from the
staged promote/ trees — three sharpen-in-place pages
(`transport_window_induction`, `ladder_step_closure` + new 19-check
evidence leg + census driver/data, `dlog_avoidance_count` (PRUNE) section),
sigma_itinerary.json installed; L585 tier 0 → 1 on the root countersign
D603BD9C (four-clause fidelity walk executed at the edit; committed
outputs path-scrubbed, all legs re-run green; countersign recorded on
verification_record.md; ledger regenerated). NO mint (L668–L682 intact).
Full gate battery: FAILED once on a wrapped-list-marker lint issue in this
seat's own filing (fixed, plus three over-length descs shortened), then
ALL GREEN whole (`tmp/review/battery_5_6_run2.log`, `gate battery: all
green`, exit 0 — the full uninterrupted sweep owed from 5.5). lint.sh
clean; memory lint clean.

**Fingerprint addendum (computed after all writes, 2026-07-30T02:46:39Z):**
token `0c54de063bbcb325e93343d1fbd28ef88b2ea146`, from the worktree root,
exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.7 — 2026-07-30T05:24:07Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.7`;
`tmp/converge/CONVERGENCE.md` line 1 = `5.7`, model stamp claude-opus-5
matching the deployed `steps/04-CONVERGE.md` pin; `tmp/resolve/RESOLUTION.md`
line 1 = `5.7`, model stamp claude-fable-5 matching the `steps/05-RESOLVE.md`
pin. All three are audit subjects.

**Central claim audited:** the two-completion pinch (CONVERGE's N1/N1.2,
verified at full depth by RESOLVE, staged as the `two_completion_bank_pinch`
lead on L580's ladder) — for adjacent anchor hops in L580's coordinates
(THEOREM U: m'·2^{d'+g} = 3^d·m + (2^g − 1), g = v_2(3^d·m − 1)) whose
endpoint mantissas satisfy m' = 3^k·m, the Archimedean leg (L328's
EIM(14.3, 360, 1) from below on Λ = A log2 − (d−k) log3) and the 2-adic leg
(LTE or Bugeaud–Laurent Thm 3 capping g from above) pinch each depth d past
an explicitly computable cutoff D(m); below the cutoff exhaustive
enumeration is complete. Consequence: the sixteen ordered 3-power-ratio
bank cells with both mantissas <= 15 carry exactly six hops in total, whose
source anchors (1, 3, 5, 15, 23, 35) all reach 1 — so by L29(i) (t1) those
sixteen cells are EMPTY on every divergent positive T-orbit, effectively,
where L580's own scope clause records "NO effectivity available". This is
the claim the L580-ladder filing and the ESS-EFFECTIVE first-increment
discharge lean on — the iteration's lead result.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the carrying rows read live from
`math/lemmas.md` — L5 t1 (the exemption clause "Position-using arguments
are NOT barred" verbatim; the pinch consumes integrality twice — g as a
2-adic valuation and m' as a prescribed odd integer — so it sits in L5's
exempted class, not the barred one), L29(i) t1, L328 t1 (exact EIM
statement as consumed), L580 t0 (anchor coordinates + THEOREM U verbatim as
consumed). (2) The load-bearing algebra re-derived by my own hand: THEOREM
U from the odd-run ascent T^d(x) = 3^d·m − 1 followed by g halvings;
Λ = log(1 + (2^g−1)/(m·3^d)) ∈ (0, 2^g/(m·3^d)] via log(1+t) <= t; the
L328 leg Λ > log2/(360·d^13.3) from |A/d − log₂3| > 1/(360·d^14.3); the
Margin sign (Margin > 0 with a majorant Gbar >= g is sufficient for no hop
at depth d); the LTE branch (v_2(3^n − 1) = 1 for odd n, 2 + v_2(n) for
even — checked at n = 2, 4, 6). (3) One computation re-run fresh by me
with my own output path from RESOLVE's staged tree, judged on printed
output: `evidence/main.py` → the full 16-cell table (cutoffs 58–45340),
`HEADLINE m=1: cutoff D=61, complete solution set [(1,1,1),(2,3,1)]`,
`MUTATION: inflated ceiling breaks exclusion = True` (a real control — the
pinch depends on the ceiling), `ALL CELLS: 16 settled, 6 hops total, every
source reaches 1: True`, `W1_THREE_POWER_RATIO_CUTOFF_PASS cells=16` —
matching CONVERGE's and RESOLVE's recorded runs. (4) The disjoint
crosscheck re-run fresh by me: 11,491,567 real anchor pairs walked by
orbit simulation (never using THEOREM U to find a successor), zero
closed-form mismatches, and the observed 3-power-ratio hops exactly the
six proved. (5) Two cells hand-verified independently of any driver:
(1→3, d=4): 3^4 = 81, g = v_2(80) = 4, 81 + 15 = 96 = 2^5·3, so d' = 1,
m' = 3; and (1→9)'s emptiness consistent at d = 1..6 (m' = 1,1,7,3,61,23).
My strongest attacks — a same-bank hop hiding between the enumeration
ceiling and the certified monotonicity point (closed: D(m) IS the
certified point and enumeration runs to it), a q <= 0 degenerate case in
the L328 application (closed: cutoffs >= 58, |k| <= 2, so q = d − k >= 56
at every applied depth), and an L5 violation (closed by L5's own exemption
clause, read live) — all fail against the written argument.

Secondary claims spot-checked, none refuted: the market settlement
(4 WORTHLESS-WITH-PROOF / 4 LIVE CARRIER / 0 NOT-ADJUDICATED) rides V1–V6,
each walked against live carrying-row text by CONVERGE and re-checked at
this seat where load-bearing (L5's consequence clause re-read here; the
abc algebra's coprimality-and-radical step is elementary and was
re-derived by both detached seats independently); the ESS uniform count
(V4) held CONVERGE's adversarial walk of all eight steps with the rank
bound and nondegeneracy transfer re-derived there — adopted at candidate
proof on that record plus RESOLVE's staged-path re-runs; the steward-2
staging verified against report bytes by CONVERGE (V7) with digest-proved
re-runs, one byte-for-byte including the report's finite corroboration.
The BL96 display defect (missing `+`, sum-vs-product) confirmed by RESOLVE
from the primary extraction and repaired in staging; the ESS probe's
algebraically-automatic mutation replaced by a provably-caught
implementation mutation (RESOLVE's own repair, mechanism re-read here:
bumping g_0 doubles xstar while fixing xplus[0], so the corrupted LHS is
2 − 1/(m_0·3^{d_0}) != 1).

Chain provenance: ATTACK (pin gpt-5.6-sol; step row exit 0, $24.66, no
model field in the activity schema — pin corroborated by codex.err
apply_patch entries timestamped inside the ATTACK window; **pin + NOT
VERIFIED** per the standing attribution rule), CONVERGE (claude-opus-5,
matches pin), RESOLVE (claude-fable-5, matches pin); all three records
stamped 5.7. The two attack drivers re-ran byte-identical under CONVERGE
and RESOLVE from digest-proved copies; the pinch drivers ran under
CONVERGE (author), RESOLVE (staged paths), and fresh under this seat —
three seats on the iteration's lead evidence.

**Wrap-up record (movement two, same seat):** filings executed whole from
`tmp/resolve/promote/` per its PROMOTION_MAP — the market lead (new L315
leads shelf), the two L580 leads (new shelf; the pinch + the ESS count),
the gap_cost_dlog_law sharpening + four evidence files, seven patches
applied (post-states byte-matched where staged), the new L66 evidence
tree. Five lint defects in the staged surface repaired at this seat (two
wrapped-list displays — the driver template reflowed and the tracked
report regenerated with results.json byte-unchanged; the prose fold
between link rows on the L568 evidence index — rerun block moved below the
`***`; the bare L66 evidence index given frontmatter; placeholder descs
filled) plus two timelessness scrubs (an iteration stamp in a filed title
and in a driver docstring). Canon addition: the link-row prose-fold
hazard recorded in `wiki/math_authoring.md`. Every evidence leg re-run
green from its tracked home at this seat (market probe payload-identical;
pinch pair; padic fit; L586 both modes; L66 leg). Full gate battery
green: wiki update/lint clean on math/wiki/helm, `tools ledger` +
`--check` current, `tools reflint` clean, `test.sh` exit 0, `lint.sh`
exit 0. NO mint (L668–L682 intact). No door walled, no route/chart edit,
no tier asserted above 0 anywhere in the filed surface.

**Fingerprint addendum (computed after all writes, 2026-07-30T05:38:45Z):**
token `0c944184dbe86e7b1c1196c5d24533186e05074e`, from the worktree root,
exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.8 — 2026-07-30T07:50:30Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.8`;
`tmp/converge/CONVERGENCE.md` line 1 = `5.8`, model stamp claude-opus-5
matching the deployed `steps/04-CONVERGE.md` pin; `tmp/resolve/RESOLUTION.md`
line 1 = `5.8`, model stamp claude-fable-5 matching the `steps/05-RESOLVE.md`
pin. All three are audit subjects.

**Central claim audited:** the iteration's load-bearing composite as staged
for filing (`tmp/resolve/promote/barrier_unification/`) — the direction law
with the M/R/C reach theorem (CONVERGE §4.2/§4.7, RESOLVE-verified at full
depth): a barrier row constrains proofs of the conjecture exactly when its
barred target is a consequence of COL in the interface's own language (free
bridge; holds for L34 and L16, upgraded to `Ax1–Ax3 ⊬ COL_S` and
level-`k` counting `⊬ COL`), while for seven rows the common-target bridge
has EMPTY CODOMAIN (the rows' own live emptiness/falsity statements), so
the portfolio is two full-reach barriers + two component-relative (via
L315's named-component route) + five shape-only — plus the Type-M closure
(§2b ceiling at 2-adic affine integrality with the balanced-branching
lemma; §2c explicit ghost ray surviving Ax5_k at every finite modulus,
collapse discontinuous at `2^k ≈ C1`). This is what the do-not-mint ruling
and the lead's route-ranking consequence lean on.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the load-bearing algebra re-derived
by my own hand — the free-bridge proposition (M ⊨ COL would force M ⊨ Q);
the REPAIRED L34-upgrade clause (COL_S applied to every orbit point returns
sizes to 1 at arbitrarily late indices, so sizes do not tend to infinity —
I confirmed RESOLVE's finding that the original "an orbit attaining size 1
is bounded" is NOT a theorem of the abstract class, and that the repair is
sound and the operative ghost argument never needed it); the
balanced-branching lemma (injection between equinumerous finite sets is a
bijection; Z/2^j has 2^{j-1} odd elements); §2c's parity-control step
(perturbation 2^k becomes 3^j·2^{k−j} after j odd steps — even below j = k,
odd at j = k) with the k = 2 control sequence [7, 15, 23, 39, 63, 95]
reproduced from my own arithmetic BEFORE comparing to the printed output.
(2) One computation re-run fresh by me with my own output path
(`tmp/review/rerun_5_8/evidence_review_run.log`), judged on printed output:
the staged `evidence/main.py` → all four legs pass (leg1 25/25 cited rows,
15 tier pins hold; leg2a ghost strict divergence, 1 never attained; leg2b
exact partition 327679+323351+348970 = 10^6, cousin counts ≥ N^{1093/2500};
leg3a 416/416 balanced; leg3b order-N Ax3 violation; leg4 k = 2/3/4/6 at
500 all-odd steps each), final `PASS`, exit 0 — matching RESOLVE's R7 and
the PROMOTION_MAP's recorded lines. (3) The empty-codomain fact checked at
its sharpest cells against live ledger text read this step: L27(ii), L62,
L167, L175 state emptiness outright; L5's exemption clause read live
("uniform exclusion must consume integrality/divisibility ((2^n − 3^k) |
rho), orbit-realizability, or the positional structure of rho") and matches
the lead's boundary cell verbatim. (4) The mint-kill verified at my own
grep: `L668_MINT_DRAFT.md` carries ZERO standalone-L31 references while the
live L62 row carries "the density prong conditionally on L31" and the
staged lead carries the fence in §1, §2a, and kill condition 3 — CONVERGE's
verdict 6b and RESOLVE's NO-MINT ruling both confirmed; the plan's
deliverable-(e) XOR is satisfied on the obstruction side and L668–L682
stays untouched. (5) RESOLVE's rescope (its own lead finding) verified:
all nine backward-package cluster rows (L33, L35, L49, L96–L101) read live
at tier 1, the load-bearing phrase "fails BX1 at every ghost point" present
verbatim in L96's row, and the staged lead's §2a census sentence correctly
scoped to the portfolio with the cluster cited — ATTACK's and CONVERGE's
technique-term greps missed a cluster the object-term grep found, exactly
the 5.3 standing rule firing as designed.

Secondary claims spot-checked, none refuted: CONVERGE's claim-3 downgrade
(exemption boundary = classification against prose fences, not a theorem)
concurred — the lead's §3 "Scope, honestly" paragraph carries it; claim 4's
scope correction (the chart probe is a chart/card text-fidelity audit;
escape columns are hand-authored prose) confirmed from the probe's own
structure as recorded; the market row-7 correction (L568-carried, not an L5
instance — the plan §3 item 3 was wrong and the attack caught it against
the live market table) adopted; the evidence card's honest weight notes
(legs 2b/3 are finite censuses corroborating cited statements, never
density theorems) present as staged.

Chain provenance: ATTACK (pin gpt-5.6-sol; step row 873 exit 0, $8.97,
empty metadata — **pin + NOT VERIFIED** per the standing attribution rule;
CONVERGE's read of the whole activity ledger confirms this build never
writes model attribution), CONVERGE (claude-opus-5, matches pin), RESOLVE
(claude-fable-5, matches pin); all three records stamped 5.8. The seven
inherited computations re-ran under RESOLVE from digest-verified copies
(7/7 byte-identical); this pass's fresh staged-evidence run makes the third
seat on the filing's evidence leg.

**Verdict scope note:** SURVIVED covers the staged tier-0 filing and its
labels (candidate proof on the portfolio/direction-law/reach/§2c ray;
proved on the two elementary lemmas; classification on the boundary;
computational evidence on the legs; no mint, no walling, no tier above 0).
The one prose imprecision found upstream (CONVERGE §4.3's "attaining size 1
is bounded") is already repaired in the staged copy and quarantined to the
scratch record.

**Wrap-up record (movement two, same seat):** the barrier_unification lead
filed whole from `tmp/resolve/promote/` (4 files) at
`math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/`;
evidence re-run green from the tracked home under system python3 (exit 0,
final PASS line read); leads-shelf index link row regenerated via
`wiki update --path math`; one hyphen-dangle rewrap in the filed page (this
seat's own lint repair, content unchanged). L668 mint NOT filed per the
three-seat ruling. Canon addition (`wiki/math_authoring.md`): the
path-only-continuation-line variant of the link-row hazard (a bare
code-span path line ends the list; the next item lints as a wrapped
marker at the WRONG line). Full gate battery green foreground: wiki
update/lint clean ×3 roots + memory (two 5.5-era `+`-leading continuation
lines and one path-only line repaired in process_notes during the fold),
`tools ledger --check` current, `tools reflint` clean, `test.sh` exit 0
(known warn-only ROUND-DOWN note on L563), `lint.sh` exit 0. Calibration
row + process_notes fold + plan post-mortem on disk. NO mint (L668–L682
intact), no door walled, no route/chart edit, no tier asserted above 0
anywhere in the filed surface. Mid-iteration cap re-arm observed in
config.json ($2500 → $3800) — flagged to MANAGE for the census/ledger
trail, not a REVIEW act.

**Fingerprint addendum (computed after all writes, 2026-07-30T08:04Z):**
token `b489c1298aa10752281a488372b33aaa6ee36aab`, from the worktree root,
exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.9 — 2026-07-30T10:00:12Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.9`;
`tmp/converge/CONVERGENCE.md` line 1 = `5.9`, model stamp claude-opus-5
matching the deployed `steps/04-CONVERGE.md` pin; `tmp/resolve/RESOLUTION.md`
line 1 = `5.9`, model stamp claude-fable-5 matching the `steps/05-RESOLVE.md`
pin. All three are audit subjects; both promote/ trees in scope.

**Central claim audited:** the loss-law reconciliation lemma and the staged
route-page consequence structure standing on it — (i) the route's raw carry
is the dossier's s_t = r_t + λ_t·D_{k−1}, and under the strengthened lemma's
guard 3^β·2^t < D_k the canonical range forces λ_t = 0, so the dossier's
(LIFT) and unguarded (COLL) witnesses (t = 9, 2^9 > 13) sit OUTSIDE the
lemma's antecedent and refute only the period-reduced form, while (CHAIN)
kills head-membership only; (ii) the (a)(ii) verdict — the route's
scalar/telescoping corollary dies (exact substitution brick; 0/200000
membership; unguarded pinned window; N-A), the guarded one-step lemma
survives; (iii) the weld SEPARATION — dominance, DL-ANCHOR, and the
anchor-side bit are separate proof obligations with no recorded implication
in either direction, so the route's residual price is LARGER than the page
recorded (five clauses, not one theorem) and no adoption fires; (iv)
CONVERGE's N-A anti-telescope (index-preserving iteration dies at step two:
2^{T_k} > D_k/2 ≥ D_{k−1}; anchor bound T ≤ 2) and N-B hypothesis redundancy
(gcd(D,D_p)=1 ⟹ gcd(e',D_p)=1).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the trapping argument re-derived by
my own hand, both sign branches — σ=+1: −1 < s < D_p by size, s ≠ 0 by the
unit residue (needs gcd(D_p,6)=1, gcd(e',D_p)=1); σ=−1: 0 < s ≤ D_p by
size with s = D_p excluded because D_p | 3^β·2^t is impossible — the minus
branch genuinely needs the residue/coprimality argument, size alone permits
s = D_p. (2) One computation re-run fresh by me with my own implementation
and output path (`tmp/review/rerun_5_9/review_audit.py`, written at this
seat from raw definitions, judged on printed output —
`review_audit.log`): all four dossier witness tuples reproduced including
guard status; a 346-cell guarded census at (19,12)→(27,17), both signs,
β ≤ K_p — every lift zero, canonical range holds, residue formula matches;
N-A's guard arithmetic at all seven non-seed pairs (second step unguarded
everywhere; telescope bound T ≤ 2 from D_min = 5); N-B on my own 10,789-pair
box, 0 counterexamples. Sentinel `REVIEW_5_9_AUDIT_ALL_CHECKS_PASS`. (3) The
staged filing surface audited against the mandated downgrades: 0 hits for
"disjoint/orthogonal"; no "iff guarded"; the N-A index-preserving scope
sentence present (the seam the captain's E5477BA0 drifted-package workshop
requires); the five-clause price present; tier text only cites other rows'
ledger tiers. (4) The staged evidence leg `loss_law.py` re-run from its
staged location: 14 × ok, `ROUTE_EVIDENCE_ALL_CHECKS_PASS`, exit 0. (5) The
live route page's internal contradiction (telescope sentence vs. the
cannot-telescope brick) confirmed by direct read — the rewrite is owed.
Chain integrity: CONVERGE and RESOLVE each re-ran byte-verified copies with
own out-paths; three-way byte-identical JSON digests recorded in their
records; RESOLVE's claims table carries no unresolved disagreement.

**Known limits carried honestly (not defects):** ATTACK's serving model is
NOT VERIFIED from the step row (field absent, not contradicted — operator
note); the dominance census is 14 cells of evidence, never a theorem; N-C's
rigidity is search-box bounded (i ≤ 40, j ≤ 4000); the true-minimum
exponents 0.93–0.95 are finite data at seven pairs; everything filed is
tier-0 author work at its stated rung.

**Audited-state fingerprint (addendum, computed after all writes):**
`b7a6b989b1ccbc94675b358ddd403e199663e971`, from the worktree root,
exact command as run (NODE_DIR was set in the running environment to the
value exported below; the export is recorded inline per the 5.1
precedent so the re-run is environment-independent):

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.10 — 2026-07-30T13:22:50Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 =
`5.10`; `tmp/converge/CONVERGENCE.md` line 1 = `5.10`, model stamp
claude-opus-5 matching the deployed `steps/04-CONVERGE.md` pin;
`tmp/resolve/RESOLUTION.md` line 1 = `5.10`, model stamp claude-fable-5
matching the `steps/05-RESOLVE.md` pin. All three are audit subjects;
both promote/ trees in scope.

**Central claim audited:** the WELD DICHOTOMY package (CONVERGE Claim 8,
with Claim 9 as second blade and Claims 11/12 as completion) and the
(TB)/(ZR)/(BAND) bridge it stands on — the iteration's lead finding: (i)
the canonical bridge numerator X̂ is a bijective, equidistributed function
of the parity prefix (Lemma 0/1 + (c)), so membership of X̂ mod D in ANY
coset family is a coin flip carrying no word information; (ii) every
prefix-determined lift rule is vacuous-or-false ((a)/(b) freeness and
prefix-invisibility; (d) the seed-1 word gives X̂ = D, gcd = D > 1, at
every rung); (iii) TIF* holds outright on eventually-periodic words, so
L568's exact-rational vocabulary is empty on the L527 counterexample
class; (iv) the drift is a 3-power twist on the same low window — the
factoring-wall conclusion withdrawn, the package's gap identified with
L568's (MISSING) windowed coset minimum, with the two-consumers caveat.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) One computation re-run fresh with
my own implementation written from raw L600/L601 definitions
(`tmp/review/rerun_5_10/review_audit.py` — a FIFTH implementation,
importing nothing from attack/converge/resolve code), judged on printed
output: 16/16 checks pass — Lemma 0 bijection WITH realization
(exhaustive A=8, every R_A's actual T-orbit parities match its word),
Lemma 1 bijection, (c) exhaustive count 236 = 236 at rung (8,5), (d)
seed-1 X̂ = D at three rungs including deep (65,41), (a)/(b) free lift +
prefix invisibility at (19,12), (TB) on 500 random words, the gcd-23
witness re-derived (O=4, C=41140, X̂=88780, gcd 23), (ZR) recursion.
Sentinel `REVIEW_5_10_AUDIT_ALL_CHECKS_PASS`, exit 0. (2) A hand-witness
the chain never used, constructed at this seat: the all-ones period-5
word is the parity word of the orbit of −1 (T(−1) = −1), and my recursion
gives C_5 = 211 = 3^5 − 2^5 = D exactly, so ν = −C_p/D = −1 with
truncations 2^N − 1 (all 1-bits) — Claim 9's negative-fixed-point sign
argument confirmed on an independent witness. (3) Hand-walks of the
load-bearing steps: (TB)'s two-line unit computation (D ≡ −ε3^K, D^{−1} ≡
−ε3^{−K}, X·D^{−1} ≡ −C_A 3^{−O_A} ≡ R_A — L601's own definition times a
unit); (a) 2^A a unit mod odd D; (b) v_2(m2^A/D) ≥ A; (d) 0 < D < 2^A at
the checked rungs; Claim 10's conductor congruence 2^{A_p} ≡ 3^{K_p}
(mod D_p) (definitional) and both fan-mode substitutions. (4)
Statement-strength spot-check of the staged filing surfaces: all three
new lead pages carry tier 0 throughout, (g) explicitly conditional on
L601's positionality inventory, the band-run all-j extension explicitly
conditional on the classical convergent estimate, the classical-contact
embargo verbatim, no walling language, no roadmap pointer, mint block
untouched. (5) The K1 census representative-dependence (RESOLVE's
four-convention re-count: 327/435/388/334, failing-pair sets differing)
verified as RECORDED on the staged route page — the census is quoted only
as "≥ 327/704 under the recorded phase representatives"; the kill witness
is convention-stable.

Chain provenance: ATTACK (serving model NOT VERIFIED from the step row —
field absent, not contradicted; operator note, fourth consecutive
iteration), CONVERGE (opus-5, matches pin), RESOLVE (fable-5, matches
pin); all three records stamped 5.10. The 66-check CONVERGE evidence leg
re-ran byte-verified at RESOLVE with 8/8 mutants killed; my fresh
implementation makes the fifth seat on the core arithmetic.

**Known limits carried honestly (not defects):** everything files tier 0
— the mathematical inputs of Lemma 0/1 and Claim 9(1)–(3) are classical
prior art (Terras/Everett/Lagarias/Bernstein), stated on the pages with
the embargo; (g) is conditional on L601 (tier 0); the band-run all-j
extension is conditional on the classical convergent estimate; the
drifted floors are conditional on the actual drifted minimum μ, which
nothing controls; the NOT-VERIFIED artifacts read-back leg of
`adversarial_audit.py` stays not verified (repair named, not applied);
K3 kills only its stated normalization (transcription caveat kept);
nothing here proves L527, closes L568, or moves a tier.

**Audited-state fingerprint (addendum, computed after all writes —
filings, L586 row edit, memory fold, calibration, plan post-mortem):**
`d61d981fb489ba92565982248e980dac67741916`, from the worktree root,
exact command as run (NODE_DIR exported inline per the 5.1 precedent so
the re-run is environment-independent):

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.11 — 2026-07-30T15:42:41Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.11`;
`tmp/converge/CONVERGENCE.md` line 1 = `5.11`, model stamp claude-opus-5
matching the deployed `steps/04-CONVERGE.md` pin; `tmp/resolve/RESOLUTION.md`
line 1 = `5.11`, model stamp claude-fable-5 matching the `steps/05-RESOLVE.md`
pin. All three are audit subjects; both promote/ trees in scope.

**Central claim audited:** the FLOOR-branch kill composite as staged for
filing (`tmp/resolve/promote/tail_fed_floor_instrument/`) — the iteration's
load-bearing result: (i) the FLOOR word law is exactly Archimedean
convergence of the Bernstein series whose 2-adic limit is −ν(w) (the
identity itself DOWNGRADED to already-filed prior art on
`phi_conjugacy_dictionary` — Bernstein 1994 / Bernstein–Lagarias 1996 (1.6);
new content is only the Archimedean reading + real ⟹ DIV*); (ii) the law is
nonvacuous inside DIV*∧H1 (the exact aperiodic critical pair w_1/w_2 with
G_i = ⌊log₂(3^{D_i}/(2^{D_i}(i+2)^c))⌋ + c straddling the convergence
boundary); (iii) the complete-prefix washout — {H1 ∧ B_R<∞} is nonempty and
finite-change invariant, so with the dichotomy's Lemma 1 every finite-rung
census stays exactly uniform (sheet counts 236 at (8,5), 249,944 at
(19,12)); (iv) the price — (F-TIF) is equivalent to L527 in truth value,
strictly stronger as a hypothesis, invisible at every finite rung
(conditional on L601 t0; L683 t1 through the Abel–Dini route); (v) the
obstruction record — the pinch is Diophantine-free at BOTH places (real:
partial sums have exact denominator 3^{p+1} and tail·q_p ≥ 2^{p+1}/3 → ∞;
2-adic: the proximity data is the Terras bijection, one prefix per target),
so any surviving comparison must constrain word grammar, never magnitudes.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) every load-bearing step re-derived by
my own hand — the (FT) regrouping from L601's S_N (O_{e_p+1} = p+1 exactly);
the DIV* leg's interval minima P_{e_{p+1}} = 1/(3t_{p+1}); the (RB) bracket
as the mantissa identity Q_i/2^{⌊log₂Q_i⌋} ∈ [1,2) rescaled; the run-i
series contribution (1/R_i)Σ_{q<d_i}(2/3)^q ∈ [1/R_i, 3/R_i); the washout
surjection (finite-change invariance × Lemma 1 — the grafted word's late
terms scale by one fixed 3-power); both legs of (VI) including the
terminating-tape contradiction ν(w) = n ∈ Z_{>0}; (VII)'s error-equals-tail
step (positive-term series) and the margin identity 2^{p+1}·3^p = 6^{p+1}/3
(RESOLVE's fix of CONVERGE's understated constant — confirmed correct);
(VII′)'s n ≡ R_A (mod 2^A) reading. (2) One computation re-run fresh with
my own implementation written from raw definitions
(`tmp/review/rerun_5_11/review_audit.py` — a SIXTH implementation, importing
nothing from any seat's code), judged on printed output: 35/35 checks —
the Terras/L601 identity 2^40 | n·3^O + C on four real orbits; Lemma 0's
bijection EXHAUSTIVE at both A=8 and A=19 (my own 524,288-seed walk); both
census headline numbers by independent modular arithmetic (order of 2 mod
7153 = 1705, sheet 3410, heavy classes 2119, count 3410·73 + 1014 =
249,944; and 236 at (8,5)); G_0 = 0, 1 ≤ g_i ≤ d_i, (RB), and both
sandwiches exact for i < 60 at both c; N3's exact denominators and margin
constant; N5's uniqueness for all n ∈ [1,300); the twin control (ν closed
form exactly 5·(1−(8/9)^200) at truncation, plus-cycle −5→−7→−10, twin
5→7→10). Sentinel `REVIEW_5_11_AUDIT_ALL_CHECKS_PASS`, exit 0. (3) The
prior-art downgrade confirmed against the live `phi_conjugacy_dictionary`
page read this step (Bernstein 1994 / Bernstein–Lagarias 1996 (1.6),
hashed primaries). (4) Statement-strength check of the staged page: tier 0
throughout, no mint, no door edit, no roadmap pointer, L683 cited t1,
L601/L577 t0 with conditionality carried, nothing consumes L580 (the
clouded row), the three-clause price present verbatim, the (VIII) height-race
clause labeled prose judgment, the beatty coordinate match explicitly
not-claimed. (5) My strongest attacks — a hidden float in the critical-pair
floor computation (closed: the staged drivers use integer bit-length
comparisons; my own exact floor_log2 agrees at every i < 61), an H1 failure
on the grafted words (closed: grafting replaces, never inserts — anchors
past A untouched, eventual quantifier), the backward leg needing H1 on the
counterexample word (closed: carried as L601-conditional, stated on the
page), vacuity of the discrimination (closed: w_1 and w_2 both inhabit
aperiodic DIV*∧H1, straddling) — all fail against the written argument.

Chain provenance: ATTACK (pin gpt-5.6-sol; step row 1281 exit 0, $6.87,
empty metadata — **pin + NOT VERIFIED** per the standing attribution rule,
fifth consecutive iteration), CONVERGE (claude-opus-5, matches pin),
RESOLVE (claude-fable-5, matches pin); all three records stamped 5.11. The
six drivers ran byte-verified under CONVERGE (3 attack drivers) and RESOLVE
(all six, digest-proved copies, byte-identical result artifacts); my fresh
implementation makes the sixth seat-independent pass on the core arithmetic.

Secondary claims spot-checked, none refuted: CONVERGE's Claim-1 downgrade
(prior art) ADOPTED and verified live; its framing disagreement on Claim 4
("equivalent, not a reduction" → the three-clause price) ENDORSED — the
staged page carries all three clauses; RESOLVE's five ruling-(iv) repairs
verified as content-preserving (NOTE lines backed by real checks beside
them; floors 38/11 match the page's Evidence section); the 11-vs-14 check
count discrepancy resolved as stale prose (cosmetic); N2e's improvement
correctly described (L325 itself is t1 — the old route was lawful, the new
one shorter). The mutation-scratch hygiene fix (system temp dir) honors the
5.10 evidence-hygiene rule structurally.

**Verdict scope note:** SURVIVED covers the staged tier-0 filing and its
labels (candidate proofs, one conditional, one labeled prose judgment; no
tier above 0 anywhere). The plan's done-condition lands at the (dead) horn —
a route matured to dead-with-obstruction with the obstruction quantitative —
which counts toward the maturation measure. Nothing here proves L527,
prices the anchor/grammar branch of (f), or moves a tier.

**Wrap-up record (movement two, same seat):** the lead filed whole from
`tmp/resolve/promote/` (one cp: page + evidence home with 7 scripts +
courtesy output snapshot, mutant-free) at
`math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/`;
evidence re-run green from the tracked home (218/285/38/11/6, RESULT PASS,
exit 0); the (f) cross-reference line added on `tape_weld_dichotomy` (this
seat's pen, per the staging notes); the doctrine candidate STAGED in
`wiki/canon_friction.md` (twin-transportability rejection rule, (g) cited
as in-class exemplar — root E9673EEF item 3 discharged); two over-length
descs shortened at this seat (content unchanged). Full gates green: `tools
ledger --check` current, `wiki update/lint` clean on math/wiki/memory
(math 159 notes, all pre-existing classes), `tools reflint` clean,
`test.sh` exit 0 (known warn-only ROUND-DOWN note on L563), `lint.sh`
exit 0. NO mint (L668–L682 intact), no door walled, no roadmap pointer,
no tier asserted above 0 anywhere in the filed surface. Calibration row +
process_notes fold + plan post-mortem on disk.

**Audited-state fingerprint (addendum, computed after all writes —
filing, (f) cross-reference, doctrine staging, desc repairs, memory fold,
calibration, post-mortem):**
token `a613de0aed1ae887083683a092e2e9d041140eab`, from the worktree root,
exact command as run (NODE_DIR exported inline per the 5.1 precedent so
the re-run is environment-independent):

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.12 — 2026-07-30T18:17:13Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.12`;
`tmp/converge/CONVERGENCE.md` line 1 = `5.12`, model stamp claude-opus-5
matching the deployed `steps/04-CONVERGE.md` pin; `tmp/resolve/RESOLUTION.md`
line 1 = `5.12`, model stamp claude-fable-5 matching the `steps/05-RESOLVE.md`
pin. All three are audit subjects; the final staging is RESOLVE's
`tmp/resolve/promote/staged/` (ten files; delta vs the attack's staging is
three lot-A files, the C1 cap-relativity fold — containment proved upstream).

**Central claim audited:** the final three-lot repair staging — the
load-bearing composite this iteration's booked debt rests on: (i) lot B's corrected
direction law (the universal-companion equivalence `A ∪ {COL} ⊨ Q ⟺ every
companion M ⊨ A ∧ ¬Q has M ⊨ ¬COL`, pointwise contraposition, no completeness
theorem; the old some-companion "exactly when" necessity killed by a concrete
two-valuation countermodel) with the five-row Type-C classification (L26/L27,
L38/L62, L167, L175, L19) and L5/L118 re-typed Type-R on their inhabited
domains; (ii) lot A's 36-cell beta-reentry inventory now DEFINED (tuple
domain, two strict guards, displayed congruence), quoted cap-relative, with
the cap-robust survivor (zero current-beta-0 cells at every cap 8–40) carrying
the conclusion; (iii) the seven complete conductor/prime/order/phase
certificates (`phase_orders.py`) closing both pages' false reproducibility
sentences; (iv) lot C's three-way coverage split with explicit denial.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the direction law re-derived by my own
hand, both directions, edge cases (`A ⊨ Q` vacuous-companions; `A ∪ {COL}`
inconsistent) included; the countermodel checked by hand (`M` upgrades, `N`
witnesses non-consequence); the free-bridge proposition walked (soundness
only). (2) One computation re-run fresh with my own implementation written
from the staged page's stated rule (`tmp/review/rerun_5_12/review_census.py`
— a FIFTH implementation, direct `pow(x,-1,m)` inverse route, importing
nothing from any seat's code), judged on printed output: cap-32 census
`(2,0,0,0,0,0,34)`, total 36, zero beta=0 cells; pair-1 cell set equal to my
own hand derivation at (5,3)→(8,5) (beta=1 only, sigma'=−sigma, congruence
walked mod 5 by hand); pair-7 degeneracy structure (sigma'=−sigma, q=0,
beta'=beta−53, beta exactly 53..69); both structural identities (D_pp=1,
e'=−1 at the seed pair; e' = +D_pp identically at the last pair); cap-sweep
endpoints 74 (cap 8, 3 pairs inhabited) and 26 (cap 40, 2 pairs) — sentinel
`REVIEW_5_12_CENSUS_ALL_CHECKS_PASS`, exit 0. (3) The staged phase-order leg
re-run fresh to my own output dir: all seven PASS rows, factors/orders/phases
byte-matching CONVERGE's V7 table through the 40432553845953101497907-row.
(4) Fence greps at this seat: staged lot B `seven` = 0, `empty codomain` = 0;
staged `main.py` float-sqrt = 0; zero held-mint ids (L668–L682) anywhere in
the staged tree; all three staged pages carry grading folds citing pin
d6730a83. (5) `git apply --check --whitespace=error-all FINAL.patch` clean
against live HEAD `84404add`; the four-mutant audit re-run at this seat —
`VERDICT PASS`, every mutant exit 1. (6) L5/L118 inhabitation read live from
`math/lemmas.md` at this iteration's PLAN and re-confirmed in the staged
Type-R paragraph — the re-typing quotes the rows' own existence clauses.

Secondary claims spot-checked, none refuted: CONVERGE's V6(a)/(b)
qualifications (cap-dependence; both inhabited pairs are structural
degeneracies — my own run reproduces both, and the staged page carries the
cap-relative quote per its own K1-census discipline); V15's DOWNGRADE of the
attack's triage disposition (the orbit-grade four-point theorem is NOT a
duplicate of live Fence 1 — confirmed by RESOLVE against the live lead's own
named fifth reopening condition, adopted at that reading); the L175
plan-discrepancy note (live row reads TIER 2 with Lean pin, plan §1 said
tier 1 — harmless here, an emptiness row at either tier; recorded as a plan
reading miss, graded in the post-mortem). CONVERGE's new work (Theorem T /
T′ / Corollary G, bounded-microcode masking on the foreign minimal_gap_object
lead) is carried at `[Candidate proof]`/tier 0, probes re-run green upstream
with fault twins — NOT audited to filing grade at this seat and NOT filed
this iteration: the plan's fence bans foreign-page edits, so the routing
holds for 5.13 (draft digest 05f6ecc2… pinned in RESOLUTION §4). Both
CONVERGE and RESOLVE flag anti-inflation: sign-blind, twin-stable, no
Collatz consequence — no breakthrough radio fires, and I concur after the
creature-test re-read.

Chain provenance: ATTACK (step row exit 0, $23.06, duration 3046s; serving
model NOT VERIFIED — the activity schema carries no model column and
config.json reads `agent: claude, model: null` (inherit); recorded per the
standing attribution rule, sixth consecutive iteration), CONVERGE
(claude-opus-5, matches pin; third implementation + cap sweep + three
manifest re-checks), RESOLVE (claude-fable-5, matches pin; fourth
implementation + 16 re-runs + the two full-depth walks). My fresh census
implementation makes the FIFTH seat-independent pass on the inventory
arithmetic and the third on the phase certificates.

**Known limits carried honestly (not defects):** everything staged is tier-0
author repair work — refuted-as-stated pages repaired by their author await
the post-repair verify wave before any verify-gated mint fires (mint map:
L668–L682 intact, gate unchanged); the beta/phase results are finite
seven-pair certificates, no all-rung theorem and no (MISSING) bound; the
direction law is textbook contraposition, corrective value only (novelty
recorded, not credited); the one blocker is the FOREIGN display-gate offense
`math/g0_cycles/L371_t_equals_f/routes/beatty_ballot_rigidity/_index.md:108`
(live `tools display-gate` exit 1, exactly one offense tree-wide, page
g0.scout-authored — root radioed 9C5D107B; no one in this subtree edits it,
per the 5.9 waiver precedent) — the full battery is recorded against that
sole pre-existing failure.

**Wrap-up record (movement two, same seat):** the ten-file repair filed by
one `git apply` of RESOLVE's pre-verified FINAL.patch (filed bytes proved
byte-identical to the audited staging, per-file cmp); `wiki update --path
math` regenerated the L315 leads/_index link row; every touched leg re-run
green from its tracked home at this seat (beta_reentry with cap sweep,
phase_orders, lot B main.py, lot A 68-check main.py under PYTHONPATH=$PWD,
lot C main.py); four-mutant audit VERDICT PASS. Gates: wiki update/lint
clean ×3 roots + memory (two mechanical repairs at this seat: one hyphen
dangle in this entry, one path-only continuation line in PREPARE's census
fold — the known 5.8 canon hazard), `tools ledger --check` current, `tools
reflint` clean, `lint.sh` exit 0; **`test.sh` exit 1 on exactly the one
FOREIGN pre-existing display offense (L371:108, root radioed 9C5D107B) —
zero offenses from this filing, recorded as the sole battery failure.**
Canon addition (`wiki/canon_friction.md`): the duplicate-disposition rule
(a "stronger fence covers this" disposition names the implication direction
and witness, or records incomparability). CONVERGE's T/T′/G draft HELD
unfiled (foreign lead; routing 5.13). NO mint (L668–L682 intact), no door
walled, no tier asserted above 0 anywhere in the filed surface. Calibration
row + process_notes fold + plan post-mortem on disk.

**Audited-state fingerprint (addendum, computed after ALL writes — filing,
link row, memory fold, calibration, canon entry, post-mortem, lint
repairs):** token `ae48d8b8939fae66ee685cf40cdff886d090c413`, from the
worktree root, exact command as run (NODE_DIR exported inline per the 5.1
precedent so the re-run is environment-independent):

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.13 (REVIEW audit, 2026-07-30)

Model stamp: Claude Fable 5 (`claude-fable-5`), the REVIEW seat.
Timestamp: 2026-07-30T21:17:38Z. Iteration label: 5.13.

**Central claim audited:** the §11a band-sign correction package on
`tape_weld_dichotomy` — the band-run section's sheet attribution is
backwards (the governing ⟨2⟩-orbit is that of −X̂, so the sheets swap
wherever −1 ∉ ⟨2⟩ mod D), the exhaustive (19,12) census of all-zero-band
prefixes splits 0 in ⟨2⟩ / 182 in −⟨2⟩ / 74 non-unit, and THEOREM (band
vacuity) reclassifies the band route from reduction to restatement of
L527. Chosen as central because it corrects a fragment BOTH the
independent weld steward and this iteration's repair retained, and it is
the walling-grade brick downstream work will lean on.

**Verdict: SURVIVED** — not refuted by this pass. My refutation attempt
(`tmp/review/audit_band_sign.py`, my own arithmetic from the stated rules
— exact T-simulation for the witness words, my own orbit/order/factoring
code, the D·x mod 2^A transcription verified against both witness rows):
26/26 facts confirmed by printed output produced at this seat — ord_D(2)
= 1705 odd with −1 ∉ ⟨2⟩ (min orbit(−1) = 11); both witness words
reproduced from raw simulation; observed band bits agree with the −X̂
orbit reading and contradict the X̂ reading in BOTH columns; census
exactly 0/182/74/0 (no other-unit hits); Lemma 2's cycle law exact on 12
exhaustive residues at D=13 and 11 sampled at D=7153; the 4/7 pre-period
countermodel (justifying RESOLVE's periodic-part scoping) reproduced;
the Theorem F freedom instance realizes the w₀ predicate on all 256
prefixes at (8,5). One initial mismatch was MY check's convention
(excluding r=0 gives 1705); the staged page's 1706/7153 is correct under
the all-residues convention (r=0 is a trivially unforced integer tape) —
re-verified inclusive: 1706 exactly. Concrete reason for SURVIVED: the
correction's decisive content is settled by direct measurement my own
code reproduces, independent of Lemma 2.

Records: all three current (5.13 first lines); CONVERGE stamp
claude-opus-5 = pin, RESOLVE stamp claude-fable-5 = pin. No record
failures. RESOLUTION spot-check: its §2 B4/B5 ground-truth verdict
re-run fresh by this seat's own implementation — matches line for line.

**Audited-state fingerprint (addendum, computed after ALL writes —
patch filing, hygiene repair, link rows, memory fold, calibration,
post-mortem, lint repairs):** token
`d220b6a86f29fed192cba616d4c93bea49f432fd`, from the worktree root,
exact command as run (NODE_DIR exported inline so the re-run is
environment-independent):

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.14 (REVIEW audit, 2026-07-30)

Model stamp: Claude Fable 5 (`claude-fable-5`), the REVIEW seat.
Timestamp: 2026-07-30T23:39:20Z. Iteration label: 5.14.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.14`;
`tmp/converge/CONVERGENCE.md` line 1 = `5.14`, model stamp claude-opus-5
matching the deployed `steps/04-CONVERGE.md` pin; `tmp/resolve/RESOLUTION.md`
line 1 = `5.14`, model stamp claude-fable-5 matching the `steps/05-RESOLVE.md`
pin. All three are audit subjects; no record failures.

**Central claim audited:** the pass's lead finding as staged for filing
(`tmp/resolve/staged/.../all_low_endpoint_transport/`) — the chain Theorem 1
(all-low endpoint: `0 ≤ a_N < A_N` at every prefix, so the cylinder endpoint
is always the conductor-canonical low representative) → Lemma 2 (the exact
anchor↔tape dictionary: `2^{d_0}r̄_N − 1 = R_{n_N+d_N}` and
`x_{n_N+d_N} + 1 = 3^{d_N}a^a_N`) → Theorem 3 (`a^a_N ≤ P^a_N`: the
transfer's high-lift branch confined to the single boundary value) →
Theorem 4 (the boundary law: `a^a_N = P^a_N` forces
`2·3^{d_{N−1}−1} | g_{N−1}`, hence `g_{N−1}` EVEN, via L582(ii)) →
Corollary 5 (on every word inside `band_to_digit_transfer`'s own `g`-odd
scope fence, the high-lift branch of its dichotomy (C) is EMPTY), plus
Theorem D (`bit_N(ν(w)) = (a_N + ω_N) mod 2`, the moving-modulus extension
of that page's fixed-modulus long division). Chosen because it is what the
prio-7 radios already told g2p and the root, and what downstream re-scoping
of the transfer lead would lean on.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the whole chain re-derived by my own
algebra — Theorem 1's induction in both branches (`e_N ∈ {a_N, a_N+A_N}`,
parity selection by odd `A_N`, `(3(2A_N−1)+1)/2 = 3A_N−1 < A_{N+1}`); the
deficit dynamics (high lift `δ ↦ (3δ−1)/2`, low lift
`δ ↦ (3A+3δ−1)/2 ≥ 3`, so `δ = 1` propagates backwards through a one-run);
the one-run cylinder law `C_{s+d} = 3^dC_s + 2^s(3^d−2^d)` re-summed and
`2^{−d}(3^d−2^d) ≡ −1 (mod 3^d)` checked; Theorem 3's integrality pinch
(`a^a_N < P^a_N + 3^{−d_N}` ⟹ `≤ P^a_N`); Theorem 4's backward zero-run
transport (`a ↦ a·2^{−1} (mod A)`, `A` fixed) and the L582(ii) order
argument; Theorem D's parity selection; the moduli match
`H_N + d_0 = n_N + d_N` re-derived from the recursion. No gap found. (2) One
computation re-run fresh with my own output path, judged on printed output:
the staged `evidence/main.py` → `checks=17 failures=0 words=8190
stage_cases=54486 boundary=4974`, all four mutation classes firing — matching
MAP.md's recorded close. (3) An independent checker written at this seat from
the stated rules alone (`tmp/review/audit_5_14/review_audit.py` — brute-force
realization by exhaustive seed search, endpoints by honest T-orbits, anchor
recursion rebuilt from the transfer page's displayed recurrences, nothing
imported from any seat's code): 8/8 PASS — T1 exhaustive on all words of
length ≤ 10; the dictionary, T3, and T4's divisibility on an independent
census (111 boundary cases, 0 violations, 0 odd-`g` boundary cases); both
named witnesses reproduced (`d=(1,1), g=(2)`: `a=P=3` with `3|C`, outside
scope exactly as T4 predicts; `d=(1,1,1), g=(1,2)` stage 2: divisibility
without boundary — the converse-false witness); Theorem D on 200 random
64-letter words with the grown residue cross-checked against brute force.
(4) Fence greps on the staged surface: zero held-mint ids (L668–L682), tier
language only on cited rows at their live tiers (L582/L260 tier 1 read live
by RESOLVE and re-checked), own claims `candidate proof`/tier 0 throughout,
`status: open`, no walling, no roadmap pointer; the staged demand-law edit is
ONE pure-insertion paragraph anchored after the Aiming section's final
sentence — exactly the plan §4 licensed edit. (5) The route disposition
checked against the live pages: the pose's `carry_corridor_split` is
correctly NOT filed — `tail_fed_floor_instrument` §2(IV) carries the exact
critical pair (both carry halves inhabited inside `DIV* ∧ H1`), §1(III)
carries Lemma 3 verbatim from L683 (tier 1), §4(VI) prices the bounded half;
CONVERGE's rename-of-live-lane verdict and RESOLVE's dead-route record are
the corpus-law disposition (sharpen/cross-reference, never duplicate).

Secondary claims spot-checked, none refuted: Theorem A's
statement-minimality rider (H1 never used, DIV* only against `r = 0`) —
confirmed by my own read of the proof; the H1-blindness finding (§5.1) and
its consequence (the lane is an L529-lane fact; an instrument aspiring to
L527 must consume H1) — walked and adopted; the L63 index transport
(`p_N = N + O_N`) novelty miss against `dissipative_skew_product_frame`'s
filed dictionary — verified on the live page, recorded as ATTACK's sweep
miss (the object-term rule fired one seat late again); the T4-converse-false
census (RESOLVE's own new result, smallest witness re-verified by my own
arithmetic above); the stale L585–L586 mint-block correction (both ids
consumed on the live ledger by other areas' filings — matches this node's
own mint map, which has carried them SPENT since 5.5).

Chain provenance: ATTACK (step row 1677 exit 0, $9.36, duration 2190s; the
activity schema carries no model column — pin gpt-5.6-sol, **pin + NOT
VERIFIED**, eighth consecutive, per the standing attribution rule), CONVERGE
(claude-opus-5, matches pin; byte-exact driver re-runs + independent
harness + the T2/T3/T4/D results themselves), RESOLVE (claude-fable-5,
matches pin; full-depth walk + wider census 54,486 stage-cases + the
converse-false witness + byte-ready staging). My fresh re-run and
independent checker make the third and fourth seat-independent passes on the
staged evidence.

**Verdict scope note:** SURVIVED covers the staged tier-0 filings and their
labels. The iteration's posed route (`carry_corridor_split`) died honestly as
a duplicate — that death is part of what survived: the record correctly
files the increments and the cross-reference, not the duplicate lead.

**Wrap-up record (movement two, same seat):** filed from RESOLVE's staging —
the `all_low_endpoint_transport` lead (page + evidence, 4 files; evidence
re-run green from the tracked home, results.json byte-equal to the staging
run) and the demand-law Aiming cross-reference (one pure-insertion paragraph
via `git apply`, filed bytes byte-equal to the audited staging); leads-index
link row regenerated (`wiki update`, row matches RESOLVE's generated
reference). The posed `carry_corridor_split` lead NOT filed (duplicate;
CONVERGE §4 mandate — the modified-form execution). REVIEW's own repairs:
the weld `evidence/output/` snapshot refreshed whole from one coherent green
run (was stale pre-5.13-correction + missing two logs; 41/41, five logs +
results.json — the weld steward pins on these bytes at MANAGE); the
`repair_output/` runtime deposit pruned TWICE (once from my run, once from
the battery's — structural fix named in the fold). Full gate battery ALL
GREEN exit 0 (first since 5.11 — the foreign L371:108 offense repaired
upstream); eight corpus-wide stale snapshots refreshed green by the
battery's leg re-runs, kept after per-file green verification; battery
runtime deposits swept. `tools ledger --check` current, `tools reflint`
clean, math lint clean (268 notes, pre-existing), memory lint clean (1
pre-existing note), lint.sh exit 0. NO mint (L668–L682 intact; L585–L586
confirmed consumed/stale per RESOLVE §3.1). No door walled, no roadmap
pointer, no tier above 0 in the filed surface. Calibration row +
process_notes fold + plan post-mortem on disk.

**Audited-state fingerprint (addendum, computed after ALL writes — filings,
weld snapshot refresh, battery refreshes + sweep, memory fold, calibration,
post-mortem, this wrap-up record):** token
`4fa2a366fe958e9112eff63f9ed2eeac351c884f`, from the worktree root, exact
command as run (NODE_DIR exported inline so the re-run is
environment-independent):

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.15 — 2026-07-31T02:19:49Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.15`;
`tmp/converge/CONVERGENCE.md` line 1 = `5.15`, model stamp claude-opus-5
matching the deployed `steps/04-CONVERGE.md` pin; `tmp/resolve/RESOLUTION.md`
line 1 = `5.15`, model stamp claude-fable-5 matching the `steps/05-RESOLVE.md`
pin. All three are audit subjects.

**Central claim audited:** the third repair wave's composite as staged for
filing (`tmp/resolve/staged/` per `promote/FILING_MAP.md`) — the two
load-bearing legs everything else leans on: (1) the E1 sparse `110/101`
Liouville witness (the iteration's lead finding): a valid parity word with
strictly increasing exponents whose every natural partial sum obeys (VII)'s
poor-quality bound while its real Bernstein value is a Liouville number via
eventually-periodic-tail approximants `r_j` with exact reduced denominators
`q_j = 9^{M_j+1}` — refuting the tail_fed_floor_instrument page's unfenced
universal ("the real place supplies convergence and zero Diophantine
quality", for any word whatever) and its "close the approximation-quality
route at both places" branch obituary, licensing the Lot E re-scope; and
(2) the corrected turn equality (the Lot D repair):
`2^{−Δ} ≡ 3^{−(m+1)K_p} 2^R (mod D_p)` at every turn, the filed display
false by exactly a spurious `3^S` factor.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the witness's every load-bearing step
re-derived by my own algebra — the block structure (two ones per 3-bit block,
so the one-index `p` is block-determined and only `e_p` shifts), the periodic
control `110^∞ ↦ 5` (per-block contribution `(8/9)^m·(5/9)`, geometric sum),
the `+(2/9)(8/9)^M` increment of a `101` block, the exact reduced denominator
(numerator `≡ 2·8^{M_j} ≢ 0 mod 3`, all other terms divisible by 3), the
tail bracket `0 < B − r_j ≤ 2(8/9)^{M_{j+1}}` from strictly increasing `M_h`,
the Liouville inequality's coefficient argument (`⌊M_{j+1}/6⌋ ≥ 16(j+1)M_j`
from `M_{j+1} = 100(j+1)M_j` with `(j+1)M_j ≥ 2`; then
`1 + 4j − M_j(12j+16) ≤ −15 − 8j < 0`, the `M_j`-coefficient negative), and
the closing irrationality step (`|B − r_j| ≥ 1/(b·q_j)` against `q_j^{−j}`
forces `b > q_j^{j−1} → ∞`). (2) The (VII)-antecedent leg checked
independently: `N_p ≡ 2^{e_p} ≢ 0 (mod 3)` makes `3^{p+1}` the exact reduced
denominator, and `e_{p+1} ≥ p+1` gives `T_p·q_p ≥ 2^{p+1}/3 → ∞` — so the
witness genuinely separates partial-sum quality from limit quality. (3) The
corrected turn equality walked by my own hand: `Δ = (m+1)A_p − R` from the
turn relation `u + r = m·v`, then `2^{−Δ} = 2^R·2^{−(m+1)A_p} ≡
2^R·3^{−(m+1)K_p}` by the definitional conductor congruence
`2^{A_p} ≡ 3^{K_p} (mod D_p)` — one line; the filed display differs by
exactly `3^S`, so the mod-13 pass is the accident `3^3 = 27 ≡ 1 (mod 13)`.
(4) One computation re-run fresh by me with my own output path, judged on
printed output: `tmp/attack/liouville_witness.py` (digest `aa043760…`
matching the recorded manifest) → `tmp/review_5_15/liouville_witness.review.log`
— 205 blocks validated, 409 partial sums exact, both j = 1,2 Liouville
bounds verified by exact integer cross-multiplication (including the
60000-bit case), `E1_RESULT=REPRODUCED`, `RESULT=PASS`. (5) The defender's
narrow reading (CONVERGE §2 E1) checked and concurred: even read narrowly,
the unqualified "zero Diophantine quality" clause is false for this word and
the obituary's universal closure is unestablished — the refutation stands on
what the page asserts and uses. (6) The chain's three-implementation
provenance verified from the records: attack (extended-Euclid), CONVERGE
(`pow(x,-1,m)`), RESOLVE (inverse-free multiplied-through, 90/90) — and
RESOLVE's four byte-identical digest-verified re-runs; this pass's fresh
witness run makes the fourth seat on the lead evidence.

Secondary claims spot-checked, none refuted: A1 (advertised `i ≤ 40,
j ≤ 4000` vs executed `i ≤ 30, j ≤ ⌊log₂D⌋` — read from the tracked page
`:454-456` and `loss_law.py:160-166` at this seat during the staged-diff
review); A3's structural sharpening (`F·D_p = D` requires `D_p | D`, against
`gcd(D_p,D)=1, D_p>1` — trivially correct by my own reading); CONVERGE's
item-10 DOWNGRADE (sweep incompleteness) adopted and independently
corroborated by RESOLVE's wider sweep finding two further consumer families;
the fence ruling ((VII″) staged, not filed) checked against the plan's
fence text and CONCURRED — adjudication recorded in the post-mortem.

Chain provenance: ATTACK (pin gpt-5.6-sol; no served-model field in the
step row — **pin + NOT VERIFIED** per the standing attribution rule),
CONVERGE (claude-opus-5, matches pin), RESOLVE (claude-fable-5, matches
pin); all three records stamped 5.15.

**Wrap-up record (movement two, same seat):** filings executed whole from
RESOLVE's byte-ready staging per `promote/FILING_MAP.md` — 13 files (10
edited + 3 new evidence drivers) copied byte-identical to their tracked
homes across the four lot pages; Lot E `evidence/output/` regenerated at
the tracked home (six checkers, RESULT PASS, zero dead-universal strings
outside the lawful quotation/owner's-grade/foreign-flag sites); all four
transport legs re-run green from tracked homes at this seat
(ROUTE_EVIDENCE_ALL_CHECKS_PASS, RESULT PASS 5/5 incl. new N2(i-b),
DENOMINATOR_CENSUS_PASS 1,580,062/0, FLOOR_CLOSED_FORM_PASS 43/43); two
generated index rows regenerated via `wiki update --path math`; one
hyphen-dangle wrap in the staged Lot E page repaired at this seat (content
unchanged). Fence ruling ADJUDICATED: concur with RESOLVE's strict reading
— (VII″) + the route-pricing sketch are NOT filed (plan fence: new
instrument-grade content waits); staged complete as the 5.16 pose
candidate. NO mint (L585–L586 intact); no walling; no tier above 0; B/C
records carry exactly "one independent adversarial cycle." Full gate
battery ALL GREEN exit 0 (foreground-equivalent, log
`tmp/review_5_15/battery.log`); `tools ledger --check` current; `tools
reflint` clean; `lint.sh` clean after one memory list-hazard repair (the
5.8 path-only-line pattern, fourth instance). Memory fold + calibration
row + post-mortem on the plan all landed before the token.

**Fingerprint addendum (computed after all writes, 2026-07-31T02:39Z; the
mid-iteration FILING COMMIT lands immediately AFTER this token per the
5.5/5.6 precedent — a later re-run of the command hashes an emptied
surface by design; the filing commit hash is recorded beside the outbox
line and in MANAGE's steward pin):** token
`1a51384d05a9b04cb1647934f2613d267a9c56ad`, from the worktree root, exact
command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.16 — 2026-07-31T05:59:53Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.16`;
`tmp/converge/CONVERGENCE.md` line 1 = `5.16`, model stamp claude-opus-5
matching the deployed `steps/04-CONVERGE.md` pin; `tmp/resolve/RESOLUTION.md`
line 1 = `5.16`, model stamp claude-fable-5 matching the `steps/05-RESOLVE.md`
pin. All three are audit subjects.

**Central claim audited:** the (VII‴) growing-run compression counterexample
with the (IX) compression-law package as staged
(`tmp/resolve/promote/stage/`, tail_fed page) — the iteration's lead result,
which REVERSES the plan's posed closure: the literal truncate-and-periodize
closure (μ ≤ 0.369 for all growing-run words) is FALSE, witnessed by
`w = A_2^{N_2}A_3^{N_3}…` with `A_j = 1^{2j}0^j`, `N_j = 12·H_j` — both run
lengths tend to infinity, the word sits in the page's `DIV* ∧ H1 ∧ FLOOR`
class, and its own truncate-and-periodize approximants `v_j` give
`0 < r_j − B(w) < 4ρ_j^{N_j} < q_j^{−j}`, so B(w) is Liouville; the route
then reorganizes to the compression coordinate κ(v) = (P+1)/H(v) — both
known Liouville witnesses are unbounded-κ witnesses, the carry-bounding
sub-route retires as a theorem ((IX)(e): −k_p = R_{p+1}T_p diverges on the
critical band), the absolute-value sub-route retires as a theorem ((IX)(f):
triangle route unsatisfiable iff Δ ≤ 2, where both witnesses sit), and the
sole remaining obligation is the sign-structure tail bound named by (IX)(d)
(conditional, mixed-plateau hypothesis per RESOLVE's non-vacuity re-scope).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the counterexample's load-bearing
algebra re-derived by my own hand — the block map B(A_j z) = a_j + ρ_j B(z)
with a_j = 1−(4/9)^j (geometric sum of A_j's own 2j ones) and ρ_j = (8/9)^j
(the 2^{3j}/3^{2j} re-scale); the fixed points F_2 = 65/17,
F_3 = 665/217 = 95/31, F_4 = 6305/2465 = 1261/493 (my unreduced forms match
the driver's reduced ones); the denominator bound q_j | 3^{h_j}(3^{2j}−2^{3j})
< 3^{H_j}; the display constant c = 3(8/9)^{12} = 2^36/3^23 ≈ 0.7300 < 3/4
with 4c^8 < 1 at jH_j ≥ 8 (j = 2: H_2 = 4, jH = 8); the recurrence
h_3 = 0 + 4·48 = 192, h_4 = 192 + 6·2376 = 14448; the defeating mechanism
named exactly (the sketch's (P2) assumed a period cannot match beyond its
own length — false when the word itself carries N_j complete copies of A_j,
so κ_j ≈ 24j → ∞ at description cost H_j). (2) One computation re-run fresh
by me with my own output path from a digest-verified staged copy (f03a7043…
matching promote/MANIFEST.sha256; its only delta vs ATTACK's original
4aad819a… is the one-line `PASS ` sentinel prefix the page's main.py
convention requires — diffed byte-by-byte this seat): printed
`PASS GROWING_RUN_PERIODIZATION_COUNTEREXAMPLE=PASS`, JSON read in full —
universal constants (2^36/3^23, 65/17, 4·(3/4)^8 = 6561/16384), stage rows
j = 2..7 (h/H/N/jH, period denominator factor 17 = 3^4−2^6 at j = 2,
anchor-score deltas −6j in-stage and 6−6j at transitions, clearance 4j),
Liouville inequality true at every stage with reduced denominators exploding
(j = 3 already ~1.25e93), honest limitations recorded (finite checks do not
prove the infinite construction; no positive-integer realization; no 2-adic
integrality; strict individual-run growth not asserted). (3) The membership
consumption checked at its live row: L577 reads `proved | 1` in
`math/lemmas.md` this seat. (4) Staged labels honest: (VII‴) "candidate
disproof; tier 0", (IX) "candidate; tier 0" with (a)/(c)/(e)/(f)
unconditional at candidate rung and (d) conditional on the named
mixed-plateau hypothesis, "(IX) … adds no sign force" and "Nothing in (IX)
touches L527's truth" fences present, no mint, no walling, no tier above 0
anywhere in the staged surface. (5) RESOLVE's spot-check of the inherited
map reproduced here at second hand: its §2 (65,41) recomputation and §3
full-depth walks read against the staged text; its four precision fixes
(exactly-m in (IX)(a); g_i ≤ d_i qualifier in (IX)(c); |Δ| symmetry in
(IX)(f); W′ lettering in Fill 1) are present in the staged page bytes.

Secondary claims spot-checked, none refuted: the (VII″) identity walk
(unit multiplication + lattice intersection 2^{e_{p+1}}Z_2 ∩ Z) is my own
5.15-audit-adjacent algebra re-confirmed on the period-110 datum
(k_p ∈ {−7,−5}, R_{p+1}T_p ∈ {5,7} — the staged JSON agrees); CONVERGE's
C2(ii) DOWNGRADE (the one-object identity B = (1/3)Σ1/R_p is ALREADY on the
tracked page — the plan's item 3 was a duplicate pose; do-NOT-file honored
in the staging); RESOLVE's (IX)(d) vacuity catch and mixed-period re-scope
(π = 1 under the naive hypothesis forces bounded runs — the corollary would
have excluded exactly the growing-run quarry; the split is licensed by
N2/N3). ATTACK's honest counterexample exit is exactly the plan's licensed
"obstruction is the product" branch, delivered beyond the ask (the
obstruction reorganized into (IX), not merely recorded).

Chain provenance: ATTACK (pin gpt-5.6-sol; step row exit 0, empty metadata —
**pin + NOT VERIFIED** per the standing attribution rule), CONVERGE
(claude-opus-5, matches pin), RESOLVE (claude-fable-5, matches pin); all
three records stamped 5.16. The three load-bearing drivers ran under ATTACK
(author), CONVERGE (byte-verified copies), RESOLVE (byte-verified copies,
own output paths), and this seat's fresh counterexample re-run makes the
fourth seat on the lead evidence; the staged package legs ran green under
RESOLVE from staged paths (nine-checker tail_fed driver, WELD, PERTIF,
MINGAP full, 8/8 verification-record controls, CWD-fixed lot_c positive +
two negative).

**Wrap-up record (movement two, same seat):** filings executed whole from
RESOLVE's byte-ready staging (63 files copied per STAGING_MANIFEST.txt,
every filed byte digest-verified against promote/MANIFEST.sha256 — 63/63,
0 mismatches): tail_fed page ((VII″) candidate, (VII‴) candidate disproof
with both C1 fills, (IX)(a,c,e,f) candidate + (d) conditional, ninth
checker wired), WELD page+evidence repairs + verification record, PERTIF
verification record, MINGAP repairs + verification record, the two
L580-reconciliation one-liners (L580 read `proved | 1` live at the edit).
All four package legs + three verify harnesses re-run green from tracked
homes this seat (tail nine checkers 218/285/38/11/12/6/1/1/18 PASS;
MINGAP full GREEN; lot_a/b/c RESULT PASS). Three staged-surface lint
defects repaired at this seat (extensionless `.py` wikilinks on the three
new verify/_index.md pages — plus the `...` stub rows wiki update added
beside them — merged into one proper link row each; staging-defect note
in the post-mortem). Battery: ledger + wiki×3 + reflint + memory lint +
lint.sh ALL GREEN; `tools display-gate` red on exactly 2 FOREIGN ROUND-UP
rows (moved_corner_residue_pincer, L528, g2p bytes from this iteration's
PREPARE merge) — no foreign-page edit, scoped waiver per the
5DC3ABFA/5.9 precedent, root radioed (9519E785); the battery's
evidence-leg segment run manually to completion, all 8 touched legs
GREEN including the offender page's own leg. L583 results.json
timing-only drift reverted to HEAD bytes; MINGAP five_class_floor.json
refresh kept (the intended repair output). Deposits swept before the
fingerprint (repair_output/ again, pycache). NO mint (L668–L682 intact),
no walling, no tier above 0 anywhere in the filed surface.

**Fingerprint addendum (computed after all writes, 2026-07-31T06:32Z):**
token `5c380f7dd83324e20dd1797f1d214b4437a8c009`, from the worktree root,
exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.17 — 2026-07-31T08:29:42Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.17`;
`tmp/converge/CONVERGENCE.md` line 1 = `5.17`, model stamp claude-opus-5
matching the deployed `steps/04-CONVERGE.md` pin; `tmp/resolve/RESOLUTION.md`
line 1 = `5.17`, model stamp claude-fable-5 matching the `steps/05-RESOLVE.md`
pin. All three are audit subjects.

**Central claim audited:** the receiver-dichotomy kill as staged for filing
(`tmp/resolve/staging_final/`, the hecke group) — the recorded
`hecke_diagonal_path_rigidity` receiver on L528's ladder is degenerate under
ALL FOUR conventions its own face records: (B(i)/ATTACK) with 3 ∈ S the
prefix matrix `g_k = [[3^{a_k}/2^k, ρ_k/2^k],[0,1]]` lies in `GL2(Z[1/6])`
(det a unit, inverse S-integral), so the diagonal path `Γ Δ(g_k) = Γ` is
CONSTANT and the moving lattice `g_k R² = R²` never moves — the lead's
central sentence ("the unipotent coordinate b_k = ρ_k/3^{a_k} survives as an
honest second coordinate") is false; (A) for EVERY S ⊇ {∞,2} the left coset
equals `Γ_S Δ(diag(3^{a_k},1))` — a function of a_k alone — because
`g_k = [[1, ρ_k/2^k],[0,1]]·diag(3^{a_k}/2^k,1)` and the unipotent factor
lies in `GL2(Z[1/2])`; (B(ii)) at S = {∞,2} the left cusp function is
exactly `3^{−a_k/2}`; (B(iii)/C) in the one reading with content (right
lattice, 3 ∉ S) the retained datum is `x_k mod 3^{a_k}`, and the lead's own
boarding pass `(x_k,1) = g_k(n,1)^T` is a lattice vector of height `x_k` in
covolume `3^{a_k}` — integrality FORCES the cusp (`m^R ≤ x_k 3^{−a_k/2} =
(n+s_k)2^{−k(1−(a_k/k)log₂3/2)} ≤ (n+s_k)2^{−0.2075k}`), inverting the face's
"does NOT escape" paragraph; (D) with L683 (tier 1, read live) bounding the
shadow via discrete Gronwall, the empirical measures escape totally — every
weak-* Cesàro limit is ZERO (Mahler properness consumed as a cited
interface, named on the face) — so no probability limit exists for any
classification theorem to receive. Consequence: the lead files DEAD with a
six-part reopening condition; the survivors are the Diophantine dictionary
(cusp coordinate = the small-height quantity of `x_k mod 3^{a_k}`, exact),
the O(log n) thick-phase bound, and the pre-killed escape-rate rename
(affine identity ⇒ same information as L31's odd-density drift lane).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the load-bearing algebra re-derived
by my own hand — the affine identity `2^k T^k(n) = 3^{a_k}n + ρ_k` with
`ρ_{k+1} = 3ρ_k + 2^k` (the +1 IS the `+2^k` summand, the sign-site);
`g_k ∈ GL2(Z[1/6])` via the `[[a,b],[0,1]]` inverse formula; the unipotent
factorization behind Theorem A (multiplied out); the lattice identity
`g_k R_{S₂}² = {(x,y): x ≡ x_k y mod 3^{a_k}}` both inclusions, with
`ρ_k ≡ 2^k x_k (mod 3^{a_k})` from the affine identity; Theorem C's
`g_k(n,1)^T = (x_k,1)` and the exponent identity
`x_k 3^{−a_k/2} = (n+s_k)2^{−k(1−(a_k/k)log₂3/2)}`; the Gronwall step
`s_{k+1} − s_k = (n+s_k)/(3x_k)` at odd steps; the §7b rename identity.
(2) A concrete instance verified by hand independent of any driver: seed 27,
k = 2 — ρ₁ = 1, ρ₂ = 5, a₂ = 2, `g₂ = [[9/4, 5/4],[0,1]]` in GL2(Z[1/6]),
coset collapses; 2²·62 = 248 ≡ 5 = ρ₂ (mod 9) confirming the residue
dictionary; (x₂,1) = g₂(27,1)ᵀ = (62,1). (3) R1's counterexample re-derived
by hand: D_p = 5, D = 13, T = 3; baseline ⌈14/5⌉ = 3 at t = 0,1; multiplier
3 gives z = 2, u = 3, bound ⌈16/2⌉ = 8 = y₀ (tight, 5·8 ≡ 1 mod 13), while
y₁ = 3 (5·3 ≡ 2 mod 13) holds the aggregate at interior t = 1 — the live
"always a window endpoint" sentence is false; the z ∤ u guard's
load-bearing role (excluding (z,u) = (2,6) at t = 1) confirmed. (4) One
computation re-run fresh by me with my own output path from the STAGED
tree: `receiver_dichotomy_probe.py` → `CHECKS 21260 / FAILURES 0 /
RESULT KILL_RECORDED_RECEIVER_ALL_FOUR_CONVENTIONS`, all four mutation
controls CAUGHT (PLUS_ONE_TO_MINUS_ONE among them — the sign-site control),
decay table printed and consistent with Theorem C's bound (m^R equals the
bound from k = 60 on). (5) The staged surface spot-checked: lead face
`status: dead`, tier-0/candidate language throughout, six-part reopening
condition present, session/seat/path leakage grep CLEAN, no mint (L585–L586
and L668–L682 untouched), the Mahler and L683 dependencies carried on every
face that uses them.

Secondary claims spot-checked, none refuted: CONVERGE's four HELD verdicts
on ATTACK's claims (collapse proposition, four-leg probe, R1–R4 staging,
G1-D/G1-A draft) each rest on re-runs and disjoint re-derivations recorded
in CONVERGENCE.md §1–§5 and were re-confirmed here where load-bearing (R1
by hand above; R2's five `check(...)` calls read from the script source by
this seat too; R3's two independent runtime measurements both in minutes);
RESOLVE's reopening-arity catch (CONVERGE's addendum dropped ATTACK's
cofinal-to-positive-mass item — the staged face carries SIX parts) verified
by grep on the staged face; RESOLVE's session-leakage catch and
corpus-shaped rewrite verified by the clean leak scan. The probe's three
PASS teeth stay honestly fenced as finite-proxy statistics implying no
asymptotic hypothesis (the twelve 2^40-scale seeds contribute nothing to
the entropy tooth — CONVERGE's scope note, carried on the staged page).
Novelty facts recorded: the absorption engine is standard (the records say
so); Theorems A/C/D and the dictionary not found in a bounded search;
nothing re-derives EKP/Lindenstrauss (cited as interfaces only).

Chain provenance: ATTACK (pin gpt-5.6-sol; step row exit 0, $10.16, no
model field — **pin + NOT VERIFIED** per the standing attribution rule),
CONVERGE (claude-opus-5, matches pin), RESOLVE (claude-fable-5, matches
pin); all three records stamped 5.17. The dichotomy drivers ran under
CONVERGE (author), RESOLVE (digest-verified, staged paths), and fresh
under this seat — three seats on the central evidence; the collapse audit
(172,415 checks) ran under all three detached seats.

**Wrap-up record (movement two, same seat):** all 21 staging targets
byte-copied per `STAGING_MANIFEST.txt` (live-side source digests verified
unchanged BEFORE replacement, staged digests verified after — 0
mismatches); indexes regenerated (`wiki update --path math`: 9 files, 9
links — the required regeneration CONVERGE flagged); all eight filed legs
green from tracked homes at this seat (four hecke drivers with their
KILL/PASS sentinels + four verify-lot disjoint legs); full gate battery
GREEN whole (`tmp/review/battery_5_17.log`, exit 0, `gate battery: all
green` — ledger, wiki×3, ledger --check, reflint, display-gate, 20
touched evidence legs incl. the filed hecke and tail_fed legs). **The
display gate ran CLEAN: the 5.16 foreign ROUND-UP pair
(moved_corner_residue_pincer :585/:54) now lists as ROUND-DOWN — the
upstream repair landed with the 5.17 PREPARE merge; the 5.16 scoped
waiver is RETIRED.** Deposits swept before the fingerprint (battery
pycache ×4 trees; the hecke leg's default probe_output/ deposit inside
the tracked evidence tree — regenerate-on-demand per fleet norm); L583's
`results.json` timing-only battery drift restored to HEAD bytes (5.16
precedent, via `git show HEAD:`). One lint repair of this seat's own
entry (a bare matrix literal parsing as a wikilink — backticked). NO
mint (L585–L586 and L668–L682 intact), no walling (the lead's dead
status is a lead-ladder filing, not a door), no tier above 0 anywhere in
the filed surface.

**Fingerprint addendum (computed after all writes, 2026-07-31T09:04Z —
the mid-iteration filing commit lands immediately AFTER this token, so a
later re-run of the command hashes an emptied surface by design; the
filing commit hash is recorded beside the outbox line and in the
post-mortem):** token `d1f4ec35469aef0e341e765473ada77cccdb0076`, from
the worktree root, exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.18 — 2026-07-31T12:20:19Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `5.18`
(codex/gpt-5.6-sol pins stated in its preflight; outcome label `Partial
result`); `tmp/converge/CONVERGENCE.md` line 1 = `5.18`, model stamp
claude-opus-5 matching the deployed `steps/04-CONVERGE.md` pin;
`tmp/resolve/RESOLUTION.md` line 1 = `5.18`, model stamp claude-fable-5
matching the `steps/05-RESOLVE.md` pin. All three are audit subjects.

**Central claim audited:** the pd-predecessor closure package as staged for
filing (`tmp/resolve/promote/.../pd_predecessor_closure/`) — the iteration's
load-bearing result, which the g2p adoption radio and the wave lead's
re-pricing both lean on: Lemmas S (2(t'−t) ≤ 3d_{t'}+2, sharp), R (backward
pd propagation in a run), P″ (d_t ≤ d_{t'}+1, sharp), C (immediate pd
predecessor of every depth-≤V pd time past the first lies in A_{V+1},
consecutive there, within M = floor((3V+2)/2), with the odd-step recurrence
clause on divergent orbits), THEOREM C0 (a divergent orbit with infinitely
many depth-0 pd times has infinite prime support on B_0, via 2X − 3Y = 1 in
⟨S⟩², L611 t1 count + L29(i) t1 distinctness — unconditional on tier-1 rows),
THEOREM C (general V, B_V form, conditional on the fixed-k lemma), Lemma H
(odd-free returns are rigid halving hops of exact length max(1,⌈3d/2⌉)),
excursion flight (conditional) — all candidate proof, tier 0.

**Refutation attempt (this seat, independent):** hand re-derivation of the
full chain from the L527 definitions — the per-step recurrence split at k=0;
Lemma R's max(3d_j+3, 3d_j−2) collapse; the case-split via R walking pd back
to t+1; Lemma S's non-pd iteration D3(x_u) = 3d_{t'} − 2(t'−u) with D3 ≥ 0 at
u = t+1; P″'s 3d_{t'} ≥ 3(d_t−1) + 2(d_t−1) = 5d_t−5 ⟹ d_t ≤ ⌊(3d_{t'}+5)/5⌋
≤ d_{t'}+1 including the d_t ∈ {0,1} and t'=t+1 edge cases; Lemma C's
odd-step clause (odd-free ⟹ halvings ⟹ d_u = 0, backward value-increasing
chain in A_V bounded by L29(i)'s x_t → ∞, with the D1-corrected quantifier
making pred(t') well-defined past the first pd time); C0's depth pinch
(d_u ≥ 1 odd, ≤ 1 by P″), the 2x_{t'} = 3x_u+1 form, two-variable
nondegeneracy, and the L29(i) visit-once injection. NO BREAK FOUND. Fresh
re-run of the staged closure evidence leg from a scratch copy
(`tmp/review/closure_evidence_rerun/`, `python3 main.py`): exit 0, RESULT
GREEN, 8.9s, printed output reproducing every number the page cites — 20,012
orbits / 1,351,813 preperiod times / 340,840 in-run pairs / 799,368
consecutive pd pairs (510,382 + 288,986) / slack-0 S witness (27,44→45) /
398,098 P″ equality cases / Lemma C 0/0/0 at V=0..4 / Lemma H 902,053
odd-free + 1,871,518 odd-carrying pairs, 0 violations. RESOLUTION spot-check:
promote wave driver digest = `dab4974b…` = the attack driver as recorded;
MANIFEST concordant. D1–D4 statement repairs verified present on the staged
bytes (Lemma C quantifier; Corollary N label; IVT minimal-descent
qualification; wave frontmatter stamps).

**Verdict: SURVIVED** — not refuted by this pass. The rungs claimed are the
rungs the artifacts support: candidate proof awaiting non-author audit,
tier 0, everywhere; Theorem C0's inputs L611/L29 read t1 live this iteration
(the composition itself stays t0, author-recorded). The conditional items
(Theorem C, excursion flight) carry their condition on their face. The wave
lead's own package (anchor theorem, fixed-k lemma, fixed-run lemma, L582
obstruction families, Leg-2 dead-as-posed with two named obstructions,
venue-kill quarantine) HELD at ATTACK/CONVERGE/RESOLVE rungs with RESOLVE's
21 full-depth walks; this seat's spot checks concord. Known honest limits
carried on the record: evidence battery is convergent orbits only (the
divergence-consuming steps are argument, not evidence — the pages say so);
ATTACK attribution pin + NOT VERIFIED (standing gap); no web sweep of the
S/P″/C/H lemma family (narrow, corpus-internal; flagged on the page's
sharpen list).

**Fingerprint addendum (the entry's one addendum; computed at 5.18 MANAGE
after the REVIEW-boundary recovery — the 5.5 precedent: the REVIEW session
ended at its step boundary while the gate battery ran in background; the
battery was re-run WHOLE at MANAGE, exit 0, `gate battery: all green`
(`tmp/review/battery_5_18b.log`: ledger, wiki×3, ledger --check, reflint,
display-gate 0 offending, all 36 touched evidence legs green incl. both
newly filed legs); post-battery sweep per the structural rule — battery →
git status → sweep → fingerprint: three timing-only snapshot drifts
restored to HEAD bytes via `git show HEAD:` (L583 results.json, two
tschakaloff probe JSONs — all `elapsed_seconds`-only), two runtime deposit
dirs removed (the hecke leg's probe_output/ AGAIN, and the wave leg's
7.6MB wave_minima_probe_output/ — regenerate-on-demand per fleet norm;
the wiki-registered link row for it reverted), battery pycache swept;
`wiki update` then reported nothing to update and `wiki lint --path math`
0 issues. The claim-bearing surface did not move between REVIEW's last
write and this token — the only post-REVIEW edits are the sweep-restores
above and the stale link-row removal, verified by git status read before
hashing.)** Token `59ad5bdf4effa64863ba2742c1ab466386c2814b`, from the
worktree root, exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 5.19 — rj_affine maturation + sixth repair wave

**Model stamp:** Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached
thread. **Timestamp:** Fri Jul 31 15:06:33 UTC 2026. **Iteration:** 5.19.

**Records:** all three stamped `5.19` and accepted — ATTACK (codex pin,
in-body preflight), CONVERGENCE (claude-opus-5, matches 04-CONVERGE pin),
RESOLUTION (claude-fable-5, matches 05-RESOLVE pin). Full audit subject.

**Central claim audited:** the w* guarded-corridor construction and its
corollary (CONVERGE §7.3, RESOLVE-integrated onto the staged
`rj_affine_rigidity_program` lead): an explicit word
w* = Π_j 1^{D_j} 0 u_j 0 (D_1=1, D_{j+1}=2q_j+2j+2, u_j the
every-word-infinitely-often enumeration) whose realizer ξ* = Q^{-1}(w*)
satisfies positional H1 (L577(E) tending form) while entering every nonempty
finite-level 2-adic cylinder infinitely often — hence NO nonempty event
decided at any finite 2-adic level satisfies "hits E i.o. ⟹ ¬H1" on the
positional/2-adic universe. This is the load-bearing surface: the O-NEW
kill, the dead-as-posed verdict on the lead, and the breakthrough flag all
rest on it.

**Refutation attempt (this seat's own):** all four claims re-derived by
hand against the LIVE L577 row — Claim 1's display re-derived
(B_{r_{j+1}} − B_k ≥ 3D_{j+1} − 5q_j − 4 = q_j + 6j + 2 > 0, using
a_k ≤ q_j and r_{j+1} − k ≤ q_j + 2); Claim 2's pinch re-derived
(pd(k) at depth a in guard j forces 5a ≥ 3D_{j+1} − 2q_j − 4 = 4q_j+6j+2);
Claim 3's assembly checked (blocks tile from the position-0 anchor, so the
initial-segment fence is trivially met; (6J+2)/5 > V picks the horizon);
Claim 4's enumeration counted (Σ_{m=1..6}(2^{m+1}−2) = 240 = the harness's
words). Transport walked independently: L577(A) is pure word combinatorics
(B decreases by exactly 5 per step inside a 1-run, equals −2j at zeros, so
the future max is attained at anchors); the run law is a Z_2 identity;
L260(T1) (tier 2) carries words↔residues; w* is not eventually all-ones so
every depth is finite. Corollary logic checked: a nonempty finite-level
event contains a word class u; Claim 4 puts u at infinitely many positions;
each such position is an orbit hit of E; H1 holds by Claims 1–3. NO BREAK
FOUND. Scope honesty verified on the staged face: ξ* is NOT shown to be a
positive integer; the integer-restricted O-NEW variant is correctly left
open (unrefutable without disproving L527 itself — vacuous truth); the
CONVERGE DOWNGRADE (the "proves … must consume nonlocal coherence" sentence
→ theorem/prose-judgment split) is applied on the filed bytes.

**Fresh computation (this seat, printed output):**
`guarded_corridor_check.py` run from the STAGED package bytes at passes=6
into `tmp/review/rerun519/`: printed `CHECKS=11 FAILURES=0`, CLAIM1
violations=0, CLAIM2 violations=0, CLAIM3 True with minima matching the
record, CLAIM4 `p(K)=2^K for K=1..6: OK` with the out-of-horizon K=7
reported as scope (128/128 present, not counted), short-guard mutation
FIRES 235/238. Matches CONVERGE §7.5/§7.8 and RESOLVE §3 line for line.
The decorative-line defect CONVERGE found in its own first harness is gone
from the staged copy.

**Secondary surfaces spot-checked on staged bytes:** D1 iff scoped to
3 ∉ S with the two-failure-modes summary (collapse when 3 ∈ S, escape when
3 ∉ S); D2 "Receiver obstruction, not a refutation of the implication"
with the inhabitation sentence; D3's non-uniform display
k ≤ [log₂n + log₂(1+(A(n)/3)e^{A(n)/3}) + 1]/(1−½log₂3) with A(n)
pointwise-finite by L683 and no uniformity claim; the lead face carries
the five-part record, dead-as-posed status, AIR+ four-bridge price, and
reopening condition. C3's countermodel algebra walked at RESOLVE and
re-checked here at the summary level (Bernoulli-p pullback: T_+-invariant,
ergodic, h = H(p) > 0, odd-mass ≠ 1/2 ⟹ non-Haar, satisfies the split
balance — the naive rigidity statement is false as stated).

**Verdict: SURVIVED** — not refuted by this pass. Rungs as claimed and
verified honest: everything tier 0; the w* theorem + corollary carry
"candidate proof awaiting independent adversarial audit" on their face;
C2 computational evidence; C3 disproof-by-countermodel with exact finite
shadow; C5's 12 repair parts verified by the acceptance driver (9/9,
A1 mutation firing) at three seats including a retargeted run on the FINAL
package. Known honest limits carried: the w* DIV* bonus is computational
evidence + sketch only (corridor P ≥ 1 band fails on opening blocks as
written — recorded as open increment, not folded into the theorem); N5b
literal-vs-literal residual named for a future wave; ATTACK attribution
pin gpt-5.6-sol + NOT VERIFIED (standing gap).

**Fingerprint addendum (the entry's one addendum; computed at this REVIEW
after all filings, corrections, folds, and the post-mortem — battery held
in-turn per the 5.18 structural note).** Filing: the RESOLVE package applied
by cp, 27/27 manifest digests OK, live-tree cmp 0 mismatches; wiki update
regenerated exactly the predicted rows; lot-B verdict collision
disambiguated on the filed bytes (tape_weld verify `_index.md` + README —
two verdicts, two pinned surfaces); `wave5_` verifier naming KEPT (recorded
decision). Gates: ledger, wiki update/lint ×3 roots, ledger --check,
reflint ALL GREEN; `tools display-gate` red on exactly TWO FOREIGN rows —
`corridor_family_dimension/_index.md:351` (`61/48 = 1.2708`, round-down
without marker) and `:355` (`1/35 = 0.0286`, round-up) — g1's pen,
byte-identical at pre-filing HEAD, arrived in the 5.19 parent merge; SCOPED
WAIVER per the 5.16/9519E785 precedent, root radioed (15B23016), not
edited. Touched-legs battery (47 legs vs merge-base, full mode, printed
output read): ALL GREEN — first sweep 8 legs green then aborted at L583;
L583 re-run standalone EXIT 0 (all four sub-legs; the initial failure was
machine contention — a sibling node ran the identical heavy leg
concurrently, both processes observed); remaining 38 legs EXIT 0
(`tmp/review/legs_5_19.log`, `l583_full.log`, `legs_rest_5_19.log`).
Aggregates from tracked homes at this seat: rj_affine
`RJ_AFFINE_ALL_EVIDENCE_LEGS_PASSED`, KAPPA nine checkers green (18/0),
DICHOTOMY 7222/0 five mutations caught; acceptance driver retargeted at
the LIVE tree: `CHECKS 9 FAILURES 0`, A1 mutation fires. Post-battery
sweep per the structural rule: two tschakaloff probe JSONs restored to
HEAD bytes (`elapsed_seconds`-only drift, verified), two runtime deposit
dirs removed (the wave leg's `wave_minima_probe_output/` AGAIN and the
hecke leg's `probe_output/` AGAIN — regenerate-on-demand), pycache swept;
`wiki update` then idempotent, lint 0 issues.

Token `d75def88e0d0da6bd089b524d83951b531c22f4c`, from the worktree root,
exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token computed IMMEDIATELY BEFORE the mid-iteration filing commit
`481aa091` (the whole math/ surface; MANAGE pins the second-cycle steward
HERE). Post-commit residual token, same command re-run after the commit:
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty surface — everything
claim-bearing is committed). COMMIT verifies against the RESIDUAL token;
the only post-token writes are this addendum and the memory folds, both
inside the hash's exclusions (verified by re-running the command).

## 5.20 (REVIEW, 2026-07-31)

**Model stamp:** Claude Fable 5 (`claude-fable-5`), REVIEW seat.
**Timestamp:** 2026-07-31T19:17:11Z. **Iteration:** 5.20.

**Central claim audited:** C2 / (SUPPLY-ZERO) — for every positive integer
seed `n`, the supply coordinate `k_N = (n + h_N)/2^N` reaches the absorbing
value 0 by `N_0 <= bit_length(n+1) + 2`, hence `y_N = n + h_N = 0` and
`h_N = -n` on the whole tail — the walling brick under the iteration's
DEAD-READING verdict on the `event_stream_cap` RC-cap route (L527 ladder),
under the L528 floor-face supply-side consequence, and under the
(IDENT-tail) form of the identification.

**Verdict: SURVIVED** — not refuted by this pass. My own hand
re-derivation, independent of all three records: (i) `h` moves only by
`0, ±2^N` (five-row table re-derived from `A' = 3A` / `A' = A + 2^N` with
canonical ranges — the row-4/row-5 split is exactly `q < M-1`), so
`|h_N| <= 2^N` by induction from `|h_0| = 1`, giving `0 <= k_N < n/2^N + 1`
and `k_N ∈ {0,1}` once `2^N > n`; (ii) the `k = 1` endgame: persistence
only via the wrap row (`q = M-1`, `k' = (k+1)/2 = 1`), which sets `q' = 0`
and `x'+1 = M'` odd, forcing an even letter with `q' = 0 < M'-1` (ordinary
even row, `k'' = 0`) — `M' = 1` would force `x' = 0`, impossible on a
positive orbit, and the wrap cannot refire (`q' = 0 = M'-1` iff `M' = 1`);
(iii) `k = 0` absorbing (the `(k±1)/2` rows need `k` odd). Refutation
angles tried and closed: canonical-division well-definedness; `k >= 0`
(else `x_N + 1 < 0`); endgame refire; scope overreach (the filing kills
the MECHANISM and retains the dictionary — the RC-cap statement itself is
TIF*_min-equivalent and untouched); consistency with the scout's filed
odd-step dichotomy (row 5 is an even-letter row — no contradiction).
Fresh computation, this seat, printed output read: staged
`evidence/main.py` from the promote package →
`"verdict": "DEAD-READING"`, `report.json` digest `d83c6b41…` and
`report.md` `12c168b3…` byte-identical to ATTACK's run.log and CONVERGE's
independent rerun; `evidence/util/probe_residue_lock.py` →
`"verdict": "RESIDUE-INCREMENT-OK"`, `residue_lock.json` digest
`e21e08bd…` equal to RESOLVE's record; all four mutation controls firing
(wrong-sign 18,965/19,134; shuffle first mismatch clock 238; probe M1
947/952 reject; M2 pin data differs). Staged manifest 7/7 OK.

**Secondary checks this seat:** (IDENT) walked by hand (the
mod-`2^N` reduction + the strict bound from `q_N < M_N`, `A_N > 0` + the criterion
`-h_N = R_N ⟺ h_N <= 0`); RESOLVE's witness `n = 2^61 - 27` verified by
my own arithmetic (`C_2 = 1`, `A_2 = 5 = 3·(-1) + 4·2`, `q_2 = 2 = M-1`,
wrap at even `w_2`, `h_3 = 3 > 0`, bit 3 of `n` is 0 since
`n = 2^61 - 32 + 5`) — the refutation of CONVERGE's "coincide onward"
clause is genuine, and the staged face carries the corrected local/tail
forms. Chain shape: ATTACK (retry after an exit-143 kill; first attempt's
product archived unread) → CONVERGE independent-division leg, all six
claims HELD, two own-check corrections recorded → RESOLVE full-depth
walks, one inherited overclaim REFUTED with witness, L528 consequence
VERIFIED against the floor face's text, evidence-shape gap closed. Rungs
honest throughout: candidate proof / computational evidence / partial
result, tier 0 everywhere, no mint (L585–L586 untouched), no tier
asserted anywhere.

**Fingerprint addendum (landed 2026-07-31T20:07:55Z, the 5.29 PREPARE
seat — the seat that found the battery marker, per the 5.20 MANAGE
handoff).** Battery run 4 (the final 22 legs, detached) exited GREEN:
marker `tmp/review/battery_run4.done` reads `GREEN`, run-4 log tail
`remaining legs: all green` — cumulative 59/59 evidence legs green
across runs 2–4. Deposit sweep executed at this seat: 47 untracked
leg-runtime paths under `math/` removed (all gitignored
`**/evidence/output/` + `__pycache__` species; `math/.wiki/cache/`
kept); zero tracked-file runtime drift (`git status` clean under
`math/` before the sweep). Audited-state handle: the 5.20 iteration's
claim-bearing surface was captured whole by the failed-iteration
auto-commit `d5c8340d` BEFORE any seat could hash it uncommitted, so
the commit hash is the byte-exact handle for the audited state. The
charter command, run as recorded from the worktree root at this seat
(post-commit, post-5.29-merges):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)$MEMORY_DIR" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)$MEMORY_DIR" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

returned `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-blob
token, certifying the surface is EMPTY (everything claim-bearing is
committed; nothing uncommitted or untracked remains). Read together:
the 5.20 audited state is `d5c8340d`'s tree, its evidence battery is
59/59 green, and no claim-bearing byte moved uncommitted since.

## 136.1 (REVIEW, 2026-07-31)

**Model stamp:** Claude Fable 5 (`claude-fable-5`), REVIEW seat.
**Timestamp:** 2026-07-31T22:59:16Z. **Iteration:** 136.1.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 = `136.1`;
`tmp/converge/CONVERGENCE.md` line 1 = `136.1`, model stamp claude-opus-5
matching the deployed `steps/04-CONVERGE.md` pin; `tmp/resolve/RESOLUTION.md`
line 1 = `136.1`, model stamp claude-fable-5 matching the `steps/05-RESOLVE.md`
pin. All three are audit subjects.

**Central claim audited:** the seventh repair wave's post-state as staged for
filing (attack `PROMOTION.patch` + RESOLVE's recommended `upgrade_full`) —
every docket defect from the graded verify_cycle2 verdicts repaired on the
two lead trees (A1 Π⁰₂ preamble authored as known-context syntactic placement;
A2 exact 2M/2R/5C census exit-determining; A3/B6 dependency fences explicit;
B1 the strengthened transport theorem rescoped to its sibling carrier with no
content loss; B2 shift sentence and executable carrier agreeing at exactly
10 turns/6 straights/96 cells/3637-bit deepest modulus; B3 PRUNE 38/14/six-deep
read-back gate; B4 `main.py` aggregating both auxiliary legs; B5 BETA-CL label
scoped to its printed loop bounds), the verify_cycle2 verdicts adopted on both
leads with the two pinned surfaces kept separate — PLUS the upgrade's two new
proved paragraphs: the closed-form transport shift proved outright
(self-contained from unimodularity + the conductor congruence; discrete logs
removed from sign/beta/phase transport at every rung) with a 702-cell
aggregated corroboration leg, and the mode word = continued fraction of
log₂ 3 in run lengths.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the transport-shift proof re-derived by
my own algebra BEFORE reading the staged text — unimodularity forces
gcd(A,K)=1, the turn relation A(S+c)=K(R+a) forces the single multiplier n
with u = nv − r (straight: u = r + nv); D | 2^A−3^K with D odd and prime to 3
gives 2^{jA} ≡ 3^{jK} (mod D); hence straight E(u) = 2^{R+nA} − 3^{S+nK} ≡
2^{nA}E(r) and turn E(u) = 2^{nA−R} − 3^{nK−S} ≡ −2^a 3^{−S}E(r) — my rows
match the staged face exactly, including the sign story (the leading minus in
g cancels against x^{-1}'s minus at turns, survives at straights). (2) The A1
Π⁰₂ paragraph walked by hand: C primitive recursive by parity cases, C^t p.r.
by recursion on t, decidable matrix, ∀∃ = Π⁰₂ syntactic placement; the face
asserts membership only, with hardness/completeness/independence explicitly
disclaimed. (3) The mode-word theorem's (iii) walked at all four cases: equal
adjacent directions make det(r_i, r_{i−1}) and det(r_i, u_{i+1}) opposite in
sign (turn); mixed directions make u_{i+1} = r_{i−1} literally (straight);
the CF run-length reading labeled classical, not claimed novel. (4) One
computation re-run fresh by me with my own output path, judged on printed
output: a pristine overlay built by me from `git archive HEAD` (27137c35)
outside the repo, the patch applied at overlay root (digest re-verified
9316bc59…), `upgrade_full` overlaid, the 21-file STAGE_UP manifest verified
21/21 OK by my own shasum run — then the wave's acceptance battery
(driver digest 5a41b6ff… re-verified) → `RESULT=PASS checks_passed=30
failures=0`, 30 PASS lines counted, all six mutation controls firing (A2
false-census, A2 duplicate-row, B2 11/6 page-scope, B2 false cell-count, B3
deep-row deletion caught by the read-back gate, B4 missing-phase-leg caught
by the aggregate entry point), each with its mutation-site-unique guard
(`tmp/review/acceptance_136_1_run.log`). (5) Label honesty checked on the
staged faces: "proved" paragraphs carry tier-0 author-recorded standing per
house convention with their corroboration scopes stated ("nothing here is
finite" honesty note; the deep sweep recorded as opt-in); the verify records
state that repaired bytes inherit neither frozen verdict; no mint (L585/L586
and L668–L682 untouched), no tier above 0, no door/chart/foreign-page edit
(ATTACK's 71-check integrity audit + CONVERGE's greps + my acceptance re-run's
fence checks concur).

Chain provenance: ATTACK (pin gpt-5.6-sol; CONVERGE read the step row —
empty metadata, pin + NOT VERIFIED per the standing attribution rule),
CONVERGE (claude-opus-5, matches pin; 9/9 claim groups HELD; contributed the
two proved paragraphs + the V6 git-apply-cwd hazard), RESOLVE (claude-fable-5,
matches pin; settled A1=AUTHOR, B2=EXTEND, upgrade=FILE `upgrade_full`; closed
the Edits-1-2 end-to-end gap on its own pristine overlay; findings F1
battery-anchored print, F2 uncarried-figures trim). The acceptance battery has
now run green under three seats plus this seat's fresh overlay run; the
grading (both lots CONCUR refuted-as-stated at package level, cores
refutation-failed) was executed at 136.1 PLAN from report bytes with two
decisive findings independently confirmed against HEAD at that seat.

**Fingerprint addendum (the entry's one addendum; computed at the 136.1
COMMIT seat — the REVIEW and MANAGE sessions each ended at their step
boundary while the 77-leg gate battery ran nohup-detached, the 5.18/5.20
species; the battery survived both teardowns).** Battery disposition,
honest: gates (ledger, wiki×3, ledger --check, reflint, display-gate) green,
then KILLED-PARTIAL at this seat per the COMMIT compute-kill law — 37 of 77
touched legs completed, every one exit-0 by fail-fast semantics (`set -e` plus
headers printed past each), **including BOTH of this iteration's filed
legs** (`ladder_step_closure` log line 1181 with the 228+228 census ok;
`barrier_unification` line 1927), which had already run green at the REVIEW
seat from tracked homes and on two byte-verified overlays. The 40-leg
remainder is prior-iteration foreign legs (green at the 5.20 cumulative
59/59 sweep; untouched by this filing) — ran-list at
`tmp/review/battery_136_1_ran.txt`, marker `tmp/review/battery_136_1.done`
reads KILLED-PARTIAL, remainder = the touched-legs list minus the ran-list,
next warm seat's re-run per the standing chunked-battery handoff. Deposit
sweep executed (gitignored `evidence/output/` + `__pycache__` species);
zero tracked-file drift (git status = exactly the filing); the 21-file
STAGE_UP manifest re-verified 21/21 OK immediately before hashing — the
battery moved no filed byte. Platform note on the record: this host has no
`setsid`; `nohup bash -c '…' & disown` is the working detach.

Token `24dadde09f892e6d68702a4cb43726ebf2a707a4`, from the worktree root,
exact command as run (NODE_DIR = this node's dir):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)$NODE_DIR/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)$NODE_DIR/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

The mid-iteration commit has NOT yet landed at token time; the 136.1 COMMIT
lands immediately after this addendum, so a post-commit re-run hashes an
emptied surface (`e69de29b…`) by design — the commit hash recorded in the
outbox line is the byte-exact handle for the audited state.

## 136.2 — S-unit alignment bridge maturation

Model stamp: Claude Fable 5 (`claude-fable-5`), serving REVIEW of iteration
136.2 on `main.collatz.research`. Timestamp: 2026-08-01T01:44:38Z.

**Central claim audited:** the matured `sunit_alignment_bridge` route
(L527 routes ladder) carries an honest re-priced bridge — ONE open
obligation (G1, growing-term-count p-adic finiteness) — because THEOREM ND
discharges the G2 non-degeneracy clause for the tower family (every block
of w* and w**, every fixed integer m ≥ 1, via the gap hypothesis vacuous on
both words), and FACT PI refutes the staged injectivity clause
(U_{t+ℓ} = 3^ℓ U_t inside a one-run), replaced by the class-count clause.

**Verdict: SURVIVED.** My refutation attempt, all at this seat, all fresh:
(1) THEOREM ND's proof walked with my own hand at full strength — Step 1's
interleaved-valuation argument (run maximality ⇒ strictly increasing
starts/ends ⇒ unique 2-adic minimum ⇒ every degeneracy contains the seed)
and Step 2's 3-level factorization (Σ_T = 3^{A_{r*}}(c_{r*} + 3^{d_{r*}}X),
v_3(c_{r*}) ∈ {0, 1+v_3(g_{r*})} by LTE, hypothesis ⇒ v_3(Σ_T) < A_0 ⇒
contradiction with 3^{A_0} | Σ_T); the r*=0 corner, the seed-containment
step, and the earlier-level exponent bound (A_{r*−1} − A_{r*} = d_{r*}) all
close; no gap found. (2) My own independent enumeration
(`tmp/review/audit_nd_own.py`, written from the record statements alone,
importing nothing): tuple builder validated against my own carry recursion
on 92,070 word/coefficient pairs; ZERO vanishing subsums on every
hypothesis-holding word (all words length 2–11 ending in 1 × 45
coefficients incl. even m and 2^10, 3^7); zero degeneracies anywhere (635
hypothesis-violating words seen — consistent with the bounded-search
sharpness record); FACT PI entrywise on 20 triples; w* rebuilt from the
FILED THEOREM T recursion (`leads/reanchor_realizer_pinch`, κ-window,
L_i = 2^{i+4}, κ_i = 25(i+1)) matching the filed N-row [64,190,470,1061]
and gap set {1}. First run of my check FAILED on the w* block ends — my own
paraphrase bug (I coded the stop rule as D_k < 1; the filed rule is
u_r ≤ κ): fixed against the filed page, then 7/7 OK. Recorded as audit
narrative — the staged word was never wrong. (3) Both staged evidence legs
fresh-run from digest-verified staging with MY output paths:
`PASS sunit_alignment_bridge CHECKS=12 FAILURES=0` and
`PASS sunit_alignment_bridge/nondegeneracy CHECKS=12 FAILURES=0`, printed
at this seat, and both outputs BYTE-IDENTICAL to the staged snapshots
(report 4f42564c…, nondegeneracy f9489f32…). (4) Staged page fidelity read:
ND/PI statements on the page match the proofs as established; labels
conservative (candidate proof / proved statement, tier 0, route-local); the
block-6 trim recorded with its proof coverage; no tier above live rows
(L146/L34/L611 tier 1, L315 tier 2 — read live); NO MINT (L668–L682
untouched); CV1 clean (ineffective finiteness only).

Chain provenance: ATTACK (codex seat per plan §8; activity row carries no
model column — recorded unattributable per the standing attribution rule;
exit 0, $14.43, 40.7 min), CONVERGE (claude-opus-5, matches pin; five
claim verdicts — four HELD, claim 5 DOWNGRADED — plus the lead finding
THEOREM ND/CLASSIFICATION C/FACT PI/THEOREM ST), RESOLVE (claude-fable-5,
matches pin; full-depth confirmation of ND/PI/cluster-ledger, w**
provenance closed against the ladder definition, two residual repair
deltas applied, settlement SAIL). The verdict "SURVIVED" is hygiene at
tier 0 — not a tier; the route files tier 0 throughout.

**Fingerprint addendum (the entry's one addendum; computed at the 136.2
REVIEW seat after all filings, corrections, folds, and the post-mortem).**
Filing executed at this seat from RESOLVE's merged staging: six files
byte-exact per `tmp/resolve/promote/STAGING_MANIFEST.sha256`, re-verified
against the FILED tracked paths after copy AND after both legs re-ran with
default output paths (snapshots byte-stable — the drivers are
deterministic from the filed tree). Battery disposition, honest: the 136.1
chunked-battery handoff CLOSED at this seat — marker
`tmp/review/battery_136_2.done` = GREEN, 40/40 remainder legs, cumulative
77/77 vs merge-base `40822e1a`; deposit sweep executed by git-status
output only (keyhole `mutation_results.json` deleted — an untracked
battery deposit on a foreign L315 lead, which also cleared the standing
math-lint red; tschakaloff `deep_probe.json`/`probe.json` timing-only
drift restored to HEAD bytes via `git show` redirect per the L583/5.15
precedent). Gates at this seat, each run by my own hand: `tools ledger`
and `--check` OK, `tools reflint` OK, `tools display-gate` 0 offenders/176
displays, `wiki update --path math` (exactly the predicted routes/_index
link-row regen) + `wiki lint` math/wiki/helm all clean (math 531 notes —
the note-count law holds), memory lint clean after one pre-existing
line-wrap repair in the 136.1 entry (content unchanged). The full
`test.sh` battery was relaunched and then STOPPED at this seat per the
compute-kill law: its touched-legs set vs the unchanged merge-base is
exactly the 77-leg set the GREEN marker certified minutes earlier (no
filed byte in those legs' scope changed since — this iteration's filing
touched only the sunit route subtree), plus this iteration's two new
legs, both green twice at this seat from tracked homes; a full re-run
duplicated hours of just-certified compute. No orphan leg process
survived the stop (checked); zero tracked-file drift beyond the filing
(git status = the filing + node memory + the plan file).

Token `43488a63d77dbd9a257c6d1f9a096f9c26d1dc31`, from the worktree root,
exact command as run (NODE_DIR = this node's dir):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)$NODE_DIR/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)$NODE_DIR/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

The 136.2 COMMIT lands after this addendum; a post-commit re-run hashes an
emptied surface by design — the commit hash in the outbox line is the
byte-exact handle for the audited state.

## 136.3 — wave-7 grading + eighth repair wave (wind-down iteration)

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.
Timestamp: 2026-08-01T05:31:41Z.

**Record stamps established first:** `tmp/attack/SUMMARY.md` line 1 =
`136.3` (retry seat — first ATTACK failed exit 143, the completed retry's
product is the subject); `tmp/converge/CONVERGENCE.md` line 1 = `136.3`,
model stamp claude-opus-5 matching the `steps/04-CONVERGE.md` pin (retry
seat — the dead first CONVERGE's partial archived untouched under
`tmp/converge/prev/`); `tmp/resolve/RESOLUTION.md` line 1 = `136.3`, model
stamp claude-fable-5 matching the `steps/05-RESOLVE.md` pin. All three are
audit subjects. The two priority-9 WIND-DOWN ORDERS RESOLVE §0 carries
(9A675D71 captain, 5AECE990 root) were re-read verbatim from the radio log
at this seat — binding: no spawns (plan §5.1 wave-8 steward CANCELLED),
REVIEW files everything, estate map to memory/state.md, DRAINED radio at
COMMIT.

**Central claim audited:** the 33-file staged repair-wave composite
(RESOLVE's `FINAL_PROMOTION.patch`, manifest digest `f39f4131…a82410`) —
the eighth repair wave (K target-sign flip + class relabel; D module
declaration `g_k·Z[1/2]²` for S₂-right; E weak boundary + the
eventual-negativity clause), four two-surface (V) verify records at pin
`27137c35`,
the ordered PERTIF repairs + two mirrors, and the iteration's lead finding
**(VII⁗)**: (VII″)'s carry IS the orbit point — `k_p = x_{e_{p+1}}`,
`k_p/R_{p+1} = ν + S^{(p)} → ν + B` — so bounded carry ⟺ eventually
periodic (a class already closed), the (IX)(e) nonvacuity gap is priced at
ZERO on the discriminated class, and the enemy-class criterion is
uniformly violated by margin ≥ 1.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the (VII⁗) identification
re-derived by my own algebra from the page's Setting: k_p =
(N_p − m·3^{p+1})/2^{e_{p+1}} = R_{p+1}(S^{(p)} − m) = R_{p+1}(ν + S^{(p)})
= x_{e_{p+1}} via the cylinder identity at N = e_{p+1}; consequence (a)
walked BOTH directions with my own hand — bounded integer orbit points
force a repeat (orbit determined by current value), and the converse's two
cases both close: expanding tail (3^K > 2^P) pins the orbit to the block
composite's fixed point via 3^{Kj}[(2^P−3^K)x_{N₀} − c] = 2^{Pj}·(integer)
for every j, contracting tail forces an integer sequence converging to the
fixed point to be eventually constant AT it; consequence (b)'s margin is
immediate (B ≥ 0 from positive terms, ν = n ≥ 1). The hypothesis-side
subtlety checked: ν(w) ∈ Z does make the integer's T-orbit realize w (the
2-adic realizer restricts). (2) Fresh computations at MY output paths
(`tmp/review/rerun_136_3/`): the inherited 17-leg suite — 17/17 PASS, all
8 in-suite mutations fired; the four NEW evidence legs from the final
staging — CARRY_ORBIT_IDENTIFICATION rows=403 failures=0;
SUPPLY_ZERO_EQUALITY_FAMILY pairs=18000 equality=1493 exact_family=True;
LOCK_SIGN_FAMILY dict_rows=4080 basin=1316; MODULE_CONSISTENCY rows=32
mismatches=0 — every number matching the records; the six new mutations
ALL exit 1 with EXPECTED_MUTATION_CAUGHT sentinels (direct invocations; my
first attempt reported exit 0 six-for-six from my own zsh loop bug — the
direct per-command re-runs are the evidence, and the false alarm is
recorded here as audit narrative, the 136.2 paraphrase-bug species). (3)
The three decisive refutation grounds were already verified by my own
arithmetic at PLAN (K seed-1 sign; D g₁ ∈ GL₂(Z[1/6]); E (2,1) equality +
1^∞ lock) and the root's countersign 159CAC24 independently re-verified
all three — triple-sourced. (4) The ordered PERTIF repair diffed against
the committed page: the other-world pin replaced by exactly the filed
shape (report commit `1703e424` + adopted `evidence/verify/` keeper path,
node-memory path dropped) and the owner-grade noun repaired at surviving
strength ("TIF* counterexample class", 1110 witness named inline); the
two sibling mirrors (tape_weld_dichotomy, minimal_gap_object) carry the
identical shape. (5) Staging integrity: manifest digest recomputed =
`f39f4131…a82410` (matches); `git apply --check FINAL_PROMOTION.patch`
clean at HEAD `066a3865`; RESOLVE's (VII‴) label-collision fix confirmed
in the staged page (existing (VII‴) at line 385, new clause filed as
(VII⁗) at line 443). (6) Two-surface honesty spot-read on all four (V)
records (frozen-pin verdicts only, repaired bytes inherit nothing, no
promotion language); no tier above 0 anywhere in the staged surface; NO
MINT (L668–L682 intact).

Chain provenance: ATTACK (pin gpt-5.6-sol; first seat failed exit 143,
retry exit 0 $12.04; activity row carries no model column — **pin + NOT
VERIFIED** per the standing attribution rule), CONVERGE (claude-opus-5,
matches pin; retry seat after exit-143 death; five §1 reproductions HELD,
four §2 verdicts HELD, four new findings §3 incl. the lead finding, one
cosmetic line-width finding), RESOLVE (claude-fable-5, matches pin;
inherited map ADOPTED after 46/46-leg own-hand verification; built the
final staging: four tracked evidence legs, (VII⁗) filed with the label
fix + converse argument, E family fences, D module note, PERTIF + two
mirrors, records updated for the asserted countersign). All three records
stamped 136.3. The staging suite has now run under three seats plus this
one; the four new legs under two (RESOLVE + this seat).

**Verdict scope note:** SURVIVED covers the staged tier-0 filings, their
labels (candidate/Partial result throughout), and the grading execution.
The repaired/extended K/D/E/PERTIF/WELD/MINGAP bytes have had NO
fresh-context independent pass — they are the named verification docket
for the next leg (estate map); nothing here confers standing on them.

**Battery disposition addendum (this seat, before the fingerprint):**
the touched `evidence/main.py` set vs merge-base `40822e1a` is 78 legs
= the 77-leg cumulative set certified GREEN at 136.2 (marker
`tmp/review/battery_136_2.done`, ran-lists on disk) + ONE delta leg
(`sunit_alignment_bridge/evidence/main.py`, the 136.2 filing's own,
green at this seat from its tracked home, deterministic output
reproducing the committed snapshot). Per the compute-kill law the full
78-leg re-run is not duplicated; the honest boundary was answered
instead: the FIVE certified legs living inside this filing's touched
trees (minimal_gap_object, rj_affine, tail_fed, event_stream_cap,
hecke) re-ran green at this seat on the FILED bytes — the face-anchor
risk is the one way page edits can red an unchanged leg. Gates all
green at this seat post-filing (ledger --check, wiki update math
"Nothing to update", wiki lint math 532 notes, reflint, display-gate
0/176, lint.sh, memory lint). Zero tracked output drift (git status =
exactly the 33-file filing + node memory/plans). No background jobs.

**Fingerprint addendum (computed after all writes, 2026-08-01T05:56Z):**
token `7d9617a8f543122d4737cb1ec80dbd031bb5fcb6`, from the worktree
root, exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)$NODE_DIR/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)$NODE_DIR/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

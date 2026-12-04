---
name: research/spine_potential/g1_tower_kill_l527/leads/sturmian_conjugacy_transcendence
desc: |
  Open literature lead: De Jesús's unrefereed 2026 Zenodo note claims
  that the conjugacy values of the characteristic Sturmian word, its
  0- and 1-prefixed forms and their shifts are transcendental for every
  irrational slope below (3 + √5)/(4 log2 3), about 0.8259, the
  canonical slope log3 2 included. Its height control re-derives from
  balance; Ridout's theorem at 2 does the rest. Sturmian words fail H1,
  so L527's kill target is untouched.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-13T12:22:52Z
updated: 2026-12-04T05:14:11Z
---

# research/spine_potential/g1_tower_kill_l527/leads/sturmian_conjugacy_transcendence

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

***

**Status: open lead (tier 0; literature context).** Nothing here is
consumed by a claim, and nothing moves standing.

**The deposit.** Elias De Jesús, "Transcendence of the 3x+1 Conjugacy
Map on Sturmian Words", Zenodo concept DOI 10.5281/zenodo.23210794, CC
BY 4.0, unrefereed. Its Zenodo records are 10.5281/zenodo.23210795
(2026-10-07),
[10.5281/zenodo.23241415](https://doi.org/10.5281/zenodo.23241415)
(2026-10-08, 27 pages, the version read here), 10.5281/zenodo.23460713
(2026-10-18) and 10.5281/zenodo.24015456 (2026-11-06). The note's
Appendix C says that the 2026-10-08 version changes nothing mathematical
from the first. The same note is posted on Hexagon as
[hexagon:2611.00108](https://hexagonmath.org/2611.00108v2): version 1 of
November 4, 2026 (20 pages) and version 2 of November 6, 2026 (21 pages;
its header gives November 5). It is also on SSRN as
[10.2139/ssrn.7584439](https://doi.org/10.2139/ssrn.7584439), whose
Crossref record was created 2026-10-08. The later records' abstracts and
the Hexagon page, read 2026-11-25, state the same Corollary 1.4 range,
and the Hexagon page says that AI tools assisted with adversarial
auditing, literature search, computation and drafting; the later PDFs
were not read. The note reports Theorem 1.3 and Corollary 1.4
machine-checked in Lean, with Ridout's theorem as the one assumption, in
the author's repository innerlightr-wq/number-theory at tag
sturmian-transcendence-lean-v1.1. Its `lean-toolchain` pins
`leanprover/lean4:v4.34.0`, outside the range that the advisory of
2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states as
affected (all Lean 4 versions up to and including v4.31.0, with
nightlies through 2026-07-27). That development was not built here.

**The claim.** Let Φ be the Bernstein–Lagarias conjugacy, which
[[research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|the
Φ-dictionary identifies term by term with the corpus's 2-adic seed ν]],
and c_γ the characteristic Sturmian word of irrational slope γ in
(0, 1). Corollary 1.4 states that Φ(c_γ), Φ(1c_γ), Φ(0c_γ) and the
values of every shift of these words are transcendental whenever
γ < γ* = (3 + √5)/(4 log2 3), about 0.82590 (page 3). Theorem 1.3
gives the same conclusion for larger γ under the hypothesis
ice(c_γ) > 2A(γ), where ice is the initial critical exponent and
A(γ) = max(1, γ log2 3). The note disclaims (§1.4) any statement on
integer orbits, on the Periodicity Conjecture in general, and on other
intercepts.

**How the proof runs.** (1) Periodic shadows: for a word w of length
ℓ with k ones, Φ(w^∞) = c_w/(2^ℓ − 3^k) with
c_w = Σ 3^(k − k_(i+1)) 2^i over the ones (López–Stoll 2009), the
corpus's word constant with its conductor up to sign. (2) The
isometry v2(Φ(v) − Φ(w)) = lcp(v, w) turns agreement with a periodic
word into 2-adic approximation depth. (3) Repetition: the prefix of
c_γ of convergent length q_k agrees with its periodic extension for
q_(k+1) + q_k − 2 letters (Berthé–Holton–Zamboni, the agreement length
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
proves as its Lemma P at the canonical slope's supercritical rungs), and
ice(c_γ) ≥ 1 + φ for every irrational γ, which follows from what the
corpus's
[[../library/berthe_holton_zamboni_2006_initial_powers/theorem_1_2|Berthé–Holton–Zamboni
page]] records: ice is at most 3 only when it equals 1 + φ. (4) Height
control, below. (5) Ridout's p-adic Roth
theorem at the place 2: rational approximations with exponent above 2
in the height force transcendence. Along the convergents the
approximation exponent has limsup at least ice(c_γ)/A(γ), so
ice(c_γ) > 2A(γ) suffices,
and the floor 1 + φ gives it whenever 2A(γ) < 1 + φ, that is,
γ < γ*.

**The height control, checked.** The bound re-derives from balance
alone. For a prefix W of c_γ of
length ℓ with k ones, the count of ones satisfies
|k_(i+1) − (i+1)k/ℓ| < 1, so k − k_(i+1) < k(ℓ − 1 − i)/ℓ + 1. Each
term 3^(k − k_(i+1)) 2^i of the numerator is then at most three times a
weighted geometric mean of 2^ℓ and 3^k, hence at most
3 max(2^ℓ, 3^k), and there are k ≤ ℓ terms: c_W ≤ 3ℓ max(2^ℓ, 3^k).
The denominator satisfies |2^ℓ − 3^k| < max(2^ℓ, 3^k), so the reduced
height of Φ(W^∞) is at most 3ℓ max(2^ℓ, 3^k). Since k < γℓ + 1 for
prefixes, that is below 9ℓ 2^(A(γ)ℓ). The constant A(γ) depends on the
slope only, the loss log2(9ℓ) is explicit, the bound holds at every
prefix length, and it bounds numerator and denominator alike; it is
the bound the Ridout step consumes. The threshold arithmetic also
checks: (1 + φ)/2 exceeds 1, so the binding branch of A is γ log2 3,
which gives γ* as stated. An earlier exact computation, not rerun here
and with its program not in the repository, tested the two bounds at
every prefix length from 2 to 3000 for five slopes (log3 2,
(√5 − 1)/2, √2 − 1, √3 − 1, and 2√2 − 2, which is above γ*) and
found no failure. At the 52 convergent lengths it reached, up to
24727 at log3 2, the agreement length q_(k+1) + q_k − 2 and the
isometry both held. The measured log2 H/ℓ is about 1.0005 at
ℓ = 24727 at log3 2, where A = 1, and within 0.0002 of A at √3 − 1
and at 2√2 − 2. So on these data A(γ) is the growth rate of the
heights, and a better height bound for the same periodic words would
not move γ*; the note says so in its §9.2.

**The canonical slope.** At γ = log3 2 the product γ log2 3 is exactly
1, so A = 1 and the hypothesis reads ice > 2, which the universal
floor 1 + φ supplies. No assumption on the partial quotients of
log2 3 is needed; they govern only the size of the approximation
exponent (the note's Theorem 6.1). The corpus's canonical word
W = 0c_β with β = log3 2, the word of L583, is the 0-prefixed form, so
the note's Corollary 1.4 makes ν(W) transcendental. L583's Theorem C
shows that no positive integral T-orbit realizes that word, through
finite windows at every value scale; the note instead excludes an
algebraic seed for the whole infinite word and says nothing about
finite windows.

**Where it bears.** The
[[research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|Φ-dictionary]]
records no published partial result on any slice of the open half of
the Periodicity Conjecture beyond density floors and cycle exclusions,
and the
[[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/_index|eventually-periodic
record]] leaves that half, rational seed to eventually periodic word,
open. On the Sturmian family, Monks–Yazinski's density floor already
excludes a rational seed at every slope below log3 2, though not at the
canonical slope itself. The genre's first entries on the whole family
are three unrefereed 2026 notes, unread here, that claim irrationality
of Φ at every slope and intercept: Pham's of 22 July, Cassidy's of
September, posted first, and the same author's earlier note
(10.5281/zenodo.23108370); if they hold, they settle the open half on
the Sturmian family. This note credits Cassidy with first proposing
transcendence, and its new content is transcendence on the shift
orbits of c_γ, 0c_γ and 1c_γ for γ < γ*, a stronger conclusion on that
sub-family. The
dictionary's first nearest-miss item, a statement reading the binary
digits of Φ against word structure, stays empty, as does the same
entry among the
[[research/spine_potential/g1_tower_kill_l527/leads/reformulation_quarry_census/_index|reformulation
census's]] standing empties: the note's digit-complexity table for
Φ(c_(log3 2)) (§1.6) is a computation, not a theorem. The note bears
nothing on the kill target: Sturmian words have bounded runs, so none
satisfies H1, and the method does not transfer as it stands to
growing-run words, whose height exponents are larger.

**What would upgrade it.** Card the note, whose license is open, with
its transcription; read Ridout's theorem in the form the note quotes
(Bugeaud–Kekeç 2018, Theorem 1.3) against the original; build the
Lean development. The same author's earlier irrationality note
(10.5281/zenodo.23108370), which the deposit cites for every slope and
intercept, was not read.

**Fence.** Literature is tier-0 context: this lead verifies no claim,
asserts no tier and moves no frontier.

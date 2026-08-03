---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/degree_two_carry_forms
title: The degree-two carry-form decision
desc: |
  The complete decision of the S-degree-<=2 carry-form class as an
  instrument class for the closure congruence: (1) the universal
  quadratic collapse -- every quadratic vanishing on the closure
  hyperplane mod Delta is closure x linear, so the universal proof
  route is a re-encoding; (2) the fixed-partition trichotomy --
  re-encoding, pivot realizability, or frozen degeneration, with
  pivot realizability a small-residue condition on the LINEAR
  closure form; (3) the vacuity trap -- searching for
  nonzero-remainder witnesses at the corner is unfalsifiable;
  (4) locally adaptive cut rules change nothing; (5) word-measurable
  conditioning (adaptive coefficients or global cut rules at full
  granularity) is predicate-complete: the class degenerates, no wall
  or mechanism exists there, and all content is the conditioning
  predicate, which the class cannot prove; (6) residue factorization
  -- at every conditioning granularity, all mod-Delta content of any
  carry-form congruence factors through the single linear pivot
  congruence; closure is consumable exactly once, and linearly. No
  branch contains new arithmetic of Delta. The class's surviving
  Delta-consumption is the linear form's small-residue containment
  (the linear_form_kernel lead's object). Tier 0, rungs per result.
tags: []
sources: []
created: 2026-07-31T08:52:22Z
updated: 2026-07-31T08:52:22Z
---

# The degree-two carry-form decision

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/_index|..]]

***

**Tier: 0 (author-recorded).** Rungs are stated per result; no
verification tier is asserted anywhere on this page. Produced by the
2.14 chain (ATTACK: the universal wall and its companion walls;
CONVERGE: the trichotomy, corollaries, and local-adaptive closure;
RESOLVE: the granularity closure and the method-independent engines).

## 1. Setting and the class

Notation as on
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/carry_collapse|the
carry_collapse page]]: words \(W\) over \(\{1,0\}\) (odd/even steps),
odd count \(K(W)\), length \(A(W)\), carry \(S(W)\), defect
\(D(W)=2^{A(W)}-3^{K(W)}\). Fix a cell \((K,A)\) with
\(\Delta=2^A-3^K\ne0\), \(N=|\Delta|>1\); \(N\) is odd and prime to
\(3\), so every \(2\)-\(3\) monomial is a unit in
\(R=\mathbb Z/N\mathbb Z\).

A **partition fiber** is a choice of cut positions *and* the per-block
cells \((A_i,K_i)\), \(i=1..m\) (\(\sum A_i=A\), \(\sum K_i=K\)): the
words of the fiber are the cell words whose blocks at those cuts carry
exactly those one-counts. This precision is load-bearing — the
separability lemma below is FALSE for "fixed cuts, any one-counts";
an instrument whose coefficients ignore the block one-counts is
handled fiber-by-fiber (finitely many one-count vectors per cut).

- \(C_i=\{S(v): v\text{ a word of cell }(A_i,K_i)\}\) — the block
  carry set.
- \(L(X)=\sum_i u_iX_i\),
  \(u_i=2^{A_1+\cdots+A_{i-1}}3^{K_{i+1}+\cdots+K_m}\) — the closure
  form in the formal atomic carries \(X_i=S(B_i)\), from the exact
  concatenation identity \(S(UV)=3^{K(V)}S(U)+2^{A(U)}S(V)\). Every
  \(u_i\) is a unit in \(R\).
- **The closing set** \(Z=\{x\in\prod_iC_i:\Delta\mid L(x)\}\). By the
  cycle equation (L2, tier 2) and concatenation, \(Z\) is exactly the
  set of block-carry tuples of fiber words \(w\) with
  \(\Delta\mid S(w)\), base point \(x=S(w)/\Delta\).
- \(\operatorname{Rem}_L(q)\) — the normal form of \(q\) modulo \(L\)
  over \(R\): divide by the monic unit-pivot linear polynomial;
  \(\operatorname{Rem}_L(q)=0\) iff \(q=Lh\) over \(R\).

**The class.** An S-degree-\(\le2\) carry form is a \(\mathbb Z\)-linear
combination of \(2\)-\(3\)-monomial coefficients times products of
\(S(\cdot)\) and \(D(\cdot)\) over contiguous cyclic factors, of total
\(S\)-degree \(\le2\); after concatenation-expansion and
\(D\)-expansion it is a polynomial \(q\) of total degree \(\le2\) in
the atomic carries of a common-refinement fiber. An **instrument** is
such a form (or a conditioned family of them) whose congruence
\(\Delta\mid q(X(w))\) holds for every closing word; its **exclusion
set** is the set of words at which the congruence fails.

## 2. The universal quadratic collapse — rung: candidate proof

> **Theorem (universal wall).** A polynomial \(q\) of total degree
> \(\le2\) satisfies
> \(\forall\xi\in R^m:\ L(\xi)=0\Rightarrow q(\xi)=0\)
> **iff** \(q=Lh\) in \(R[X]\) for a linear \(h\).

**Proof.** (⇐) immediate. (⇒) The pivot coefficient \(u_m\) is a
unit; division by the monic
\(X_m+u_m^{-1}\sum_{i<m}u_iX_i\) gives \(q=Lh+r(X_1..X_{m-1})\) with
\(\deg r\le2\). Every \(\xi'\in R^{m-1}\) extends to a hyperplane
point (set \(\xi_m=-u_m^{-1}\sum_{i<m}u_i\xi_i\)), so \(r\) vanishes
identically on \(R^{m-1}\); evaluation at \(0,\pm e_i,e_i+e_j\) (with
\(2\) a unit mod odd \(N\)) kills every coefficient. \(m=1\):
\(q=q_{11}X_1^2=L\cdot(u_1^{-1}q_{11}X_1)\). ∎

Notes. (i) The statement covers inhomogeneous \(q\) (total degree
\(\le2\)), so mixed S-degrees \(2,1,0\) cannot escape. (ii) The only
hypothesis used is a unit pivot; the odd modulus enters only through
unit-ness of the \(2\)-\(3\) coefficients. (iii) Rotation adds
nothing: for \(w=UV\), the cell relation gives
\(2^{A(V)}S(UV)\equiv3^{K(V)}S(VU)\pmod N\) with unit multipliers, so
**every cyclic base cut defines the same hyperplane**.

**Scope sentence, filed as prose judgment (not theorem):** "every
degree-two congruence whose proof uses only concatenation, closure,
and the cell relation is the closure congruence times a linear carry
form." No formal proof calculus is defined here; the load-bearing
content is carried by the theorem (membership in the universal class)
and by the trichotomy and factorization below, which need no calculus.

## 3. The fixed-partition trichotomy — rung: candidate proof

> **Lemma A (fiber separability).** For a partition fiber, the set of
> block-carry tuples realized by the fiber's words is exactly
> \(\prod_iC_i\).

**Proof.** Concatenating any block words of the fixed cells gives a
fiber word; cutting a fiber word gives block words. ∎ (For a fixed
partition the carry language has no cross-block coupling of its own:
the counting constraint \(\sum K_i=K\) *is* the fiber, already spent.)

> **Lemma (three-carry set).** A block cell with \(K_i\ge1\),
> \(A_i\ge K_i+2\) has three carries with pairwise unit differences
> mod \(N\) (\(2^{K_i-1},2^{K_i},3\cdot2^{K_i-1}\)).

> **Theorem B (trichotomy).** Let \(q\) have total degree \(\le2\) and
> assert \(\Delta\mid q(x)\) on \(Z\); let every block satisfy
> \(K_i\ge1\), \(A_i\ge K_i+2\). Exactly one of:
> 1. \(\operatorname{Rem}_L(q)=0\): the universal wall's class — the
>    congruence holds at every formal hyperplane point and excludes
>    nothing (closure × linear, a re-encoding).
> 2. \(\operatorname{Rem}_L(q)=r\ne0\): then \(r\) fails somewhere on
>    the free product \(\prod_{i<m}C_i\) (unit-Vandermonde
>    interpolation on the three-carry grid, inside the product by
>    Lemma A), so the assertion holds only because
>    \(\operatorname{proj}Z\) omits grid points — and
>    \(\operatorname{proj}Z\) is exactly the **pivot-realizable** set
>    \(\{x':g(x')\bmod N\in C_m\bmod N\}\),
>    \(g(x')=-u_m^{-1}\sum_{i<m}u_ix_i\).

> **Corollary C (small-residue form).** If
> \(2^{A_m-K_m}3^{K_m}<N\) then \(C_m\subset[0,N)\) without wraparound
> (\(\max C_m=2^{A_m-K_m}(3^{K_m}-2^{K_m})\)), and pivot realizability
> reads: the least nonnegative residue of a *linear* carry form lands
> in an explicit sparse set of small integers. At the corner cell the
> hypothesis holds for every balanced partition with \(m\ge2\)
> (it is \(A_m+K_m(\log_23-1)<A-74\), supplied by the certified
> \(\Delta>2^{A-74}\)). **The quadratic contributes no arithmetic of
> its own:** a case-2 instrument's force is a statement about the
> linear closure form hitting a sparse small set — the
> [[spine_potential/L526_no_nontrivial_t_cycles/leads/linear_form_kernel/_index|linear_form_kernel
> lead]]'s closest-vector object.

> **Theorem D (vacuity trap).** The space of quadratics vanishing on
> \(\operatorname{proj}Z\) has dimension
> \(\binom{m}{2}-\operatorname{rank}(\text{conditions from }Z)\); if
> \(Z=\varnothing\) it is the whole quadratic space. At the corner,
> "there is a nonzero-remainder quadratic vanishing on every genuine
> closing word" is implied by L526's own conclusion: **searching for
> such witnesses is unfalsifiable — only a proved small-residue
> containment counts.** (Pricing rule: reject zero-remainder forms AND
> searched-up nonzero-remainder witnesses; demand the containment
> proof.)

> **VERDICT (independent verification, refuted-as-stated — the
> dimension clause only).** Theorem D's opening dimension formula is
> false over the composite modulus: at the in-domain cell
> \((K,A)=(4,8)\), \(N=\Delta=175\), the space of quadratic
> coefficients vanishing on the projection is
> \(\{0,25,50,75,100,125,150\}\) — cardinality 7, while free
> \(\mathbf Z/175\)-modules have cardinality \(175^k\); the solution
> set is a non-free module and no dimension formula of the stated
> shape describes it. Repair options, either sufficing: restrict the
> clause to prime moduli, or restate it componentwise via CRT /
> Smith normal form. **The vacuity warning — the clause the corpus
> actually consumes (the empty-\(Z\) unfalsifiability of witness
> searches and the pricing rule) — SURVIVED the same pass**, as did
> the universal collapse (§2), Lemma A, E/E′, Theorem F (§5, "no
> smuggled premise, no field assumption"), and G/H under the
> \(K\le A-2\) fence. Verification pending countersign; no tier is
> asserted. Secondary note from the same pass: §10's "exact
> arithmetic" blanket overstates one corner-gap leg computed in
> 80-digit Decimal (an exact-Fraction certificate covers the same
> window, so no conclusion rides on it).

## 4. Letter-level and locally adaptive cuts — rung: candidate proof

> **Theorem (Hamming-slice classification).** Over any ring where
> \(2\) is a unit, \(A\ge4\), \(2\le K\le A-2\): a homogeneous
> quadratic in a homogenizing unit \(t\) and letter carries
> \(b_i\in\{0,1\}\) vanishing on every cell word is
> \((\sum_ib_i-Kt)(\alpha t+\sum_iv_ib_i)+\sum_i\mu_i(b_i^2-tb_i)\).
> Fixed count and Boolean idempotence — both \(\Delta\)-free — are the
> complete fixed-coefficient degree-two identities on the full cell.
> (The hypothesis \(K\le A-2\) is load-bearing: at \((A,K)=(6,5)\) the
> kernel dimension is 16, not \(A+1=7\).)

> **Lemma A′ (local rules stay separable).** If an adaptive cut rule's
> shape assignment is a conjunction of per-block conditions
> (\(w_i\in W_i'\subseteq W_i\)), the realized carry set is
> \(\prod_iC_i'\), and Theorem B applies verbatim wherever each
> \(C_i'\) retains a unit-difference triple.

> **Theorem H (fat blocks stay walled).** Under "every block starts
> with a one", the three-carry triple lies inside the sublanguage
> exactly when \(K_i\ge2\); with all \(K_i\ge2\), \(A_i\ge K_i+2\) the
> trichotomy is unchanged.

> **Theorem G (frozen degeneration).** A \(K_i=1\) block under that
> rule has the singleton carry set \(\{1\}\); the canonical cycle
> decomposition freezes every variable (\(L(1,..,1)=S(w)\) exactly),
> any quadratic in frozen variables is a shape constant, and the
> congruence lands on the
> [[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/full_modulus_exponential_congruence/_index|full_modulus
> lead]]'s object (whose \(m=1,2\) cases are killed there).

## 5. The granularity closure — rung: candidate proof

The trichotomy conditions on block-local data. The two shapes outside
it — coefficients adapted to the word, and genuinely global (non-local)
cut rules — **degenerate rather than survive**:

> **Theorem E (word-conditioned degeneration; predicate-completeness).**
> Fix any cell with \(N>1\). For EVERY predicate \(P\) on the cell's
> words with \(\{w:\Delta\mid S(w)\}\subseteq P\), the family
> \[
>   q_w \;=\; c(w)\,S(w)\,S(B_1(w)),\qquad c(w)=[\,\neg P(w)\,],
> \]
> over the cut-after-the-first-one partition (first block
> \(1\)-preceded-by-\(z\)-zeros… i.e. \(B_1=w[0..z]\), cell
> \((z+1,1)\), carry \(2^z\), a unit mod \(N\)) satisfies:
> (i) each \(q_w\) is in the posed class (a product of two contiguous
> cyclic factor carries with an integer coefficient), and after
> expansion \(q_w=c(w)\,L_w\!\cdot\!X_1\) lies in the **universal
> class of its own fiber** (\(\operatorname{Rem}_{L_w}(q_w)=0\)) — its
> congruence is derivable from closure alone;
> (ii) the family is a valid instrument;
> (iii) its exclusion set is **exactly** \(\neg P\).

**Proof.** (i) \(L_w X_1\) is closure × linear. (ii) If
\(\Delta\mid S(w)\) then \(\Delta\mid S(w)\cdot2^z\); and \(c(w)=0\)
on \(P\supseteq\) the closing words. (iii) For \(\neg P(w)\):
\(q_w(X(w))=S(w)2^z\), and \(2^z\) is a unit, so the congruence fails
iff \(\Delta\nmid S(w)\) — true on all of \(\neg P\) by the
hypothesis. For \(P(w)\): \(q_w=0\). ∎

**Consequence.** At word-measurable conditioning the class realizes
*every* exclusion predicate on the non-closing words — even within the
fiber-universal (wall) subclass. The class carries **no mechanism as a
class**; no wall theorem for it can exist (any claimed wall is refuted
by the family built from its own survivor set); and every instrument's
entire content is its conditioning rule \(c\), which the carry-form
apparatus does not derive. More generally, a family conditioned on any
fiber structure \(\sigma\) realizes exactly the \(\sigma\)-measurable
predicates: **conditioning granularity, not quadratic algebra, is the
only dial.**

> **Corollary E′ (global cut rules degenerate identically).** The same
> exclusion content rides a pure cut rule with fiber-fixed recipes:
> send \(P\)-words to the trivial cut (\(m=1\); fiber multiplier
> \(0\)) and \(\neg P\)-words to the first-one cut (recipe
> \(L\cdot X_1\); multiplier \(1\)). All conditioning enters through
> the rule; the coefficients are functions of the fiber alone. Hence
> "genuinely global cut rules" — the shape left open by the
> local-adaptive closure — are, at full rule granularity, likewise
> predicate-complete: not a surviving mechanism.

> **Theorem F (universal residue factorization).** For ANY cut rule
> (fixed, local, or global), any fiber \(F\), and any form \(q_F\) of
> total degree \(\le2\) on \(F\)'s variables, with
> \(r=\operatorname{Rem}_{L_F}(q_F)\): the congruence
> \(\Delta\mid q_F(X(w))\) holds for every closing \(w\in F\) **iff**
> \(r\) vanishes mod \(N\) on \(\operatorname{proj}(Z_F)\). The
> closing condition on tuples is the single linear congruence
> \(x_m\equiv g(x')\ (\mathrm{mod}\ N)\) within \(F\)'s realized set.
> Hence **every degree-\(\le2\) instrument's mod-\(\Delta\) content
> factors through the linear closure congruence**; the quadratic layer
> chooses a variety containing a set it does not help define.

**Proof.** \(q=L h+r\) by division at the fiber's unit pivot; on
closing tuples \(L\equiv0\). ∎

*Remark (degree-free).* The division step nowhere uses
\(\deg q=2\): the same factorization holds at every \(S\)-degree.
Closure is consumable exactly once, and linearly, by any carry-form
congruence instrument of any degree. (The trichotomy's interpolation
leg, by contrast, is degree-sensitive — a degree-\(d\) analogue needs
\(d+1\) pairwise-unit-difference carries per block, which is
cell-dependent for \(d\ge3\): the differences involve \(2^j-1\)
factors not automatically prime to \(N\).)

## 6. The decision

| conditioning granularity | verdict | carrier |
|---|---|---|
| fixed partition fiber | closure re-encoding (vacuous), or pivot realizability (a small-residue condition on the LINEAR form), or frozen degeneration (exponent-vector condition) | §2, §3, §4 |
| locally adaptive rules | the same trichotomy verbatim | §4 |
| word-measurable conditioning: adaptive coefficients or global cut rules | predicate-complete degeneration — no mechanism, no wall possible; all content is the conditioning predicate, unprovable inside the class | §5 E, E′ |
| every granularity, every degree | all mod-\(\Delta\) content factors through the one linear pivot congruence | §5 F |

**No branch contains new arithmetic of \(\Delta\).** The class's
entire surviving \(\Delta\)-consumption is pivot realizability of the
linear closure form — a small-residue containment, the
[[spine_potential/L526_no_nontrivial_t_cycles/leads/linear_form_kernel/_index|linear_form_kernel]]
object. The chart-ranked demand "genuinely new arithmetic consuming
\(\Delta>0\)" is **not served by the S-degree-2 route**; the route's
residue-half demand re-prices to **a proved small-residue containment
for the linear closure form**. \(S\)-degree-\(\ge3\) forms remain
formally open as a class, but Theorem F's factorization already binds
them: closure spends once, linearly, at every degree; only the
interpolation leg would need new (cell-dependent) input.

## 7. Sign-site and twin accounting

The affine \(+1\) enters exactly through the carries \(X_i\), which
vanish for the homogeneous map; quadratic forms are even under the
twin's sign flip \(S_-=-S_+\), so the class spends nothing at the
sign. The walls here exclude no words and owe no twin-spend; any
attempt to use a universal-class congruence as an exclusion is
twin-transportable and pre-killed (the twin cells \((2,3)\), \((7,11)\)
are inhabited). Corollary C's no-wrap hypothesis is corner-specific
through the certified \(\Delta>2^{A-74}\): on the twin cell \((7,11)\),
\(|\Delta|=139\) is toothless — stated as a scope fact, since this page
proves no exclusion. The twin cell \((2,3)\) has \(|\Delta|=1\): the
entire congruence layer is vacuous there, so every congruence-shaped
statement on this page is tested against \((7,11)\), the inhabited twin
cell with \(N>1\). Theorem E's construction is sign-blind by design —
verified on the twin cell — which is exactly its point: it encodes
predicates, it does not exclude cycles.

## 8. Anchor record

The mandatory rename test fired on the 2.14 instrument branch: the
universal complementary-pair candidate's numerator is the closure form
itself (for complementary \(U,V\) the two closure numerators are
\(S(UV)\), \(S(VU)\) — unit multiples of \(L\)), so the candidate was
the anchor-4 (\(m=2\) complement) re-encoding, and the branch was
re-aimed to the walls recorded here. Fourth consecutive
anchor-test kill of a re-encoding; the door's one-sided kill test
(degree \(\le1\)) does not catch this class — the anchor test does.
Bilinear collapse and the
[[g0_cycles/L618_depth_m_collapse_identity/_index|L618]] family are
carry-degree-one anchors; L573's conductor comb is a proper-divisor
family outside the full-hyperplane class.

**Published frontier (the committed scout2 Böhm–Sontacchi brief):** no
published bilinear/quadratic layer exists on the cycle-equation
numerators, so the collapse and factorization results above are
corpus-bespoke at that layer; each individual algebraic step is
elementary and no literature novelty is claimed for it.

## 9. Dead ends this page closes (walling bricks are theorems)

- **The universal quadratic proof route** (any conditioning): §2 — a
  re-encoding, exactly.
- **Separable block validity as the escape relation**: §3 Theorem B —
  killed by three-carry interpolation on the fiber product.
- **Fixed-coefficient letter/counting identities**: §4 — generated by
  fixed count and Boolean idempotence, both \(\Delta\)-free.
- **Locally adaptive cut rules**: §4 — trichotomy verbatim (fat
  blocks) or frozen (a \(K_i=1\) block).
- **Witness search at the corner** (nonzero-remainder forms found by
  search): §3 Theorem D — unfalsifiable, dead as a research move.
- **Adaptive coefficients and global cut rules as mechanism classes**:
  §5 — predicate-complete degeneration; nothing to wall, nothing to
  gain.

## 10. Evidence

All engines are stdlib-only, exact integer/Fraction arithmetic, and
take an output directory argument; each writes `report.json` and
prints `checks=<n> failures=0` then `status=pass`.

- `evidence/degree_two_carry_forms/main.py` — the trichotomy engine:
  fiber separability at 6 partitions (realized == product, up to 7776
  tuples), unit-difference triples, a planted nonzero remainder
  nonzero at every grid point, `proj Z` == pivot-realizable at all 6
  partitions, the corner no-wrap arithmetic at 80-digit scale with the
  sign control, and the vacuity-trap dimension counts; 13 checks, 4
  controls (mismatched spec, lopsided partition, truncated-surrogate
  sign reversal, nonempty-Z rank witnesses).
- `evidence/degree_two_carry_forms/adaptive.py` — the local-adaptive
  closure: sublanguage separability for two local rules at 10
  (rule, cell) pairs, the K_i >= 2 boundary exact across 77 cells, the
  frozen degeneration at 5 cells; 7 checks, 3 controls (a genuinely
  global rule breaks separability: 15/36, 55/216, 180/400).
- `evidence/degree_two_carry_forms/granularity.py` — the granularity
  closure: Theorem E at cells (2,4), (3,6), (5,8) and twin (7,11)
  (N = 7, 37, 13, 139) across 5 predicates each — exclusion set equals
  the predicate complement EXACTLY in all 20 runs, with the exact
  S(w) = L(X(w)) invariant, per-word fiber-universality, and unit
  first carries; Corollary E′ at (2,4) and (7,11); Theorem F verified
  non-vacuously on a genuinely global fiber at (7,11) and (2,4)
  (216-form battery, both verdict classes inhabited) plus the empty
  global fiber at (5,8) as a live vacuity-trap witness; 15 checks, 6
  controls (flipped conditioning, dropped L factor, punctured
  hypothesis, perturbed closure vector, perturbed pivot, N=1 scope).
- `evidence/degree_two_carry_forms/crosscheck.py` — method-independent
  cross-checks: the universal collapse by exhaustive SET equality on
  Z/35, Z/49 (m=2) and Z/7 (m=3); identity (1) exact over Z; the
  (2,4) and twin (7,11) closing censuses; fiber separability by
  position-DP; `proj Z` == pivot-realizable by whole-cell direct
  enumeration; 14 checks, 2 controls (shifted plane, perturbed closure
  vector).
- `evidence/degree_two_carry_forms/corner_sign_certificate.py` —
  certified exact-rational enclosure (arctanh series, Fraction tails;
  no floating point): eps = A − K·log2(3) in
  [1.284107e−22, 1.284108e−22], so Delta > 0 at the corner; and
  2^(A−74) < Delta < 2^(A−73), reproducing the door's certified F4
  lower bound by an independent method and adding the certified upper
  side; 5 checks, 2 controls (the 1.585 surrogate reverses the sign;
  a low-precision run returns UNDECIDED rather than a verdict).
- `evidence/degree_two_carry_forms/quadratic_wall.py` and
  `independent_division_check.py` — the 2.14 ATTACK engines (56 and 11
  checks): exhaustive classifications over F_13 and Z/25, the
  three-carry grid, exact integer quotient collapse at the proxy cells
  (5,8), (41,65), (306,485) with unreduced coefficients >= Delta, the
  Hamming-slice kernel at (8,5) and the exhaustive (4,2) brute force
  (177147 forms; 243 = 3^(A+1) zero functions, sets equal), and the
  four anchors. **Controls honesty:** of `quadratic_wall.py`'s five
  named controls, three are genuine mutations (`add_remainder`,
  `drop_delta`, `wrong_relation`); `even_modulus` and `anchor_mislabel`
  are vacuous as controls (the former's detection is a tautology and
  both run the unmutated suite) — the odd-modulus-necessity substance
  lives in `independent_division_check.py`'s witness (x²−x over Z/2)
  instead. The anchor-3 check is a type-level comparison, not a
  computation; the mathematical judgment behind it is recorded in §8.

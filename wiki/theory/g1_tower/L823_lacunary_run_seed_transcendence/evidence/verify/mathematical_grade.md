---
name: theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/mathematical_grade
desc: "Adversarial assessment of the frozen review's mathematical reasoning and exact consequence boundary."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/mathematical_grade

This is a grade of the retained original review, examined on 2026-10-20.
It is not a replacement review of the later L823 paragraph. References to
`../assets/verification_2026_10_20/review/` below identify the unchanged review being graded; its
`inputs/manifest.json` identifies the original mathematical paths and cuts.
Project mathematics is credited to Plasma AI.

## L823: the three vulnerable interfaces

The first attack was on the local degree factor and the height of the
*moving* tail. If an algebraic seed belongs to the chosen copy of
\(\mathbb Q_2\), then \(K=\mathbb Q(\nu)\) has completion \(\mathbb Q_2\)
at that embedding: its closure contains the closure of \(\mathbb Q\) and
is contained in \(\mathbb Q_2\). Thus the local degree is one and the
absolute normalization is \(|2|_v=2^{-1/[K:\mathbb Q]}\).
Using the unnormalized 2-adic absolute value here would incorrectly
remove the degree from the conclusion. The review retains the factor.

For a prefix of length \(r\), the cylinder recurrence bounds
\(0\leq C_r\leq3^r-2^r\). This follows by induction in each of the two
binary branches; it does not assume an integer orbit. The partial signed
sum is
\[
 P_k=(C_{r_k}-3^{A_k}+2^{r_k})/3^{A_k}.
\]
Both the denominator and the absolute numerator are at most \(3^{r_k}\)
before reduction. Consequently \(h(P_k)\leq r_k\log3\) and
\(h(F_k)\leq r_k\log3+O(1)\). The fixed algebraic constant in this last
bound is independent of \(k\). This addresses a moving-tail estimate,
not merely the height of one large unit.

The second attack was on strictness and the order of quantifiers in the
Subspace Theorem application. Fix the hypothetical degree \(D\), then a
fixed \(J\) violating the claimed bound, and choose
\(a>D\log_2 3\) below that limsup. On infinitely many indices write
\(R=r_{k+J}\geq a r_k\), \(\lambda=\log2/D\), and
\(\mu=\lambda-\log3/a>0\). The review's inequalities give, eventually,
\[
 h(F_k)\leq(\lambda-\mu/2)R,\qquad
 \widehat h(-F_k,X_k,Y_k,\ldots)\leq B R,\quad
 B=\lambda+2J\log3.
\]
Taking \(\delta=\mu/(4B)>0\) leaves a strict margin of at least
\(\mu R/4\). The local valuation of the sum is at least \(R\), so the
printed smallness inequality follows with the correct strict sign.
The set of places, the number of coordinates, and \(\delta\) are fixed
before \(k\) varies. No diagonal choice of an increasing cluster size is
passed to a finiteness theorem for a fixed dimension.

The third attack tried to make an exceptional subsum vanish. The signed
unit valuations interlace strictly:
\[
 r_j+d_j<r_{j+1}<r_{j+1}+d_{j+1}.
\]
A subsum containing the moving tail is, up to sign, an infinite signed
tail after deleting finitely many terms. It has a unique least valuation,
which cannot cancel. This handles **every** exceptional subsum required
by the source, including one consisting of the moving tail alone.
The increasing valuation of the \(Y_k\) coordinate also proves that the
contradiction supplies infinitely many distinct tuples. The proof does
not assume that the moving tail is itself a unit.

The selected source place is in the fixed set \(S\). Enlarging \(S\) by the
finitely many denominator places of \(F\) makes all moving tails
S-integers; the other coordinates are exact S-units of positive height.
For \(N=2J\), choose \(0<\epsilon<\delta/(N+2)\). The source's strict
unit-height inequality then holds. Positive height is essential: it
would not follow from a zero outside-S height for a root of unity.
The positive 2-exponents and positive 3-denominator exponents exclude
that problem here.

These checks corroborate the review's **refutation-failed** finding for
the full degree criterion. They do not supply a sharpness assertion.

## Published source fidelity

I read the supplied primary notation on printed p.320, all of Section 1
on pp.324–330, and the [Sc] entry on p.340, and inspected all nine supplied
visual crops. The coefficient domain is the nonzero algebraic closure;
tuple coordinates belong to the fixed number field. The application uses
permitted rational coefficients. The source's \(\widehat H\) is a product
of scalar heights, not projective height. Its factor
\((H(w_0)H_S(w_0)^{N+1})^{-1}\), its strict inequalities, and its
subsum condition match `../assets/verification_2026_10_20/review/source_interface.md`.

The proof's exceptional hyperplanes are not discarded. The review
reconstructs the maximal relation-space argument, reduction of the
coordinate count while retaining coordinate zero, and the truncation
lemma producing a forbidden 0–1 subsum. Bounded-height finiteness
justifies passing from distinct tuples to heights tending to infinity.
The printed \(\Lambda\) and \(L=\pi\Lambda|_{V_1}\) are different maps;
the retained derivation keeps them different. The final decomposition
needs \(x=\Lambda(y)+z\), not an unjustified assertion that
\({\rm Im}\Lambda+V_2\) is direct. The zero-coordinate reduction and the
argument excluding \(x_0\equiv0\) address the potentially misleading
sentence on p.325. No defect in the consumed specialization was found.

The separately published Subspace Theorem, basic absolute-height facts,
and the general primitive Perron theorem are explicit foundational
inputs. Their separate proofs are not in this closed examination.
No general Mahler theorem or alternative coset argument is substituted.

## L823 consequences and the successful attack

For eventual \(h\)-step growth by \(\eta>1\), iterating a fixed number
\(m\) of times gives a fixed cluster size \(mh\) and lower ratio
\(\eta^m\). This supplies the required unbounded supremum over *fixed*
cluster sizes. Finite prefixes act by a rational affine map with nonzero
coefficient. Solving that identity in both directions gives equality of
the generated fields, so the stronger assertion about exact algebraic
degree, not just transcendence, is justified.

For the paired dyadic word, summing the two equal runs at each scale gives
the two stated start asymptotics. The accumulated gaps are \(O(m)\) for
each fixed bound \(G\). Both parity subsequences have
\(r_{j+2}/r_j\to2\). Aperiodicity of the gaps does not enter, and no
uniform starting index across all bounds or scales is claimed.
The linked page's separate membership argument is not supplied. Its
existence or correctness is not certified by this grade; the arithmetic
conclusion here needs no such premise.

For the cascade, the review re-derives the supplied support rather than
citing L822's irrationality theorem. Positive integral headroom decreases;
the contraction gives \(R_i=O(i)\), \(U_i=O(i)\), and telescoping gives
the exact block lengths. Subtracting the last two cascade runs **and two
separating zeros** from the anchor yields
\(a_i=(76/25)L_i+O(i^2)\). Three starts later the next block begins its
first run at \(5L_i+O(i^2)\). Removing the single initial zero shifts
both by one. Hence the ratio tends to \(125/76>8/5>\log_2 3\).
The last strict inequality has the exact certificate \(3^5<2^8\).

The converse-looking lacunarity sentence was separately attacked.
The number of generated runs tends to infinity: a bounded number of
contractions cannot take an exponentially large initial headroom to
the linear stopping threshold. Reversing a fixed number of recurrence
steps from \(U_i=O(i)\) bounds any fixed number of the shortest initial
runs by \(O(i)\). At positions of order \(2^i\), their fixed-step ratios
tend to one. This defeats eventual uniform lacunarity for every fixed
step size. It does not prove that the supremum criterion fails, or that
the cascade seed is algebraic or transcendental.

The original polynomial-growth consequence has a real adverse witness.
The frozen review defines
\[
 r_0=0,\quad r_k=2k+4^m\quad(2^m\leq k<2^{m+1}),\quad
 d_j=1,\quad g_j=r_{j+1}-r_j-1 .
\]
Its positive gaps are one off boundaries, at least one on boundaries,
and two initially. The bounds
\(k^2/4<4^m\leq k^2\) prove two-sided quadratic comparability.
For a fixed \(J\), late intervals cross at most one dyadic boundary.
Noncrossing ratios tend to one; crossing ratios tend to four and occur
infinitely often. Thus the liminf is one and the limsup is four for
**each** fixed \(J\). The construction refutes both the ratio-one
sentence and its claimed survival of the rational necessary condition
under polynomial boundedness or comparability. It does not refute the
degree criterion, imply transcendence by the infinite-supremum
corollary, or establish DIV*/TENDING for this witness.

The original review already treats the distinct hypothesis
\(r_k\sim Ck^p\), factors the ratio into the two asymptotic factors and
\((1+J/k)^p\), and obtains convergence to one. That proof belongs to
the **old frozen report**. The later replacement is assessed only for
its correspondence to these existing findings. The unrestricted original
phrase cannot be read as that stronger hypothesis by fiat.

## L821: whole matrix class and exact word interfaces

The most consequential matrix attack is a slower invariant subspace for
\(q_0\). Primitivity defeats it through a positive *left* Perron vector:
\((\ell^tq_0)/(\ell^tv)>0\) for every allowed nonzero nonnegative column,
including boundary columns with zero entries. Positive observation
projections give \(N_j\sim c(a^tv)\rho^j\), and exact telescoping gives
\(r_j=N_j-N_0\). Thus consecutive starts have ratio tending to
\(\rho>1\). Singular matrices, repeated or reducible characteristic
polynomials, signed observations, and a bounded gap stream do not
invalidate this argument. No matrix inverse or positive gap projection
is used. The implication from L823's core is mathematically sound;
its whole-claim acceptance dependency is separately governed in
`report.md`, not waived here.

For the carrier construction, the five shifted observation columns
have positive projections; a common transpose-Perron shift makes their
coordinates positive. Commutation with \(S^t\) makes this an exact
finite block tail, not a new schedule. The monomial convention gives
\((Tz)^q=z^{Sq}\), with all the exponents in the report. Distinct
supports follow from increasing \(\ell^tq_j\), and total degrees grow
exponentially, proving convergence on the open 2-adic unit polydisc.
The finite telescope contains its terminal term; the limit contains
constant 1 and normalization \(3^{W_0}/2^{N_0}\). Dropping any of
these changes the seed. Strict interlacing of the two stream valuations
proves signed-tail nonvanishing without individual-value independence.

The bounded-gap example has the stated closed orbit by direct
multiplication and \(g_j=3\). Its characteristic polynomial factors
as \((X-7)(X-1)^2\). The identity \(X_j=8Y_j\) permits dependence
of the two individual values; the signed difference is nonzero.
This is not a counterexample within the specified L765 comparison
cone: every cone gap stream inherits \(g_{j+5}=g_{j+1}+g_j\), whereas
the constant stream three would require \(3=6\). This checks the
scope distinction without assuming L765's value theorem is true.
The positive rank-one example satisfies
\(S^ju=6^ju\), \(d_j=10\cdot6^j\), \(g_j=5\cdot6^j\).
The signed-observation example's shift is precisely a two-block tail,
and the rational prefix identity restores the original word.

The report's boundary attacks are exact and do not satisfy all the
theorem's hypotheses. Removing primitivity permits the slower orbit
\((0,j,1)^t\), \(d=g=1\), and seed 1. Removing the positive observation
projections in the primitive bounded-gap matrix permits \(d=g=3\)
and seed \(19/37\). Allowing zero gaps or zero runs also permits the
all-ones or all-zero words, with seeds \(-1\) and zero. These are
meaningful tests of the hypotheses, not purported counterexamples to
the stated theorems.

## Literal 7B/11B membership and limits

The companion graph is strongly connected with cycle lengths four and
five. Its positive root of \(x^5-x-1\) is in \((1,5/3)\); the displayed
positive eigenvector identifies the Perron root. The increment sequence
has the given positive initial vector and the same recurrence.
The review provides both the Perron limiting inequalities and a
separate recurrence proof for positive clearance and score descent:
\[
 Q_{0..4}=(86,99,112,125,159),\qquad
 D_{0..4}=(89,111,133,155,156).
\]
Five terms bounded below by \(m>0\) force the next five to be at
least \(2m\). Thus \(Q_j\to\infty\) and \(\sum D_j=\infty\).
These conclusions are infinite inductions, not finite sample inference.

For the **literal word**, set \(a_t\) to the remaining run depth and
score \(3a_t-2t\). The exact anchor-score difference is \(-D_j\);
the next anchor exceeds every point of the preceding gap because
its score plus \(2e_j\) equals \(Q_j>0\). Decreasing anchor scores
then make the next anchor the maximum after the current run.
Within the run the score is \(5h-2e_j\), giving precisely
\({\rm pd}(t)\iff5h\geq Q_j\). All anchors are pd, gaps are not,
and \(Q_j\to\infty\) gives the eventually-always TENDING quantifier.
No existence-of-maxima or recurrence theorem for positive integer
orbits is imported from L577.

The endpoint product is
\((3^7/2^{11})^{B_j-B_0}\), which tends to infinity since
\(2187>2048\). Products rise in each one-run and fall in each gap;
their minima are at endpoints, proving the all-times limit.
Nonnegative real partial sums then give exactly DIV*.
The subcritical comparison actually claimed is
\(h_j=3W_j-2N_j=-B_j\) with negative increments, together with the
stated spectral bound. It is not an all-times density classification.
Negative increments depend only on the maximal run and gap lengths,
so changing additive observation offsets cannot repair them.
An arbitrary tail either begins with zero and is outside the cone's
displayed form, or changes at most its first run; subsequent complete
blocks still violate the positive-increment requirement. This justifies
the exclusion from every tail of the specified finite cone.

Transcendence excludes nonnegative integer seeds, hence finite binary
expansions. Restriction to DIV*/H1 members gives TIF* with the literal
implication convention, including pd-free vacuity. No class-wide
DIV*/H1 assertion, positive integer realization, general L601
equivalence, full L527 exclusion, or independent value theorem follows.

## Weight of the computational checks

The retained independent keeper uses backward inverse branches and
forward parity validation, closed matrix orbits, scalar recurrence
generation, and literal suffix maxima. The author's drivers use per-one
sums, forward cylinder carries, and matrix orbit generation. This is a
structurally different reproduction route for the suspected sign,
orientation, terminal-term and normalization failures. Both routes
could still share a mathematical modeling error; the literal infinite
derivations above address that separate risk.

Fresh grader executions reproduce the finite scopes and negative
controls stated in `reproduction.md`. The source and retained failure
table identify concrete false inputs for all logical legs. The count of
33 rejections is not misrepresented as including every named
counterfactual source mutation. Assertions in the exploratory probe
limit it to ordinary Python. It is supplementary and uses different
initial vectors from 7B/11B. The portable adapter's mathematical
branches remain execution-unverified; no required infinite argument
or independent finite result relies on them.

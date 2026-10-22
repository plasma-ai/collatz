---
name: theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify/review
desc: "Complete independent L781 review at its frozen scope."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify/review

**Subject.** The reviewer is an independent adversarial reviewer using
gpt-6-astra, in a fresh context that neither authored nor collaborated on the
subject. The examination concerns the frozen text of 2026-10-20, preserved
under [assets/subject](../assets/verification_2026_10_20/assets/review/assets/subject/provenance.json), and was performed on
2026-10-20 UTC. The mathematics under examination is credited to Plasma AI.
This is a whole-conclusion examination charged to refute; it is not a grading
record or a tier assertion.

The exact source identities and retained scope are:

| Original repository-relative path | Reviewed material | Preserved subject |
| --- | --- | --- |
| `wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction/_index.md` | Statement field, Conventions and scope, and scope-complement paragraph: original lines 12–40, 58–86, 99–101. | [statement.md](../assets/verification_2026_10_20/assets/review/assets/subject/statement.md) |
| `wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction/_proof.md` | Whole mathematical proof: original lines 1–16 and 19–228. | [proof.md](../assets/verification_2026_10_20/assets/review/assets/subject/proof.md) |
| `wiki/research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/_index.md` | Exact-complement paragraph: original lines 258–264. | [complement.md](../assets/verification_2026_10_20/assets/review/assets/subject/complement.md) |
| `wiki/research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/evidence/_index.md` | Supplied execution, domain, witness, and limitation paragraphs, with the precise line/column cut in provenance. | [evidence README](../assets/verification_2026_10_20/assets/review/assets/subject/evidence/README.md) |
| `wiki/research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/evidence/main.py` | Entire 397-line program. | [main.py](../assets/verification_2026_10_20/assets/review/assets/subject/evidence/main.py) |
| `wiki/research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/evidence/assets/witnesses.json` | Entire exact input, including the full seed, all factor positions, and all selected matrix exponents. | [witnesses.json](../assets/verification_2026_10_20/assets/review/assets/subject/evidence/assets/witnesses.json) |

The preserved extracts, not subsequently edited source pages, identify the
assessed text. The source map is retained in
[provenance.json](../assets/verification_2026_10_20/assets/review/assets/subject/provenance.json). Mathematical reasoning and
attacks are below. The independent computational route is
[independent.py](../assets/verification_2026_10_20/assets/review/independent.py), with [rerun instructions](../assets/verification_2026_10_20/assets/review/README.md).
It requires only the retained witness input and Python's standard library.

## Restatement and convention

For block \(i\geq1\), put \(L_i=2^{i+4}\), \(\kappa_i=25(i+1)\), and
\(u_0=3L_i\). While \(u_{h-1}>\kappa_i\), set
\[
 D_h=\left\lfloor\frac{u_{h-1}-3}{5}\right\rfloor,\qquad
 u_h=u_{h-1}-2D_h-2.
\]
If the stopping index is \(r_i\), append
\((D_{r_i},\ldots,D_1,L_i)\). The resulting infinite sequence is indexed
\(d_0,d_1,\ldots\), with \(S_{-1}=0\) and
\(S_j=\sum_{h=0}^j d_h\). Define
\[
 H_*(x)=\sum_{j\geq0}2^j x^{S_j}\in\mathbb Q[\![x]\!].
\]

The main assertion is that, for every integer \(b\geq2\), every finite
\(m\geq0\), and all \(P_0,\ldots,P_m,Q\in\mathbb Q[x]\),
\[
 \sum_{a=0}^m P_a(x)H_*(x^{b^a})=Q(x)
 \quad\Longrightarrow\quad P_0=\cdots=P_m=Q=0.
\]
The same assertion holds for any positive strictly increasing integer support
\((S_j)\) whose consecutive gaps tend to infinity and for which one sequence
\(k_i\to\infty\) satisfies
\[
 \frac{S_{k_i+R}}{S_{k_i}}\longrightarrow1
 \quad\text{for every fixed integer }R\geq0.
\]
The threshold may depend on the proposed relation and on \(R\); the claim does
not give one finite threshold simultaneously for all coefficients or degrees.

The consequences concern a finite vector \(G\) over \(\mathbb Q((x))\) and a
fixed integer \(b\geq2\), with all coefficients in \(\mathbb Q(x)\):
\[
 G(x)=P(x)+A(x)G(x^b),\qquad H_*(x)=r(x)+R(x)G(x).
\]
Such a system does not exist. There is no invertibility hypothesis on \(A\).
Finite collections of positive powers of one base are included by the stated
state enlargement. Rational functions may have poles at zero: their formal
Laurent expansions are the convention.

If \(a_i,b_i\) are the first and last run indices of block \(i\), define
\[
 F_i(x)=\sum_{j=a_i}^{b_i}2^j
          (x^{S_{j-1}}-x^{S_j}).
\]
For every fixed \(q\geq1\) and \(1\leq a\leq q\), the grouped terms
\(B_m=\sum_{i=a+mq}^{a+(m+1)q-1}F_i\) have total
\[
 T_a(x)=1+H_*(x)-\sum_{i<a}F_i(x).
\]
The obstruction applies to a finite grammar of the stated affine form whose
rational-affine output is this signed total. A match of exponent sets alone,
or a construction of isolated finite blocks without that output identity,
is not the asserted class.

The word is \(w^*=\prod_{j\geq0}0\,1^{d_j}\). With the carry convention
\(C_0=O_0=0\),
\[
 C_{N+1}=3^{w_N}C_N+w_N2^N,\qquad
 O_N=\sum_{p<N}w_p,\qquad
 \nu(w^*)=-\lim_N C_N/3^{O_N},
\]
the separately convergent 2-adic identity is
\[
 -\nu(w^*)/2-1=H_*(2/3).
\]
This identity is not a statement that either value is irrational or
nonintegral. No asymptotic quality theorem is part of this subject.

## Independence, allowed material, and reading depth

The reviewer received a prepared frozen extraction from a different context.
The statement, complete proof, complement, evidence description, and entire
checker source were read. The entire witness file was parsed as data and
subsequently checked by independent reconstruction; no inference rests on
visually inspecting a few hexadecimal digits or sample factor positions.

The extraction's README, manifest, placement map, and administrative launcher
were read. All 26 named operating inputs were identity-checked before reading
their content, and the packet's own private continuity identities were checked
at continuation. The operating reading comprised:

- root `AGENTS.md` and `README.md`;
- `docs/anatomy.md`, Introduction, Claims, Evidence, Tiers, Naming, and
  Collatz-specific sections;
- the complete `docs/verification.md`, `docs/evidence.md`, and
  `docs/approach_vetting.md`;
- `campaign/AGENTS.md` and `campaign/guides/verification.md`, complete, and
  `campaign/guides/research.md`, Reading section;
- the authorized local role/configuration, step, and operating-skill guidance.

These operating pages supplied rules only; their links and examples were not
followed into mathematical material. There was no discovery reading.
The named 25 repository runtime modules and installed locked packages were
executed as runtime only, never read as additional source. A preflight
confirmed that the imported repository modules resolved inside the frozen
runtime after removal of the checkout path injected by the editable
installation. This establishes the observed import placement, not a separate
audit of the Python interpreter or arithmetic implementation.

The subscription checks at each examination boundary returned empty tables.
The ordinary inbox listing reported a sealed inbox and exposed no message
bodies. No author or collaborator mathematics, prior review, sibling verdict,
live ledger, original corpus subject page, web source, or broad search result
entered this examination. No excluded communication or search exposure
occurred. Empty subscriptions alone would not establish those facts; the
actual reads were confined to the named set and this examination's own work.
No source was acquired, no subject bytes were repaired, and no mathematical
dependency was obtained through an unlisted read.

The source-code and data snapshots retained with this report were copied from
the examined extraction. The unextracted portions of the original pages,
standing and acceptance material included, were not assessed. This report
covers no later correction.

## Consumed premises and assumptions

The dependency account was derived from the complete frozen statement and
proof, including consequences, and checked on 2026-10-20 UTC. The set of
consumed project claims and published mathematical theorem premises is empty.
Consequently there is no live dependency-standing row to read, no pending
dependency grade, and no conditional promotion order to assume.

The link identifying THEOREM T supplies provenance for a recurrence that is
restated and proved sufficient here. Its H1, DIV*, and realizer assertions
are not used. L601 and L696–L699 are context only. A claim number in a
provenance path is not a consumed premise. The separate quality derivation
mentioned by the evidence description was neither opened nor needed.

The mathematical foundations used are exact integer and rational arithmetic,
the formal Laurent field and substitution \(x\mapsto x^b\), finite-dimensional
linear algebra over \(\mathbb Q(x)\), and the definition/completeness of
\(\mathbb Q_2\). The specific valuation, elimination, convergence, and
object-identity deductions are given below rather than imported from another
claim. The general support theorem is conditional on its explicitly stated
support hypotheses; the literal tower is checked against every one of them.
The grammar result is conditional on the specified coefficient identity and
finite rational-affine representation, not on an unproved assertion that every
possible encoding has that form.

## Weakest steps: independent derivations and attacks

### 1. Support collisions versus coefficient valuations

Suppose a nonzero relation is proposed, and clear its rational coefficient
denominators. Choose the largest active dilation \(J\), a nonzero coefficient
\(c x^\ell\) of \(P_J\), and a common finite bound \(D\) on the degrees of the
nonzero \(P_a\). Let \(v\) be the smallest 2-adic valuation of these finitely
many nonzero integer coefficients and put \(M=v_2(c)-v\geq0\).
All these choices are fixed before choosing an index from the clustering
subsequence.

At \(n=b^J S_k+\ell\), the selected contribution is \(c2^k\).
Another term at the same dilation would require
\[
 b^J(S_h-S_k)=\ell-t,\qquad |\ell-t|\leq D.
\]
Beyond a fixed initial segment, every consecutive gap exceeds \(D\), so this
forces \(h=k\), and then \(t=\ell\). The finitely many earlier support
positions cannot contribute once \(n\) exceeds their largest shifted degree.
This addresses both nearby collisions and the otherwise easy-to-miss early
support exception.

A contribution at any smaller dilation satisfies
\[
 S_h=b^{J-a}S_k+(\ell-t)/b^a\geq2S_k-D.
\]
For the fixed \(M,D\), clustering and \(S_k\to\infty\) give
\(S_{k+M}<2S_k-D\) eventually. For example, eventually
\(S_{k+M}<\tfrac32S_k\) and \(D<\tfrac12S_k\), with strictness arranged
by increasing \(k\). Hence \(h>k+M\), so
\[
 v_2(c_{a,t}2^h)\geq v+h>v+k+M=v_2(c2^k).
\]
Each polynomial coefficient receives only finitely many contributions:
for a fixed \(a,t,n\), strict increase of support allows at most one \(h\).
Dividing the coefficient at \(n\) by \(2^{v_2(c)+k}\) leaves one odd integer
and finitely many even integers. Its value is nonzero. Choosing \(n\) above
the finite degree of \(Q\) gives the contradiction.

The attack used the most favorable possible two-term cancellation:
\(2^M H(x^{b^J})\) against a shifted lower dilation with coefficient \(-1\).
Cancellation of the selected term would require a bounded index jump \(M\)
at a support ratio at least two. The clustering hypothesis forbids precisely
that combination. Arbitrarily large but fixed \(M\) only moves the threshold.
Additional lower terms and negative signs cannot cancel the odd residual.
Bounded same-dilation shifts also fail by the gap condition. This is the
strongest attempted attack on the main lemma.

Edge cases are covered: \(J=0\) needs only same-dilation isolation; \(M=0\)
still forces a strictly larger lower-dilation index; constant polynomials are
allowed; zero polynomials are ignored until the final inference \(Q=0\).
Odd integer bases cause no difficulty, since only \(b^{J-a}\geq2\) is used,
not the 2-adic valuation of \(b\). No bound uniform over all proposed relations
has been inferred from finitely many relations.

Two exact hypothesis controls show why the attack cannot simply discard a
hypothesis:

- \(S_j=j+1\) has the required clustering, but its gaps stay one and
  \(H=x/(1-2x)\). Thus \((1-2x)H=x\) is a nonzero relation.
- \(S_j=2^j\) has diverging gaps, but
  \(S_{k+1}/S_k=2\) for every \(k\), and \(H(x)-2H(x^2)=x\).
  There is no subsequence satisfying the \(R=1\) clustering condition.

These counterexamples refute weakened hypotheses, not the frozen theorem.
The base endpoint is also necessary: at \(b=1\), the coefficients
\(P_0=1,P_1=-1,Q=0\) give a relation for every \(H\).
The proof of the quantified support result survives the attacks.

### 2. The literal tower and the eventual threshold

For every executed cascade step, \(u>\kappa_i\geq50\), so \(D>0\) and the
integer headroom strictly decreases. It cannot remain above \(\kappa_i\)
indefinitely. The lower bound on the next headroom below also shows positivity.
Every window has
\[
 D\geq\left\lfloor\frac{\kappa_i-3}{5}\right\rfloor=5i+4.
\]
The anchors obey \(2^{i+4}\geq5i+4\): it holds at \(i=1\), and doubling
an anchor increases it by at least five. Each block is finite, so the run
lengths, and therefore the consecutive support gaps, tend to infinity.

Writing \(u-3=5q+r\), \(0\leq r<5\), gives
\(u'=3q+r+1\) and
\[
 u'+2\geq\frac35(u+2).
\]
Thus \(u_h+2\geq(3/5)^h(3L_i+2)\) at every existing step.
For any fixed \(h\), the latter lower bound eventually exceeds
\(\kappa_i+2\). If \(r_i\leq h\), its value at the terminal index is at
least that large, contrary to \(u_{r_i}\leq\kappa_i\). Hence \(r_i\to\infty\).
This argument proves termination and growth of the number of windows
separately; it does not assume either one in an induction.

The same inequality read backwards gives
\[
 u_{r_i-h}+2\leq(5/3)^h(\kappa_i+2).
\]
Fix \(R\). Once \(r_i>R+1\), the first \(R+1\) runs in *word order* are
window runs, not the large anchor. Their sum is less than
\[
 \frac{\kappa_i+2}{5}\sum_{h=1}^{R+1}(5/3)^h.
\]
With \(k_i=a_i\), the difference \(S_{k_i+R}-S_{k_i}\) uses only the
next \(R\) runs, and is bounded by this larger sum. Previous anchors give
\(S_{k_i}\geq L_i-32\). Consequently
\[
 0\leq\frac{S_{k_i+R}}{S_{k_i}}-1
 \leq\frac{(\kappa_i+2)\sum_{h=1}^{R+1}(5/3)^h}
               {5(L_i-32)}
 \longrightarrow0
\]
for sufficiently large \(i\). Also \(k_i\geq i-1\to\infty\).
This checks the one-subsequence/every-fixed-\(R\) quantifier in full.

The attempted stronger all-block interpretation actually fails. At block 10,
there are eleven window runs, and \(k_{10}+12\) has passed the anchor:
\[
 S_{k_{10}+12}-2S_{k_{10}}=566>0.
\]
Both reconstructions reproduced this exact value. The frozen proof already
exposes this exception and makes only an eventual assertion. The witness
therefore tests the threshold rather than refuting the theorem. No finite
sixty-block sample is used to prove the limit.

### 3. Singular auxiliary systems and rational recovery

Set \(\sigma f(x)=f(x^b)\), and write \(G_j=\sigma^jG\),
\(A_j=\sigma^jA\), \(P_j=\sigma^jP\). Repeated substitution in
\(G_j=P_j+A_jG_{j+1}\) gives, for \(0\leq j\leq d\),
\[
 G_j=B_j+M_jG_d,
\]
where \(M_d=I\), \(B_d=0\), and
\(M_j=A_jM_{j+1}\), \(B_j=P_j+A_jB_{j+1}\).
All entries are rational functions. This derivation uses products and sums,
never an inverse of \(A_j\); rank-zero and singular cases remain included.

For the output, \(H_j=\sigma^jH_*=\rho_j+U_jG_d\), with
\(\rho_j=\sigma^jr+(\sigma^jR)B_j\) and
\(U_j=(\sigma^jR)M_j\). There are \(d+1\) rows \(U_j\) in a
\(d\)-dimensional vector space over \(\mathbb Q(x)\). Finite linear
elimination therefore gives scalars \(\lambda_j\), not all zero, with
\(\sum\lambda_jU_j=0\). It follows that
\(\sum\lambda_jH_j=\sum\lambda_j\rho_j\).
Multiplication by one common nonzero polynomial denominator makes both sides
polynomial-coefficient expressions. At least one coefficient remains nonzero,
because \(\mathbb Q(x)\) is a field. This contradicts the support result.
For \(d=0\), a rational output itself gives a forbidden order-zero relation.

The Laurent/pole attack does not create a gap. Every nonzero rational
denominator is invertible in \(\mathbb Q((x))\), including a power of \(x\),
and substitution preserves rationality. No analytic value at a pole or
convergence at \(2/3\) enters this elimination.

For
\(G=P+\sum_{k=1}^K A_kG(x^{b^k})\), the states
\(V_h(x)=G(x^{b^h})\), \(0\leq h<K\), satisfy
\[
 V_0(x)=P(x)+\sum_{k=1}^K A_k(x)V_{k-1}(x^b),\qquad
 V_h(x)=V_{h-1}(x^b)\quad(1\leq h<K).
\]
This is a finite system of exactly the required form; it introduces no
inversion or new assumption. It covers \(K=1\), zero coefficients, and any
finite subset of these powers by filling absent powers with zero matrices.
It does not cover an unconstrained identity term \(G=G\), arbitrary
substitutions, or noncommensurable bases.

For a grouped output, the exact recovery is
\(H_*=T_a-1+\sum_{i<a}F_i\). In particular, the omitted positive prefix
sum is *added back*. This explicit sign check resolves the informal
finite-prefix wording without changing the theorem or its rational-affine
output class. Recovering exponent sets while dropping coefficients would not
supply this identity and cannot be used in the elimination.

## Object, carry, grouping, and evaluation checks

The map convention is the shortcut parity map:
\(T_0(z)=z/2\) and \(T_1(z)=(3z+1)/2\).
Composition along a specified word gives
\[
 2^N z_N=3^{O_N}z_0+C_N.
\]
This follows directly by induction from the displayed carry recurrence.
Since \(3^{O_N}\) is odd, the congruence at precision \(2^N\) gives one
residue \(-C_N3^{-O_N}\pmod{2^N}\). These residues are compatible.
Indeed, the normalized carry changes by zero at a zero-step and by
\(2^N/3^{O_N+1}\) at a one-step, whose valuation is \(N\).
The resulting 2-adic limit is \(\nu\).

Compatibility gives the prescribed parity word in \(\mathbb Z_2\): all
prefix states lie in \(\mathbb Z_2\), and integrality of
\((3^{w_N}z_N+w_N)/2\) forces \(z_N\) to have parity \(w_N\).
This is an object check, not an imported parity-conjugacy theorem.
It makes no inference that \(\nu\) is a positive ordinary integer, that its
ordinary integer orbit diverges, or that it realizes any unexamined tower
assertion.

The \(j\)-th run begins at \(t_j=S_{j-1}+j+1\).
Its one-step contributions to the normalized carry are
\[
 \sum_{h=0}^{d_j-1}
       \frac{2^{t_j+h}}{3^{S_{j-1}+h+1}}
 =\frac{2^{t_j}}{3^{S_{j-1}}}
       \left(1-(2/3)^{d_j}\right)
 =2^{j+1}\left((2/3)^{S_{j-1}}-(2/3)^{S_j}\right).
\]
In the signed polynomial sum from run \(a\) to run \(b\), the internal
coefficient at \(S_j\), \(a\leq j<b\), is
\(-2^j+2^{j+1}=2^j\). The two remaining coefficients are
\(+2^a\) at \(S_{a-1}\) and \(-2^b\) at \(S_b\).
This proves the finite telescope with both boundary terms.

At the end \(N=S_n+n+1\) of run \(n\), it gives
\[
 \frac{C_N}{2\,3^{S_n}}
 =1+\sum_{j<n}2^j(2/3)^{S_j}-2^n(2/3)^{S_n}.
\]
The terminal negative term is nonzero at every finite cutoff. The
terminal-deletion attack changes the identity by exactly that term, and is
rejected by the independent finite checker. The terminal term's valuation
is \(n+S_n=N-1\), which tends to infinity. The summands of \(H_*(2/3)\)
have valuations \(j+S_j\to\infty\). Thus the limit in \(\mathbb Q_2\)
is justified and gives the asserted seed identity.

The formal argument is separate: the terminal degree \(S_n\) tends to
infinity, so the terminal monomial tends to zero coefficientwise. Hence
\(\sum_iF_i=1+H_*\). Consecutive grouping from block \(a\) omits exactly
the finite prefix \(\sum_{i<a}F_i\), independent of the group size \(q\).
This proves the identity for every fixed \(q\) and every specified start.
In the 2-adic sum, the valuations of the omitted tail run terms also tend to
infinity, justifying the corresponding regrouping after evaluation.
Neither an uncontrolled rearrangement nor a real-limit/2-adic-limit
substitution is being made.

Replacing the carry increment by \(c\,w_N2^N\) gives \(C_N^{(c)}=cC_N\)
by direct induction, and consequently
\(-\nu_c/2=c+cH_*(2/3)\). At \(c=0\) the carry-derived expression is zero.
The support-defined series \(H_*\) itself has not thereby become zero;
its coefficient in this carry identity is zero. In particular, deletion
does not preserve a nonzero evaluated object to which an arithmetic value
theorem could be applied. For even \(c\), this algebraic carry comparison
does not claim that the same prescribed parity word is an integral orbit
of the modified odd branch.

## Computational examination and exact scope

The unchanged supplied program completed its default run with 2,963 checks.
Its `--quick` run under optimized Python also completed the same 2,963 checks
and reproduced the displayed diagnostics. Both used the commissioned
isolating launcher and frozen runtime. The README's original unisolated
repository-path example was not run verbatim: the commission expressly
replaced it with this isolated execution. No broader claim about all native
installation layouts is made.

The independent program completed its own reconstruction, compared its
mathematical results with the fresh supplied output, and completed a
standalone run under optimized Python without that output as an input.
It does not import the supplied checker, its helpers, or a repository
package. The two implementations share the mathematical specification,
retained witness data, Python's exact integer arithmetic, and modular
arithmetic primitives; their agreement is not a claim of probabilistic
independence or a replacement for the derivations.

The main route differences and coverage are:

| Subject | Supplied route | Independent route and covered domain |
| --- | --- | --- |
| Tower and seed | Floor recurrence; forward bitwise carry and modular division | Quotient/remainder head update; reverse whole-run affine maps at increasing precision. All 11 block residues and the entire retained seed, plus a blockwise parity check covering every letter. |
| Finite telescope and quality rows | Bitwise carry versus run-Horner accumulator | Whole-run affine carry composition versus direct homogeneous evaluation of every telescope monomial. All 80 endpoints and 160 raw/one-tail rows, exact gcds, heights, and error orders. |
| Factors | Shift-register codes | Literal byte-window comparison in reverse position order. All seed factor lengths 1–12 and every retained first position, and parity-word lengths 1–16. |
| Binary kernels | Highest-pivot elimination on row bitsets | Least-pivot elimination on transposed column bitsets, for all depths 0–7 at common width 512; the same domains for the Thue–Morse control. |
| Finite pd inventory | Backwards per-letter suffix maxima | Direct future maxima of run-start scores, with the score linear inside each run. All first 10 padded blocks, the block-nine cutoff, and the constant-slack witness. |
| Symbolic hypotheses and groups | Direct recurrence; sparse coefficient accumulation | Quotient/remainder recurrence for all 60 blocks; direct coefficient queries for all 90 finite groups across the ten starts through block 24. |
| Polynomial box | Sparse row insertion and row reduction | Entrywise exponent queries followed by dense column elimination on the 325 retained rows; occupied rows counted by interval union. The positive-control matrix is independently rebuilt and reduced too. |
| Carry mutation/deletion | Mutated full carry and a deleted increment recurrence | Reverse seed plus exact modular increment \(-2^{17}3^{-S}\); whole-run carries with constants \(1,0,-1\). |

The suspected implementation errors differ across these routes. A misplaced
per-letter carry update is not repeated by reverse whole-run inversion; its
word-index interface is checked by exact parity divisibility. A shift-register
update or first-occurrence insertion error is not repeated by literal slices
visited in reverse order. Sparse coefficient overwrites and row-pivot
bookkeeping are absent from direct exponent queries and dense column
elimination. A suffix-scan endpoint error is tested against the separately
derived run-score maximum and the explicit cutoff counter-control. Direct
monomial evaluation and coefficient queries do not reuse the author's
Horner accumulator or sparse signed-sum dictionary. Shared specifications or
exact-arithmetic implementation defects could still affect both routes;
the preceding mathematical derivations, rather than numerical agreement
alone, check the conventions and interfaces.

For the reverse seed route, \(d\) consecutive odd steps satisfy
\[
 T_1^d(z)+1=(3/2)^d(z+1).
\]
Thus the inverse, before the leading zero, is
\[
 y\longmapsto 2\left(2^d(y+1)3^{-d}-1\right)
                 \pmod{2^{k+d+1}},
\]
when the known terminal residue has precision \(2^k\). Starting with
terminal residue zero modulo one (zero known bits) and reversing all runs produces the
unique seed residue. A residue change divisible by \(2^k\) changes this
inverse by a multiple of \(2^{k+d+1}\), so the successive precision choices
are sound. The forward parity check uses divisibility of \(z+1\) by \(2^d\)
to certify all \(d\) odd steps, rather than repeating the author's
letter-by-letter loop.

The independently reproduced least-nonnegative seed-residue coordinates are:

| Block | Precision \(N\) | \(\lfloor\log_2(\nu\bmod2^N)\rfloor\) |
| --- | ---: | ---: |
| 1 | 64 | 63 |
| 2 | 190 | 189 |
| 3 | 470 | 464 |
| 4 | 1061 | 1058 |
| 5 | 2282 | 2281 |
| 6 | 4772 | 4771 |
| 7 | 9807 | 9806 |
| 8 | 19945 | 19943 |
| 9 | 40302 | 40300 |
| 10 | 81174 | 81173 |
| 11 | 162988 | 162987 |

These are residue coordinates, not heights of the infinite 2-adic number.
The full 162,988-bit residue agrees with the retained hexadecimal input.
Every one of the 4,096 length-12 factors occurs, and every retained position
is its first occurrence. Factor counts at lengths 1–12 are \(2^\ell\).
The parity-word counts at lengths 1–16 are
\[
 2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18.
\]
The cumulative binary-kernel ranks are
\(1,3,7,15,31,63,127,255\); the control ranks are
\(1,2,2,2,2,2,2,2\).
These overlapping windows and nested kernel families are not independent
random samples. No normality, randomness, infinite kernel rank, or
nonautomaticity conclusion is inferred.

For a position \(p\) in the finite word, let \(d(p)\) be the consecutive
one-run length starting there, or zero at a zero. The checked finite pd
predicate is that \(3d(p)-2p\) is at least every later position's score
within that same finite word. The score at offset \(\ell\) of a run of
length \(d\) starting at \(t\) is \(3d-2t-5\ell\).
Its future maximum within a later run is at that run's start. A separating
zero is dominated by the next run's first one, whose score exceeds it by
\(3d-2>0\). Thus future run starts suffice for an exact independent
finite calculation. The first ten padded block floors are
\[
 14,16,20,24,28,34,41,50,36,43.
\]
The cutoff at block nine instead has minimum one. Constant slack eight
produces the retained witness at position 233 with depth two.
These finite inventories do not certify an infinite H1 or realizer property.

The raw approximant at endpoint \(N\) is \(-C_N/3^{O_N}\); the one-tail
approximant at run start \(t\) is \(-(C_t+2^t)/3^{O_t}\).
All 160 quality rows use reduced rational height
\(h=\max(|p|,q)\) for \(p/q\), with \(q>0\), and the exact 2-adic error
order \(e\). The checked inequality is \(h>2^e\), equivalently
\(e/\log_2h<1\); here \(h>1\) in every row. This checks the claimed
boundary in its own coordinates without floating-point logarithms.
The only failures of that inequality are the one-tail rows at runs 0, 1,
and 2. Raw truncations have error order \(N+1\); one-tail approximants
at run start \(t\) and length \(d\) have order \(t+d\).
The independent route extends the literal word by just its next zero and
one, reaching precision 162,990, so even the final two recorded error
orders are checked against a sufficiently long seed residue. The supplied
program checks an error against its longer retained prefix only when the
error order is below 162,988. The two-entry extension is a bounded
independent check, not an asymptotic quality argument.

The bit-17 carry mutation changes seed bits first at 17, next at 18, and
changes 81,856 bits in the stated precision. Since the arithmetic
difference is \(-2^{17}\) times an odd 2-adic unit, preservation strictly
below bit 17 is explained algebraically. Preservation of all higher bits
would be false; the higher changes are checked explicitly.

The symbolic \(R=12\) support differences at blocks \(10,14,18,30,60\)
are respectively
\[
 566,\quad -513003,\quad -10308208,\quad -42949464758,\quad
 -46116860184273373442,
\]
with window counts \(11,15,20,36,75\). They are finite confirmations of
specific values, not the warrant for eventual clustering.

### The finite matrix and what its rank proves

Columns are indexed by \(0\leq a\leq4\), \(0\leq t\leq64\).
For a row exponent \(n>64\), the integer matrix entry is \(2^j\) if
\(n-t=2^aS_j\), and zero otherwise. Strict increase of \(S_j\) makes
this entry unambiguous. The independent code queries that equation from
each row/column pair instead of generating rows by traversing shifted
support terms.

The 325 retained row exponents are distinct and lie between 65 and 400.
In their listed order, with columns in lexicographic \((a,t)\) order,
their square matrix has determinant
\[
 60338\pmod{65521},
\]
and the modulus is prime. Thus the integer determinant is nonzero and
the matrix has full column rank over \(\mathbb Q\). The full interval
through degree 20,000 has 6,820 occupied rows. All necessary support below
the cutoff is present; future support is larger and cannot enter a column
with a nonnegative shift.

For the finite box with \(\deg P_a,\deg Q\leq64\), these rows have zero
right-hand side, so full rank forces all \(P_a=0\), then \(Q=0\).
This is an actual finite certificate for that box. Its rows alone do not
handle arbitrary degree of \(Q\), arbitrary order, or arbitrary base.
Those stronger conclusions rest on the written support proof.

For \(K(x)=\sum_j2^j x^{2^j}\), the independent positive-control matrix has
583 occupied rows and rank 73. The nonzero coefficient vector for
\(K(x)-2K(x^2)=x\) is checked directly through degree 20,000 as well.
This tests whether the procedure can recognize an actual relation, not
just whether it reports full rank for the tower.

### Concrete failing inputs and optimized execution

The default independent run executes all 18 controls below and requires
each one to be rejected by the corresponding predicate or computation.
The optimized standalone run rejects the same controls. They are not
cached failure messages.

| Control | Altered input or false boundary that is rejected |
| --- | --- |
| `seed-bit` | Flip seed bit 17; blockwise parity replay fails. |
| `beta` | Increase the block-three residue-log coordinate from 464 to 465. |
| `terminal` | Delete the first finite telescope's terminal subtraction. |
| `error-order` | Increase the first one-tail error order by one. |
| `quality` | Assert quality below one for the first exceptional one-tail row. |
| `carry-deletion` | Use the nonzero \(c=1\) carry as the deleted \(c=0\) carry. |
| `factor-position` | Shift the retained first position of factor 0 by one. |
| `parity-complexity` | Assert 14 rather than 15 length-13 factors. |
| `kernel-rank` | Require rank 255 for the all-zero stream; its computed rank is zero. |
| `mutation-boundary` | Change only bit 17 and require the actual higher-bit mutation property. |
| `pd-unpadded` | Substitute the cutoff minimum one for the padded block-nine floor 36. |
| `slack` | Require all depths at least three in the constant-slack sample containing \((233,2)\). |
| `head-floor` | Replace the first next headroom by zero. |
| `all-block-threshold` | Require the block-10 \(R=12\) difference to be negative. |
| `group-boundary` | Reverse the last boundary coefficient's sign. |
| `prime` | Substitute 65520 for 65521. |
| `matrix-column` | Zero the first column of the retained square matrix and require full rank. |
| `geometric-relation` | Replace \(K-2K(x^2)=x\) by \(K-K(x^2)=x\). |

An additional process-level test changed only bit 17 of the retained
`seed_hex` field and supplied that JSON as the input under optimized
Python. The program exited 1 with `FAIL: retained full seed`. Thus
failure is not dependent on an `assert` that optimization can remove.
The exact mutation recipe is retained in the rerun instructions; the
large defective copy need not be retained as a second witness.

## Exact complement and failed overextensions

The functional result does not certify an evaluated value. This distinction
has an exact control, rather than merely an absence of an irrationality proof.
Let
\[
 K(x)=\sum_{j\geq0}2^j x^{(j+1)^2},\qquad
 Z(x)=(3x-2)K(x).
\]
The support of \(K\) has gaps \(2j+3\to\infty\), and, with \(k_i=i\),
\((i+R+1)^2/(i+1)^2\to1\) for every fixed \(R\). The support argument
examined above therefore excludes all the stated finite linear Mahler
relations for \(K\). A nonzero relation for \(Z\) would give one for \(K\)
by replacing each \(P_a\) with \(P_a(3x^{b^a}-2)\); these products are
not all zero. Thus \(Z\) also has no such relation, yet its convergent
2-adic value is \(Z(2/3)=0\). This refutes the general implication from
formal non-Mahler behavior to irrationality or nonintegrality at \(2/3\).
It says nothing new about the particular value \(H_*(2/3)\).

The exact remaining boundaries are:

- **Value-only identities:** an equality only at \(2/3\) supplies no formal
  coefficient identity. Evaluation has a nontrivial kernel, as the control
  above demonstrates.
- **Unrelated auxiliary functions attached by a new arithmetic identity:**
  a relation between evaluated values alone does not provide the rational
  row output needed in the elimination.
- **Nonlinear or non-rational recovery:** its substituted outputs need not
  be \(d+1\) vectors in a common \(d\)-dimensional rational row space.
  No exclusion of that broader class is proved.
- **Substitutions outside the power-dilation class and noncommensurable
  multiple bases:** the displayed companion-state construction uses only
  finitely many positive powers of one integer base.
- **Infinite-state or level-dependent coefficients/shifts:** the finite
  row-dependence argument and fixed degree/valuation threshold do not
  establish the advertised obstruction for these larger classes.
- **Other methods:** the theorem gives no prohibition on approaches outside
  the stated Mahler representation.

An enlarged class can contain individual systems that happen to reduce to the
excluded finite affine class. Saying the enlarged class is outside the result
does not assert that every member escapes. Conversely, none of these listed
possibilities is asserted to work. The obstruction does not settle the tower
seed's nonintegrality, irrationality, or any integer-orbit target.

## Canonical checklist verdicts

Each verdict below concerns the frozen subject, not unexamined surrounding
research. “No failure found” means the indicated attack and derivation
survived; it is not a separate acceptance or grading decision.

| Failure mode or named pattern | Verdict and reason |
| --- | --- |
| “Almost all” upgraded to “all” | Inapplicable as a density argument. The theorem is universally quantified and proved for each proposed relation; there is no almost-all premise. The eventual support threshold is explicitly preserved. |
| Induction presupposing termination | No failure found. The headroom strictly decreases while above a fixed bound; termination precedes the proof that the number of steps grows with the block index. Carry induction is on a finite prefix. |
| Probabilistic or averaging heuristic presented as proof | Inapplicable. The proofs and computations use exact algebra, inequalities, and finite fields, with no probabilistic inference. |
| Circular use of an equivalent statement | No failure found. The support hypotheses are derived from the literal recurrence; nonintegrality, realizer existence, and a Mahler classification theorem are not assumed. |
| Exceptional sets dropped from density arguments | Inapplicable: no density argument. The actual finite exception at block 10 is retained and cannot be mistaken for a uniform finite threshold. |
| Finite verification overreach | No failure found. Full rank proves only its finite coefficient box; the infinite-base/order/degree result has the independent support proof. Factors, kernels, qualities, and pd inventories retain their finite domains. |
| Relaxed or averaged objects replacing actual ones | No failure found. The same literal recurrence and signed coefficients are used in the support, carry, grouping, and computational interfaces. The 2-adic seed is not substituted for a proved positive integer start. |
| Model-class transport instead of entailment | No failure found in the applicable representation claim. The excluded class is an explicit system/output identity, and elimination proves its entailment of a forbidden scalar relation. No classification by a grammar's label or superficial syntax is used. No new axiom-system extension is proposed. |
| Infinite-family uniformity from finite instances | No failure found. The relation's finite coefficient valuations determine \(M\), and all thresholds may depend on \(M,D,b,J\). The tower estimate is for each fixed \(R\). No uniform constant is inferred from the sixty-block check. |
| Extrema in the claim's own units | No sharpness or global optimum is asserted. The applicable finite boundaries were checked in their own units: exact residue-log coordinates, reduced rational heights versus \(2^e\), exact support differences, and finite-field ranks. |
| Consequence sentences are claim surfaces | No failure found after separate attacks. Singular-state elimination, finite collections of base powers, signed regrouping at every fixed \(q,a\), the carry-derived seed identity, and the exact complement are each covered above. |
| Carry hypotheses actually used by quantified arguments | No failure found. Positive increasing support, diverging gaps, fixed-\(R\) clustering, finite state dimension, fixed rational coefficients, one common base, and the exact signed output identity all remain explicit. |
| A composition inherits unproved premises | No failure found. The literal recurrence supplies the support hypotheses; the finite system supplies the scalar relation; the carry sum supplies the seed identity. The consumed project/source theorem set is empty. |
| Reproducibility notes are claims | The commissioned isolated replay succeeded for default and optimized quick modes; the independent final route, inputs, and failure controls are retained. The original unisolated command was superseded by the commission and is not claimed to have been run verbatim. The supplied sub-minute runtime description was consistent with the observed executions. |
| Verifier quotations are claims | Inapplicable to this blind subject. Standing and prior-verifier characterizations were excluded; none was supplied or used. Their later filing remains for the grader/integrator. |
| Verdict words spelled in full | Satisfied. The mathematical verdict is written in full below; no ambiguous abbreviation is used. |
| Certified brackets fail on exhausted caps | Inapplicable to the implemented mathematics: no numerical enclosure or capped approximation routine returns a certified bracket. All relevant quantities are exact. The finite word cutoff is separately attacked and explicitly distinguished from a padded inventory. |
| Harness legs have a failing input | Satisfied for the independent warrant by the 18 executed controls and the optimized process-level corrupt-seed test. Each computational family has a concrete altered input or false boundary that is rejected. Shared runtime source was not independently audited. |
| Gates rerun rather than read caches | Satisfied for the evidence used here. The supplied run rebuilt its objects; the independent code reconstructed them and also ran without author-output comparison. Witnesses were checked as inputs, not read as success banners. No repository gate is offered as a mathematical warrant. |
| 2-adic conjugacy misuse | No failure found. The carry map and precision compatibility are derived explicitly. Parity realization is in \(\mathbb Z_2\); there is no transfer from a shift/parity description to the existence or behavior of a positive integer orbit. |

The adjacent disciplines are also covered: overlapping factors and nested
kernel rows are not counted as independent statistical samples, and every
finite check is separated from the universal theorem it cannot establish
on its own.

## Verdict and limitations

**Verdict: refutation-failed.** The frozen general support lemma, its
specialization to the literal tower, the finite rational-affine state
consequence, all fixed consecutive-block groupings with their signed
coefficient identity, and the literal 2-adic seed identity survived the
commissioned attacks. The retained finite diagnostics were independently
reconstructed at their stated scope, including their actual witnesses and
controls. No mathematical counterexample or unproved load-bearing link was
found in the frozen conclusion.

The useful failed attacks remain explicit: bounded-index cancellation with
large coefficient valuations, same-dilation shifted collisions, singular
matrices and Laurent poles, premature use of the block-start threshold,
terminal deletion, coefficient-free regrouping, and the unsupported
inference from formal non-Mahler behavior to a value theorem. The two missing-hypothesis counterexamples and the rational-value control delimit why
stronger conclusions would not follow.

This verdict does not establish seed irrationality or nonintegrality,
an asymptotic quality theorem, any H1/DIV*/realizer assertion, automaticity
or normality of the infinite seed digits, or a Collatz conclusion.
The exact complement remains untested beyond the boundary explanations.
The proof is not kernel-formalized, and the computational checks use the
ordinary Python exact-arithmetic runtime; there is no claim of an independent
implementation audit of that runtime. The original page portions outside
the extraction, and any subsequent edits, remain outside this examination.

The report supplies a completed examination, not its own grade. A separate
eligible grader must decide whether it satisfies the contract and warrants
any standing change.

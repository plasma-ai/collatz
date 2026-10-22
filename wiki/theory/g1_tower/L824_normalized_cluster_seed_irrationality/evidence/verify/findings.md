---
name: theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/findings
desc: "The grader's full mathematical and evidence findings on the unchanged L824 review, preserving its exact limits."
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/findings

This is a grade of the frozen review, not a new review of a repaired theorem.
The subject is the supplied statement, proof and evidence of
`wiki/theory/g1_tower/L824_normalized_cluster_seed_irrationality/`, frozen
2026-10-20 at 10:24:14 UTC, together with its completed independent review.
The examination date is 2026-10-20. Project mathematics is credited to Plasma AI.

The reviewed arguments survive the checks below. The formal dependency
disposition, which is separate from these mathematical findings, is in
[grade.md](grade.md). Exact copies of the review and its keepers are in
`../assets/verification_2026_10_20/submitted_review/`; no change to those bytes is proposed.

## 1. The three consequential inferences

**Normalization and all distinguished subsums.** Put
\(A_j=O_{r_j}\), \(S_n=C_n/3^{O_n}\), and \(P_n=3^{O_n}/2^n\).
The contribution of run \(j\), derived directly by a finite geometric sum, is
\[
 \frac{2^{r_j}}{3^{A_j}}
 \left(1-(2/3)^{d_j}\right).
\]
With \(X_j=2^{r_{j+1}}/3^{A_{j+1}}\) and
\(Y_j=2^{r_j+d_j}/3^{A_{j+1}}\), this gives
\[
 S_{r_m}=1+\sum_{j<m}(X_j-Y_j)-2^{r_m}/3^{A_m}.
\]
The last term tends to zero 2-adically. Thus the review's sign and endpoint
are correct:
\[
 F_k=-\nu-S_{r_k}-2^{r_k}/3^{A_k},\qquad
 Z_k=-3^{A_k}F_k/2^{r_k}.
\]
Positive gaps and depths give the strict order
\[
 v_2(Y_j)=r_j+d_j<v_2(X_j)=r_{j+1}<v_2(Y_{j+1}).
\]
After any finite deletion of individual signed terms, the convergent tail
still has a unique term of least valuation. Dividing by that power of two
leaves one odd unit and an even remainder. This establishes nonvanishing
for every distinguished subsum, including deletions that split pairs.

For a single rational seed \(\nu=a/b\), reduced with \(b>0\), membership in
\(\mathbb Z_2\) forces \(b\) odd. If \(r=r_k\) and \(A=A_k\), then
\[
 Z_k=\frac{a3^A+bC_r+b2^r}{b2^r},\qquad v_2(Z_k)=d_k.
\]
The integer numerator has valuation \(r+d_k\), so division by \(2^r\)
leaves an integer \(q\). The reduced denominator of \(q/b\) divides the
same fixed \(b\), regardless of \(k\). For \(m=\max(|a|,b)\),
\[
 |q|\le m\widehat X_r+b,\qquad
 H(Z_k)\le\max(|q|,b)\le m\widehat X_r+b.
\]
The denominator contribution to ordinary height is therefore included,
even for a negative seed or cancellation in \(q/b\).
This checks the review's \(h_2(Z_k)\le B_k+O_\nu(1)\).
The argument does not replace the formal L823 citation in the frozen proof.

**The strict finiteness-theorem inequality.** With \(J\) fixed, write
\(\ell=r_{k+J}-r_k\), \(e=\ell+d_{k+J}\).
Each normalized unit \(2^u/3^v\) has positive integers \(u,v\le\ell\);
its ordinary logarithmic height is \(\max(u,\alpha v)\le\alpha\ell\),
where \(\alpha=\log_2 3\). The error after the \(J\) pairs has exactly
valuation \(e\). If the limsup exceeds one, a fixed \(\eta>0\) gives an
infinite subsequence with \(e\ge(1+2\eta)B_k\). Since \(B_k\to\infty\),
the seed-dependent additive height constant is eventually absorbed:
\[
 h_2(Z_k)\le(1-a)e,\quad
 \widehat h_2\le Me,\quad
 a=\frac{\eta}{1+2\eta},\quad M=1+2J\alpha.
\]
Taking \(\delta=a/(2M)\) proves
\[
 h_2(Z_k)+\delta\widehat h_2\le(1-a/2)e<e.
\]
This is the sum of individual heights, not a projective-height shortcut.

The fixed set \(S\) contains infinity, 2, 3 and the prime divisors of \(b\).
The distinguished coordinate is an \(S\)-integer, so its outside-\(S\)
height factor is one. The other coordinates are exact \(S\)-units of
strictly positive height. With \(N=2J\), choose the source parameter
\(0<\varepsilon<\delta/(N+2)\). This makes even the source's strict
unit condition valid; height-zero coordinates would not do so.
All coefficients and the dimension remain fixed on the subsequence.
The nonzero errors have valuations tending to infinity. A finite set of
tuples would give a finite set of nonzero signed sums and could not have
this property. The review correctly supplies distinct tuples, not just
infinitely many indices.

**Every choice sequence and the infinite suffix.** Set
\(c=\alpha-1\), \(E_j=\alpha A_j-r_j\).
The inequalities \(3^2>2^3\), \(3^5<2^8\) imply
\(1/2<c<3/5\); both depth schedules begin at six, so all their gaps are
positive, even for choice two. For every choice sequence, exactly
\[
 E_{j+1}-E_j=\{cd_j\}+\epsilon_j\in[1,3),
 \qquad j\le E_j<3j\quad(j\ge1).
\]
The positive real contribution of run \(j\) is at most \(2^{-j}\).
Hence \(0\le S_n\le2\), and
\[
 E_j\le B_j\le E_j+2<3j+2.
\]
The product \(P_n\) increases through ones and decreases through zeros;
the minimum on a block is at a run-start endpoint, and the next endpoint
is larger. Consequently \(P_n\ge2^j\) throughout block \(j\).
This proves all-position DIV*, including arbitrarily late zeros.

For either schedule let
\[
 Q_j=3d_{j+1}-2g_j,\quad
 D_j=5d_j-Q_j=2d_j+2g_j-3(d_{j+1}-d_j).
\]
Since \(d_{j+1}-d_j\in\{0,1\}\), \(D_j>0\), while
\(Q_j>(5-2\alpha)d_j\to\infty\).
Absolute run-start scores \(3d_j-2r_j\) strictly decrease.
Inside a one-run the score decreases by five per position; a zero-gap
is dominated by its next run start. Thus, at remaining depth \(h\),
the full infinite-future condition is precisely \(5h\ge Q_j\).
It is false at every zero and true at every run start. Taking \(Q_j>5V\)
proves the literal TENDING implication, with equality included and
without obtaining it by vacuity. A finite suffix scan alone would not
establish this claim.

## 2. Consequences and their actual quantifiers

For linear depths \(d_j=j+6\), the exact two-run distance satisfies
\[
 e_j>\alpha(2d_j+1)-6+d_j+2
      =(2\alpha+1)d_j+\alpha-4>4j+21.
\]
Together with \(B_j<3j+2\) this yields
\(\liminf e_j/B_j\ge4/3>1\), uniformly in all choices.
The criterion then excludes a rational seed for each individual word.
The review neither replaces this per-word argument with cardinality nor
claims transcendence. Distinct gap sequences recover the choices and
give continuum many words. Also
\[
 A_j=j(j-1)/2+6j,\qquad r_j=\alpha j^2/2+O(j),
\]
with uniform \(O(j)\), so \(r_{j+J}/r_j\to1\) for fixed \(J\).
The ratio is asymptotic and does not evaluate \(r_0\) in a denominator.

For every allowed one-window, \(t=r_j+l\) and
\(1\le L\le d_j-l\). Its density deficit satisfies
\[
 \widehat\delta(t,L)\ge E_j+cl-L-1\ge E_j-d_j-1.
\]
There is no restriction to run-start windows or fixed lengths.
For linear depths, pairs of consecutive fractional parts satisfy
\(\{x\}+\{x+c\}\ge\min(c,1-c)>2/5\).
Thus \(E_j>6j/5-2/5\), and
\(\widehat\delta>j/5-37/5\); the subject's weaker
\(j/5-38/5\) is valid. Since \(0\le S_t\le2\),
the floor correction from \(\log_2(1+S_t)\) is an integer in \([0,2]\).
This checks both deficits and their uniform limit.

For logarithmic depths the same direct growth and suffix proofs apply.
The deficit bound is \(j-d_j-1\to\infty\). Each block is finite, so
window starts tending to infinity necessarily have run indices tending
to infinity. For any fixed positive \(J\),
\[
 0<\frac{r_{j+J}-r_j+d_{j+J}}{B_j}
   <\frac{(2J+1)d_{j+J}}{j}\longrightarrow0 .
\]
This uses the criterion's actual numerator and denominator.
These words disprove the proposed broader implication from DIV*/TENDING
to a sufficient fixed-cluster margin. They do not disprove the criterion,
determine their own seeds, settle L527, or analyze growing \(J\).

## 3. Serious attacks and exact surviving boundaries

The review's strongest attack targets a real failure mode of a finite-tuple
theorem: infinitely many indices can repeat the same tuple.
For \((10)^\infty\), the affine block map is \(x\mapsto(3x+1)/4\);
the compatible seed and the real seed-one orbit at block starts equal one.
Hence \(B_k=1\), the ratio is \(2J+1\), and for \(J=1\) the tuple
is constantly \((2,4/3,2/3)\) with error \(8/3\).
This is an exact counterexample after deleting growth. The growth and
violated-margin hypotheses of the frozen proof exclude it.

The sharper check is \((110)^\infty\), whose block map is
\(x\mapsto(9x+5)/8\). Its fixed rational seed is \(-5\), but the forced
real orbit from one is \(6(9/8)^k-5\to\infty\).
Its normalized coordinate is constantly \(-4\), and its error valuation
is \(3J+2\). Thus growth alone does not force distinct tuples or growing
distinguished height. The actual proof uses growth together with a
violated margin. This example satisfies the criterion with ratio zero.

For \(g_j=0,d_j=2^j\), the word is all ones, \(\nu=-1\),
\(\widehat X_n=2(3/2)^n-1\), and \(X_j=Y_j\).
The nonvanishing assertion fails and the \(J=1\) ratio tends to
\(3/(\alpha-1)>1\). Positive gaps exclude this second exact
hypothesis-deleted counterexample. Similarly, replacing the family offset
six by five permits gap zero at choice two.

The equality witness \(j=4,t=47,h=5,Q=25\) in the linear all-choice-one
schedule rejects a strict `>` suffix test. Changing the rational seed
with the finite cutoff cannot challenge the infinite proof's fixed
denominator or fixed height constant. Individual signed deletions,
terminal-depth indices, carry floors and adverse oscillating choices
were also tested. None supplies a counterexample to the frozen hypotheses.

These witnesses support **refutation-failed** as a mathematical finding.
They do not support **refuted-as-stated** for L824.
Nor was an unsupported mathematical inference found that would require
**proof defective; statement unresolved**. The separate tier-zero
dependency issue is a contract failure, not a mathematical disproof.

## 4. Source fidelity and depth

The consumed external result is Corvaja–Zannier, *Some New Applications
of the Subspace Theorem*, Compositio Mathematica 131 (2002), 319–340,
Theorem 4. The supplied journal print and text were examined only at
p. 320, Notation before “By Laurent series”; pp. 324–330, Section 1
through the proof of Theorem 4 before Section 2; and p. 340, entry [Sc].
All nine actual retained displays were inspected at those boundaries.
The full PDF container was not permission to read other sections.

The printed theorem uses ordinary height of the distinguished coordinate,
outside-\(S\) height, and the product of the individual coordinate
heights. The review matches its strict inequalities and the exclusion of
all subsums containing the distinguished coordinate. The application
uses rational coefficients, which are within the source's broader
algebraic-coefficient domain.

The consumed proof was checked through the product-formula estimate,
the finite union of exceptional hyperplanes, the maximal relation space,
and induction on a decreasing number of coordinates. Elimination retains
coordinate zero, decreases the product height and outside-height exponent,
and does not weaken the strict hypothesis. On an infinite family,
unbounded height in a fixed number field permits errors tending to zero;
finitely many reduced tuples cannot have nonzero errors with this limit.
Lemma 1's projection, finite-union argument, truncation operator and
kernel/image decomposition yield precisely a zero-one relation with
distinguished coefficient one, hence a forbidden subsum.

The journal's published Subspace Theorem input remains an external premise.
The Schmidt book identified by [Sc] was neither supplied nor read.
This checks the application and consumed proof, not the entire paper or
every algebraic-coefficient variant. The source-display helper was read but was not executed by the grader. Its historical command was not rerun; primary displays, their permitted
content, exact custody, and the bounded rendering recipe were examined.
No source correction or proof repair was used to obtain the grade.

## 5. Executable evidence and what it warrants

The grader replayed 60 invocations through the commissioned safe launcher:
four author runs (default, quick, optimized, and the delivered duplicate),
two independent normal/optimized runs, 52 injected failures, and two
shared-Checker false controls. The four author runs each passed 50
obligations. Both independent runs reproduced every one of the 26
reported counts. Every injected failure exited one with its intended
predicate; the Checker controls named the false obligation and exited one.
Neither a runtime exception nor an unexercised control was accepted as
the expected rejection.

The independent route is structurally different where it matters:
literal bit carries and reverse affine composition challenge compressed
block carry; rational parity walks challenge compatible-seed construction;
all signed subsets challenge paired-only cancellation; doubling brackets
challenge the gap floor; suffix maxima challenge symbolic anchor algebra.
The exact ratio check includes the normalization exponent \(4r\).
It tests \(2^{3e+4r}>(2^r+3^O+C)^4\), equivalent to \(e/B>4/3\).

The author's endpoint mutation `signed - 1 != target` is redundant once
the identity holds. It is not a separate sign-reversal test and is not
independent support for the theorem. The frozen review says so and supplies
distinct sign and endpoint failures. Its 26 controls are actual bad
candidates to the stated predicates, including both non-strict and strict
boundary failures. Explicit exceptions, rather than Python assertions,
preserve rejection under optimization.

The exact domain is 729 three-block patterns, 512 family prefixes
(eight arbitrary choices followed by two fixed guard blocks), and four
specified linear schedules of 128 blocks. Rational-cylinder checks use
denominators 1, 5 and 7 with both signs. The last block is excluded from
finite suffix comparisons. The longest remaining one-window minimizes
the deficit over allowed lengths. These facts justify the coverage
descriptions, not any infinite theorem.

Counts overlap and are not statistical trials. No success cache is an
input to the mathematical checks. Runtime-module identity and import
isolation were checked, but those modules were not read as mathematical
source. The infinite conclusions rely on the derivations above and the
frozen review, not on these finite replays.

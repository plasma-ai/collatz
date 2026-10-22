---
name: theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/derivations
desc: "Independent telescope, normalization, height, growth, suffix and window arguments, with exact hypothesis-deleted counterexamples."
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/derivations

Subject: the statement and argument in
`wiki/theory/g1_tower/L824_normalized_cluster_seed_irrationality/`, frozen
2026-10-20 at 10:24:14 UTC. Examination date: 2026-10-20.
Reading: the complete supplied statement and mathematical proof, the supplied
L823 telescope interface, and the permitted Corvaja–Zannier statement, notation
and proof sections. This account supplies the mathematical reasoning for
`review.md`; it awards no tier.

## 1. Telescope, rational denominator and distinguished subsums

All positions and indices are nonnegative integers. Both \(d_j\) and \(g_j\)
are positive integers. Write
\[
A_j=\sum_{i<j}d_i=O_{r_j},\qquad
P_n=\frac{3^{O_n}}{2^n},\qquad S_n=\frac{C_n}{3^{O_n}}.
\]
The carry recurrence gives
\[
S_{n+1}-S_n=\frac{w_n2^n}{3^{O_{n+1}}},
\qquad \widehat X_n=P_n(1+S_n).
\]
In particular, \(C_n,S_n\geq0\). The forced real trajectory obeys
\[
\widehat X_{n+1}=\frac{3^{w_n}\widehat X_n+w_n}{2},
\qquad \widehat X_0=1.
\]
This is a trajectory driven by the given word. No parity compatibility with
the starting value one is assumed, and it is not identified with a positive
integer Collatz orbit.

The contribution of one entire run to \(S\) is the exact geometric sum
\[
\sum_{s=0}^{d_j-1}\frac{2^{r_j+s}}{3^{A_j+s+1}}
=\frac{2^{r_j}}{3^{A_j}}\left(1-(2/3)^{d_j}\right)
=\frac{2^{r_j}}{3^{A_j}}-Y_j,
\]
where
\[
Y_j=\frac{2^{r_j+d_j}}{3^{A_{j+1}}},\qquad
X_j=\frac{2^{r_{j+1}}}{3^{A_{j+1}}}.
\]
The zero-gap contributes no summands. Since the start term of run \(j+1\)
is \(X_j\), summing through the first \(m\) blocks gives
\[
S_{r_m}=1+\sum_{j<m}(X_j-Y_j)-\frac{2^{r_m}}{3^{A_m}}. \tag{D1}
\]
The final term tends to zero in \(\mathbb Q_2\), because its valuation is
\(r_m\to\infty\). The negative seed series converges in \(\mathbb Z_2\):
the valuation of its nonzero term at position \(t\) is exactly \(t\).
Thus, with \(F_k=\sum_{j\geq k}(X_j-Y_j)\),
\[
-\nu=1+F_0,\qquad F_k=-\nu-S_{r_k}-\frac{2^{r_k}}{3^{A_k}}. \tag{D2}
\]
These are 2-adic equalities. A real limit of the positive partial sums \(S_n\)
is never identified with the real value of a hypothetical rational \(-\nu\).

The valuation order is
\[
r_j+d_j=v_2(Y_j)<v_2(X_j)=r_{j+1}
 <v_2(Y_{j+1})=r_{j+1}+d_{j+1}. \tag{D3}
\]
Consequently \(v_2(F_k)=r_k+d_k\). More generally, delete any finite set of
individual signed terms from the tail. There is still a first remaining term.
After dividing the remainder by its power of two, that first term is a
2-adic unit and every other term is divisible by two. The convergent
remainder therefore has precisely that first valuation and is nonzero.
This proves the whole consumed L823 interface directly, including deletion
of single terms rather than just complete pairs.

Put \(r=r_k\), \(A=A_k\), and suppose \(\nu=a/b\) in lowest terms, \(b>0\).
The seed is 2-adically integral, so \(b\) is odd. From (D2),
\[
Z_k=-\frac{3^A}{2^r}F_k
 =\frac{a3^A+bC_r+b2^r}{b2^r},\qquad v_2(Z_k)=d_k. \tag{D4}
\]
Writing the numerator as \(N\), the equality
\(v_2(N)=r+d_k\) follows because \(b\) is odd. In particular,
\(q=N/2^r\) is an integer and \(Z_k=q/b\). Reducing this fraction can
only decrease its denominator; its denominator divides the fixed integer
\(b\). This holds for negative \(a\), and requires no integer realization.

Let \(m=\max(|a|,b)\). Ordinary absolute values give
\[
|q|\leq |a|P_r+bC_r/2^r+b\leq m\widehat X_r+b.
\]
For a reduced rational number, \(H\) is the maximum of the absolute
numerator and positive denominator. Hence
\[
H(Z_k)\leq m\widehat X_r+b
 \leq(m+b)(1+\widehat X_r),
\quad h_2(Z_k)\leq B_k+\log_2(m+b). \tag{D5}
\]
The constant depends on the one hypothesized rational seed, not on \(k\).
The estimate remains valid after cancellation in \(q/b\).

For fixed \(J\geq1\), set
\[
\ell_k=r_{k+J}-r_k,\qquad e_k=\ell_k+d_{k+J},
\]
and normalize the next \(J\) pairs as in the frozen proof:
\[
U_j=\frac{2^{r_{j+1}-r_k}}{3^{A_{j+1}-A_k}},\quad
V_j=\frac{2^{r_j+d_j-r_k}}{3^{A_{j+1}-A_k}},
\quad k\leq j<k+J.
\]
The signed error is
\[
Z_k+\sum_{j=k}^{k+J-1}(U_j-V_j)
  =-\frac{3^{A_k}}{2^{r_k}}F_{k+J},
\qquad v_2(\text{error})=e_k. \tag{D6}
\]
Every subsum involving \(Z_k\) has the same description with some of the
finite signed terms removed from \(F_k\). Equation (D3) proves all such
subsums nonzero. The sign of a term is not discarded in making this
identification; it only becomes irrelevant after taking its valuation.

### Adversarial boundaries

If positive gaps are removed, take \(g_j=0\), \(d_j=2^j\). The word is all
ones, \(\nu=-1\), and
\(\widehat X_n=2(3/2)^n-1\to\infty\). But \(X_j=Y_j\), so \(F_k=0\);
the unique-valuation and distinguished-nonzero arguments fail. In fact for
\(J=1\), \(r_k=2^k-1\) and the cluster ratio tends to
\(3/(\log_2 3-1)>1\). This is a counterexample to the hypothesis-deleted
variant, not to the stated criterion. The positive-gap hypothesis is doing
essential work.

A separate attempted shortcut was to use a different compatible rational
seed at each cutoff. Such seeds exist for every finite binary prefix.
Their numerators, or denominators, and thus the constant in (D5), may change
with the cutoff. They do not satisfy the single fixed rationality premise.
The author's cylinder tests and the independent finite checks do not make
this substitution in the infinite proof.

## 2. Height margin and the published finiteness theorem

For \(u,v>0\), \(2^u/3^v\) is reduced and
\[
h_2(2^u/3^v)=\max(u,\alpha v),\qquad \alpha=\log_2 3.
\]
Each exponent in \(U_j,V_j\) is positive. Each numerator exponent is at most
\(\ell_k\), and the denominator exponent counts ones within those
\(\ell_k\) positions, so it too is at most \(\ell_k\). Therefore
\[
0<h_2(U_j),h_2(V_j)\leq \alpha\ell_k. \tag{D7}
\]
These are ordinary rational heights, not a projective height obtained by
cancelling common factors across coordinates.

Suppose the displayed limsup exceeds one. Choose \(\eta>0\) and an infinite
subsequence on which \(e_k\geq(1+2\eta)B_k\). Since
\(\widehat X_{r_k}\to\infty\), \(B_k\to\infty\), so (D5) eventually gives
\[
h_2(Z_k)\leq(1+\eta)B_k\leq(1-a)e_k,\qquad
a=\frac{\eta}{1+2\eta}>0.
\]
The source's scalar-product logarithmic height is the sum of the
individual logarithmic heights. By (D7),
\[
\widehat h_2\leq(1-a)e_k+2J\alpha\ell_k
 \leq M e_k,\qquad M=1+2J\alpha.
\]
Set \(\delta=a/(2M)>0\). Then
\[
h_2(Z_k)+\delta\widehat h_2
 \leq(1-a/2)e_k<e_k. \tag{D8}
\]
Thus the strict, not weak, source inequality holds:
\[
\left|Z_k+\sum(U_j-V_j)\right|_2
 =2^{-e_k}<H(Z_k)^{-1}\widehat H^{-\delta}. \tag{D9}
\]
Changing logarithm base multiplies both sides of the logarithmic comparison
by the same constant, so introduces no extra factor.

Choose \(K=\mathbb Q\), the place \(2\), and the fixed finite set
\(S=\{\infty,2,3\}\cup\{p:p\mid b\}\). Equation (D4) makes \(Z_k\)
an \(S\)-integer; all \(U_j,V_j\) are exact \(S\)-units. Take \(N=2J\)
and the fixed coefficients \((1,1,-1,\ldots,1,-1)\).
For the printed theorem choose a positive \(\varepsilon\) less than
\(\delta/(N+2)\). Exact unit heights outside \(S\) vanish, and their
positive ordinary heights make its condition (i) strict. Also
\(H_S(Z_k)=1\), so its condition (ii) is exactly (D9).
All distinguished subsums are nonzero by Section 1.

On this subsequence \(e_k\to\infty\). The nonzero signed errors tend to zero.
If only finitely many tuples occurred, their fixed signed sums would form a
finite set of nonzero rational numbers, whose 2-adic absolute values have a
positive minimum. That is impossible. The infinitely many distinct tuples
contradict Corvaja–Zannier, Theorem 4. This proves the criterion for each
fixed \(J\); it makes no statement with \(J\) varying in \(k\).

### Strongest attempted escape: repeated tuples

The word \((10)^\infty\), with \(d_j=g_j=1\), has \(\nu=1\),
\(\widehat X_{r_k}=1\) and \(B_k=1\). Its ratio is \(2J+1\), so removing
the growth hypothesis would make the criterion false. For \(J=1\) its
tuple is always \((2,4/3,2/3)\) and its error always \(8/3\).
Finiteness of the set of tuples does not prohibit infinitely many repetitions.
The frozen proof avoids this exact obstruction by using the violated margin
together with \(B_k\to\infty\), not merely by counting indices.

Growth alone does not make the tuples distinct. For \((110)^\infty\),
the rational seed is \(-5\), while the real forced trajectory at block
starts is \(6(9/8)^k-5\to\infty\). The normalized distinguished coordinate
is constantly \(-4\), and the units are constant for fixed \(J\).
Here \(e_k=3J+2\) is bounded and the ratio tends to zero. This admissible
rational example survives the criterion, as it must. It also checks that
neither positive seeds nor growing distinguished height were smuggled into
the proof.

The other attempted escapes were an unbounded set \(S\), a height-zero
unit coordinate, omission of the denominator in \(H(Z_k)\), and partial
signed cancellation. Respectively, the fixed \(b\), positive exponents,
(D5), and (D3) exclude them.

## 3. Both arbitrary-choice families and every consequence

Write \(c=\alpha-1\). The exact integer inequalities
\(3^2>2^3\) and \(3^5<2^8\) give
\[
\tfrac32<\alpha<\tfrac85,\qquad \tfrac12<c<\tfrac35.
\]
Both depth schedules have \(d_j\geq6\), so \(cd_j>3\) and
\(g_j=\lfloor cd_j\rfloor-\epsilon_j\geq1\), including the adverse
choice \(\epsilon_j=2\). The offset six matters: depth five and choice two
would give gap zero.

For either family set \(E_j=\alpha A_j-r_j\). Then \(E_0=0\) and
\[
E_{j+1}-E_j=\{cd_j\}+\epsilon_j\in[1,3),
\qquad j\leq E_j<3j\quad(j\geq1). \tag{D10}
\]
No randomness, frequency, periodicity or averaging of the choices is used.
The real run contribution in Section 1 is at most \(2^{-E_j}\leq2^{-j}\).
Every partial sum therefore satisfies \(0\leq S_n\leq2\).
At run starts, \(P_{r_j}=2^{E_j}\), whence
\[
E_j\leq B_j=\log_2(1+2^{E_j}(1+S_{r_j}))
 \leq E_j+2<3j+2\qquad(j\geq1). \tag{D11}
\]
For the upper bound use \(2^{E_j}\geq1\) and \(1+S_{r_j}\leq3\).

Within a block, \(P_n\) rises by \(3/2\) on each one and falls by \(1/2\)
on each zero. Its minimum is at an endpoint. By (D10) the next run start
is higher, so throughout block \(j\), \(P_n\geq2^{E_j}\geq2^j\).
Since \(\widehat X_n\geq P_n\), both families satisfy DIV* at all
positions, including the zero-gaps.

### Linear depths: the irrationality margin

For \(d_j=j+6\), \(J=2\), rounding gives
\[
\begin{aligned}
\ell_j&=d_j+g_j+d_{j+1}+g_{j+1}
 >\alpha(2d_j+1)-6,\\
e_j&=\ell_j+d_{j+2}
 >(2\alpha+1)d_j+\alpha-4
 >4j+21.
\end{aligned}
\]
Together with (D11), this proves
\(\liminf e_j/B_j\geq4/3>1\). It contradicts the rationality criterion.
Every choice sequence therefore has irrational seed. The constants above
are independent of the choice sequence.

The gap sequence determines each \(\epsilon_j=\lfloor cd_j\rfloor-g_j\),
so the words are distinct for distinct choice sequences. This yields
continuum many words; it is not used to replace the per-word irrationality
argument. Also
\[
A_j=j(j-1)/2+6j,\quad
r_j=\alpha A_j-E_j=(\alpha/2)j^2+O(j).
\]
Consequently \(r_{j+J}/r_j\to1\) for every fixed \(J\).
No division by \(r_0=0\) is involved in this asymptotic assertion.

### Literal TENDING, including equality and zeros

For a position \(t\), set \(s(t)=3\,\mathrm{runDepth}(t)-2t\).
The literal condition in the statement is precisely that \(s(t)\) is at
least every future score. At run start \(r_j\), let \(b_j=3d_j-2r_j\).
Put
\[
Q_j=3d_{j+1}-2g_j,\qquad D_j=5d_j-Q_j.
\]
Both schedules have \(d_{j+1}-d_j\in\{0,1\}\), so
\[
D_j=2d_j+2g_j-3(d_{j+1}-d_j)>0,\qquad
Q_j>(5-2\alpha)d_j\longrightarrow\infty. \tag{D12}
\]
For linear depths the stronger \(Q_j>(5-2\alpha)d_j+3\) also holds.
Direct subtraction gives \(b_{j+1}-b_j=-D_j<0\).

Within a one-run the absolute score decreases by five at each step. At a
zero it is \(-2t\). If the remaining one-depth is \(h\) in run \(j\),
the current score and next anchor score are respectively
\[
5h-2(r_j+d_j),\qquad Q_j-2(r_j+d_j).
\]
The next anchor exceeds every score in the intervening zero-gap, because
\(Q_j>0\). All still later anchors are smaller, and each later zero-gap is
dominated by its own next anchor. Therefore the largest strictly later
block score is the next anchor score. It follows for the entire infinite
suffix, not a sampled prefix, that
\[
\mathrm{pd}(t)\ \Longleftrightarrow\ 5h\geq Q_j
\quad\text{inside run }j,
\]
and no zero position is pd. Equality is included. Run starts are pd since
\(D_j>0\), so the conclusion is not obtained by eventual vacuity.

For any threshold \(V\), take a run index after which \(Q_j>5V\).
Every pd position after that run start has \(h\geq Q_j/5>V\).
This proves the statement's exact TENDING quantifier for both schedules.

### Every all-one window

Write \(t=r_j+l\), \(0\leq l<d_j\), and
\(1\leq L\leq d_j-l\). Then
\[
\begin{aligned}
\widehat\delta(t,L)
 &=\lfloor\alpha O_t\rfloor-t-L\\
 &\geq E_j+(\alpha-1)l-L-1
 \geq E_j-d_j-1. \tag{D13}
\end{aligned}
\]
The bound is uniform in both \(l\) and \(L\). Also
\[
\log_2(3^{O_t}+C_t)
=\alpha O_t+\log_2(1+S_t),\quad
0\leq\log_2(1+S_t)\leq\log_2 3<2.
\]
Hence the integer floor difference satisfies
\[
0\leq\delta(t,L)-\widehat\delta(t,L)\leq2. \tag{D14}
\]

For linear depths, split consecutive fractional parts into pairs. For any
real \(x\), separating the cases \(\{x\}<1-c\) and \(\{x\}\geq1-c\)
gives
\(\{x\}+\{x+c\}\geq\min(c,1-c)>2/5\).
Using \(d_{j+1}=d_j+1\) in (D10),
\[
E_j\geq j+\tfrac25\lfloor j/2\rfloor
 >\tfrac65j-\tfrac25\quad(j\geq1).
\]
Equations (D13) and \(d_j=j+6\) yield even
\(\widehat\delta>j/5-37/5\); in particular the frozen, slightly weaker
bound \(j/5-38/5\) is valid. Equations (D13)–(D14) prove the two deficits
tend to positive infinity uniformly over all allowed windows.

For logarithmic depths,
\[
d_j=\lfloor\log_2(j+1)\rfloor+6,\qquad
\widehat\delta\geq j-d_j-1\longrightarrow\infty.
\]
The bounded nonnegative carry correction in (D14) applies here too.
Because each individual block is finite and run starts tend to infinity,
window starts \(t\to\infty\) imply their run indices \(j\to\infty\).
Thus these estimates prove exactly the stated window limit, without fixing
window length or selecting only run-start windows.

### Residual ratios and the precise limitation

For logarithmic depths and fixed \(J\), monotonicity of \(d_j\), together
with \(d_j+g_j<\alpha d_j<2d_j\), gives
\[
0<r_{j+J}-r_j+d_{j+J}<(2J+1)d_{j+J}.
\]
Since \(B_j\geq E_j\geq j\),
\[
0<\frac{r_{j+J}-r_j+d_{j+J}}{B_j}
 <\frac{(2J+1)(\lfloor\log_2(j+J+1)\rfloor+6)}{j}
\longrightarrow0. \tag{D15}
\]
The numerator, terminal depth, and denominator are the criterion's exact
ones. Increasing a fixed \(J\) does not alter this conclusion.

These same words satisfy DIV*, TENDING and the window conclusions just
proved. They therefore refute the proposed universal implication from
DIV*/TENDING to a sufficient fixed-cluster margin. This is a limitation of
the criterion. It determines neither rationality nor irrationality of their
seeds, and does not analyze a growing cluster size \(J=J(j)\).
No conclusion about transcendence or the general L527 target is obtained.

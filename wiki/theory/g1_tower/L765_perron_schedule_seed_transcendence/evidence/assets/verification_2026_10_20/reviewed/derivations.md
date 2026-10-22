# Three consequential derivations

These derivations assess the frozen statement and proof reproduced in
[assets/statement.md](assets/statement.md) and
[assets/proof.md](assets/proof.md). They distinguish elementary deductions,
finite computation and imported arithmetic premises. The project mathematics
is credited to Plasma AI.

## 1. The literal object, seed and positional consequences

The finite cone is a condition on ten positive integer initials, not a
numerical approximation to a Perron eigenvector. Every linear combination of
fixed shifts of the two recurrence sequences obeys the same recurrence.
Consequently each of \(d,g,D,Q,\Delta Q,\Delta h\) has five strictly
positive initial entries and stays positive by induction using
\(U_{j+5}=U_{j+1}+U_j\). This induction assumes no stopping or orbit
termination. The spectral argument below also shows each stream tends to
infinity. All constants concern one fixed pair of initials.

For the given witness, extending the recurrence gives
\(W_5=65,W_6=76\) and \(N_5=87,N_6=102\). For example,
\(d_4=9,d_5=11,g_4=3,Q_4=27,D_4=18\), and
\(\Delta Q_4=4\). The complete six initial rows are in the retained
inputs and are independently recomputed. Every simultaneous positive integer
dilation multiplies all six rows by that integer; this proves the asserted
infinite dilation family without sampling it.

Define \(r_j=N_j-N_0\), \(A_j=W_j-W_0\), and \(e_j=r_j+d_j\).
Since \(r_{j+1}-r_j=d_j+g_j\), these are exactly the start, accumulated
ones and exit of the literal block. In particular \(r_0=A_0=0\).
There is no prefix adjustment. In that block,
\[
 O_t=A_j+\min(t-r_j,d_j).
\]
Both run and gap lengths are finite and positive, and the blocks tile all
nonnegative integer times.

For the shortcut map on a prescribed parity prefix, write
\[
 C_0=0,\qquad C_{t+1}=3^{w_t}C_t+w_t2^t.
\]
Induction on the affine branch formula gives
\[
 2^t x_t=3^{O_t}x_0+C_t,\qquad
 C_t3^{-O_t}=S_t,\qquad x_t=P_t(x_0+S_t).
\]
The denominator exponent in a contribution at a one is \(O_{s+1}\),
not \(O_s\). Each contribution to \(S_t\) has 2-adic valuation \(s\),
so the sums converge in \(\mathbb Z_2\), with compatible residues
\(-S_t\bmod2^t\).

Compatibility is also sufficient for the prescribed parities: the inverse
branches are \(y\mapsto2y\) and \(y\mapsto(2y-1)/3\). They produce the
required even and odd parities, respectively. Composing \(t\) inverse
branches changes the starting value by \(2^t3^{-O_t}\) times a change
in the terminal value. Thus the starting residue modulo \(2^t\) is unique.
This proves the literal seed convention directly; no theorem about positive
integer orbits is transported from a symbolic shift.

To avoid confusing block terms with remaining run depth, denote the former by
\[
 u_j=2^{r_j}3^{-A_j},\qquad v_j=2^{e_j}3^{-A_{j+1}}.
\]
Summing a run's geometric progression gives \(u_j-v_j\). Summing blocks
through \(J-1\), and using \(u_0=1\), yields
\[
 S_{r_J}=1+\sum_{j<J}(u_{j+1}-v_j)-u_J.
\]
The valuations of the omitted terms tend to infinity, so this is an
infinite-series identity after taking the limit, not a modular conjecture.
With the exact ten-coordinate \(\alpha\) and \(c=3^{W_0}/2^{N_0}\),
\[
 c(\alpha_j)_1=u_{j+1},\qquad c(\alpha_j)_6=v_j,
 \qquad-\nu=1+c(F_1(\alpha)-F_2(\alpha)).
\]
The factor \(2^{-N_0}\) is not a 2-adic unit. A calculation modulo \(2^L\)
therefore retains \(L+N_0\) digits before division. For the witness,
the correct seed is \(31\bmod32\), because the first five parities are ones.
The opposite sign gives \(1\bmod32\). Omitting \(c\) instead gives a proposed
seed equal to \(-1\bmod2^{45}\), contradicting the zero at time 5.
These are concrete convention attacks.

For the positional maximum, the exact score at an anchor is
\(B_{r_j}=3d_j-2r_j\), and
\[
 B_{r_{j+1}}-B_{r_j}=-D_j<0,\qquad
 B_{r_{j+1}}+2e_j=Q_j>0.
\]
In a run the score decreases by 5 per step; in a gap it is \(-2t\).
Thus the next anchor strictly dominates every point of the preceding gap,
and later anchors have still smaller scores. The scores at anchors tend to
\(-\infty\), since their successive drops are positive integers; gap scores
also do. Every future supremum under discussion is an attained maximum.

At depth \(a\) in run \(j\), \(t=e_j-a\) and \(B_t=5a-2e_j\).
The only possible competitor to the current point is the next anchor.
Therefore, with equality included,
\[
 \operatorname{pd}(t)\ \Longleftrightarrow\ 5a\ge Q_j.
\]
There are no pd points in a gap. In particular every anchor is pd
(\(5d_j-Q_j=D_j>0\)); recurrence of pd anchors is proved separately
from the eventual depth statement. For any integer \(V\ge0\), choose \(J\)
so that \(Q_j>5V\) for every \(j\ge J\). Then all pd points with
\(t\ge r_J\) have \(a_t>V\). This is the required eventually-every-pd
quantifier, not merely unbounded depth on a subsequence. The next-anchor
maximum at an exit is precisely the word-level clearance used for the
comparison with L577(E).

Finally \(\Delta h_j>0\) implies
\[
 3A_j-2r_j=h_j-h_0\ge0,\qquad
 P_{r_j}\ge(3^{2/3}/2)^{r_j}\longrightarrow\infty,
\]
where the base exceeds one because \(9>8\). Through a run \(P_t\)
increases by factors \(3/2\); through a gap it decreases by factors \(1/2\).
Its block minimum is at one of the two endpoints, both of which tend to
infinity. Hence \(P_t\to\infty\) at all integer times. Since \(S_t\ge0\)
in the real ordering, DIV* follows. This real inequality does not identify a
real limit of the 2-adic seed.

## 2. Spectral separation, functional independence and coset escape

The five rows \(e_1^tM^j\), \(0\le j<5\), are the coordinate rows.
They form a cyclic basis, and \(M^5=M+I\). Thus the characteristic
and minimal polynomials are both \(p(X)=X^5-X-1\), and
\(\det M=1\). Modulo 3, \(p\) has no root and its remainders modulo
\(X^2+1,X^2+X+2,X^2+2X+2\) are \(2,X+2,X+2\).
A reducible degree-five polynomial has an irreducible factor of degree at
most two. This proves irreducibility; numerical root separation is unnecessary.

The directed graph is strongly connected, with cycles of lengths 4 and 5,
so it is primitive. The separate length-17 path enumeration verifies the
specific finite certificate \(M^{17}>0\). Perron–Frobenius therefore gives
a simple dominant positive root \(\rho>1\), with
\[
 v=(1,\rho,\rho^2,\rho^3,\rho^4)^t,\qquad
 \ell=(1,\rho^4,\rho^3,\rho^2,\rho)^t.
\]
Direct multiplication checks both eigenvector conventions. For a fixed
positive rational column \(b\), \(\ell^tb>0\), and
\[
 M^kb=\rho^kv\,\frac{\ell^tb}{\ell^tv}+o(\rho^k).
\]
For every nonzero rational row \(a\), \(av\ne0\), since otherwise a
nonzero polynomial of degree at most four would vanish at \(\rho\).
It follows that \(|aM^kb|\to\infty\) in the *real* absolute value.
Positivity of \(b\) and rationality of \(a\) are retained throughout.
The argument is not a generic zero-avoidance theorem for arbitrary recurrences.

For the monomial action, substitution transforms an exponent row \(q\)
to \(qT\). Hence \(q_j=e_1^tM^j\) and
\[
 F_1(z)-F_1(Tz)=z_1,\qquad F_2(z)-F_2(Tz)=z_6.
\]
The vectors \(q_j\) are distinct because \(q_jv=\rho^j\);
their total degrees tend to infinity at order \(\rho^j\). The two
series define formal power series, and converge uniformly on every closed
polydisc of radius less than one over \(\mathbb C_2\).

The system matrix is \(A=I+z_1E_{21}+z_6E_{31}\) and
\(Y=I+F_1E_{21}+F_2E_{31}\). Since the products of these two
matrix units are zero,
\[
 Y(Tz)^{-1}=I-F_1(Tz)E_{21}-F_2(Tz)E_{31},
 \quad A=Y(z)Y(Tz)^{-1}.
\]
The ordered product of the \(A(T^iz)\) telescopes as claimed, with
determinant one and analytic inverse throughout the domain. This is a single
ten-variable system. No purity theorem is inferred from two copies having the
same spectral radius.

For functional independence, clear denominators in a rational-function
relation to obtain \(P_0+P_1F_1+P_2F_2=0\). Give the first five
variables weight vector \(v\) and ignore the weights of the last five.
The first-block weights of \(P_0\) and \(P_2F_2\) are bounded.
Those of \(P_1x^{q_j}\) lie in \(\rho^j+E\), with \(E\) finite.
The successive gaps between \(\rho^j\)'s tend to infinity, so a sufficiently
late translated support is disjoint from every other translated support and
the bounded supports. If \(P_1\ne0\), one of its monomials cannot cancel.
Thus \(P_1=0\). Swapping the blocks proves \(P_2=0\), then \(P_0=0\).
This works over every characteristic-zero coefficient field. In particular,
any nonzero constant combination of \(F_1,F_2\) is nonpolynomial.

At the evaluation point the two valuation columns are
\[
 v_2(\alpha)=(MN,\ N+(M-I)W),\qquad
 v_3(\alpha)=(-MW,-MW).
\]
They evolve by \(M^k\) in each block. All numerator columns are positive,
so \(\alpha_k=T^k\alpha\) remains in the convergence domain and tends
to zero.

For a nonzero integer character \((u,v)\), if \(u+v\ne0\), its
3-valuation is
\[
 -(u+v)M^kMW,
\]
whose real magnitude tends to infinity. If \(v=-u\), its 2-valuation is
\[
 uM^k(M-I)(N-W)=uM^k(g_0,\ldots,g_4)^t,
\]
again with diverging real magnitude. This second case is essential: one
valuation alone does not suffice. Any fixed character value attained at a
rational orbit point is rational and has fixed 2- and 3-valuations, so it is
attained only finitely often. Every proper connected torus coset has such a
nontrivial constant character. Thus no finite union of proper cosets covers
an infinite tail, or an infinite subsequence, of this orbit.

As a boundary attack, set \(N=W=(30,35,41,48,56)\). The gap column becomes
zero, the two coordinate blocks of \(\alpha\) coincide, and the two evaluated
series are equal. The word also loses its separating gaps. This excluded input
shows why strict positive gaps cannot be dropped; it is not an admissible
counterexample.

## 3. The arithmetic step: checked hypotheses and a conditional exact-unit route

The printed general Corvaja–Zannier statements fail the counterexamples in
[source_counterexamples.md](source_counterexamples.md). Merely verifying their
four displayed hypotheses does not make their general conclusion valid. The
checks below still determine the exact strength needed by L765.

Fix an embedding into \(\mathbb C_2\), and suppose
\[
 \lambda_0+\lambda_1F_1(\alpha)+\lambda_2F_2(\alpha)=0
\]
with algebraic coefficients not all zero. At least one of \(\lambda_1,\lambda_2\)
is nonzero. Set \(f=\lambda_1F_1+\lambda_2F_2\), \(\eta=-\lambda_0\).
Choose a number field \(K\) containing the coefficients and its induced place
above 2. Include in \(S\) the archimedean places, all places above 2 and 3,
and all coefficient denominator places. The additive equations give
\[
 f(\alpha_k)=\eta-\sum_{i<k}
       \bigl(\lambda_1(\alpha_i)_1+\lambda_2(\alpha_i)_6\bigr)
       \in\mathcal O_{K,S}.
\]
The coordinates are exact \(S\)-units. Their outside-\(S\) heights and inverse
outside-\(S\) heights are zero, while their scalar heights tend to infinity.

Positive spectral projections give
\[
 \sum_i h((\alpha_k)_i)=O(\rho^k),\qquad
 -\log\max_i|(\alpha_k)_i|_\nu\gg\rho^k.
\]
Normalizing the chosen place multiplies the logarithm by a fixed positive
factor; it does not change these comparisons. The crucial projective lower
bound uses the ratio of the second and first coordinates:
\[
 \frac{(\alpha_k)_2}{(\alpha_k)_1}
 =\frac{2^{d_{k+1}+g_{k+1}}}{3^{d_{k+1}}},\qquad
 h\left(\frac{(\alpha_k)_2}{(\alpha_k)_1}\right)
 =\max\{(d_{k+1}+g_{k+1})\log2,\ d_{k+1}\log3\}\gg\rho^k.
\]
The numerator and denominator are coprime. The ratio height is at most the
projective height of all ten coordinates, by the product formula applied to
the denominator coordinate in the local maxima. Hence
\(h(\alpha_k)\gg\rho^k\), *without* adjoining a coordinate 1.
This is stronger than a lower bound on the sum of scalar heights.

Height inequalities for the finite additive sum give
\[
 h(f(\alpha_k))=O\left(k+\sum_{i<k}\rho^i\right)=O(\rho^k)
     =O(h(\alpha_k)).
\]
Its outside-\(S\) height vanishes. These calculations verify all four printed
hypotheses at their exact meanings, rather than substituting affine height
for projective height.

The nonzero-value convention is harmless here. In each evaluated series the
2-valuations of successive summands strictly increase, so
\[
 v_2(F_1(\alpha_k))=N_{k+1},\qquad
 v_2(F_2(\alpha_k))=N_k+d_k.
\]
Their difference is \(g_k\to\infty\). Fixed nonzero coefficient valuations
cannot maintain cancellation between these two leading terms. Thus
\(f(\alpha_k)\ne0\) for all sufficiently large \(k\). This is an eventual
statement proved for every allowed coefficient pair, not a sampled
nonvanishing test.

### Precisely stated arithmetic assumptions

The following two published arithmetic inputs are *assumed* for the
conditional derivation that follows:

1. The Subspace-Theorem consequence stated as Lemma 2 on p.86: under its
   displayed near-unit inequalities and sufficiently small local linear form,
   there are only finitely many tuples having no vanishing subsum involving
   the distinguished term. Its original proof, identified as Theorem 4 of
   Corvaja–Zannier (2002), is not supplied.
2. For a fixed number field, finite set of places and number of terms, a
   nondegenerate zero sum of nonzero *exact* \(S\)-units has only finitely
   many projective solutions. This is the exact-unit consequence of the
   Evertse input invoked in the p.87 proof through Nishioka (1994), p.91.
   That original statement/proof is not supplied. This assumption is not the
   false near-unit Lemma 3.

The second input's use in the supplied reduction can be separated from the
false scalar/projective comparison. For exact units choose the clearing
factor equal to 1. The sum of their logarithmic absolute values over \(S\)
is zero by the product formula; the outside-\(S\) terms are all zero.
There is then no need to bound individual heights by projective height.
This explains the restriction being assumed; it does not claim an independent
proof of Evertse's theorem.

### Conditional derivation using only the exact-unit restriction

Write \(R_k=\max_i|(\alpha_k)_i|_\nu\), so \(R_k\to0\). Choose a
partial-degree cutoff \(B\) in the nonconstant support of \(f\), containing
\(N\ge1\) monomials \(M_1,\ldots,M_N\) with coefficients \(c_i\).
Set \(w_0=f(\alpha_k)\), \(c_0=-1\), and \(w_i=M_i(\alpha_k)\).
Convergence bounds the truncation error by \(C R_k^{B/2}\). The ordinary
sum bound used for this estimate is valid at the nonarchimedean place as
well, by the ultrametric inequality.

Here \(H_S(w_0)=1\), the \(w_i\) for \(i>0\) are exact units,
and their heights tend to infinity. With constants independent of \(B,k\),
the height bounds above give
\[
 H(w_0)\le R_k^{-C_0},\qquad
 \widehat H(w_0,\ldots,w_N)\le R_k^{-C_1BN}
\]
for sufficiently large \(k\). Fixed dimension is absorbed into \(C_1\).
Choose \(\epsilon=1/(BN^2)\) and \(\delta=(N+3)\epsilon\).
The threshold on the right of Lemma 2(ii) is then at least
\(R_k^{C_0+4C_1}\). For \(B/2>C_0+4C_1\), the truncation error is
strictly smaller eventually. Lemma 2(i) holds because its left sides are
zero and each nonconstant monomial has positive, growing height.

The tuples cannot repeat a fixed value infinitely often: any one of their
nonconstant monomial coordinates tends to zero. The finite exceptional
tuples in Lemma 2 therefore account for only finitely many indices.
For every remaining index, a subsum involving \(-f(\alpha_k)\) vanishes.
There are finitely many subsets, so an infinite subsequence has
\[
 f(\alpha_k)=P(\alpha_k)
\]
for one fixed polynomial \(P\) made from the truncated support. This step
uses a subsequence explicitly, not an unjustified replacement of the entire
sequence by one subset.

The series \(g=f-P\) is nonzero, has infinite support and no constant term.
It vanishes on that subsequence. Select a fixed nonzero monomial of \(g\)
as the distinguished \(M_0\) *before* increasing a new cutoff \(B\).
For sufficiently large \(B\), include at least one more nonzero monomial.
Apply the same truncation argument to \(g\), now with all
\(w_i=M_i(\alpha_k)\) exact units. Because \(M_0\) is fixed, its
height exponent \(C_0\) stays independent of \(B\). The sum-height bound
has \(N+1\) rather than \(N\) terms; the factor
\((N+1)(N+3)/N^2\) is at most 8 for \(N\ge1\).
A sufficiently large fixed \(B\) again makes Lemma 2 apply.

One obtains a nonempty vanishing subsum of the terms \(c_iM_i(\alpha_k)\).
Enlarge \(S\) for the finitely many nonzero coefficients and their inverses;
all these terms remain exact units. Pass to a minimal vanishing subsum and
account for the finitely many possible subsets. Assumption 2 gives only
finitely many projective solutions, hence finitely many possible ratios
\[
 M_r(\alpha_k)/M_s(\alpha_k),\qquad r\ne s.
\]
Distinct monomials have a nontrivial character as their ratio. The coset
escape proved above permits each fixed ratio at only finitely many indices.
The finite union cannot cover the infinite zero subsequence. This is a
contradiction.

Thus, *under assumptions 1 and 2*, the three values \(1,F_1(\alpha),F_2(\alpha)\)
are linearly independent over the algebraic numbers. This gives exactly the
restricted arithmetic implication required by L765. It does not establish the
general near-unit source theorem, nor does it invoke a general lifting or
purity theorem.

For comparison, the frozen direct invocation would conclude polynomiality
on finitely many cosets, then use coset escape to force the full torus. The
formal/local restriction interface in Section 2 is adequate for that last
step: on the full torus distinct monomials have distinct restrictions, and
Propositions 2 and 2′ make polynomiality equivalent to finitely many nonzero
coefficients. In particular the printed \(K[[X]]\) in Proposition 2 is
essential; the supplied correction of the reading aid agrees with the print.
The general source's finite-cover step, rather than this restriction step,
is what the counterexample invalidates.

Finally, under the two explicit arithmetic inputs, an algebraic \(\nu\)
would produce the nontrivial algebraic linear relation with coefficients
\((1+\nu,c,-c)\). Thus the same conditional derivation proves seed
transcendence. A 2-adic integer with finitely many nonzero binary digits is
a nonnegative rational integer, so infinite binary support follows. No
equivalence theorem from L601 is consumed, and no integer realization is
asserted.

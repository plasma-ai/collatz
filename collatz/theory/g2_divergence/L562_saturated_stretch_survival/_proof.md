---
name: theory/g2_divergence/L562_saturated_stretch_survival/_proof
desc: |
  Elementary proof of L562 from a digit-by-digit seam identity
  for 3x+1, including the exceptional a=1 carry branch,
  survival dichotomy, non-boundary re-entry, consecutive bound,
  and all boundary and total-count fences.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-07-27T00:00:00Z
---

# theory/g2_divergence/L562_saturated_stretch_survival/_proof

[[theory/g2_divergence/L562_saturated_stretch_survival/_index|..]]

***

Let \(x_i\in\{0,1\}\) denote digit \(i\) of \(x\), counted from the least
significant digit.  Thus an odd \(L\)-bit integer has
\(x_0=x_{L-1}=1\).  Brackets \([P]\) denote \(1\) when \(P\) is true and \(0\)
otherwise.

## 1. The positional seam

**Lemma.** If \(x\) is positive, odd, \(00\)-free, and has bit length \(L\),
then \(y=3x+1\) has bit length \(L+2\), with digits
\[
 y_0=0,\qquad
 y_i=[x_i=x_{i-1}]\quad(1\le i\le L-1),\qquad
 y_L=0,\qquad y_{L+1}=1.
\tag{1}
\]

**Proof.** Add
\[
 3x+1=x+(2x+1)
\]
column by column.  The second summand has digit \(1\) in column \(0\), digit
\(x_{i-1}\) in column \(i\ge1\), and no other contribution.  Let \(c_i\) be
the carry entering column \(i\), with \(c_0=0\).

In column \(0\), oddness gives \(x_0+1=2\), hence \(y_0=0\) and \(c_1=1\).
Suppose \(1\le i\le L-1\) and \(c_i=1\).  The column sum is
\[
 x_i+x_{i-1}+1.
\]
The two input digits cannot both vanish, so the sum is \(2\) or \(3\).
Consequently \(c_{i+1}=1\), and its output parity is \(1\) exactly when the
two input digits agree.  Induction proves the middle part of (1) and keeps the
carry alive through the input word.

In column \(L\), the summands contribute \(0\) and \(x_{L-1}=1\), while the
incoming carry is \(1\).  The sum \(2\) emits \(y_L=0\) and carries \(1\).
Column \(L+1\) then emits that carry as \(y_{L+1}=1\) and leaves no carry.
The top \(1\) proves that the length is exactly \(L+2\). \(\square\)

This proof locates the sign-site.  The \(+1\) is precisely what makes column
zero sum to \(2\) and ignites the carry; \(00\)-freeness is precisely what
prevents a later column from killing it.  Without that hypothesis,
\(x=9=1001_2\) is already a counterexample: (1) would set only the equality
digit \(2\) and the top digit \(5\), predicting
\(2^5+2^2=36\), whereas \(3\cdot9+1=28=11100_2\).

## 2. The seam in block coordinates

Write the one-blocks from the least significant end as
\[
 b_0,b_1,\ldots,b_m,
\]
so \(b_j=a_{m-j}\).  Let block \(j\) begin at position \(t_j\).  Then
\[
 t_0=0,\qquad t_{j+1}=t_j+b_j+1,
\tag{2}
\]
because every separating zero is single.

Within a block of length \(b_j\), formula (1) gives
\[
 y_{t_j}=0,\qquad
 y_{t_j+1}=\cdots=y_{t_j+b_j-1}=1.
\tag{3}
\]
The zero immediately above the block is also an output zero: it is a
separator when \(j<m\), and it is \(y_L\) for the top block.  Thus the output
across a block and the zero above it has the word
\[
 0\,1^{\,b_j-1}\,0.
\tag{4}
\]
In particular, a singleton block contributes \(00\), while a block of length
at least two contributes an internal \(1\).  This digit-level fact, not a
digit-sum identity from another claim, drives all that follows.

## 3. The two image branches

Assume first that
\[
 x=1^a(01)^m.
\]
The leading block contributes \((2^a-1)4^m\), and the \(m\) remaining ones
contribute \(1+4+\cdots+4^{m-1}=(4^m-1)/3\).  Therefore
\[
\begin{aligned}
 x&=(2^a-1)4^m+\frac{4^m-1}{3},\\
 3x+1
   &=3(2^a-1)4^m+(4^m-1)+1\\
   &=4^m(3\cdot2^a-2)
    =2^{2m+1}\bigl(3\cdot2^{a-1}-1\bigr).
\end{aligned}
\tag{5}
\]

If \(a\ge2\), the final factor in (5) is odd.  Hence
\[
 v_2(3x+1)=2m+1,\qquad
 S(x)=3\cdot2^{a-1}-1.
\tag{6}
\]
Moreover
\[
 3\cdot2^{a-1}-1=2^a+(2^{a-1}-1),
\]
whose binary word is \(10\,1^{a-1}\).  The normalized image in (6) is
independent of \(m\); the valuation is not, and is explicitly \(2m+1\).
This proves clause (b).

If \(a=1\), formula (5) has an extra factor of \(2\):
\[
 x=\frac{2^{2m+2}-1}{3},\qquad
 3x+1=2^{2m+2}\quad\hbox{exactly}.
\tag{7}
\]
For the theorem's \(x\ge3\), this branch has \(m\ge1\).  Equation (7) gives
\[
 v_2(3x+1)=2m+2,\qquad S(x)=1.
\tag{8}
\]
Thus applying \(2m+1\) without the \(a\)-split would divide (7) by one power
of two too few and produce \(2\), contradicting the odd normalized value
\(S(x)=1\).  Substituting \(m=1,2,3,4\) in (7) gives
\[
 x=5,21,85,341,\qquad v_2(3x+1)=4,6,8,10,
\]
not \(3,5,7,9\).  This proves clause (c) and isolates the binary-carry
sign-site.

## 4. Survival is equivalent to singleton lower blocks

If \(a_1=\cdots=a_m=1\), then \(x=1^{a_0}(01)^m\).  For \(a_0\ge2\),
section 3 gives the \(00\)-free image \(10\,1^{a_0-1}\); for \(a_0=1\), it
gives the \(00\)-free image \(1\).  This proves the forward implication in
clause (a).

Conversely, suppose some block below the most significant block has length at
least two.  In least-significant-first notation, choose the least
\[
 j_* \in\{0,\ldots,m-1\}\quad\hbox{with}\quad b_{j_*}\ge2.
\]
We locate an adjacent pair of zero digits that remains after the trailing
zeros of \(3x+1\) are removed.

- If \(j_*=0\), (3) gives \(y_0=0\) and \(y_1=1\), so
  \(v_2(y)=1\).  Block \(1\) exists.  The separator above block \(0\) and the
  low end of block \(1\) occupy consecutive positions \(b_0,b_0+1\), and
  both output digits are zero by (3)--(4).  This \(00\) lies at or above the
  retained position \(v_2(y)\).
- If \(j_*\ge1\), all earlier blocks are singletons, so (2) gives
  \(t_{j_*}=2j_*\).  Equations (3)--(4) show that every digit
  \(y_0,\ldots,y_{2j_*}\) is zero, whereas the first internal digit
  \(y_{2j_*+1}\) is one.  Thus \(v_2(y)=2j_*+1\).  Block \(j_*+1\) exists,
  and the separator above block \(j_*\), at
  \(t_{j_*}+b_{j_*}\), is followed by the zero at the low end
  \(t_{j_*+1}=t_{j_*}+b_{j_*}+1\).  Both positions are strictly above
  \(v_2(y)\).

Dividing \(y\) by \(2^{v_2(y)}\) only deletes digits below the valuation, so in
both cases the displayed adjacent zeros remain in \(S(x)\).  They are internal
digits of its canonical word rather than leading zeros: in either case the
upper position of the pair is \(t_{j_*+1}\le t_m\le L-1\), strictly below the
top digit \(y_{L+1}=1\) of (1).  Therefore a
\(00\)-free image forces every lower block to be a singleton.  This is the
reverse implication and completes clause (a).  When \(m=0\), there are no
lower blocks and the condition is vacuous, as required.

## 5. Non-boundary re-entry

Let \(x\ge3\) have saturated word \(1^a(01)^m\).  If \(a\ge2\), section 3 says
that the image word is
\[
 1\,0\,1^{a-1}.
\]
It has saturated form exactly when its lower one-block has length one, i.e.
exactly when \(a-1=1\).  Thus \(a=2\), and then
\[
 S(x)=3\cdot2-1=5=1(01)^1
\]
for every \(m\).  If \(a=1\), section 3 gives \(S(x)=1\), which has the raw
saturated word \(1^1(01)^0\) but is not above the boundary.  Consequently
\[
 S(x)>1\ \hbox{and \(S(x)\) is positionally saturated}
 \quad\Longleftrightarrow\quad a=2,
\]
which is exactly the non-boundary re-entry assertion (d).

## 6. The consecutive bound and its sharpness

Consider any three consecutive terms \(x_i,x_{i+1},x_{i+2}\) in a stretch all
of whose terms exceed \(1\), and suppose all three are positionally saturated.
Clause (d), applied to \(x_i\to x_{i+1}\), forces \(x_{i+1}=5\).  But
\[
 S(5)=\frac{16}{2^4}=1,
\]
contradicting \(x_{i+2}>1\).  Hence no such triple exists, so every
consecutive run has length at most two.

The bound is attained.  Directly,
\[
 13=1101_2\longmapsto \frac{40}{2^3}=5,\qquad
 53=110101_2\longmapsto \frac{160}{2^5}=5,
\]
and \(13,53,5\) all have the saturated form.  Appending \(5\mapsto1\) gives
the stated tight boundary displays \(13\to5\to1\) and \(53\to5\to1\).

Requiring every term to exceed \(1\) is essential.  The raw saturated-word
definition includes \(1=1^1(01)^0\), and
\[
 5\longmapsto1\longmapsto1\longmapsto1\longmapsto\cdots.
\]
Thus a hypothesis requiring only the initial point to exceed \(1\) permits
arbitrarily long saturated runs.  This proves clause (e), including its
boundary qualification.

## 7. Why the bound is consecutive, not a total count

The first fence is the exact calculation
\[
 7\longmapsto11\longmapsto17\longmapsto13\longmapsto5,
\tag{9}
\]
using respective valuations \(1,1,2,3\).  Here
\[
 7=111_2,\qquad13=1101_2,\qquad5=101_2
\]
are saturated, while \(11=1011_2\) has a lower block of length two and
\(17=10001_2\) is not \(00\)-free.  Thus (9) has three saturated points and
maximum consecutive run two.

For the larger fence, repeated exact substitution in the same map gives the
following stretch, all of whose entries exceed \(1\):
\[
\begin{split}
1819&\to2729\to2047\to3071\to4607\to6911\to10367\to15551\\
&\to23327\to34991\to52487\to78731\to118097\to88573\to33215\\
&\to49823\to74735\to112103\to168155\to252233\to189175\\
&\to283763\to425645\to159617\to119713\to89785\to67339\\
&\to101009\to75757\to28409\to21307\to31961\to23971\\
&\to35957\to3371\to5057\to3793\to2845\to1067\to1601\\
&\to1201\to901\to169\to127\to191\to287\to431\to647\\
&\to971\to1457\to1093\to205\to77\to29\to11\to17\to13\to5.
\end{split}
\tag{10}
\]
Inspecting the canonical words in (10), the saturated entries are exactly
\[
 2047=1^{11},\quad127=1^7,\quad29=11101_2,\quad
 13=1101_2,\quad5=101_2.
\]
Their maximum consecutive run is again two.  Equations (9)--(10) refute any
replacement of “at most two consecutive” by “at most two total.”  They do not
give, and no step of the proof uses, a bound on orbit length, total returns,
descent, or divergence.

## 8. Robustness under the broader \(00\)-free terminology

The consecutive constant remains two if “saturated” is instead read in L541's
broader contextual sense of merely \(00\)-free.  Indeed, suppose
\(x_0,x_1,x_2>1\) were three consecutive \(00\)-free points.  Applying clause
(a) to \(x_0\to x_1\) and to \(x_1\to x_2\) shows that both \(x_0\) and \(x_1\)
have the narrower saturated shape.  Clause (d) then gives \(x_1=5\), hence
\(x_2=1\), a contradiction.  This rider uses L541 only to name the alternate
terminology; the argument itself uses solely the clauses proved above.

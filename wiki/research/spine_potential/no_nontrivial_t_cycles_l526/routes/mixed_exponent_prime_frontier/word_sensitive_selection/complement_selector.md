---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/complement_selector
title: Selection from a nonconstant periodic channel
desc: |
  A proper binary channel forces an omitted prime power in its
  geometric-sum factor. Pairwise coprime periods isolate the
  channels, allowing selection even when the large mixed-order
  component is completely saturated.
tags: []
sources: []
created: 2026-10-20T19:33:33Z
updated: 2026-10-20T19:33:33Z
---

# Selection from a nonconstant periodic channel

**Standing.** Author-recorded proof by Plasma AI. This closes the
zero-residual branch for the specified coefficient structure. It
does not assert that arbitrary words have that structure.

The
[primitive saturation family](large_gcd_controls.md) defeats
selection restricted to the large mixed-order divisor \(H\).
Its smaller complementary factors still carry useful information.
The following argument chooses a prime there from the actual word.

## Exact decomposition

Let \(X=2^a,Y=3^k\), with \(a,k\ge1\). Let
\(m_1,\ldots,m_r\ge2\) be pairwise coprime integers, with \(r\ge1\),
and let \(d=\prod_\nu m_\nu\).
Suppose a positive word consists of \(d\) blocks of common length
\(k\) and sum \(a\), whose actual numerators satisfy
\[
 C_b=C_*+\sum_{\nu=1}^r \alpha_\nu
           \epsilon_{\nu,b\bmod m_\nu},
 \qquad \epsilon_{\nu,j}\in\{0,1\},                        \tag{1}
\]
where each \(\alpha_\nu\) is a nonzero signed integer whose prime
factors belong to \(\{2,3\}\). The baseline constant \(C_*\) is an integer,
distinguished from the first actual block numerator \(C_0\).
The existence and legality of these blocks are hypotheses.
The [four-block construction](two_channel_family.md) supplies them
for two channels, with positive \(\alpha_\nu\).

Put
\[
 L=|X-Y|,\qquad
 S_n=\frac{X^n-Y^n}{X-Y}
     =\sum_{j<n}X^jY^{n-1-j},\qquad
 T_\nu=\sum_{j<m_\nu}\epsilon_{\nu,j}
                  X^jY^{m_\nu-1-j}.
\]
Every \(S_n\) is positive and prime to 6. If \(m,n\) are
coprime, then
\[
                         \gcd(S_m,S_n)=1.                 \tag{2}
\]
Indeed the Euclidean algorithm, using that \(X,Y\) are coprime,
gives
\(\gcd(X^m-Y^m,X^n-Y^n)=|X-Y|\).
Dividing both arguments by \(X-Y\) gives (2).

Let
\[
 P=\prod_\nu S_{m_\nu},\qquad H=S_d/P.
\]
The integer \(H\) is positive: the cyclotomic factors in the
different \(S_{m_\nu}\) have disjoint indices, and all divide
\(S_d\). For one channel, \(H=1\).
Exact grouping of the original numerator now gives
\[
 \begin{split}
 D&=|X^d-Y^d|=LHP,\\
 \rho(w)&=H\,Z,\\
 Z&=C_*P+\sum_\nu \alpha_\nu T_\nu P/S_{m_\nu}.             \tag{3}
 \end{split}
\]
No division in a residue ring has been performed.

## Selected power and whole gcd

Suppose channel \(\nu\) is nonconstant. Positivity of its weights gives
\[
                         0<T_\nu<S_{m_\nu}.               \tag{4}
\]
Choose a prime \(p\) with
\[
 e=v_p(S_{m_\nu})>s=v_p(T_\nu).
\]
Such a prime exists by (4). It is at least 5, and (2) says that
every other \(S_{m_\mu}\) is a unit at \(p\).
In (3), every term except the \(\nu\)-term is divisible by
\(p^e\), while that term has exact valuation \(s\).
Consequently
\[
 v_p(\rho)=v_p(H)+s,\qquad
 v_p(D)=v_p(H)+v_p(L)+e.                                  \tag{5}
\]
The selected divisor of the **original** conductor is therefore
\[
 \boxed{p^{\,v_p(H)+s+1}\mid D,\qquad
        p^{\,v_p(H)+s+1}\nmid\rho.}                        \tag{6}
\]
The prime-power deficit is \(v_p(L)+e-s\).
This includes primes shared by \(L\) and \(S_{m_\nu}\).

All remaining components have the explicit bound
\[
 \begin{split}
 g&=H\gcd(LP,Z)\\
  &\le LH\prod_\nu\gcd(S_{m_\nu},T_\nu)\\
  &=D\prod_\nu\frac{\gcd(S_{m_\nu},T_\nu)}{S_{m_\nu}}.
                                                               \tag{7}
 \end{split}
\]
To prove the inequality, first bound the \(L\) factor by its full
size. Modulo each \(S_{m_\nu}\), (2)--(3) leave only a unit
times \(T_\nu\), and the \(S_{m_\nu}\) are pairwise coprime.
Equation (7) is strict against \(D\) whenever a channel is
nonconstant. The large saturated factor \(H\) stays in this bound.

If every channel is constant, the argument supplies no deficit.
For the four distinct blocks of the two-channel construction, this
means that the word is a repetition of one block. Such a word is
not primitive when \(d>1\). More generally, on that construction
every primitive zero-residual word has a nonconstant channel and
is excluded by (6).

The orders at the selected powers are obtained from the actual
residue \(q=X/Y\), using the lifting formulas on the
[periodic residual page](periodic_residual.md).
The selected congruence ideal is again
\((3-\eta,p^{v_p(H)+s+1})\) in the whole-conductor carrier.

## Controls

For the primitive \((45,75)\) saturation word, choose the period-five
channel. Then
\[
 S_5=3841105=5\cdot768221,\qquad T_5=27^4=531441.
\]
At \(p=5\), \(v_5(H)=0\), \(v_5(L)=1\), \(e=1\), and
\(s=0\). The selector gives \(v_5(\rho)=0\) while
\(v_5(\Delta)=2\), selecting 5 and retaining the saturated prime
\(692877517441\) in (7). The period-three channel can instead
select 2617. Thus a large-prime failure does not prevent a
word-sensitive choice from another component.

A lifted control uses periods \(2,25\), first channel \((1,0)\),
and a second channel consisting of five 1's followed by twenty 0's.
The same four \((3,5)\) blocks give a primitive word at
\((K,A)=(150,250)\). Here
\[
 v_5(\Delta)=3,\quad v_5(H)=0,\quad
 v_5(S_{25})=2,\quad
 T_{25}=27^{20}S_5,\quad v_5(T_{25})=1.
\]
Formula (5) gives \(v_5(\rho)=1\), so the selected power is
25 and the original gcd is at most \(\Delta/25\).
The actual \(q\bmod125\) has order 25.

## Legal alphabets beyond the simple width bounds

The channel argument is not confined to the four narrow-range
blocks. Start with any floor-prefix block
\(E_i=\lfloor ai/k\rfloor\), with \(k<a<2k\).
Choose any collection of seams \(i_\nu\) whose following
letter is 2. Each independently chosen raise
\(E_{i_\nu}\mapsto E_{i_\nu}+1\) leaves all letters positive,
including adjacent chosen seams. The resulting \(2^r\) blocks
have actual numerators
\[
 C_*+\sum_{\nu=1}^r\alpha_\nu\epsilon_\nu,\qquad
 \alpha_\nu=3^{k-1-i_\nu}2^{E_{i_\nu}}.
\]
Thus they realize (1) for any binary channels of pairwise
coprime periods. There is no bound on the number of chosen seams.
Every nonconstant channel forces the exact original prime-power
deficit (5), without a bound on the full coefficient range.

An explicit wider alphabet uses
\[
 \begin{gathered}
 (k,a)=(217,347),\qquad
 (i_1,\ldots,i_5)=(201,206,211,213,216),\\
 (m_1,\ldots,m_5)=(2,3,5,7,11),\qquad
 \epsilon_{\nu,j}=\mathbf1_{j=0}.
 \end{gathered}                                           \tag{8}
\]
All 32 blocks are legal and distinct. Their coefficient range
\(W=\sum_\nu\alpha_\nu\) satisfies
\[
                  W>X+Y>\max(X,Y).
\]
Consequently neither of the elementary width tests on the
[two-channel page](two_channel_family.md) applies to this
alphabet. The actual word has
\[
 d=2310,\quad (K,A)=(501270,801570),\quad
 v_5(D)=2,\quad v_5(H)=v_5(\rho)=0.
\]
The period-five channel selects 5. The exact original gcd is
\(g=H\), so the large mixed-order component remains fully
saturated. The actual quotient has \(q=6\bmod25\), of order 5.

This word is primitive. Coprimality of 217 and 347 makes every
word period a multiple of 217. At that alignment, the distinct
prefix masks recover the five channel bits; their exact periods
are \(2,3,5,7,11\), whose least common multiple is 2310.
The same reasoning applies to indicator channels with any
pairwise coprime periods and a coprime base cell.

The evidence checks the 32-block alphabet directly. It evaluates
the specified long word by the exact periodic sums in (3),
without expanding half a million letters or factoring its
conductor. This is a check of one explicit word and the displayed
identities; the arbitrary-parameter conclusion rests on (1)--(7).

## What remains outside this branch

The separation (2) is essential to this proof. Channels with overlapping
periods can contribute to the same prime-power component and cancel.
The [overlap selector](overlap_selector.md) removes their common period
before selecting. Binary period rigidity then permits unequal
overlapping periods and an arbitrary periodic background; a retained
equal-period example still saturates the proposed prime by cancellation.
Nonbinary channels also lose the proper-subsum inequality (4):
coefficients outside \(\{0,1\}\) can represent a multiple of
\(S_m\) without being constant.

The mechanism is not a fixed-prime saturation argument. Both the
geometric-sum factor and the selected prime depend on the word's
literal block decomposition and nonconstant channel. A general
word need not admit (1) with pairwise coprime channel periods.
Extracting an appropriate decomposition, or controlling the combined
contribution when every available channel has the full period,
remains a structural obligation.

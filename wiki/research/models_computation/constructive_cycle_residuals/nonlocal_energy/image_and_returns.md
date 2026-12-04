---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/image_and_returns
desc: "Exact signed fibres, a conditional polynomial coefficient box, and the proper-return obstruction on thin words."
tags: []
sources: []
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/image_and_returns

***

Let \(w=(e_0,\ldots,e_{K-1})\) be a positive-exponent cyclic word,
\(A=\sum e_i\), \(D=2^A-3^K>0\). Retain the original rotation
numerators \(\rho_i\) and maximal-block numerators
\(b_s=(\rho_s+D)/2^{k_s}\). All are odd. The statements here are
author-recorded. The quantitative bounds explicitly invoking
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective measure]]
retain its published-Rhin premise; Rhin's proof is not reconstructed here.

## Exact image and word-sensitive finite fibres

Put \(g=\gcd(D,\rho_0)\). The recurrence
\(2^{e_i}\rho_{i+1}=3\rho_i+D\), with \(D\) prime to six,
makes \(\gcd(D,\rho_i)=g\) invariant. The same odd \(g\) divides
every block numerator. Dividing the full list by \(g\) leaves odd entries,
so every even-sum coefficient image is in \(2g\mathbb Z\).

Conversely, for ANY edge exponent \(e\), the even-sum vector
\(2^e e_{i+1}-4e_i\) evaluates in full numerators to \(D-\rho_i\).
The image also contains \(2\rho_i\), and

\[
\gcd(2\rho_i,D-\rho_i)=2g.
\]

Thus the even image is exactly \(2g\mathbb Z\), including words without
an exponent-one edge. Its strict band \(0<|N|<2D\) is inhabited exactly
when \(g<D\). This characterizes the missing nonintegrality condition;
it does not force it.

Finite-box counts are NOT determined by \(D/g\) alone. In
\(\{-1,0,1\}^5\), restricted to even coefficient sum, the two primitive
words below both have \(D/g=37\) and one exact-zero vector, but different
strict-band counts:

| Word | Full numerator list | Exact zero | Nonzero strict band |
| --- | --- | ---: | ---: |
| (1,2,3) | (23,53,49,15,43) | 1 | 82 |
| (1,3,2) | (31,65,29,17,33) | 1 | 76 |

For a fixed word in expanding symmetric boxes, each fixed attainable fibre
has the same leading lattice-slice coefficient, so band count divided by zero
count tends to \(2(D/g-1)\). That asymptotic coefficient and all finite
counts retain the word. The image formula therefore does not rule out a
recurrence-dependent finite-count argument; no such forcing bound is known here.

## Symbolic one-block transfer

For \(w=(1^{k-1},\ell+1)\), set

\[
m=2^\ell-1,\quad D=2^{k+\ell}-3^k,\quad q=m/D,
\qquad x_j+1=2^{k-j}3^j q.
\]

For a coefficient vector on its rotations and its quotient, put
\(P=\sum_{j<k}v_j2^{k-j}3^j+v_q\), \(s=\sum_{j<k}v_j\).
Then

\[
N=D(v\cdot a)=mP-Ds,
\qquad \sum v_i\equiv0\pmod2\quad\Longleftrightarrow\quad P\equiv s\pmod2.
\]

Every such pair \((P,s)\) is realized by \(v_0=s\),
\(v_q=P-2^ks\), with support at most two and mass at most
\(|P|+(2^k+1)|s|\). The zero fibre has
\((P,s)=t(D/g,m/g)\); both components are odd multiples of the same
integer, so parity imposes no further condition there. Nonzero images are
\(2g\mathbb Z\setminus\{0\}\). This computes zero and band fibres
separately while preserving the original conductor.

For variable cyclic interleavings of maximal blocks, source joining gives

\[
2^{\ell_s+k_{s+1}}q_{s+1}
=3^{k_s}q_s+2^{\ell_s}-1.
\]

The rotations within each block still have
\(x_{s+j}=2^{k_s-j}3^j q_s-1\). The resulting signed form is
\(\sum_s P_s q_s-c\), with \(\sum_s P_s\equiv c\pmod2\).
It has the same complete-source image characterization above. Choosing
independent residues for the blocks would lose this joining equation.

## Nearest-odd construction and its qualified polynomial cost

For any coordinate \(a\) with odd numerator and odd denominator, its nearest
odd integer is \(r=2\lfloor a/2\rfloor+1\), with \(|a-r|<1\).
A tie would make \(a\) an even integer, impossible. On an exponent-one edge,
\(u=-3e_i+2e_{i+1}\) evaluates to one. Hence
\(v=e_a-ru\) has even coefficient sum, support at most three and mass
at most \(1+5r\le5a+6\). It vanishes exactly when that coordinate is
integral, equivalently when all rotations are integral. If \(0<a<1\),
use \(2e_a\) instead, with mass two.

Write \(m_0=\min_i x_i\), \(\delta=A-K\log_2 3\). Complete closure
and \(\log(1+t)<t\) give

\[
\delta=\sum_i\log_2(1+1/(3x_i))<K/(3m_0\log2).
\]

L328 gives \(\delta>1/(360K^{133/10})\); using \(\log2>2/3\),
\(m_0<180K^{143/10}\). If \(m_0<1\), mass two suffices. If
\(m_0=1\), integrality propagates and the word is a terminal repetition.
If \(m_0>1\), an exponent-one edge exists, and a minimizing rotation is
a maximal-block start: an incoming exponent-one edge would come from a smaller
positive value. Its quotient obeys \(q\le(m_0+1)/2\).

Nearest-odd subtraction at that quotient, or \(2q\) if it is below one,
therefore gives the conditional bounds

\[
\|v\|_1\le450K^{15}+9,\qquad
\|v\|_\infty\le270K^{15}+6,\qquad |\operatorname{supp}v|\le3.
\]

These bounds apply when the source is nonintegral. On an integral source the
strict band is empty, so a polynomial-size coefficient box does not close the
cycle-exclusion gap.

For one block, the special mass-two vector is \(2q\). Apart from
\(k=\ell=1\), the inequality \(D>2^\ell-1\) follows conditionally
from L328 and a finite check. Its difference increases with \(\ell\),
so check the least admissible \(\ell\). A failure would give
\(0<\delta<2^{1-k}/\log2\). For \(k\ge100\), this conflicts with
L328: the exact threshold is
\(2^{1000}>1080^{10}100^{133}\), and monotonicity follows from
\(101^{14}<2\cdot100^{14}\). The evidence checks \(k\le100\)
exactly. Consequently a cyclic parsing all of whose maximal blocks contract
excludes a nonterminal ordinary source: each block start has integral odd
\(q\ge1\) and lies strictly above its block fixed point, hence decreases.
The terminal block \((2)\) decreases when its input exceeds one.
This is a qualified calibration, not a new proof of universal cycle exclusion.

## Good returns, full closure, and their precise limit

For a contracting segment \(\sigma\), define

\[
f_\sigma(x)=\frac{3^k x+\rho_\sigma}{2^a},\quad
p_\sigma=\frac{\rho_\sigma}{2^a-3^k},\quad
R_\sigma=p_\sigma\bmod2^{a+1},\quad 0<R_\sigma<2^{a+1}.
\]

The residue means multiplication by the odd denominator's inverse.
\(R_\sigma\) is the least positive odd ordinary realizer of the exact
segment. If \(R_\sigma>p_\sigma\), every ordinary realizer strictly
decreases. If both equal one, nonterminal realizers also decrease.

A cyclic parsing into contractions has every cut value at most
\(\max p_\sigma\), because the interval between the smallest and largest
fixed points is invariant and the cyclic source is unique. Ordinary cuts
also satisfy \(x_s\ge R_\sigma\). Hence
\(\max R_\sigma>\max p_\sigma\) excludes integrality.
Likewise any directed cycle of good proper segments gives strict ordinary
descent, even when the segments overlap or wind through several periods.

The one-cut inequality is not equivalent to nonintegrality. The 17-step word
through 165 has \(D=5077565\), \(\rho_0=1106233681\), \(R_0=165\),
and ends at 167. Its rational fixed point exceeds 165 but is not integral.
This example is already recorded in
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/integer_return_lifts|the integer-return lift analysis]],
which supplies the prior failure of unconditional positive return defect.

A larger two-sided modulus \(M_6=2^{A+1}3^K\) does give
\(R_i\ge x_i\), with equality exactly on the integral fibre: the original
numerator satisfies \(0<\rho_i<M_6\), so
\(DR_i=\rho_i+tM_6\) has \(t\ge0\). This is the divisibility test
again, not the stronger binary one-cut claim.

## Thin words block every proper-contraction cycle

Suppose no complementary pair of proper cyclic segments both contracts.
Choose a cut and put \(H_j=S_j-j\log_2 3\), \(\Lambda=H_K>0\).
For \(i<j\), the complementary increments are
\(d=H_j-H_i\) and \(\Lambda-d\). The hypothesis implies either
\(d<0\) or \(d>\Lambda\). The sole contracting direction in each
case increases the same ordinary ordering of the \(H_i\). Thus the directed
graph of ALL proper contracting segments is acyclic. Conversely a contracting
complementary pair is a directed two-cycle. Overlap and repeated winding with
segments shorter than one period therefore do not repair the obstruction.

For \((K,A)=(17,27),(29,46),(41,65)\), exact powers give

\[
\lceil j\log_2 3\rceil+\lceil(K-j)\log_2 3\rceil>A
\quad(0<j<K).
\]

Every word in these cells lacks such a proper cycle, independently of its
interior exponents. Retiming cuts inside even runs does not help: a segment
with \(j\) odd steps still needs at least \(\lceil j\log_2 3\rceil\)
halving steps to contract, and a nonempty all-even segment needs at least one.

This obstruction does not cover all rising segments. The ordinary segment
1071 of 46 odd steps has weight 73 and ends at 1079, yet its cyclic word has
a good 5+41 parsing. At cut 19 the length-five segment has \(p=437/13\)
and \(R=73\); at cut 24 the complementary segment has
\(p=123609391943132634251/420491770248316829\) and
\(R=67303041172259209287\). Both inequalities are strict.

The [first-passage transfer analysis](return_transfers.md) retains complete
return arithmetic as another repair. The [energy sketch](_index.md) instead
permits odd diagonal weights, which bypass the raw-contraction ordering
barrier on specified sources. Both universal suppliers remain open.

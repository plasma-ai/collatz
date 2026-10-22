---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/derivations
desc: "Complete frozen g0 derivations at its exact qualified scope."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/derivations

This examination reads the frozen `integral_cycle_bound.md` argument in full.
Notation is restated here so the checks do not depend on another proof's
unstated conventions. These are mathematical checks, not conclusions inferred
from the finite tests in `independent_checks.py`.

## 1. Objects and the integer entrance

For a positive exponent word \(e=(e_0,\ldots,e_{K-1})\), let
\(E_i=\sum_{j<i}e_j\), \(A=\sum e_i\), and
\(\rho=\sum_i3^{K-1-i}2^{E_i}\). Successive substitution in the letter maps
\(x\mapsto(3x+1)/2^{e_i}\) gives
\[
 x_K=(3^Kx_0+\rho)/2^A.
\]
Thus \(\Delta=2^A-3^K>0\) and \(\Delta\mid\rho\) produce a positive
integer return point \(x_0=\rho/\Delta\).

This alone must not be mistaken for an arbitrary rational itinerary being an
integer orbit. Starting from an integer, however, every intermediate value is
in \(\mathbb Z[1/2]\). If an intermediate value has valuation \(v_2(x)<0\),
then \(v_2(3x+1)=v_2(x)\), so the next valuation is \(v_2(x)-e_i\),
strictly smaller. It can never return to valuation at least zero. Hence
every intermediate value is integral. An even intermediate value has
\(3x+1\) odd and would make the next value nonintegral, including across
the closing edge. Consequently every intermediate value is odd, and
\(3x+1=2^{e_i}x_{i+1}\) shows that \(e_i\) is the exact valuation.
The return condition, not a termination assertion, closes this argument.

The actual odd map is
\[
 U(x)=(3x+1)/2^{v_2(3x+1)},\qquad x\in\mathbb Z_{>0}\text{ odd}.
\]
The journal's shortcut map is \(C(x)=(3x+1)/2\) on odd \(x\) and
\(C(x)=x/2\) on even \(x\). One \(U\)-step expands into one odd
shortcut step and \(e_i-1\) even shortcut steps. The word therefore
describes \(K\) odd shortcut steps and \(A-K\) even ones.

A circuit \((k,h)\) is the exponent block \(1^{k-1},h+1\), with
\(k,h\ge1\). In its first \(k-1\) shortcut odd steps the next value
is odd; in its \(k\)-th such step the next value is even. On a
shortcut odd step \(x+1\) is multiplied by \(3/2\). Before the last
step, \(v_2(x+1)\) is exactly one: an even next value has odd successor
after adding one. Therefore the entrance satisfies
\[
 v_2(x+1)=k.
\]
This includes \(k=1\). The final even chain has length \(h\ge1\).
Writing \(y=x+1\), \(N=2^{k+h}\), \(T=3^k\), \(b=2^k\), one circuit is
\[
 y\longmapsto (T/N)y+1-2^{-h}.
\]
For a defect \((k_i,h_i)\), set \(p_i=3^{k_i}/2^{k_i+h_i}\).
With \(\alpha=\log_2 3\) and \(\beta=\alpha-1>0\),
\[
 2^{k_i}\le y_i,\qquad
 p_i\le 2^{\beta k_i}/2\le y_i^\beta/2.                 \tag{D1}
\]
The lattice inequality in (D1) is essential.

Every rotated reading starts at another member of this same integer orbit.
The integer \(\Delta\) is coprime to 6, since \(A,K\ge1\).
No primitiveness of the word or circuit schedule is assumed. The least
period of the deterministic odd orbit divides the traversal length \(K\);
its number \(K_0\) of odd members satisfies \(1\le K_0\le K\).
Expanding one least odd period into shortcut steps gives its associated
shortcut cycle with exactly \(K_0\) odd steps.

If the orbit were trivial, every odd value would be 1, and its unique
exponent would be 2. Every circuit in the word would then be \((1,1)\).
Because at least one repeated copy occurs, and every defect differs from
that repeated circuit, the hypothesis excludes this possibility. The
least shortcut cycle is therefore nontrivial. This establishes the source
interface without attributing a least-period convention to the printed
definition. The all-\(m\) row needs no bound on the number of local minima.

## 2. Separation, nonvanishing and the transfer

Only L328's effective two-sided measure is needed. At the integer pair
\((a,k)\), multiplying that measure by \(k\) gives
\[
 \delta=|a-\alpha k|>\frac1{360k^{133/10}}.
\]
Here \(a=k+h\) and \(2^a\ne3^k\). For \(v>0\),
\(e^v\ge1+v\) gives \((1-e^{-v})^{-1}\le1+1/v\).
Also \(\ln2=\int_1^2dt/t>1/2\). Thus
\[
 \tau=\frac{\max(2^a,3^k)}{|2^a-3^k|}
 <1+720k^{133/10}<1024k^{14}.
 \tag{D2}
\]
The last comparison follows from
\(1+720k^{133/10}\le721k^{14}\). The same argument at \((A,K)\)
gives \(B=2^A/\Delta<1024K^{14}\). Since \(n\ge1\), \(k\le K\).
Consequently \(\log_2B,\log_2\tau<L=10+14\log_2K\).
Both signs of \(2^a-3^k\) are covered; no continued-fraction
denominator or downstream application in L328 is consumed.

Let \(D=N-T\), \(b_0=N-b\), \(\rho_C=T-b\), and
\[
 W(C,z)=D\rho(z)-\rho_CD(z).
\]
Both \(\rho\) and \(D(z)\) obey the same concatenation rule with
multipliers \(3^{|v|}\) and \(2^{A(u)}\). Subtracting gives
\[
 W(C,uv)=3^{|v|}W(C,u)+2^{A(u)}W(C,v).
 \tag{D3}
\]
For \(C_i=(k_i,h_i)\), with \(N_i=2^{k_i+h_i}\),
\(T_i=3^{k_i}\), and \(b_i=2^{k_i}\), direct substitution gives
\[
 W(C,C_i)=b_0T_i-Db_i-\rho_CN_i.
 \tag{D4}
\]
If \(k<k_i\), the unique least-valuation term in the expanded formula
is \(-bT_i\), of valuation \(k\). If \(k_i<k\), it is \(Tb_i\),
of valuation \(k_i\). If \(k=k_i\), (D4) reduces to
\((T-b)(N-N_i)\), of valuation \(k+\min(h,h_i)\), since \(h\ne h_i\).
In every case this is finite and at most \(k_i+h_i\).

In the composite expansion starting at \(C_i\), the leading pair has
this valuation. Every later nonzero pair has valuation at least one
and is multiplied by a prefix containing all of \(C_i\), so its
valuation is strictly greater than \(k_i+h_i\). There is no cancellation
of the leading valuation, even for adjacent or equal defects.
Repeated copies of \(C\) contribute zero.

Let \(\ell_i=s_{i-1}\), and remove the final \(C^{\ell_i}\) from the
reading starting at \(C_i\), leaving \(v_i\). By (D3),
\(W(C,w_i)=T^{\ell_i}W(C,v_i)\). Since the rotated return point
\(x_i\) is integral, \(\Delta\) divides the left side. Coprimality with
\(T\) implies that \(j_i=W(C,v_i)/\Delta\) is an integer; nonvanishing
just proved implies \(j_i\ne0\). Therefore
\[
 Dx_i=\rho_C+T^{\ell_i}j_i,\qquad
 Dy_i=b_0+T^{\ell_i}j_i.                             \tag{D5}
\]
This argument includes \(\ell_i=0\). It establishes the required
implication from actual quotient integrality, without reversing it.

For later use, a cyclic normalization can be proved without logarithms.
For positive slopes \(a_0,\ldots,a_{r-1}\) of product \(P<1\), choose
the smallest prefix among \(1,a_0,\ldots,a_0\cdots a_{r-2}\).
At its endpoint \(i\), a nonwrapped backward product is the ratio of
that minimum to another prefix, at most 1. A wrapped product is \(P\)
times such a ratio, less than 1. Thus every proper backward product
is at most 1, and their sum including the empty product is at most
\(r\). Ties and \(r=1\) present no exception.

## 3. The positive conductor branch

Assume \(D>0\), so \(p=T/N<1\). The number
\(b_+=b_0/D\) satisfies \(1<b_+<\tau\). A defect followed by its run
acts by
\[
 y_{i+1}=q_i y_i+e_i,\quad q_i=p_ip^{s_i},\quad
 e_i=c_ip^{s_i}+b_+(1-p^{s_i}),\quad c_i=1-2^{-h_i}.
\]
Because \(0<c_i<1<b_+\), \(0<e_i<b_+\), also when \(s_i=0\).
The product of the \(q_i\) is \(P=3^K/2^A=1-1/B<1\).
At a normalized reading the affine return formula and the preceding
suffix bound give \(y_0<rBb_+\).

Put \(u=8/5\), \(\lambda=\log_2r\), \(U=2L+\lambda\) and
\(Z_i=\max(4,b_+,y_i)\). Each entry in this maximum is below \(2^U\)
at \(i=0\); in particular \(L\ge10\). From (D1),
\[
 y_{i+1}< y_i^\alpha/2+b_+
 \le Z_i^\alpha/2+Z_i<Z_i^\alpha .
\]
The last strict comparison uses \(\alpha>3/2\) and \(Z_i\ge4\):
\(Z_i^\alpha/2>Z_i\). It also absorbs the constant terms in
\(Z_{i+1}\), so \(Z_{i+1}<Z_i^\alpha<Z_i^u\).
Since \(k_i\le\log_2 y_i\),
\[
 S<H_rU,\qquad H_r=\sum_{j=0}^{r-1}u^j.
 \tag{D6}
\]
At least one \(s_i\) is positive. Immediately after its defect the
actual repeated-circuit entrance is \(p_i y_i+c_i<Z_i^\alpha\),
and it is at least \(2^k\). Hence
\[
 k<u^rU.                                           \tag{D7}
\]

For the longest run \(t\ge1\), rotate so it is the final run. The
integer \(j\) in (D5) must be positive: a negative \(j\) would give
\(Dx\le\rho_C-T^t<0\), while \(j=0\) is excluded. In (D4), both
subtracted terms are positive, so \(W(C,C_i)<b_0T_i\). Substitute
these positive upper bounds into the whole composite expansion first.
Only then discard the internal factors \(p^{s_i}\le1\). After dividing
by \(\Delta\), each term has a common factor \(B b_0N^{-t}\);
its remaining factor is a suffix product of defect slopes, starting
with that defect. Thus
\[
 1\le j<B N^{1-t}
   \sum_{\text{nonempty defect suffixes}}\prod p_i
 <B N^{1-t}2^{\beta S}.                            \tag{D8}
\]
The last step uses
\(\prod_{\text{suffix of length }d}p_i
\le2^{\beta S}2^{-d}\) and \(\sum_{d=1}^r2^{-d}<1\).
It does not discard a multiplier from a negative summand.
Taking logarithms gives \((t-1)a<L+\beta S\).
Since \(n\le rt\) and \(k\le a\),
\[
 K=nk+S<rk+rL+(1+r\beta)S
 <(2ru^r+H_r-r)U+rL.                              \tag{D9}
\]
The last equality of coefficients uses
\(\beta<u-1\) and \((u-1)H_r=u^r-1\). The case \(t=1\) remains
inside these comparisons.

## 4. The negative conductor branch and the empty-run attack

Assume \(D<0\). Then \(k\ge2\), \(T\ge9\), \(p>1\), and
\(|D|=T-N\ge1\). Define
\[
 u_i=p_ip^{\ell_i},\quad
 F_i=\sum_{d=0}^{r-1}\prod_{j=1}^d u_{i-j},\quad
 R_i=BT F_i,\quad Q_i=R_i/(T-N),\quad \tau=T/(T-N).
\]
The product of all \(u_i\) is \(P=1-1/B\).
Multiplying the defining sum by \(u_i\) shifts every term and adds
the full product. Therefore
\[
 F_{i+1}=1+u_iF_i-P,\quad
 R_{i+1}=T+u_iR_i,\quad
 Q_{i+1}=\tau+u_iQ_i.                              \tag{D10}
\]
In particular the additive constant in the \(R\) recurrence is \(T\),
not \(BT\). At a normalized reading \(F_0\le r\).

Every \(j_i\) in (D5) is negative; write \(l_i=-j_i\ge1\).
Equation (D4) now gives
\[
 -W(C,C_j)=\rho_CN_j+Db_j-b_0T_j<TN_j.
\]
To check the potentially dangerous index shift, start the composite
at \(C_i\) and remove the trailing run \(\ell_i\).
After a pair belonging to \(C_j\), the remaining factors are
\[
 p^{s_j}p_{j+1}\ p^{s_{j+1}}p_{j+2}\cdots
 p^{s_{i-2}}p_{i-1}
 =u_{j+1}u_{j+2}\cdots u_{i-1}.
\]
The upper bound \(TN_j\) cancels the current defect's denominator.
Dividing by the whole \(\Delta\) leaves the common factor
\(BT/N^{\ell_i}\). Summing exactly these suffixes yields
\[
 1\le l_i< R_i/N^{\ell_i},\qquad N^{\ell_i}<R_i,
 \qquad |D|y_i=T^{\ell_i}l_i-b_0<R_i p^{\ell_i},
 \qquad y_i<Q_i p^{\ell_i}.                         \tag{D11}
\]
Also \(2^{k_i}\le y_i\le |D|y_i\). This identifies the preceding
run in \(u_i\); replacing it by the following run is generally false.

Let \(q\) be the first index with \(\ell_q>0\) after normalization.
It lies in \(0,\ldots,r-1\). For \(i<q\), \(\ell_i=0\) and
\(2^{k_i}\le y_i<Q_i\). As \(Q_i\ge B\tau>\tau\), putting
\(Z_i=\max(4,Q_i)\) in (D10) gives
\[
 Q_{i+1}<\tau+Q_i^\alpha/2<Z_i^\alpha,\qquad
 Z_{i+1}<Z_i^u,\qquad \log_2Z_0<U.
\]
The actual entrance \(y_*\) to the run preceding \(C_q\) is at least
\(2^k\). Iterating its repeated affine map gives
\[
 y_q=p^{\ell_q}y_*+
       \frac{b_0}{T-N}(p^{\ell_q}-1)>p^{\ell_q}2^k.
\]
Comparison with (D11) yields
\[
 2^k<Q_q,\qquad k<u^qU.                            \tag{D12}
\]
For \(q=0\), this is the direct comparison at the normalized entrance.
For \(q=r-1\), precisely \(r-1\) preceding transitions have empty runs.
Nothing here supposes a lower bound on \(n+r\).

The strongest indexing attack was to charge those initial empty transitions
as if their growth exponent were \(u^2\), or to place the first nonempty
run one position earlier. The explicit suffix expansion and the following
termwise calculation settle both possibilities.

For an empty run, (D11) and (D1) imply \(p_i<R_i^\beta/2\).
Since \(R_i\ge BT>T\ge9\),
\[
 R_{i+1}<T+R_i^\alpha/2<R_i^\alpha<R_i^u.
\]
For an arbitrary run, let
\(\delta=(\alpha k-a)/a>0\) and
\(\gamma=\alpha(1+\delta)=\alpha^2k/a\).
Here \(\alpha<\gamma<\alpha^2<u^2\).
By \(N^{\ell_i}<R_i\), \(p^{\ell_i}<R_i^\delta\), also for
\(\ell_i=0\). Equations (D1) and (D11) give
\[
 u_i<\tfrac12R_i^\beta p^{\alpha\ell_i}
      <\tfrac12R_i^{\gamma-1},\qquad
 R_{i+1}<T+\tfrac12R_i^\gamma<R_i^\gamma<R_i^{u^2}.
\]
The absorption is strict because \(R_i>T\), \(R_i>9\), and
\(\gamma>\alpha>3/2\).

Thus \(\log_2R_j\) has multiplier \(u^j\) for \(j\le q\),
and \(u^q(u^2)^{j-q}\) for \(j>q\), relative to \(\log_2R_0\).
Let their sum be \(H_{r,q}\), and let \(J_r=\sum_{j=0}^{r-1}u^{2j}\).
Then
\[
 \sum_i\log_2R_i<H_{r,q}(L+\lambda+uk),\quad
 H_{r,q}\le J_r,\quad u^{q+1}H_{r,q}\le u^rH_r.
 \tag{D13}
\]
For the second comparison, the exponents after multiplication are
\(q+1+j\) for \(j\le q\) and \(2j+1\) for \(j>q\). They are
respectively at most \(r+j\), since \(q+1\le r\) and \(j+1\le r\).
This is an all-\(r\) proof including both endpoints of \(q\).

Write \(V=\sum_i\log_2R_i\). From (D11),
\[
 na<V,\qquad
 S<V+n(\alpha k-a)<(\alpha k/a)V.
\]
The substitution for \(n\) uses \(\alpha k-a>0\), so does not
reverse the inequality. It follows that
\[
 K<(1+\alpha)(k/a)V
 <(1+u)\{J_r(L+\lambda)+u^rH_rU\},                 \tag{D14}
\]
using \(k/a<1\), (D12) and (D13). This rederives (N) without losing
an initial empty run.

## 5. Uniform bound and finite reduction

The inequalities \(r\le K\) and \(L=10+14\log_2K\) give
\(\lambda<L/14\) and \(U<(29/14)L\).
Also
\[
 H_r<\frac{u^r}{u-1},\quad
 J_r<\frac{u^{2r}}{u^2-1},\quad r\le u^r.
\]
For the last inequality, \(r=1,2\) hold directly and
\((r+1)/r\le3/2<u\) propagates it for \(r\ge2\).
These are uniform comparisons, not assertions extrapolated from a box.

In (D9), the coefficient \(2ru^r+H_r-r\) is less than
\((11/3)u^{2r}\). The resulting coefficient of \(u^{2r}L\) is
\[
 (11/3)(29/14)+1=361/42<11.
\]
In (D14), that coefficient is
\[
 \frac{13}{5}\left(\frac{15/14}{39/25}
                  +\frac{29/14}{3/5}\right)=226/21<11.
\]
Thus both signs imply (G), \(K<11(64/25)^rL\).

Put \(c_r=11(64/25)^r\), \(M_r=2^{2r+11}\).
At \(r=1\), \(c_1(10+14\log_2M_1)=135168/25<8192=M_1\).
The ratio of successive right sides at \(M_r\) is
\[
 (64/25)\frac{192+28r}{164+28r}
 \le(64/25)\frac{220}{192}<4,
\]
whereas \(M_{r+1}/M_r=4\). Therefore \(c_rL(M_r)<M_r\) for
every \(r\ge1\). For \(K\ge M_r\),
\[
 \frac{d}{dK}(c_rL(K))=\frac{14c_r}{K\ln2}
 <\frac{28c_r}{K}\le\frac{28c_r}{M_r}<\frac{28}{192}<1.
\]
The gap \(K-c_rL(K)\) is positive at \(M_r\) and increasing thereafter.
This rules out the entire tail, not just its endpoint.

The exact odd-step equations multiply to
\[
 2^A=\prod_{i=0}^{K-1}(3+1/x_i)\le4^K.
\]
Equality forces every \(x_i=1\), already excluded. Hence \(A<2K\).
Moreover \(K=nk+\sum k_i\) and \(A-K=nh+\sum h_i\);
with \(n,k,k_i,h,h_i\ge1\), all these circuit parameters, \(n\),
and each \(s_i\le n\) are bounded once \(K\) and \(A\) are bounded.
For fixed \(r\), there are finitely many tuples to test by integer
arithmetic. No such full finite search has been performed here.

For \(r\le17\),
\[
 c_r\le c_{17}<95823515,\quad
 95823515\cdot514=49253286710<2^{36},\quad
 28\cdot95823515=2683058420<2^{36}.
\]
The same monotonic-gap argument gives \(K<2^{36}=68719476736\).
The least cycle's \(K_0\le K\) is consequently less than
\(72000000000\), contradicting the qualified published all-\(m\)
floor. Even the weaker reading \(K_0\ge72000000000\) would suffice.
This last contradiction depends on the published floor; (G) and the
finite parameter reduction do not.

## 6. Relaxation family and its limiting margins

For even \(k\), use the stated six defects, preceding runs
\(\ell=(0,1,3,9,23,50)\), and repeated circuit \((k,1)\).
The run total is 86, the defect lengths sum to \(131k/2\), and
\(K=303k/2\). The first five defect heights and the repeated heights
contribute \(5+86=91\), so the final height \(A-K-91\) makes the
letter sum exactly \(A=\lceil\alpha K\rceil\).
It is positive eventually. All defects differ from \((k,1)\), and
\(\Delta>0\). The prime-power inequality \(2^A\ne3^K\) ensures that
the ceiling is strict. By (D2), \(\log_2B=O(\log k)\).

The first five normalized log-slopes \((\log_2u_i)/k\) tend to
\(\beta(3/2,4,19/2,24,121/2)\), and the last tends to
\(-199\beta/2\). Every proper backward product at zero has negative
limiting log-slope: the total of all six limits is zero, and such
a product omits a nonempty initial collection of positive slopes.
Thus \(F_0\to1\) and reading zero is normalized eventually.

For \(i>0\), the largest suffix exponent in \(F_i\) is the
nonwrapped product \(u_0\cdots u_{i-1}\). Its successive exponents
are \(\beta(3/2,11/2,15,39,199/2)\); all longer wrapped suffixes
include the negative final slope and are smaller. A finite sum of
positive terms has the limiting logarithmic rate of its largest term.
Consequently
\[
 \lim_{k\to\infty}\frac{\log_2R_i}{k}
 =\alpha+\beta d_i,\quad
 d=(0,3/2,11/2,15,39,199/2).
\]
At the lower endpoint \(\alpha=79/50\), the differences from
\(\ell_i+1\) are exactly
\[
 (29/50,\ 9/20,\ 77/100,\ 7/25,\ 1/5,\ 829/100).
\]
After adding \(\beta\ell_i\), the differences from \(k_i/k\) are
\[
 (2/25,\ 3/100,\ 1/100,\ 1/2,\ 1/25,\ 8629/100).
\]
All are positive, and increasing \(\alpha\) increases each comparison.
Thus the two magnitude inequalities hold eventually. The smallest
second margin is \(1/100\); checking only coarse growth of the largest
component would not have certified it.

The last inequality in (D11) does not need \(l_i\ge1\): positivity
of the rational fixed point gives \(j_i<0\), and the upper Wronskian
bound alone proves \(y_i<Q_ip^{\ell_i}\). It is therefore legitimate
to apply \(y_0<Q_0\) to this rational family. Here
\(\tau=1/(1-2(2/3)^k)\to1\), \(F_0\le6\) eventually, and
\(Q_0=BF_0\tau=O(k^{14})\). It is eventually less than
\(2^{3k/2}\), the actual integer entrance lower bound.
This proves the claimed distinction for the unbounded family.
The checks at \(k=200,400\) are exact examples, not a proof of the limit.

## 7. Concrete refutation attempts and limits

- **Shifted preceding run.** In the positive whole cell with base
  \((2,1)\), defects \((1,2),(3,3)\), and runs \((0,1)\), replacing
  \(p_i p^{\ell_i}\) by \(p_i p^{s_i}\) fails the exact \(Q\)
  recurrence. The retained `run_index` control detects this failure.
  The frozen proof uses the correct preceding run, as (D10)–(D11) show.
- **Wrong recurrence constant.** Replacing \(T\) by \(BT\) in the
  same cell fails because \(B>1\). The `recurrence` control rejects
  it. The missing factor \(1-P\) is not missing from the frozen proof.
- **Extra entrance depth.** At \(x=3\), \(x+1=4\) and \(k=2\).
  The false bound \(2^{k+1}\le x+1\) fails. The frozen proof uses
  \(2^k\), and both direct shortcut enumeration and independently
  constructed segments test that exact boundary.
- **Dropping positivity.** The word \((1,1,1,2,1,1,4)\), circuits
  \((4,1)(3,3)\), has \((K,A,\Delta,\rho)=(7,11,-139,2363)\)
  and integral fixed point \(-17\). Its existence does not refute a
  theorem assuming \(\Delta>0\). The word and signed fixed point
  are reconstructed by the independent inverse route.
- **Transport to another affine map.** The word \((3,1,2)\) has
  \((\Delta,\rho)=(37,49)\). Its rational \(3x+1\) return point
  scales to the positive \(3x+37\) cycle
  \(49\mapsto23\mapsto53\mapsto49\), with exact exponents \(3,1,2\).
  At its repeated \((2,1)\) entrance, \(v_2(23+1)=3\), not 2.
  The circuit coordinate for that map is \(x+37\), and its affine
  additive terms scale by 37. Hence neither the entrance identity
  nor the bounded additive constants transport as used here.
- **Dropping a structural hypothesis.** With no repeated copy, one
  can take a single defect \((1,1)\) and an unused different \(C\),
  obtaining \(x=1\). Allowing defects to equal \(C=(1,1)\) also
  gives repeated trivial returns. The strict inequality \(A<2K\)
  and the claimed nontriviality fail on these excluded inputs.
- **Discarding actual integer entrance.** The six-defect relaxation
  family survives the strengthened magnitude predicates and still
  fails the entrance condition. This is a successful attack on the
  relaxed implication, not a counterexample to (G).
- **Overextending the numerical endpoint.** At \(r=18\),
  \(11(64/25)^{18}\cdot514>2^{36}\). The `endpoint` control
  rejects that proposed extension. The frozen theorem asserts the
  published-floor exclusion only through seventeen defects.

The proof review found no defective implication in the commissioned
height, finite-reduction or qualified exclusion arguments. The failed
attacks above preserve the distinctions on which that finding depends.

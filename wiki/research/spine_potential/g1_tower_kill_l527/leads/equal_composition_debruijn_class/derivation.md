---
name: research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class/derivation
title: A de-Bruijn-coded greedy-band class satisfying (H)
desc: The full candidate-proof derivation (tier 0) that the de-Bruijn-coded greedy-band class W_dB satisfies the strong (H) cap (H_infty) — quantified target, class construction, preservation of the greedy band, polynomial height, DIV* and H1, the superpolynomial complexity lower bound, the appearance horizon, the concluding cap with THEOREM D' transfer to maximum window excess, and the adversarial obligations. No integer-realizer claim is made.
tags: []
sources: []
created: 2026-07-31T07:12:25Z
updated: 2026-10-19T07:40:08Z
---

# A de-Bruijn-coded greedy-band class satisfying (H)

***

Outcome rung: **Candidate proof awaiting adversarial audit**.  Everything below
is tier 0.  The imported positional-height dictionary is the proved/tier-0
THEOREM D′ on
`wiki/research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/_index.md`.
No claim about an integer realizer is made or needed.

## 1. Quantified target

The phrase `p_w(K)/poly(K)` in the posed (H) has no bound variables.  To remove
that ambiguity, prove the strictly stronger, parameterized statement

\[
  \tag{H\(_\infty\)}
  \forall A\geq 0,\qquad
  \frac{K^A\log_2 H_w^*(R_w(K)+K)}{p_w(K)}\longrightarrow0 .
\]

THEOREM D′ then gives the same assertion with
\(E_w(R_w(K)+K)\), the maximum supercritical window excess, in place of
\(\log_2H^*\).  Thus this meets every interpretation in which `poly(K)` is a
fixed polynomial (and is stronger than merely exhibiting one denominator).

## 2. The class \(\mathcal W_{\rm dB}\)

Put

\[
 \lambda=\log_2(3/2),\qquad \gamma=3-\log_2 3=2-\lambda .
\]

For block index \(i\geq0\), set

\[
 d_i=\lceil\log_2(i+2)\rceil+20.
\]

At the start of block \(i\), let \(N_i,O_i\) be the length and ones-count
already written and let

\[
 m_i=\max\{m\geq0:
 3^{O_i+d_i+m}\geq2^{N_i+d_i+1+3m}\}.
\]

The control bit \(b_i\) is defined stretchwise.  The constant-\(d\) stretch has
indices

\[
 I_d=[2^{d-21}-1,\,2^{d-20}-2]
\]

and length \(2^{d-21}\).  For \(d\leq22\), take all \(b_i=0\).  For \(d\geq23\),
put \(q=d-22\), choose any binary de Bruijn cycle \(z_q\) of order \(q\), and
write \(z_qz_q\) across \(I_d\).  (The two copies have exactly the required
length \(2^{q+1}\).)

Let \(C_0=100\), \(C_1=010\), and append

\[
 \tag{2.1}
 B_i=1^{d_i}\,0\,C_{b_i}(100)^{m_i-1}.
\]

The inequalities below imply \(m_i\geq7\), so (2.1) is defined.  Allowing an
arbitrary de Bruijn cycle at every order gives the named class
\(\mathcal W_{\rm dB}\).

The codewords have equal length and equal ones-count.  Consequently
\((N_i,O_i,m_i)\) is identical to the filed W★ construction for every \(i\);
only the order of the first cell's symbols changes.

## 3. Greedy band, polynomial height, and DIV*

Write

\[
 \beta_i=O_i\log_2 3-N_i=\log_2P_{N_i}.
\]

Taking logarithms in the definition of \(m_i\) gives

\[
 m_i=\left\lfloor\frac{\beta_i+\lambda d_i-1}{\gamma}\right\rfloor,\qquad
 \beta_{i+1}=\beta_i+\lambda d_i-1-\gamma m_i.
\]

Hence, inductively,

\[
 \tag{3.1}0\leq\beta_i<\gamma.
\]

Both \(100\) and \(010\) change \(\log_2P\) by
\(\lambda-2=-\gamma\), and along either cell the minimum is at its end.
The leading zero occurs while the preceding \(1^{d_i}\) bank is still high.
Therefore

\[
 \tag{3.2} P_n\geq1\quad\hbox{at every position }n.
\]

The block peak is the end of \(1^{d_i}\).  Since
\(\lceil\log_2(i+2)\rceil\leq\log_2(i+2)+1\),
\(\lambda<3/5\) (equivalent to \(3^5<2^8\)), and
\(\gamma+21\lambda<14\), (3.1) yields

\[
 \tag{3.3}P_n\leq2^{14}(n+2)^{3/5}.
\]

In L601's notation,
\[
 S_n=\frac13\sum_{\substack{k<n\\w_k=1}}P_k^{-1}.
\]
By (3.2), \(S_n\leq n/3\).  The first one of every long run begins with
\(P_{N_i}<2^\gamma\), so it contributes more than
\((3\cdot2^\gamma)^{-1}\) to \(S\).  There are infinitely many blocks, hence
\(S_n\to\infty\).  Combining this with (3.2),

\[
 H_w(n)=P_n(1+S_n)\to\infty.
\]

Thus every \(w\in\mathcal W_{\rm dB}\) is in DIV*.  Also, uniformly,

\[
 \tag{3.4}H_w^*(N)\leq2^{14}(N+2)^{8/5}.
\]

## 4. H1 is unchanged by the coding

The two exact rational comparisons
\[
 3^7>2^{11},\qquad 3^{17}<2^{27}
\]
give
\[
 \tag{4.1}\frac{2d_i}{5}-2<m_i<\frac{5d_i}{12}+1.
\]
Indeed these are respectively
\(\lambda/\gamma>2/5\) and \(\lambda/\gamma<5/12\), with the harmless
floor constants included.

Let \(A_k=3v_k-2k\), where \(v_k\) is the length of the 1-run starting at
\(k\), and let
\[
 B_i=3d_i-2N_i
\]
be the score at the long-run anchor.  Since
\[
 B_i-B_{i+1}=5d_i-3d_{i+1}+6m_i+2>0,
\]
the anchor scores strictly decrease.  Put
\[
 h_i=3d_{i+1}-6m_i-2.
\]
By (4.1),
\[
 \tag{4.2}h_i>d_i/2-8\longrightarrow\infty.
\]

Every gap one is isolated for both codewords.  For a gap zero at position
\(k\), comparison with the next anchor gives
\[
 A_k-B_{i+1}\leq2(1+3m_i)-3d_{i+1}=-h_i<0.
\]
For a gap one, the earliest possible position gives
\[
 A_k-B_{i+1}\leq3+6m_i-3d_{i+1}=1-h_i<0.
\]
Thus no gap point is pd.  Within the long run, at offset \(j\),
\(A_{N_i+j}=B_i-5j\), while the maximum later score is \(B_{i+1}\).
Consequently
\[
 \tag{4.3}
 N_i+j\text{ is pd}\quad\Longleftrightarrow\quad
 5j\leq5d_i-3d_{i+1}+6m_i+2,
\]
and the least pd depth in block \(i\) is \(\lceil h_i/5\rceil\).
It tends to infinity by (4.2): every member of
\(\mathcal W_{\rm dB}\) satisfies H1.

This is also the **+1 sign-site**.  The score uses the plus identity
\(v_k=v_2(x_k+1)\), not the \(3x-1\) twin's \(v_2(x_k-1)\); the height is
\(P_n(1+S_n)\).  Equal-composition coding preserves these two plus
coordinates rather than identifying the completions.

## 5. Complexity lower bound

For a stretch with \(q=d-22\), every binary \(q\)-word occurs in the control
sequence \(z_qz_q\), starting in its first copy.  From
\(\lambda<\gamma\) one has \(m_i\leq d_i\), hence a block of depth \(d\) has
length at most \(4d+1\).

For every control word \(u\in\{0,1\}^q\), start a factor at the anchor of an
occurrence of \(u\) and give it length
\[
 \tag{5.1}K_q=q(4d+1)=4q^2+89q.
\]
It contains the code marker of each of the first \(q\) blocks.  Long runs
\(1^d\) uniquely parse the block anchors (gap runs have length one), and the
four symbols after an anchor are \(0100\) for bit 0 and \(0010\) for bit 1.
Thus distinct \(u\)'s give distinct length-\(K_q\) factors:
\[
 \tag{5.2}p_w(K_q)\geq2^q.
\]

Factor complexity is nondecreasing.  For \(K\geq1024\), take
\(q=\lfloor\sqrt K/4\rfloor\); then \(K_q\leq K\), so
\[
\tag{5.3}p_w(K)\geq2^{\lfloor\sqrt K/4\rfloor}.
\]

There is a matching subexponential upper scale.  A factor meeting at most two
run/gap segments has only \(O(K)\) local templates.  A spanning factor either
crosses a constant-depth stretch transition or stays in one depth-\(d\)
stretch.  Only \(O(K)\) transition depths are visible to a spanning
length-\(K\) factor (a complete middle segment has depth \(<K+5\), and depth
can rise by at most one per subsequently crossed block), with at most \(K\)
starts crossing each fixed transition.  In the one-stretch case the factor is
determined by:

1. its offset in the first block (at most \(4d+1\) choices);
2. an \(m\)-word of length
   \(\ell\leq K/d+3\), with at most \(2\ell\) choices by the same two-arc
   rotation refinement as W★ (the \(\beta\)-orbit is unchanged); and
3. a control word of length \(\ell\), with at most
   \(\min(2^\ell,2^{d-21})\) choices.

For \(23\leq d\leq K+5\),
\[
 \min(\ell,d-21)\leq\sqrt K+3
\]
(split at \(d=\sqrt K\)).  Summing the displayed polynomial prefactors over
the \(O(K)\) depths gives
\[
\tag{5.4}p_w(K)\leq C K^3\,2^{\sqrt K+3}
\]
for an absolute \(C\).  Thus \(p_w(K)=2^{\Theta(\sqrt K)}\) up to polynomial
factors, and in particular \(p_w(K)=2^{o(K)}\).

## 6. Appearance horizon

Write each block as \(U_iV_i\), with \(U_i=1^{d_i}\) and
\(V_i=0C_{b_i}(100)^{m_i-1}\).  A length-\(K\) factor meeting at least three
segments contains a complete middle segment.  A complete \(U_i\) gives
\(d_i\leq K\); a complete \(V_i\), together with the lower half of (4.1),
gives
\[
 6d_i/5-5<1+3m_i\leq K,
\]
so \(d_i<K+5\).

Now set \(D=3K+30\).  At depth \(D\), (4.1) gives \(m_i>K\), the de Bruijn
stretch contains both control bits, and both \(U_i,V_i\) have length \(>K\).
Any factor first seen at a larger depth meets at most two segments.  Such a
factor is one of:

1. \(1^K\);
2. a periodic factor inside the \(100\)-tail of \(V_i\);
3. a factor meeting the exceptional first cell of \(V_i\), determined by
   \(b_i\);
4. a run-to-gap factor, determined by its run suffix and \(b_i\);
5. a gap-to-run factor, whose gap suffix is a suffix of \((100)^\infty\).

All five types already occur at depth \(D\).  Hence the whole length-\(K\)
language appears by the end of the depth-\(D\) stretch.  There are fewer than
\(2^{D-20}\) blocks through that stretch and every one has length at most
\(4D+1\), so
\[
 \tag{6.1}
 R_w(K)\leq(12K+121)2^{3K+10}.
\]

With \(h_K=R_w(K)+K\), the elementary bound
\(12K+121\leq2^{K+8}\) and (3.4) give
\[
 \tag{6.2}
 \log_2H_w^*(h_K)\leq\frac{32K+222}{5}.
\]

## 7. Conclusion: the strong (H) cap

Combine (5.3) and (6.2):
\[
 0\leq
 \frac{K^A\log_2H_w^*(h_K)}{p_w(K)}
 \leq
 \frac{K^A(32K+222)}
 {5\,2^{\lfloor\sqrt K/4\rfloor}}
 \longrightarrow0
\]
for every fixed \(A\geq0\).

THEOREM D′ gives
\[
 E_w(h_K)\leq1+\log_2H_w^*(h_K)
 \leq\frac{32K+227}{5},
\]
so the identical conclusion holds for maximum window excess.  If \(1^t\)
occurs in the prefix then \(\lambda t\leq E_w(h_K)\), hence
\[
 t\leq\kappa E_w(h_K),\qquad \kappa=1/\lambda=1.70951\ldots,
\]
which is exactly the posed run-cap consequence.

Therefore **HORN B is satisfiable**, conditional only on this candidate proof
surviving the independent audit.  This is a class theorem, not a single-scale
plateau and not an integer-orbit claim.

Moreover, (3.4) and (5.4) put every member in the filed
polynomial-height/subexponential-complexity branch of the positional-height
fence.  Once this construction is audited, that existing exclusion mechanism
fires on the whole named class; no new firing theorem is being asserted here.

## 8. Adversarial obligations

The proof must be attacked at these precise seams:

1. Does changing \(100\) to \(010\) ever create a gap run of length \(>1\) or
   a new pd score?  (No: both cells begin/end with zero around a single one.)
2. Does (5.1) really parse the first \(q\) blocks when the \(m_i\)-sequence
   varies?  (Yes: the \(1^d\) anchors are unique; differing block lengths
   themselves only separate factors sooner.)
3. Does the appearance classification omit a window seeing both the
   exceptional first cell and the next run?  At depth \(D\), \(m_i>K\), so
   those boundaries are more than \(K\) apart.
4. Is a class-uniform onset claimed?  No.  (H\(_\infty\)) has the displayed
   uniform elementary bounds, but no realizer/firing onset is used.
5. The only imported non-elementary carrier is THEOREM D′; its rung is proved
   / tier 0, not a ledger tier.  The upper bound (5.4), which (H\(_\infty\))
   does not use, also borrows W★'s two-arc rotation count (at most
   \(2\ell\) \(m\)-words) from `pd_ladder_and_h1_reach`.

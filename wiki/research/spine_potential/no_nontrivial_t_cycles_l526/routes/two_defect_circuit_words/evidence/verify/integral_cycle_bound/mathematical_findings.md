---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/mathematical_findings
desc: "Complete frozen g0 mathematical_findings at its exact qualified scope."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/mathematical_findings

These are checks of the frozen argument and the frozen review, dated
2026-10-20 UTC. They supply reasons for the grade, not a replacement proof
of a later subject. The original project mathematics is credited to Plasma AI.
The assessed text and the reviewer's derivations are preserved in
[frozen_review](../../assets/integral_cycle_bound_verification_2026_10_20/frozen_review/README.md).

## 1. Realizability, nonvanishing and the source interface

An integral positive fixed point of the prescribed affine word really is a
positive odd orbit. Starting with an integer, all intermediate points are
dyadic. If a nonintegral intermediate point has valuation \(v<0\), then
\(v_2(3x+1)=v\), so the next prescribed division lowers that valuation by
its positive exponent. It can never return to an integer. If an intermediate
integer were even, the next point would be nonintegral. Thus every point
is odd, and integrality plus oddness of the next point proves that the
prescribed exponent is exact. This reasoning needs an assumed finite return;
it assumes no termination theorem.

At a circuit entrance, the first \(k-1\) shortcut odd steps keep the
point odd, and the \(k\)-th makes it even. During those shortcut steps,
\(x+1\) is multiplied by \(3/2\). Consequently its initial valuation is
exactly \(k\), not \(k+1\). Positivity gives \(2^k\le x+1\).
The input \(x=3\), with \(x+1=4\), prevents strengthening that bound.

Write \(D=2^{k+h}-3^k\), \(N=2^{k+h}\), \(T=3^k\),
\(b=2^k\), \(b_0=N-b\), and \(\rho_C=T-b\). Direct expansion gives
\[
 W(C,C_i)=b_0T_i-D2^{k_i}-\rho_CN_i.
 \tag{1}
\]
If \(k<k_i\), the unique lowest-valuation term in the fully expanded
expression is \(-2^kT_i\); if \(k_i<k\), it is \(T2^{k_i}\).
When \(k_i=k\), the expression factors as
\[
 2^k(T-2^k)(2^h-2^{h_i}).
\]
The assumption \(C_i\ne C\) then makes its valuation
\(k+\min(h,h_i)\). In every case the valuation is at most \(k_i+h_i\).
Every later nonzero term in a composite expansion contains the first
defect's factor \(2^{k_i+h_i}\) and a pair Wronskian with positive
valuation. Thus the leading term cannot cancel, even for equal defects
or zero intervening runs. This checks the nonzero-carrier assertion
without consuming the older two-defect theorem.

Concatenation gives
\[
 W(C,uv)=3^{|v|}W(C,u)+2^{A(u)}W(C,v).
\]
Removing the trailing repeated run of length \(\ell_i=s_{i-1}\) gives
\[
 Dy_i=b_0+T^{\ell_i}j_i,\qquad j_i=W_i/\Delta.
 \tag{2}
\]
The whole rotated word is integral; its Wronskian is divisible by
\(\Delta\). Since \(\gcd(T,\Delta)=1\), removal of that run preserves
divisibility. The preceding nonvanishing argument makes \(j_i\) a
nonzero integer. No full-conductor factor may be discarded elsewhere:
308 passes 7 and fails 49, while the actual negative tuple
\((5,2,5,4,2,1,0,1)\) gives a numerator 31315 that passes 5 and
fails 115 with remainder 35.

The L328 statement is applicable to both integer pairs \((a,k)\) and
\((A,K)\), not just convergents. Multiplication by the denominator changes
its exponent from \(143/10\) to \(133/10\). For a positive separation
\(d\), \(1/(1-e^{-v})\le1+1/v\) with \(v=d\log 2\), together with
\(\log 2>1/2\), gives the displayed strict bounds
\[
 \tau<1+720k^{133/10}<1024k^{14},\qquad B<1024K^{14}.
 \tag{3}
\]
The last inequalities hold already at \(k,K=1\). This confirms the actual
consumption interface; it does not re-audit Rhin's published proposition.

For the seventeen-defect consequence, a repeated traversal has a least
odd-step period \(K_0\le K\). Expanding each accelerated step into the
shortcut map adds exactly one odd step and its following even steps, so
\(K_0\) counts the source's odd entries. If the orbit were trivial, every
letter would be 2 and every used circuit would be \((1,1)\). The base
occurs because \(n\ge1\), and every defect differs from it; triviality is
therefore impossible. The published all-\(m\) row can be applied without
assuming that the input traversal is primitive or that \(m\ge92\).

The supplied primary JIS pages 1, 2, 3 and 16 support the journal
identity, shortcut convention, odd-step count, Definition 4 cutoff
\(695\,2^{60}\), and Table 1's all-\(m\) lower bound. The arXiv-v3
extract's cutoff is \(704\,2^{60}\); the two versions are kept separate.
The caption's strict bound and the prose's weaker “at least” both suffice
against \(K<2^{36}\). The source proof attributes the final row to
earlier \(m\)-independent results and the published verification floor.
Neither that implementation nor those earlier proofs was supplied or
audited. The review exposes this as a premise, as required.

## 2. Both conductor signs and the indexing attack

For positive slopes with product below 1, choose the minimum cumulative
logarithmic prefix before the last term. A proper backward segment ending
there has nonpositive logarithm: without wrapping it subtracts another
prefix; with wrapping it also adds the negative total. The normalized
suffix sum is at most \(r\). This is a pointwise argument, not an average.

For \(D>0\), put \(b_+=b_0/D\), so \(1<b_+<\tau\).
The true defect-followed-by-run block has intercept
\[
 c_ip^{s_i}+b_+(1-p^{s_i})\in(0,b_+).
\]
At the normalized reading \(y_0<rBb_+\).
With \(Z_i=\max(4,b_+,y_i)\), entrance depth and \(h_i\ge1\) give
\(p_i\le y_i^\beta/2\), hence
\(Z_{i+1}<Z_i^\alpha<Z_i^{8/5}\).
The maximum is absorbed because \(Z^\alpha/2>Z\) for \(Z\ge4\)
and \(\alpha>3/2\). This proves the stated bound on \(S\);
entrance to one nonempty base run bounds \(k\).

In the longest trailing run \(t\ge1\), a nonpositive integer \(j\)
in (2) would make \(Dx\le\rho_C-T^t<0\). Thus \(j\ge1\).
The pair bound \(W(C,C_i)<b_0T_i\) is positive on its right side.
It must be substituted into every summand before dropping any internal
factor \(p^{s_i}\le1\); dropping such a factor from a negative original
summand would reverse the intended comparison. After the substitution,
each term has common factor \(Bb_0N^{-t}\) and a nonempty suffix of
defect slopes. The geometric sum of their \(2^{-d}\) factors is below 1.
This yields
\[
 (t-1)a<L+\beta S,\qquad
 K<(2ru^r+H_r-r)U+rL.
 \tag{4}
\]
The frozen argument and the reviewer's derivation take the safe order of
these operations. The suspected sign error is not present.

For \(D<0\), the upper bound from (1) is
\(-W(C,C_j)<TN_j\). In the tail-removed composite starting at \(i\),
the factors after the \(j\)-th defect are
\[
 p^{s_j}p_{j+1}\,p^{s_{j+1}}p_{j+2}\cdots
 p^{s_{i-2}}p_{i-1}.
\]
They are exactly products of \(u_h=p_hp^{s_{h-1}}\); the following-run
convention is wrong. Division by the whole conductor leaves
\(BT/N^{\ell_i}\) times the proper backward suffix sum \(F_i\).
Writing \(R_i=BTF_i\), \(Q_i=R_i/(T-N)\) gives
\[
 R_{i+1}=T+u_iR_i,\quad Q_{i+1}=\tau+u_iQ_i,\quad
 N^{\ell_i}<R_i,\quad y_i<Q_ip^{\ell_i}.
 \tag{5}
\]
The additive constant is \(T\), because \(BT(1-P)=T\), including
the one-defect case. The exact controls at base \((2,1)\), defects
\((1,2),(3,3)\), runs \((0,1)\), reject both erroneous replacements.

Let \(q\) be the first positive preceding run from the normalized
reading. Before it, actual entrance depth gives \(2^{k_i}<Q_i\);
the \(Q\) recurrence grows with exponent at most \(u\).
At its end, the actual run entrance supplies
\(y_q>p^{\ell_q}2^k\). Comparing with (5) proves
\[
 k<u^qU.
 \tag{6}
\]
This uses the actual entrance omitted by the relaxed magnitude system.
It also works at \(q=0\) and \(q=r-1\).

Empty-run \(R\) transitions cost exponent \(u\).
For other transitions \(p^{\ell_i}<R_i^\delta\), where
\(\delta=(\alpha k-a)/a>0\), gives exponent
\(\gamma=\alpha^2k/a\in(\alpha,\alpha^2)\).
Since \(R_i>T\ge9\), the additive \(T\) is strictly absorbed in both
cases. The mixed multiplier at index \(j\) has exponent \(j\) if
\(j\le q\), otherwise \(2j-q\). These are at most \(2j\); after
multiplication by \(u^{q+1}\), the exponents are \(q+1+j\) or
\(2j+1\), both at most \(r+j\). Hence
\[
 H_{r,q}\le J_r,\quad u^{q+1}H_{r,q}\le u^rH_r.
\]
Summing (5), then using (6), proves the frozen bound (N). No finite
list of \(q,r\) pairs is needed for this inference.

## 3. Uniform consequences and the apparent relaxation counterexample

The two sign cases reduce to coefficients \(361/42\) and \(226/21\)
of \((64/25)^rL\), each strictly below 11. The auxiliary
\(r\le(8/5)^r\) holds at 1 and 2 and then propagates because
\((r+1)/r\le3/2<8/5\). Thus the coefficient estimate is uniform.

At \(M_r=2^{2r+11}\), the bound is smaller than \(M_r\) for \(r=1\).
Its endpoint ratio as \(r\) increases is
\[
 \frac{64}{25}\frac{192+28r}{164+28r}
 \le\frac{64}{25}\frac{220}{192}<4.
\]
For the full tail \(K\ge M_r\), the derivative of the right side is
less than \(28\cdot11(64/25)^r/K<1\), using the endpoint comparison.
The gap therefore increases on the whole tail, so there is no hidden
second crossing. The same argument at \(2^{36}\), using
\[
 95823515\cdot514=49253286710<2^{36},\quad
 28\cdot95823515=2683058420<2^{36},
\]
establishes the separate endpoint for \(r\le17\).
The \(r=18\) control rejects extension of this particular certificate;
it does not refute an eighteen-defect exclusion.

The product of the true odd-step equations gives
\(2^A=\prod(3+1/x_i)<4^K\); equality would be the excluded trivial
orbit. Both sum identities are essential:
\[
 K=nk+\sum k_i,\qquad A-K=nh+\sum h_i.
\]
They bound every positive circuit parameter and each \(s_i\le n\)
for fixed \(r\). An unused base with \(n=0\) would escape that argument,
which is why its exclusion is substantive. No completed search or
unconditional all-\(r\) nonexistence follows.

For the six-defect even-\(k\) family, the first five rates of
\(\log_2u_i/k\) are
\(\beta(3/2,4,19/2,24,121/2)\), summing to \(199\beta/2\);
the last rate is its negative. Every proper backward product at
reading zero therefore decays, so \(F_0\to1\).
At reading \(i\), the largest growing suffix is the unwrapped prefix
from zero. Since \(\log B/k\to0\), this gives
\[
 \lim\frac{\log_2R_i}{k}
 =\alpha+\beta(0,3/2,11/2,15,39,199/2)_i.
\]
At the rational lower bound \(\alpha=79/50\), the two required margin
vectors are
\[
 (29/50,9/20,77/100,7/25,1/5,829/100),
\quad
 (2/25,3/100,1/100,1/2,1/25,8629/100).
\]
All entries are positive and increase with \(\alpha\). The omitted
height \(A-K-91\) is eventually positive; the parameter totals give
exactly \(n=86\), \(K=303k/2\), and the stated \(A\).

The rational upper-bound part of (5) uses neither integrality nor the
lower bound \(-j_i\ge1\). It consequently applies to this family's
rational fixed point: \(y_0<Q_0\le6B\tau=O(k^{14})\), since
\(\tau\to1\). This is eventually less than \(2^{3k/2}\).
The apparent counterexample satisfies the relaxed magnitude predicates
but violates the true integer entrance. The frozen proof and the review
already make this distinction; no repaired statement is being substituted.

The signed cycle at \(-17\) likewise violates \(\Delta>0\).
For the affine-map transport attack, word \((3,1,2)\) has
\((\Delta,\rho)=(37,49)\), giving the \(3x+37\) orbit
\(49\to23\to53\to49\). At the \((2,1)\) entrance \(23\),
\(v_2(23+1)=3\), while \(v_2(23+37)=2\). This directly validates
the review's warning that the additive coordinate must change under
that transport. Neither example disproves the commissioned statement.

No actual counterexample or defective consequential inference was found
in the frozen scope. The external published premises remain assumptions
at the depths stated in the grading report.

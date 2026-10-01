---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/j8_frame_rule
title: The exact finite frame rule at j = 8
desc: |
  Candidate theorem R_8: at level j = 8 (depth 6, m = 2), the four-case
  frame rule F_0/F_3/F_2/F_1 with thresholds (64, 229, 293) certifies
  every letter-valid interior three-unit configuration — all normalized
  magnitudes below |D_8|/4, C' nonzero by explicit valuation witnesses,
  inverse-free unit chain. Discharges bar item 3's j = 8 leg. Checker:
  evidence/depth_free/rule_certify_j8.py.
tags: []
sources: []
created: 2026-07-30T09:16:32Z
updated: 2026-07-30T09:16:32Z
---

# The exact finite frame rule at j = 8

***

**Standing: author-recorded, tier 0, audit open.**  This is a candidate proof
awaiting adversarial audit.  It composes L618(i),(iii)
(author-recorded tier 0), L372/Theorem CG (tier 0), and L375(i) (tier 0) at
their live ledger standing.  It does not promote any row.

## Precise result

<!-- BEGIN PRECISE STATEMENT -->

**Candidate theorem \(R_8\) (interior three-unit finite frame, standard
cut).**  Let \(s_8\) be the standard convergent word at
\((q_8,p_8)=(665,1054)\), with prefix heights \(E_s\), and put
\[
 D_i=2^{p_i}-3^{q_i},\qquad
 b=p_7+p_6-2=567.
\]
Take three distinct interior seams
\[
 1\le S_1<S_2<S_3\le664
\]
and signs \(d_i\in\{+1,-1\}\).  The move at \(S_i\) changes
\((e_{S_i},e_{S_i+1})\) to
\((e_{S_i}+d_i,e_{S_i+1}-d_i)\).  Assume the resulting word \(w'\) is
letter-valid (all letters positive), and set
\[
 u_i=E_{S_i}-[d_i=-1].
\]

Choose depth index \(\ell=6\), hence \(m=8-\ell=2\).  (The symbol \(R=3\)
below denotes the defect count and is not this depth index.)  This depth is admissible:
\(\gcd(D_6,D_8)=1\).  Keep the base coefficient whole as
\[
 K=K_{6,8}=A_8
 =3870637261798984270046795034286332325048421762890362012496343441667392302630336227545744357147113575485005068172281567883333113070126040183225416253753179727571322651317003.
\]
The four raw monomials are
\[
\begin{aligned}
T_0&=-K\,2^{567},\\
T_i&=\operatorname {sgn}(D_6)d_i|D_6|\,
       2^{u_i}3^{664-S_i}\quad(1\le i\le3),
\end{aligned}
\]
where
\[
D_6=-40432553845953101497907.
\]
For \(k=(k_0,k_1,k_2,k_3)\in\{0,1\}^4\), trade each term once at most by
\[
(e_2,e_3)\longmapsto(e_2+k_i p_8,e_3-k_iq_8).
\]
Subtract the two coordinate minima \(m_2,m_3\), and call the resulting
integer \(C'\).  The global trade is a no-op, so fixing \(k_0=0\) leaves
eight effective patterns per depth.  Select one of four staircase prefixes:
\[
\begin{array}{c|c|c}
\text{case}&\text{condition}&k\\ \hline
F_0&S_1\ge64&(0,0,0,0)\\
F_3&S_1\le63,\ S_3\le293&(0,1,1,1)\\
F_2&S_1\le63,\ S_3\ge294,\ S_2\le229&(0,1,1,0)\\
F_1&S_1\le63,\ S_3\ge294,\ S_2\ge230&(0,1,0,0).
\end{array}
\]
These four cases are disjoint and total.

In every case, each of the four normalized monomial magnitudes, with
\(K\) and \(|D_6|\) included as coefficients, is strictly less than
\(|D_8|/4\).  Moreover \(C'\ne0\), by the explicit valuation witnesses
proved below.  Consequently
\[
 0<|C'|<|D_8|,
\qquad
2^{m_2}C'\equiv 3^{-m_3}D_6\rho(w')\pmod {D_8}.
\]
Here \(m_2\ge0\) and \(m_3\le0\), so all powers in the displayed
unit-chain have nonnegative exponents; no modular inverse is taken.  Since
\(\gcd(6D_6,D_8)=1\), it follows that \(D_8\nmid\rho(w')\).  The same residue/divisibility
conclusion holds for \(3n+c\), \(c\in\{+1,-1\}\), since changing \(c\)
negates the numerator and every collapsed term; no positivity inference is
used.

**Exact base boundary and census convention.**  This theorem is an
interior-only standard-cut census: it uses triples from
\(\{1,\ldots,q_j-1\}\), excluding the wrap seam.  It does not silently count
redundant linear cuts.  Beside it, the all-cyclic absolute-seam census uses
the \(q_j\) cyclic seams, including the wrap, once each on the fixed standard
representative.  At \(j=3,4,5,6\), respectively, the all-cyclic
absolute-seam census has
**80 / 1,760 / 85,280 / 187,408** formal signed configurations and the
interior-only standard-cut census has
**32 / 1,320 / 79,040 / 176,800**.  The exact direct tables have zero
letter-valid hits in both conventions.  At \(j=3\) the false formal-exclusion
boundary remains explicit: the interior convention has two formal hits, with
quotients 23 and 53; the all-cyclic convention has seven, with quotients
23, 20, 53, 65, 85, 16, 61.  This theorem claims the horizon level \(j=8\),
not a replacement for those base tables.

**Statement fences.**  The scope is standard convergent cells only:
no semiconvergents, no defect-count \(R\ge4\) or area-4 conclusion, no mixed \(2+1\)
rung, and no descent certificate.  The real **3n-1 twin** at
\((K,A)=(7,11)\) stays outside the conclusion because \((7,11)\) is not a
convergent cell.  The statement answers L5 only by consuming integrality and
seam position jointly; it answers L118 only by coupling the closure
congruence to the conductor-size window; and, as required by L167, it is an
exclusion and explicitly makes no descent claim.  No inversion modulo \(D_8\),
cut-selection margin, wrap transport, moving-quotient bound, or
Bajpai--Bennett input occurs.  Under the c-scaling covariance test the
exclusion reads residue/divisibility data and the strict coefficient window,
never positivity or another scaling-covariant quantity alone.

**Anchor fence.**  At \(m=2\), \(K_{6,8}=A_8\), so the determinant and every
term predicate are W2S predicate-for-predicate, with the
\(3^{q_6}\) factor folded into the whole base coefficient as this door
requires.

<!-- END PRECISE STATEMENT -->

## Derivation of the four normalized systems

L618(i) at depth indices \((\ell,j)=(6,8)\) gives, without inversion,
\[
\rho_8D_6-\rho_6D_8=-2^{567}K_{6,8}.
\]
A seam move contributes
\(\operatorname {sgn}(D_6)d_i|D_6|2^{u_i}3^{664-S_i}\).
Thus the displayed \(T_i\) sum is congruent to \(D_6\rho(w')\) modulo
\(D_8\).  Since \(2^{1054}\equiv3^{665}\pmod {D_8}\), every permitted
one-step trade preserves the residue class after denominators are cleared.
Because the untraded base has exponent pair \((567,0)\), every selected
frame has \(m_2\ge0\) and \(m_3\le0\).  Clearing the negative 3-exponent
and the common positive 2-exponent gives the inverse-free integer chain
\[
 3^{-m_3}\sum_i T_i\equiv 2^{m_2}C'\pmod {D_8}.
\]
This is the transfer displayed in the theorem statement.

Because the letters of \(s_8\) are 1 or 2,
\[
u_1\le u_2\le u_3.
\]
After trading the first \(h\) defects, a traded defect has 2-exponent at
least \(p_8-1>b\).  Hence the exact minima are
\[
\begin{array}{c|c|c}
&m_2&m_3\\ \hline
F_0&\min(b,u_1)&0\\
F_1&\min(b,u_2)&-1-S_1\\
F_2&\min(b,u_3)&-1-S_2\\
F_3&b&-1-S_3.
\end{array}
\]
The indicator in \(u_i=E_{S_i}-[d_i=-1]\) is the sign-site: it is exactly
where the \(+1\) of \(3n+1\), through the Bohm--Sontacchi numerator and the
signed seam move, shifts the finite-completion lattice by one.

## Sign-uniform Archimedean bounds

Write \(D=|D_8|\), \(D'=|D_6|\), and
\(\ell_i=\min(b,E_{S_{i+1}}-1)\) for \(i=0,1,2\).  Since
\(u_s\le E_s\) and the actual minimum is at least \(\ell_i\), the following
are upper bounds for the four actual normalized monomial magnitudes:
\[
\begin{array}{c|l}
F_0&
K2^{b-\ell_0},\
D'2^{E_{S_i}-\ell_0}3^{664-S_i}\ (i=1,2,3)
\\[2mm]
F_1&
K2^{b-\ell_1}3^{S_1+1},\
D'2^{E_{S_1}+p_8-\ell_1},\
D'2^{E_{S_2}-\ell_1}3^{q_8+S_1-S_2},\
D'2^{E_{S_3}-\ell_1}3^{q_8+S_1-S_3}
\\[2mm]
F_2&
K2^{b-\ell_2}3^{S_2+1},\
D'2^{E_{S_1}+p_8-\ell_2}3^{S_2-S_1},\
D'2^{E_{S_2}+p_8-\ell_2},\
D'2^{E_{S_3}-\ell_2}3^{q_8+S_2-S_3}
\\[2mm]
F_3&
K3^{S_3+1},\
D'2^{E_{S_i}+p_8-b}3^{S_3-S_i}\ (i=1,2,3).
\end{array}
\]

The finite proof does not enumerate the
\(\binom{664}{3}8\) configurations.  Put
\[
R_s=2^{E_s}/3^s.
\]
Exact cross multiplication builds the prefix and suffix maxima of \(R_s\).
They bound all unshown seam coordinates.  What remains is:

- 599 one-coordinate \(S_1\) rows for \(F_0\);
- 291 one-coordinate \(S_3\) rows for \(F_3\);
- 84,588 \((S_2,S_3)\) endpoint rows for \(F_2\), with \(S_1\) replaced by a
  prefix maximum;
- 27,342 \((S_1,S_2)\) endpoint rows for \(F_1\), with \(S_3\) replaced by a
  suffix maximum.

The exact worst endpoint in each selector rectangle is its base monomial:
\[
\begin{array}{c|c|c}
\text{case}&\text{endpoint}&M_{\max}\\ \hline
F_0&S_1=64&K2^{466}\\
F_3&S_3=293&K3^{294}\\
F_2&(S_2,S_3)=(229,294)&K2^{102}3^{230}\\
F_1&(S_1,S_2)=(63,230)&K2^{203}3^{64}.
\end{array}
\]
For each row `rule_certify_j8.py` checks the strict exact inequality
\(4M<D\).  It also checks that the maxima above are attained exactly; the
JSON report records the positive decimal integer \(D-4M_{\max}\) for all four
cases.  Prefix/suffix induction and the displayed bounds therefore prove the
inequality for every omitted seam and both signs.  Since there are four terms,
\[
|C'|\le\sum_i|T_i'|<D.
\]

## Valuation witnesses

For \(F_1,F_2,F_3\), the last traded defect has normalized 3-exponent zero.
Every earlier traded defect has exponent \(S_h-S_i>0\), every later untraded
defect has exponent \(q_8+S_h-S_i>0\), and the base has positive exponent.
Because \(3\nmid D_6\), this is a unique 3-adic minimum.

For \(F_0\),
\[
v_3(T_0')=v_3(K)=q_6=53,\qquad
v_3(T_i')=664-S_i.
\]
The defect valuations are strictly decreasing, so the minimum is unique except
at the sole equality \(S_3=664-53=611\).

On that slice, an odd number of terms of minimum 2-valuation gives W2
immediately.  If the minimum count is even, a two-defect tie below the base
would force
\[
S_2=S_1+1,\quad(d_1,d_2)=(+1,-1),\quad e_{S_2}=1;
\]
the two moves then subtract 2 from that middle letter, contradicting
letter-validity.  Thus the only valid even case is a base/first-defect tie.
The exact height table has the unique solution
\[
(S_1,d_1)=(358,-1),\qquad u_1=b=567.
\]
After normalization, the first two components satisfy
\[
\begin{aligned}
X_0+X_1
&=-3^{53}(3^{306}+2^{485})+(3^{53}-2^{84})3^{306}\\
&=-2^{84}(3^{53}2^{401}+3^{306}),
\end{aligned}
\]
so their sum has 2-valuation 84.  Put \(h=u_2-b>0\).  If \(h\ne84\),
the first-three-term block has valuation \(\min(h,84)\).  The exact height
table has just one \(h=84\) solution, \((S_2,d_2)=(411,-1)\); direct exact
division gives block valuation 168 there.  In all cases it is at most 168.
The last term has valuation
\[
u_3-b\in\{400,401\}.
\]
The first-three-term block is therefore the unique lower-valuation block, so
\(C'\ne0\).  The checker verifies the tie classification over the fixed
two-seam endpoint table and reports exactly 297 letter-valid even rows, not a
triple enumeration.

## End-to-end and kill-test battery

The driver rebuilds each moved word and its Bohm--Sontacchi numerator from
scratch.  It checks
\[
\sum T_i\equiv D_6\rho(w')\pmod {D_8}
\]
and then checks the shifted/normalized unit relation.  The required incumbent
LCG stream uses seed 1008 and accepts and fully rebuilds
600/600 letter-valid configurations.  The structured leg uses every
\(S_1\in\{1,\ldots,662\}\), all eight signs, and tight
\((1,1),(1,2)\), medium \((2,3)\), and dynamic-wide-third gap patterns:
21,136 formal pattern/sign rows, 4,449 letter-valid rows, and
4,449/4,449 full rebuilds.  There are no self-check failures.  These checks
are adversarial controls, not the totality proof; totality is supplied by the
endpoint and valuation reductions above.  The executed counts are in
`rule_certify_j8_output.json`.

The same run executes the five mandatory controls:

1. the \(3n-1\) twin has \(2^{11}-3^7=-139\) and
   \(2363=17\cdot139\), while \((7,11)\) is not a convergent pair;
2. the \(m=2\) determinant, raw term tuple, and all four frame predicates are
   compared with W2S;
3. \(c=-1\) negates every component, whereas scaling by \(c^*=|D_8|\) makes
   divisibility automatic and the strict size predicate fail;
4. the precise statement, not merely this proof prose, carries the
   L5/L118/L167 fences;
5. the two census counts are recomputed as
   \(8\binom q3\) and \(8\binom{q-1}3\), and their convention labels and
   \(j=3\) formal-hit quotients are checked in the precise statement.

## Runnable check

Run, from the door's `evidence/depth_free/` directory:

```sh
python3 rule_certify_j8.py --dossier ../../j8_frame_rule.md \
  --output output/rule_certify_j8_output.json
```

The driver takes its dossier and output paths as arguments; the endpoint,
valuation, and end-to-end legs are self-contained exact computations, and the
kill-test leg additionally checks the fence and census phrases inside this
page's precise-statement block. Exit 0 only when every row passes. Expected
runtime is a few seconds.

## Scope

This establishes only the exact \(j=8\) frame rule at the candidate-proof
rung.  It does not establish the separate mixed \(2+1\) rung, an area-4
statement, or L526.  The horizon levels \(\{10,11,12,13\}\) are the ground of
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/horizon_frame_rule|horizon_frame_rule]],
and the symbolic selector required by bar item 4 is the ground of
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/selector_theorem|selector_theorem]]
(both candidate, tier 0); this page is their \(j=8\) anchor.

---
name: theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_proof
desc: |
  Self-contained proof of L559: composable horizon windows
  telescope; alpha-zero endpoint bounds give the chain ledger;
  shallow reads cancel; the funnel budget is a rearrangement; and
  exact finite evidence prices every committed chain at the
  minimum of its validity points.
tags: []
sources: []
created: 2026-07-27T12:57:21Z
updated: 2026-10-19T19:53:44Z
---

# theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_proof

[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index|..]]

***

All notation is as in the statement. In particular, the proof works with the
shortcut map \(T\), the horizon hop
\[
  \operatorname{hop}(x)=T^{\operatorname{bitlen}(x)-1}(x),
\]
and only finite valuations. The finite chain construction is checked afresh in
this claim's `evidence/main.py`; no mathematical assertion from L246, L247, or
L301 is used.

## 1. Composition and the exact threshold inventory

Let
\[
  x_{i+1}=\operatorname{hop}(x_i)\qquad(1\le i\le r)
\]
and suppose \(x_i\ge n_0\) for \(1\le i\le r\). The certificate inequality can
therefore be applied exactly \(r\) times:
\[
  R(x_{i+1})-R(x_i)\le-\delta.
\]
Summing and canceling the \(r-1\) interior values gives
\[
  R(x_{r+1})-R(x_1)\le-r\delta,
\]
or
\[
  r\delta\le R(x_1)-R(x_{r+1}). \tag{1}
\]
This uses no coefficient hypothesis and no special property of the horizon
other than that one window ends at the next window's start.

The threshold hypothesis has deliberately been written only for
\(x_1,\ldots,x_r\). The terminal point \(x_{r+1}\) is needed to evaluate the
last inequality, but validity is not applied there. Thus the threshold attached
to any fixed exhibit is
\[
  M'_r=\min_{1\le i\le r}x_i, \tag{2}
\]
not \(\min_{1\le i\le r+1}x_i\).

## 2. The alpha-zero endpoint ledger

Now assume \(\alpha=0\). Put \(d_u(x)=\nu_2(u(x))\), so every \(d_u(x)\) is a
nonnegative integer on the read domain. At the first endpoint,
\[
\begin{aligned}
R(x_1)
 &=\sum_u\beta_u d_u(x_1)+\gamma_{x_1\bmod 2^m}\\
 &\le\sum_u[\beta_u]_+d_u(x_1)+\max\gamma,
\end{aligned} \tag{3}
\]
because deleting a nonpositive summand can only increase the expression.
Likewise, at the final endpoint,
\[
\begin{aligned}
R(x_{r+1})
 &\ge-\sum_u[-\beta_u]_+d_u(x_{r+1})+\min\gamma,
\end{aligned} \tag{4}
\]
because deleting every nonnegative summand can only decrease it. Subtracting
(4) from (3), and then using (1), yields
\[
\begin{aligned}
r\delta\le {}&
 \sum_u[\beta_u]_+\nu_2(u(x_1))
 +\sum_u[-\beta_u]_+\nu_2(u(x_{r+1}))
 +\operatorname{osc}(\gamma).
\end{aligned} \tag{5}
\]
This is (L). The step \(\alpha=0\) is used exactly here: otherwise the
uncontrolled endpoint term
\(\alpha(\log_2x_1-\log_2x_{r+1})\) remains. Nothing in this proof derives its
vanishing.

## 3. The shallow sign-site and oriented budget

Suppose \(x\equiv2\pmod4\). Then \(\nu_2(x)=1\), while
\[
 x+1\equiv3,\quad x-1\equiv1,\quad x+3\equiv1,\quad
 3x+1\equiv3 \pmod4.
\]
All four latter quantities are odd. The last congruence is the point at which
the \(+1\) in the odd branch enters the pinch. In the fixed order
\((x,x+1,x-1,x+3,3x+1)\), the read vector is therefore
\[
  (1,0,0,0,0). \tag{6}
\]
Under \(\alpha=0\),
\[
  R(x)=B_0+\gamma_{x\bmod2^m}. \tag{7}
\]

If both endpoints of the chain are shallow, equations (1) and (7) give the
exact orientation
\[
\begin{aligned}
r\delta
 &\le R(x_1)-R(x_{r+1})\\
 &=\gamma_{x_1\bmod2^m}-\gamma_{x_{r+1}\bmod2^m}\\
 &\le\max\gamma-\min\gamma
  =\operatorname{osc}(\gamma). \tag{8}
\end{aligned}
\]
The \(B_0\) terms cancel. No beta sign is used. Notice that reversing the two
gamma terms would no longer equal the potential drop in (1).

## 4. Conditional funnel and the \(S=0\) budget

Let \(h_0\) lie on an \(n_0\)-high ordinary \(T\)-orbit, and define
\(h_{j+1}=\operatorname{hop}(h_j)\). Each horizon hop is a positive number of
ordinary \(T\)-steps, so every \(h_j\ge n_0\). Apply (5) to
\(h_0,\ldots,h_i\):
\[
i\delta\le
\sum_u[\beta_u]_+\nu_2(u(h_0))
+\sum_u[-\beta_u]_+\nu_2(u(h_i))
+\operatorname{osc}(\gamma). \tag{9}
\]
With
\[
 C(h_0)=\sum_u[\beta_u]_+\nu_2(u(h_0))
         +\operatorname{osc}(\gamma),\qquad
 S=\sum_u[-\beta_u]_+,
\]
if \(S>0\) then the negative-coefficient index set is nonempty and
\[
 \sum_u[-\beta_u]_+\nu_2(u(h_i))
 \le S\max_{\beta_u<0}\nu_2(u(h_i)). \tag{10}
\]
Combining (9) and (10) proves (F), and division by \(S\) gives the stated
lower budget. This is a conditional consequence, not an assertion that an
\(n_0\)-high orbit or a negative coefficient exists.

If \(S=0\), the second endpoint sum in (5) is zero. If only the first endpoint
is shallow, (6) turns the first sum into \([B_0]_+\), proving
\[
  r\delta\le[B_0]_++\operatorname{osc}(\gamma). \tag{11}
\]
No step here supplies chains of increasing length, so (11) is recorded only as
a budget for any chain actually given.

## 5. The finite constructor claim

The remaining assertions are finite and are discharged by the full run of
`evidence/main.py`. Its assumed arithmetic base is Python's arbitrary-precision
integers and `fractions.Fraction`; no floating-point value enters a verdict.
For each of the seven values
\[
  r\in\{1,2,3,5,8,12,16\},
\]
the script does all of the following from the constructor code included in the
file:

1. rebuilds a list of exactly \(r+1\) positive integers;
2. recomputes \(\operatorname{hop}(x_i)\) by streaming exactly
   \(\operatorname{bitlen}(x_i)-1\) shortcut-map steps and checks that it equals
   \(x_{i+1}\) for every \(i\);
3. checks the two endpoint residues and their read vectors;
4. recomputes the terminal point, whole-chain minimum, start bit length, and
   the validity-point minimum (2), comparing each against the number stated on
   the claim card;
5. checks the telescope and endpoint ledger on exact rational beta/gamma
   samples for \(m=0,2,4\), including the law-oriented sign in (8);
6. replays the same horizon clock with the charter map \(C\) and checks that
   every displayed chain link fails, preventing a silent map transfer.

This loop exhausts the entire committed inventory named by the proposition; it
does not sample from a larger asserted family. It finds, exactly,
\[
 z=1351079888211148762
\]
as the common endpoint and whole-chain minimum, and
\[
\begin{aligned}
M'_1&=19346080282258185306036310,\\
M'_r&=9673040141129092653018155
  &&(r\in\{2,3,5,8,12,16\}).
\end{aligned} \tag{12}
\]
The internal constructor floor \(2^{60}\) explains how the fixtures were
searched; equation (2), recomputed after construction, is what controls a
certificate's admissible \(n_0\).

## 6. Consequences and the untouched region

Fix one of the finite exhibits. If \(n_0\le M'_r\), every validity point
\(x_1,\ldots,x_r\) is at least \(n_0\). Both endpoints are shallow, so (8)
applies and division by \(r>0\) gives
\[
  \delta\le\frac{\operatorname{osc}(\gamma)}r. \tag{13}
\]
Taking \(r=16\) and its value in (12) gives the displayed \(1/16\) budget. If
\(S=0\), equation (11) gives the additional (weaker on these both-shallow
fixtures) budget
\[
  \delta\le\frac{[B_0]_++\operatorname{osc}(\gamma)}r. \tag{14}
\]

The exact comparisons in the evidence also give
\[
  M'_r<2^{85}<2^{100}
\]
for all seven \(r\). Hence no listed chain has all of its validity points at
or above an \(n_0>2^{85}\), and in particular none is admissible at
\(n_0=2^{100}\). Since the inventory contains only seven finite chains,
nothing in the preceding proof creates chains above a new threshold or of a
new length. This proves the untouched-region clause and explains why an
all-\(n_0\) conclusion cannot be inferred from the fixture.

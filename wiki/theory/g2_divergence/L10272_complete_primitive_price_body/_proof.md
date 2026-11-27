---
name: theory/g2_divergence/L10272_complete_primitive_price_body/_proof
title: Exact primitive cells and actual renewal
desc: |
  Complete search bounds, convex slice optimization, original-bank payment and a transparent nonmonotone full-pd witness.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exact primitive cells and actual renewal

## Conventions and the consumer

Write the ordinary shortcut orbit in shifted coordinates \(z=x+1\ge2\).
An E step sends an even state to \(3z/2\); a C step sends an odd state to
\((z+1)/2\). Keep this one original throughout. Its prefix is
\(P_t=(a_t,E_t)\), where \(a_t=3^{k_t}\) and
\(a_tz+E_t=2^tz_t\). Put \(C_t=E_t/a_t\) and \(\rho_t=2^t/a_t\).

For a primitive original pair \((A,B)\), orient \(A>0\), require
\(V=Az+B\ne0\), and set
\[
 \nu=v_2(V),\qquad Q=\frac{2^\nu}{A+|B|}.
\]
If \(|V|=2^\nu d\), then
\[
 Qd=\frac{|Az+B|}{A+|B|}\le z.                    \tag{1}
\]
This is a fixed-source integer inequality, not a divergence theorem.

Fix an actual positive-depth anchor \(T_0\), and put
\(M_0=T_0+v_2(z_{T_0})\). The body \(\Gamma_{z,q}\) consists of all
primitive pairs with A odd, \(\nu\ge M_0\), and \(Q\ge1/q\), for a
fixed integer \(q\ge2\). All have an odd-scalar representation in the
same original first bank by
[[theory/g2_divergence/L10268_earliest_odd_root_image/_index|L10268's complete image theorem]].
This is an image condition, not a claim that the representation is cheap.

At a cut \(t\ge T_0\), write \(Y=z_t\), \(a_t=3^k\). The intrinsic
local price of a primitive local pair \((\alpha,\beta)\), \(\alpha>0\),
is \(\max(\alpha,|\beta|)\). Let \(B_q(t)\) be the minimum larger price
of two distinct original rays in \(\Gamma_{z,q}\). Positive-leading
primitive pairs specify rays uniquely; two distinct such pairs are
linearly independent. Invertible prefix transport preserves this.

## A uniform finite upper bound

Let \(s=2^{\lfloor\log_2Y\rfloor}\). The primitive local pairs
\[
 (1,s-Y),\qquad (1,2s-Y)                           \tag{2}
\]
have price at most Y. Their primitive originals are
\((a_t,2^ts-a_tz)\) and \((a_t,2^{t+1}s-a_tz)\): their full gcds are
one because \(a_t\) is odd and each evaluation is a power of two.
For either local value S their quality is
\[
 Q=\frac{\rho_tS}{1+|\rho_tS-z|}.
\]
For \(S=s\), \(\rho_ts\ge(z+C_t)/2\ge(z+1)/3\), using \(z\ge2\).
If this numerator is below z, that inequality gives \(Q\ge1/2\);
if it is at least z, \(Q\ge1\). For \(S=2s\) the numerator is at
least \(z+C_t\ge z\).

Their precisions are \(t+\lfloor\log_2Y\rfloor\) and one larger.
If \(t\ge M_0\), both are eligible. If \(T_0\le t<M_0\), the still
uninterrupted initial E run gives \(v_2(Y)=M_0-t\), so
\(\lfloor\log_2Y\rfloor\ge M_0-t\). They are eligible in that case
as well. Thus
\[
 B_q(t)\le Y.                                    \tag{3}
\]
In particular the body is nonempty and a minimizing pair exists, since
the possible prices are positive integers.

An improving row can be restricted to price at most Y. It has positive
local evaluation: if \(\alpha Y+\beta<0\) with \(\alpha\ge1\), then
\(|\beta|>Y\). Zero evaluation is excluded by definition.

## Complete primitive cells

Write the positive original evaluation as \(V=2^\nu d\), d positive
odd. Then \(B=2^\nu d-zA\), and primitivity is equivalent to
\(\gcd(A,d)=1\), since A is odd. By (1), \(d\le qz\). The exact
quality condition is
\[
 A+|2^\nu d-zA|\le q\,2^\nu,
\]
or equivalently
\[
 \max\left(0,\frac{2^\nu(d-q)}{z-1}\right)
 \le A\le\frac{2^\nu(d+q)}{z+1},\qquad A>0.        \tag{4}
\]

Let \(r=\min(k,v_3(A))\) and \(A=3^rh\). The complete original-to-local
normalization in
[[theory/g2_divergence/L10270_complete_local_signed_price/_index|L10270]]
divides the raw pair by
\(2^{\min(t,\nu)}3^r\). It gives
\[
 q_2=2^{\max(t-\nu,0)},\quad
 S=2^{\max(\nu-t,0)}3^{k-r}d,\quad
 (\alpha,\beta)=(q_2h,S-q_2hY).                   \tag{5}
\]
Exactly the following restrictions remain: h is positive odd;
\(\gcd(h,d)=1\); \(3\nmid h\) when \(r<k\); and \(r=0\) when
\(3\mid d\). These conditions include every possible higher 3-adic
valuation of h in the case \(r=k\). They make both the original and
local pairs primitive. In particular (5) includes \(\nu<t\), which
cannot be discarded when retaining older anchors.

At price at most Y, \(\alpha\ge q_2\) gives
\(\nu\ge t-\lfloor\log_2Y\rfloor\). Also
\[
 0<S=\alpha Y+\beta\le Y(Y+1).
\]
Since \(S\ge2^{\max(\nu-t,0)}d\), the complete finite ranges are
\[
 \begin{split}
 &1\le d\le qz,\quad d\ {\rm odd},\quad d\le Y(Y+1),\quad 0\le r\le k,\\
 &\max(M_0,t-\lfloor\log_2Y\rfloor)\le\nu
 \le t+\left\lfloor\log_2\frac{Y(Y+1)}d\right\rfloor.             \tag{6}
 \end{split}
\]

For fixed \((\nu,d,r)\), (4) is an interval in h. Its cost
\[
 f(h)=\max(q_2h,|S-q_2hY|)
\]
decreases up to \(h_*=S/[q_2(Y+1)]\) and increases thereafter.
It therefore suffices to take the nearest two permitted integers on
each side, clipped to the interval (4). A permitted integer is tested
against all the coprimality conditions above; a fixed rounding radius
would not suffice. Retain the two cheapest rows in each cell and then
the two cheapest distinct rows globally. A row omitted from its cell
has two no-more-expensive competitors there, so cannot be needed for
the second global order statistic. Equations (3)--(6) prove completeness.

## What the optimizer pays

The minimizing local price is not a row cost. For every selected ray
the evidence solves the three original column equations at
\[
 L=M_0-1,\quad M_0,\quad M_0+1.
\]
Their coordinates are
\((P_j(z),a_{j+1},P_{j+1}(z))\); the target is
\((0,A,2^\nu d)\). Clearing the rational solution with its least
denominator produces an odd scalar \(\sigma\), by the image theorem.
The complete output is \(\sigma(A,B)\), of content \(\sigma\);
the primitive coefficient row has gcd one. The true last nonzero
column U is used, even when a coefficient vanishes.

For coefficients \(c_j\), the separately retained normalized prices are
\[
 J_{\rm col}=\frac{\sum_j(a_{j+1}+E_{j+1})|c_j|}{\sigma},
 \qquad
 J_{\rm end}=\frac{(a_{U+1}+E_{U+1})\sum_j|c_j|}{\sigma}.
\]
Their certificates obey
\(2^\nu/J_{\rm end}\le2^\nu/J_{\rm col}\le Q\).
They can be very different from the intrinsic local price.
Requiring a new representation at t replaces \(M_0\) by
\(t+v_2(Y)\) and can remove cheap old rays; that is a different body.
The theorem does not silently make that replacement.

Exact local transport of a fixed ray is
\[
 E:(\alpha,\beta)\mapsto{\rm prim}(2\alpha,3\beta),\qquad
 C:(\alpha,\beta)\mapsto{\rm prim}(2\alpha,\beta-\alpha).          \tag{7}
\]
The divisors divide 6 and 2 respectively. Transport preserves the
original ray and Q; renewal means minimizing over the same original
body after this transport.

## An actual full-pd increase

Keep \(x=27\), \(z=28\), \(T_0=0\), \(M_0=2\), \(q=2\).
At \(T=23\) the state is 446 and its depth is one. Its actual first
return is
\[
 446\longmapsto669\longmapsto335\longmapsto168,
\]
so \(N=26\), with depth three. The finite orbit reaches the shifted
cycle \(2,3\). Checking the depths through that entry and bounding the
cycle depths by one certifies the entire future inequalities
\(3v_2(z_{T+h})\le3v_2(z_T)+2h\), for both T and N.
The same original has \(z_s\ge28\) through \(s=27\).

At T the minimum pair price is two, with witnesses

| Original pair | \(\nu\) | d | Local pair at T | Q |
| --- | --- | --- | --- | --- |
| \((1594323,1496300)\) | 22 | 11 | \((2,-1)\) | \(4194304/3090623\) |
| \((129140163,142171820)\) | 29 | 7 | \((1,2)\) | \(536870912/271311983\) |

Transporting them to N gives \((16,-15)\) and \((1,0)\).
Complete renewal lowers the retained price 16 to three: take
\((1,0)\) and \((1,3)\). The second comes from original
\((43046721,69760228)\), with \(\nu=26\), \(d=19\) and
\(Q=67108864/112806949\).

The lower bounds can be read without trusting the optimizer.
At T the price-one local pairs \((1,-1),(1,0),(1,1)\) have original
odd cores 445, 223, 149. All exceed \(qz=56\).
At N the price-at-most-two primitive pairs are
\((1,b)\), \(-2\le b\le2\), and \((2,-1),(2,1)\).
Their odd cores are respectively 83, 167, 7, 169, 85, 335, 337.
Only \((1,0)\) can qualify. Thus
\[
 B_2(23)=2,\qquad B_2(26)=3.                     \tag{8}
\]
This refutes monotone complete renewal from full pd and the finite
original floor. It does not refute a hypothesis using DIV or a
permanent original floor.

## A lower fixed quality repairs this example

The exact optimizer works for every fixed integer \(q\ge2\).
The retained examples give

| Source and return | \(q=2\) | \(q=4\) | \(q=8\) | \(q=16\) |
| --- | --- | --- | --- | --- |
| \(x=27,\ 23\to26\) | \(2\to3\) | \(2\to3\) | \(2\to2\) | \(1\to1\) |
| \(x=31,\ 11\to15\) | \(1\to2\) | \(1\to1\) | \(1\to1\) | \(1\to1\) |

For example, \((1,-2)\) at \(x=27,t=26\) has original quality
\(134217728/679718221\); it qualifies at \(q=8\), not at \(q=4\).
The complete finite optimizer proves the minima in the table and
retains every upper witness. This success is finite. A uniform
positive quality cofinally requires one fixed q for the source;
letting q grow with t does not meet that requirement.

## Aligned valuation obstruction and controls

Suppose distinct primitive local pairs of price at most B have positive
values \(S_1=mS_2\), with m a positive integer. Then
\[
 (\alpha_1-m\alpha_2)Y=m\beta_2-\beta_1.
\]
The left coefficient is a nonzero integer. If \(m\le2B\), this gives
\(Y\le B(1+m)\le3B^2\). If \(m>2B\), its absolute value exceeds
\(m/2\), giving \(Y<3B\le3B^2\).
For pure two-prime values, aligned exponents make one value divide the
other. For unit cores \(u_i\le M\), first multiply the two values by
\(u_2,u_1\); the same argument gives \(Y\le3M^2B^2\).
Thus bounded-core pairs at a subpower price must eventually use
crossed two-prime exponents. This does not construct them.

The normalization and search also hold for the native five-map shift
\(z=3x+1\), with 5 replacing 3. They admit both price gains and losses
there. Signed-three cycles remain consistent with the row algebra;
the positive-state bounds are not applied to their negative shifted
states. No specifically-three divergence exclusion follows from this
claim. The ordinary-source input is exact integrality of every prefix
and primitive content for one unchanged z, not a finite word substituted
for an infinite source.

## Verification record

Author-recorded proof, without independent review. The linked
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/primitive_tail_body/evidence/_index|finite evidence tests the optimizer against complete brute-force slices and reconstructs the displayed rows]].
It covers 1,100 bounded-core slices, 64 pure slices, 26 complete old-bank
bodies, 20 actual first-return transitions and 12 additional
fixed-quality bodies. These checks support the finite statements.
Neither a cofinal rate nor a proof of L528 is asserted.

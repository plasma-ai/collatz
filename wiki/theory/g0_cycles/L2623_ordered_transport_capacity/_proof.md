---
name: theory/g0_cycles/L2623_ordered_transport_capacity/_proof
desc: Greedy rank-ordered representatives exactly decide transported cylinder feasibility and give a sound nonlinear exclusion functional.
tags: []
sources: []
created: 2026-10-28T04:46:39Z
updated: 2026-10-28T04:46:39Z
---

# theory/g0_cycles/L2623_ordered_transport_capacity/_proof

***

Let $e=(e_0,\ldots,e_{K-1})$ be a positive exponent word whose literal
unit cycle has $K\ge2$ distinct rational values $y_i>1$. Write
$E=\sum e_i$, $\rho=3^K/2^E<1$. Its common denominator is prime to
six; its reduced numerators are odd and nonzero modulo three. These
facts also follow directly from the unrolled carry formula.

## Transported intervals and residue cylinders

Choose a phase at which every nonempty incoming homogeneous gain of
length at most $K$ is below one, and rotate it to zero. Such a phase
exists: a minimum of the proper prefix gains has the required property;
a segment crossing zero has the additional factor $\rho<1$.
Unrolling the incoming unit terms gives

$$
1<y_0<H=\frac{K}{3(1-\rho)}.
$$

In fact the numerator of $(1-\rho)y_0$ is a sum of $K$ terms, each
one third of one incoming gain and therefore strictly less than $1/3$.
Write the literal prefixes as

$$
y_i=u_i y_0+\beta_i,\qquad
u_i=3^i/2^{S_i},\quad\beta_i=C_i/2^{S_i}.
$$

An integer realization must put its phase $i$ value in
$I_i=[\ell_i,U_i)=[u_i+\beta_i,u_iH+\beta_i)$.

For positive depths $f,h$, put $F_i=\sum_{j=0}^{f-1}e_{i+j}$ and
$B_{i,j}=\sum_{r=1}^j e_{i-r}$, with cyclic indices. Its residue is
the unique $r_i$ modulo $M_i=2^{F_i+1}3^h$ satisfying

$$
r_i\equiv(2^{F_i}-C_{i,f})3^{-f}\pmod {2^{F_i+1}},\qquad
r_i\equiv\sum_{j=1}^h3^{j-1}2^{-B_{i,j}}\pmod {3^h}.
$$

The first congruence unrolls $f$ outgoing rows with odd last value.
The second unrolls $h$ incoming rows and discards the term divisible
by $3^h$. Both concern the same integer. CRT combines them. Different
positive depths may be chosen at different phases in what follows.

## Exact ordered feasibility

Let $\sigma$ order the distinct rational $y_i$ increasingly. A literal
realization has this order, since the cyclic affine system has a unique
real solution. Define

$$
\operatorname{ceil}_i(z)=r_i+M_i\left\lceil\frac{z-r_i}{M_i}\right\rceil,
$$

$$
p_{\sigma(0)}=\operatorname{ceil}_{\sigma(0)}(\max(1,\ell_{\sigma(0)})),
\qquad
p_{\sigma(j)}=\operatorname{ceil}_{\sigma(j)}
  (\max(\ell_{\sigma(j)},p_{\sigma(j-1)}+2)).
$$

Every admissible ordered assignment dominates this one coordinatewise
in rank. The first step chooses the least allowed integer. At each
later step an admissible preceding value is at least the greedy one,
and the rounding operation is nondecreasing. All residues are odd,
so a strict integer rank rise is exactly a rise of at least two.

It follows that an assignment exists if and only if every $p_i<U_i$.
Equivalently, the nonlinear functional

$$
\Theta(e)=\max_i\left((p_i-\beta_i)/u_i-H\right)
$$

is negative exactly when these constraints are feasible. A nonnegative
value certifies that the word has no ordinary integer realization.
The converse is not asserted: a feasible assignment need not satisfy
the literal rows between its selected values.

For an integer $B\ge2$, intersection at one phase of all windows
$f,h\ge1$, $f+h\le B$, is exactly its cylinder with $f=h=B-1$.
The outgoing dyadic moduli and incoming ternary moduli are separately
nested; the windows $(B-1,1)$ and $(1,B-1)$ supply their maxima. This
per-phase intersection and the subsequent ordering are distinct
strengthenings of independently filling every window.

## Separating certificates

The retained words `patch306` and `bridge1277` in
`wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/assets/closure_words.json`
have record phase zero. The exact driver checks all cylinders are
individually inhabited at the following depths. Indices are zero-based;
the displayed interval endpoints are inclusive integer endpoints.

| Word | $(f,h)$ | Increasing rational phases | First cylinder | Second cylinder |
| --- | --- | --- | --- | --- |
| patch306 | $(5,5)$ | $12,301$ | $[20,809563]$, $r=263$, $M=124416$ | $[25,840538]$, $r=257$, $M=995328$ |
| bridge1277 | $(10,10)$ | $21,22$ | $[2571,265554542]$, $r=198877031$, $M=241864704$ | $[3857,398331814]$, $r=177383195$, $M=241864704$ |

In the first case, $p_{12}\ge263$ while the second cylinder has its
unique representative $p_{301}=257$. In the second case both displayed
representatives are unique and in the wrong order. These adjacent
phases also have actual exponent one, so this second certificate is
already a short shared-row test: its row defect is $-241864704$.
The first comparison uses separated phases. Neither requires claiming
that all useful rank obstructions are nonlocal.

## Overlap and exact rows

Fix the same $f,h$ at all phases and take any integer choices $p_i\in I_i$
in their cylinders. The defect
$R_i=2^{e_i}p_{i+1}-3p_i-1$ is a multiple of $M_i$. Indeed
$p_i-y_i$ is $M_i$ times a rational with denominator prime to six, and

$$
2^{e_i}M_{i+1}=2^{e_{i+f}}M_i.
$$

Subtract the literal rational row and clear its denominator. Inverting
that denominator modulo $M_i$ proves the asserted integer divisibility.

Set $z_i=(p_i-\beta_i)/u_i$, so $1\le z_i<H$. For $i<K-1$,

$$
R_i=3u_i(z_{i+1}-z_i),\qquad |R_i|<3u_i(H-1).
$$

At the closing edge,

$$
R_{K-1}=2^{e_{K-1}}
 [z_0-\rho z_{K-1}-(1-\rho)y_0],\qquad
|R_{K-1}|<2^{e_{K-1}}(H-1).
$$

The closing bound holds because $\rho z_{K-1}+(1-\rho)y_0$ lies
strictly between $1$ and $H$. If $M_i$ is at least the relevant strict
bound, the defect is zero. This forces some rows of an assignment;
there is no assertion that it forces all of them.

## Controls and integrality

For $2^e y'=my+c$, replace $3^h$ by $m^h$, multiply the literal
carries by $c$, and use $H=cK/[m(1-m^K/2^E)]$ when $c>0$.
The actual positive integer controls are feasible. Negative forcing
has expanding cycle coefficient and does not satisfy this height
hypothesis. Multiplier-five controls use their own incoming modulus;
their rise rule is different. Offset normalizations lose the required
integer lattice. The trivial unit cycle has $K=1,y=1$, outside the
stated nontrivial domain. All ten literal controls are checked.

Integrality supplies one odd integer per phase with both endpoint
residues and the actual order. The test is necessary for a shared
integer cycle; it does not yet enforce both literal incidences at that
chosen integer. The fixed-depth shadows of L2624 demonstrate that gap.

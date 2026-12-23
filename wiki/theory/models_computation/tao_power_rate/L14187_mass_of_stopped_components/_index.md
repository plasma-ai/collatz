---
name: theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components
desc: |
  At a height cut B, the number of components with reciprocal
  mass at least R ln(2R)/B has order B/R^2 in a fixed power
  range. This determines the sharp cutoff for recovering sums
  of powers of full component densities. It allows a persistent
  component of positive normalized mass.
tags: []
sources: []
id: L14187
statement: |
  Use T(2n)=n, T(2n+1)=3n+2 on positive integers. For each
  integer B>=3 keep edges with both ends in [1,B]. Take weak
  components G, omitting the one containing 1. Put w_G=sum_(x in G)
  1/x, u_G=w_G/ln B and eta=1-H_2(log_3 2) with binary entropy
  in bits. For fixed 0<r<eta/(1+eta), uniformly for real
  1<=R<=B^r as B tends to infinity, the number of G with
  w_G>=R ln(2R)/B is comparable to B/R^2 with constants depending
  only on r. The lower bound holds even counting only components
  exiting above B. Let C range over the weak components of the
  full graph other than the one containing 1, with natural
  densities d_C. For fixed 1-eta<p<1, sum_C d_C^p is finite.
  For every positive real sequence t_B tending to zero,
  sum_(G with u_G>=t_B) u_G^p tends to sum_C d_C^p iff
  B^(1/(2-p)) t_B tends to infinity. If B^(1/(2-p)) t_B
  tends to zero the truncated sum tends to infinity.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13779, L13814, L14059]
created: 2026-12-22T21:28:55Z
updated: 2026-12-22T23:17:52Z
---

# theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_proof|_proof]]: Split at a minimum of the tilted multiplier. Count short
suffixes by ternary residues and bound the remaining mass
by parity words. Climbs before contact give distinct exits
with enough strict arrivals to make the cutoff sharp.

***

**Counting components by their reciprocal mass gives the exact
scale at which small components change the sum of powers.**

## Statement

Use the shortcut map $T(2n)=n$, $T(2n+1)=3n+2$ on positive
integers. For integer $B\ge3$ keep the edges with both ends
in $[1,B]$. Let $\mathcal G_B$ consist of the weak components
of this graph except the one containing $1$. Put
$$
 m_G=\min G,\qquad w_G=\sum_{x\in G}\frac1x,\qquad
 u_G=\frac{w_G}{\ln B}.
$$
Write $\mathcal C$ for the weak components of the full graph
other than the one containing $1$, and $d_C$ for the natural
density of $C$. Use binary entropy in bits and put
$$
 H_2(v)=-v\log_2 v-(1-v)\log_2(1-v),\qquad
 \alpha=\log_3 2,\qquad \eta=1-H_2(\alpha).
$$

For each fixed $0<r<\eta/(1+\eta)$, uniformly for real
$1\le R\le B^r$ as $B\to\infty$,
$$
 \#\{G\in\mathcal G_B\mid w_G\ge R\ln(2R)/B\}
                          \asymp_r B/R^2 .                       \tag{1}
$$
The lower bound holds even if one counts only components
whose paths exit above $B$.

For each fixed $1-\eta<p<1$ put $q=1/(2-p)$. Then
$\sum_{C\in\mathcal C}d_C^p<\infty$. For every positive real
sequence $t_B\to0$,
$$
 \sum_{\substack{G\in\mathcal G_B\\u_G\ge t_B}}u_G^p
       \longrightarrow\sum_{C\in\mathcal C}d_C^p
       \quad\Longleftrightarrow\quad B^q t_B\longrightarrow\infty .
                                                                  \tag{2}
$$
If $B^qt_B\to0$ the sum on the left tends to infinity.

## What it says

Label a start by the first site above $B$ that it visits, or by
its eventual cycle if it stays inside. Each label identifies one
component. At $B=5$ the component $\{3,5\}$ exits at $8$ and
then reaches $1$. Such temporary separations count in (1).

At a cutoff of order $B^{-q}$ in normalized mass, exits contribute
a positive amount to the sum of powers even after removing every
component meeting a fixed initial interval. When $B^q t_B\to\infty$
and $t_B\to0$, the limiting sum depends only on the full graph.

## What it does not give

The count permits a component of mass comparable to $\ln B$ at
every large cut. It excludes neither an escape nor another cycle.
The proof does not treat $r=\eta/(1+\eta)$ or $p=1-\eta$.

## Comparison

On the same finite graph,
[[theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_index|L13824]]
sums the component norms $(\sum_{x\in G}x^{-s})^{1/s}$ at
fixed $s>1$.
[[theory/models_computation/tao_power_rate/L13825_entropy_of_cut_components/_index|L13825]]
takes the joint limit as $s$ decreases to one and the cut grows,
including the Shannon entropy under reciprocal sampling. In (2)
the weights stay equal to $1/x$. The power $p$ applies to their
sum in each component after a moving cutoff on its normalized mass.

## Standing

Proved, tier 0, recorded by Plasma AI. The statements and argument
come from a working text on the sizes of components at first exits.
An independent reader checked both conclusions in the working
text. The source record gives no model for that reader. A separate
reader (Astra) derived the estimates from the text and that reading.
The author of the [proof](_proof.md) derives the count and both
directions of (2), including the product bound and the passage from
finite connectivity to full densities. A mathematical reader (GPT),
independent of the writer of the working text and the card's author,
checked these derivations and their constants.
The proof uses the following four results at tier 0. No
independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
bounds the inverse weights on either side of the minimizing time
by (2) and (7) of its proof.
[[theory/g2_divergence/L14059_moving_heights_before_first_contact/_index|L14059 (1)]]
supplies distinct exits by counting climbs before any contact with
a smaller start. Only its elementary range is used.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
gives a uniform lower bound on the reciprocal mass feeding each
selected exit.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
gives the natural density of each invariant set. The ternary
digit estimates of L13756 enter through the cited results.

## How to verify

Check the initial halvings in (3) and the empty suffix in (4).
For (5) use the sum over all record lengths before passing to
one period of ternary residues. Keep $H,C$ fixed while varying
$R$ in the lower bound. For necessity in (2) remove the components
meeting a fixed initial interval before taking the lower limit.
The finite identities follow by substitution. No numerical search
is required.

## Roadmap

The count and truncation criterion are proved. To exclude a
persistent component of positive normalized mass one still needs
control of paths with bounded sites at the minimizing time.

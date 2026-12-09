---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks
title: Genuine pd forks and the two-failure height problem
desc: |
  Actual H2 occurrence and two original-source failure rows are explicit; bounded mixing survives finite tests but the moving-bank height estimate remains open.
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-12-09T06:46:49Z
---

# Genuine pd forks and the two-failure height problem

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/_index|costed_completion/]]: Exact content and representation costs expose the odd completion obligation; mixing distinct genuine banks has a finite gain but lacks a same-history height theorem.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/evidence/_index|evidence/]]: Reconstructs phase expansions, split ideals, complete two-failure pairs, bounded mixtures and signed/quinary controls from retained inputs.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/phase_interface|phase_interface]]: The direct phase determinant has no dyadic excess beyond its first monomial; fixed-arity valuation and solution-count theorems do not supply a hidden height saving.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/scope_tests|scope_tests]]: Formal-input, pair-dominance, polynomial-zero and rational-consumer counterexamples leave the actual moving-bank height obligation explicit.

***

**Standing.** Author-recorded identities and a conditional occurrence
theorem. L528 is open. The construction supplies cofinal genuine
balanced banks on a hypothetical divergent H2 integer orbit, but it
does not bound their complete primitive height. All finite witnesses
below are convergent controls.

## Whole-target sketch and exact remaining link

1. Assume one divergent positive shifted shortcut history
   $z_t=x_t+1$, with cofinal pd times at bounded depth. Retain every
   original prefix $2^tz_t=3^{O_t}z_0+E_t$.
2. [[theory/g2_divergence/L4315_cofinal_genuine_pd_forks/_index|L4315]]
   proves cofinal adjacent pd pairs of depths $(d+1,d)$ for some fixed
   $d$. Chronological contact triples among their depth-one exits
   give actual cuts $(a,b,b+1,c+1)$ with contacts $r,s$, $s\ge r+2$.
3. The canonical vector $\kappa=(\alpha,-\alpha,-\beta,\beta)$
   has zero mass separately on both branches. Its latest coefficient
   is odd, proving a genuine initial multiple of $Z-z_0$. Its first
   full failure $F_1$ has odd content and exact primitive precision
   $L=M+s$, where $M=c+1+d$.
4. [[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316]]
   identifies the same vector's first internal-separation row
   $F_{r+1}$, with exact primitive precision $L-1$. It retains the
   full first row, a zero-evaluation row and the weighted original
   pullback of $2z_t-1$. The rows are independent.
5. **[GAP]** On the one hypothetical history, select moving banks
   forcing, for their complete primitive heights $H_1,H_2$,

   $$
   \min\left(\frac{H_1}{2^L},\frac{H_2}{2^{L-1}}\right)
   \longrightarrow0,
   $$

   or prove the corresponding useful estimate for integer mixtures
   with a controlled cost in their **raw-row** coefficients. Complete
   content and nonzero evaluation must remain explicit.
6. For every nonzero integer pair $F=(A,B)$ at the fixed $z_0\ge2$,
   $2^{v_2(F(z_0))}\le |F(z_0)|\le z_0(|A|+|B|)$. Thus the
   supplier in step 5 contradicts the ordinary-integer consumer.

This is a whole-win supplier obligation, not an independently confirmed
strictly weaker keystone. Occurrence and genuineness are established
for this family; useful height is the sole missing implication in this
particular sketch. Earlier singleton cosets and moving triples remain
alternative families with the same type of height obligation.

## General branch-balanced rows and their common content

For any actual four-cut split with even values $e_1,e_2$ and odd
values $o_1,o_2$, let $\delta_E=e_1-e_2$, $\delta_O=o_1-o_2$,
$g=\gcd(\delta_E,\delta_O)$. Let $U,V$ be the complete original
prefix differences aligned at $2^M$. While each pair shares its own
future word, let $o_E(j),o_O(j)$ be those words' one counts. Zero mass
on each branch cancels its affine deposits, giving

$$
F_j=3^{o_E(j)}\frac{\delta_O}{g}U
       -3^{o_O(j)}\frac{\delta_E}{g}V,
\qquad
F_j(z_0)=H\bigl(3^{o_E(j)}-3^{o_O(j)}\bigr),
\quad H=\frac{2^M\delta_E\delta_O}{g}.
\tag{1}
$$

For a nonzero row put $R=|o_E-o_O|>0$. Elementary factorization
of $3^R-1$ gives

$$
v_2(F_j(z_0))=v_2(H)+
\begin{cases}1,&R\text{ odd},\\2+v_2(R),&R\text{ even}.
\end{cases}
\tag{2}
$$

This is a logarithmic gain in $R$, not $j$ free bits.
Write $U=g_Uu,V=g_Vv$ with $u,v$ primitive. Divide the signed
weights $(\delta_O/g)g_U,(\delta_E/g)g_V$ by their gcd $h$, giving
coprime signed $a_0,b_0$. After removing $h$ and the common power
of three, each row is

$$
G_R=3^{\max(R,0)}a_0u-3^{\max(-R,0)}b_0v,
\quad R=o_E-o_O,\quad d_R=\gcd(G_R),\quad D=\det(u,v).
$$

For a nonzero integer $n$, let $n^{(3')}$ mean $|n|$ with its
three-primary part removed. Then for nonzero rows

$$
d_R^{(3')}\mid |D|^{(3')}\quad(D\ne0),\qquad
\gcd(d_R,d_S)^{(3')}\mid 3^{|R-S|}-1\quad(R\ne S).
\tag{3}
$$

To prove (3), a prime $\ell\ne3$ dividing a row's content cannot
divide either weight: otherwise the other weight is a unit and the
other primitive vector would vanish modulo $\ell$. Taking a
determinant with $u$ proves the first divisibility at every prime power.
For two rows, multiply by powers of three to align their equations
modulo $\ell^k$, subtract, and use a unit coordinate of a primitive
vector. This gives the second divisibility. The static factor $h$ is
not controlled by this argument and must stay in the full height.

The exact content of a single row is also given by the unimodular
formula in [[theory/g2_divergence/L4314_balanced_split_image/_index|L4314]].
Neither formula provides a moving-bank height estimate.

In the canonical family the neighboring-shift words force the plateau
of L4316: every nonzero evaluated row before internal separation has
the same primitive pair. The generic varying-$R$ improvement therefore
cannot be credited again in that special family.

## Exact improvements and their limitations

For source 4092, globally-pd cuts $(3,20,47,55)$ split at once, with
values $(4604,6228,17993,5697)$, contacts $(3,3)$ and vector
$(53,-53,7,-7)$. Its initial multiplier is 1499311537063875.
The first row has primitive pair
$(-1508801886284478525,-28123915356447183092)$, content one and
precision 59. The second has primitive pair
$(-208265706198245025,-3244486655061813892)$, content 29 and
precision 61. Its ratio improves by
$118530868970926646468/3452752361260058917>34$.
The factor 29 is not shared, consistently with (3).

For a canonical example use source 704, starts $(13,22,46)$,
cuts $(13,22,23,47)$, $d=1$, $(r,s)=(2,5)$ and
$\kappa=(-2124,2124,269,-269)$:

| Row | Complete content | Primitive pair | Precision |
| --- | ---: | --- | ---: |
| $F_1$ | 81 | $(203011051392692433,33479191538811200)$ | 53 |
| $F_3$ | 6561 | $(-17731468640102013,-5527844066568256)$ | 52 |

The ratio $Q=2^{\text{precision}}/\text{primitive height}$ improves
by $236490242931503633/46518625413340538>5$ despite losing one bit.
Thus the precise loss of a bit does not imply domination by the first row.

The finite bounded-mixing test uses every coprime pair of weights with
$|u|+|v|\le32$, up to common sign, on seven reconstructed canonical
banks. It combines the original raw rows and normalizes only afterward.

* Source 28, cuts $(20,43,44,61)$, $d=1$, $(r,s)=(2,4)$:
  weights $(5,2)$ give content 567, primitive pair
  $(-320786025397143133383,-462724254619282692668)$ and value
  $-2^{73}$. Its ratio
  $9444732965739290427392/783510280016425826051$ is over 122
  times the better individual row, and is still less than 28.
* For the source-704 canonical bank, weights $(27,2)$ give content
  2187, primitive pair $(96622239552080355,312127139401664)$ and
  precision 60. Its ratio
  $1152921504606846976/96934366691482019$ improves by over 61.

Some other large relative improvements reconstruct ordinary prefixes:
a source-28 mixture gives $(-9,-4)$, and a source-63728128 mixture
with weights $(3,-1)$ gives the primitive prefix at time 151.
To test a claimed local reconstruction of $(A,B)$ at time $t$, invert
the full prefix to the direction

$$
\bigl(2^tA,\ 3^{O_t}B-AE_t\bigr)
$$

and primitive-normalize. Over all prefixes in the computed finite
histories, the smallest local heights of the two displayed mixed forms
are 88026067844084 at time 54 and 14115633788913 at time 30,
respectively. This is a finite comparison, not a classification of all
possible future pullbacks.

Unrestricted two-row saturation is not this test: by the adjugate
identity in L4316, its primitive closure is every integer direction.
Any proposed use of bounded mixing must pay for its coefficients and
retain the odd integral index. Separately normalizing the two input
rows would change the meaning of the coefficient budget.

## Next mathematical input

The [costed-completion analysis](costed_completion/_index.md) computes
the two-row content classes and the exact three-row cost of a specified
primitive direction over every output scalar. Keeping the same relation's
genuine zero row repairs a finite two-row cost obstruction. The remaining
odd completion modulus has a necessary charged congruence, and a fully
positive convergent lift family gives a sharp fixed-budget calibration.

The tested continuation mixes distinct genuine banks with both raw zero
rows retained. A finite example improves both individual bank optima; a
larger positive lift defeats a uniform-advantage inference. The next input
is a joint congruence and original-height estimate using the consistency
of cofinal banks on one divergent H2 history. It is open. Free saturation,
a census of large contacts, or counting the same exits under depth padding
would leave this gap unchanged.

The [failure scopes](scope_tests.md) preserve alternative eliminants,
rational controls and genuine-input counterexamples. The
[phase interface](phase_interface.md) explains why the direct normalized
S-unit estimate supplies no extra inequality for the phase determinant.
The [evidence](evidence/_index.md) reconstructs all finite tests from
retained data and fixed source/cut parameters.

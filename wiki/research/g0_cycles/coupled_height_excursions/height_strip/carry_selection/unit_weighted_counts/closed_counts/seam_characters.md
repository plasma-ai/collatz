---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/seam_characters
desc: "Seam ratios telescope in both conductors; valuation and regularizer repairs leave the target count open, while joint contents retain a forcing-factor split."
tags: []
sources: []
created: 2026-10-27T20:15:00Z
updated: 2026-10-27T20:15:00Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/seam_characters

***

The target is the supplier of a shorter positive ordinary half cycle from
one globally least nontrivial primitive ordinary literal-unit source in
the nonconstant-absolute-half-height even-even class. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|weighted-count sketch states the full source and target domains and the consumer]].
The calculations below preserve the same connected source and both
conductors. They do not supply the missing nonzero target count. All
arguments and finite checks are author-recorded.

For an ordinary positive $3x+d$ cycle of primitive period $2t$ and total
exponent $2a$, put $A=3^t,T=2^a,D=T-A,M=T+A$. At cut $i$ define

$$
h_i=\sum_{j<t}e_{i+j}-a,\quad
\ell_i=\max(-h_i,0),\quad r_i=\max(h_i,0),
$$

$$
U_i=2^{\ell_i}x_i-2^{r_i}x_{i+t},\qquad
S_i=2^{\ell_i}x_i+2^{r_i}x_{i+t}.
$$

These are the all-cut normalized coordinates: $U_{i+t}=-U_i$ and
$S_{i+t}=S_i$. Every $U_i$ is nonzero on a primitive source. At nonzero
height it is odd; at height zero it is even, and zero would repeat an
ordinary source value after $t$ steps. Nonconstant height does not imply
a balanced cut.

## The conductor character is a coboundary

The rational ratios $q_i=U_{i+1}/U_i$ satisfy

$$
\prod_{j<t}q_{i+j}=-1,\qquad \prod_{j<2t}q_{i+j}=1.
$$

Cancellation proves these identities before any modular reduction. They
use only the nonzero antiperiodic seam, not forcing one. Whenever the
ratios define elements of the conductor unit groups, their half products
are $-1$ modulo $D$, $M$, and $DM$. Applying a multiplicative character
therefore gives only its value at $-1$.

Even the quadratic characters have prescribed opposite values. For $a\ge2$,
$D\equiv-3^t$ and $M\equiv3^t\pmod4$, so

$$
\left(\frac{-1}{D}\right)=(-1)^{t+1},\qquad
\left(\frac{-1}{M}\right)=(-1)^t.
$$

This discrepancy belongs to the moduli, not to a source-specific count.
It supplies no legal word with a periodic seam. The conclusion is a direct
telescoping calculation; it does not depend on L2833's different adjacent-value
character obstruction.

The [evidence entry point](evidence/main.py) recomputes these complete cells:

| $(t,a,d)$ | full rooted words | nonconstant absolute height | half targets | half products modulo $(D,M)$ |
| --- | ---: | ---: | ---: | --- |
| $(3,5,1)$ | 0 | 0 | 0 | no source |
| $(3,5,59)$ | 36 | 30 | 0 | $(4,58)$ |
| $(4,7,1)$ | 0 | 0 | 0 | no source |
| $(4,7,11)$ | 8 | 8 | 0 | $(46,208)$ |

Every seam in the two inhabited cells is a unit in both conductors.
Forcing 59 at minimum 149 has word $(1,1,1,2,1,4)$ and
$U=(-47,9,43,47,-9,-43)$. Its first-half ratio lists are
$(3,2,4)$ modulo 5 and $(45,31,45)$ modulo 59. Forcing 11 at minimum
13 has word $(1,1,2,2,1,1,3,3)$ and
$U=(-3,1,7,4,3,-1,-7,-4)$; its lists are $(31,7,14,36)$ modulo 47
and $(139,7,120,53)$ modulo 209. All lists multiply to $-1$.

These sources refute an existence inference from the conductor character
alone across forcings. They are not ordinary unit sources. The empty unit
cells neither prove nor refute a hypothetical-source implication.

## Removing conductor valuations

The expression formed by inverting each vertex $U_i$ in
$(\mathbb Z/C\mathbb Z)^*$ requires all those vertices to be units.
Ordinary integrality does not guarantee this. The forcing-191 control
has all 24 seams divisible by 191, which divides $D=7857167$. In that
example the rational ratios can nevertheless be reduced modulo $D$
after cancellation. A nonexistent vertex inverse is different from a
nonexistent reduced rational ratio.

The unit rational controls W1016 and W2337 have ordinary $U$ and
nonordinary $S$. Four of W1016's 20 seams are nonunits modulo $M$;
W2337 has eight of 46 nonunits modulo $D$ and four modulo $M$.
They illustrate varying conductor valuations without supplying a full
ordinary unit source. A possible coprimality theorem on that full domain
is not refuted by these examples.

Strip the primes dividing $C$ from a nonzero rational $U_i$, writing
$U_i=c_iV_i$ with positive $C$-supported $c_i$ and rational $C$-unit $V_i$.
This operation keeps the sign in $V_i$. Antiperiodicity gives

$$
c_{i+t}=c_i,\qquad V_{i+t}=-V_i,
$$

$$
\prod_{j<t}\frac{c_{i+j+1}}{c_{i+j}}=1,\qquad
\prod_{j<t}\frac{V_{i+j+1}}{V_{i+j}}=-1.
$$

The code checks both parts, at every cut and for $C=D,M,DM$, on the
small full cells, the five coprime controls and both rational controls.
The repair makes the character defined but still leaves a prescribed
half product. Other uses of the valuation profile are not ruled out.

## Joint contents retain integer arithmetic

Set $b_i=2^{\ell_i}-2^{r_i}$, $c_i=2^{\ell_i}+2^{r_i}$ and
$\alpha_i=e_i+\ell_i-\ell_{i+1}$. The two original ordinary edges give

$$
2^{\alpha_i}U_{i+1}=3U_i+db_i,\qquad
2^{\alpha_i}S_{i+1}=3S_i+dc_i.
$$

The exponents $\alpha_i$ are positive and $t$-periodic of total $a$.
Define $g_- =\gcd_i|U_i|$, $g_+=\gcd_i S_i$,
$B_-=\gcd_i|b_i|$ and $B_+=\gcd_i c_i$.
[[theory/g0_cycles/L2851_joint_seam_content_split/_index|L2851 proves the exact forcing split]]
when $\gcd(x_0,d)=1$:

$$
d=d_Dd_M,\quad g_-=d_Dk_-,\quad g_+=d_Mk_+,\quad
k_-\mid B_-,\quad k_+\mid B_+,\quad \gcd(g_-,g_+)=1,
$$

where $d_D=\gcd(d,D)$ and $d_M=\gcd(d,M)$.
In particular, $B_-=B_+=1$ gives $g_-=d_D,g_+=d_M$.
At unit forcing the two contents are one under this additional height
condition, which is not assumed for the entire source class.

The finite test of the exact formulas gives:

| $d$ | $g_-$ | $g_+$ | $B_-$ | $B_+$ | $(d_D,d_M)$ |
| ---: | ---: | ---: | ---: | ---: | --- |
| 49 | 1 | 49 | 1 | 1 | $(1,49)$ |
| 67 | 1 | 67 | 1 | 1 | $(1,67)$ |
| 149 | 1 | 149 | 1 | 1 | $(1,149)$ |
| 191 | 191 | 1 | 1 | 1 | $(191,1)$ |
| 245 | 1 | 245 | 1 | 1 | $(1,245)$ |

All five complete half cells are empty. The named forcing-49 and
forcing-245 cycles have leastness only in the forcing-coprime domain;
that is weaker than ordinary leastness. The forcing-11 eight-cycle
also has a shorter ordinary two-cycle. These distinctions are retained
in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/quotient_controls|coprime control specification]].

In the forcing-59 cell, minima 133 and 181 have $g_-=B_-=3$; the
other four cycles have $g_-=B_-=1$. All six have $g_+=59$.
At minimum 133, $B_+=5$; at the others $B_+=1$.
The forcing-11 cycle has $(g_-,g_+,B_-,B_+)=(1,11,1,1)$.
The rational unit controls have $g_-=1$ but no ordinary $S$ content.

Thus $g_-=1$ alone does not force a half target: the forcing-59
minimum-149 source already refutes that relaxation, even at least
nontrivial period. The joint literal-unit condition is not refuted.
Its use as a supplier remains open: the content lemma has not moved
weight to a different, legal periodic word.

## Regularizing the fixed terms

For a half-swap fixed full word $vv$, every $h_i=U_i=0$. The ratio
character is undefined on exactly these desired fixed terms. A concrete
extension is the rational function

$$
R_w(z)=\prod_{i<t}\frac{z+U_{i+1}}{z+U_i}
=\frac{z-U_0}{z+U_0}.
$$

On a fixed word its rational continuation is one. On a nonfixed word
$R_w(0)=-1$, and its partner has

$$
R_w(z)+R_{\operatorname{swap}(w)}(z)
=\frac{2(z^2+U_0^2)}{z^2-U_0^2}.
$$

Let $N_d$ count the complete ordinary rooted full-word cell and $F_d$
its fixed words. The fixed words correspond to legal ordinary half words,
so $F_d=\#\mathcal T_d(t,a)$ and

$$\sum_wR_w(0)=2F_d-N_d.$$

This is an exact identity with an unknown evaluation, not a supplier.
Its values in the two inhabited small cells are $-36,-8$, with no
half target. The derivative $R_w'(0)=2/U_0$ cancels with its partner;
the higher odd coefficients cancel as well, while the coefficient of
$z^{2j}$ for $j\ge1$ is $-4/U_0^{2j}$ per nonfixed pair.
Those terms remain supported on paired full words.

The code checks the regularizer at every cut with
$z=2\max_i|U_i|+1$, the exact partner identity, and derivative
cancellation. The actual fixed word $(2,2,2,2)$ at value one checks
the extension. It lies at $a=2t$ with primitive period one, outside
the strict-slope source domain. Restricting the count to primitive
full words removes every fixed word by definition.

## Scope and the remaining link

The algebraic seam cancellation and regularizer transport to other odd
multipliers and either forcing sign. Exact native $3x-1$ cycles through
5 and 17 have primitive totals $(2,3),(7,11)$, and $5x+1$ cycles
through 1,13,17 have totals $(2,5),(3,7),(3,7)$. They are outside
primitive even-even scope. Doubling their words gives zero half seams
and loses primitivity; this is checked, not treated as extra coverage.

The joint-content lemma uses ordinary $S,U$ on the same cycle. W1016
and W2337, with primitive totals $(20,32),(46,74)$, retain only the
ordinary-$U$ part. Neither provides an ordinary source or refutes the
full unit supplier. L1077 supplies a different, specified padded-family
target; L1078 obstructs its own distinct common-one padding rule.
No general legal-word operation follows from the character extension.

The proposed extra conductor information in the seam product is absent.
Valuation removal repairs the definition, and the regularizer defines
fixed contributions, but neither proves a forcing-one nonzero target
evaluation. L2851 retains genuine integer arithmetic without proving
that missing implication. A source-dependent identity or construction
using the affine recurrence and legal words remains unknown, including
the exact closed-source case $\epsilon=\delta=\lambda=0$ and $k_*=0$.
No general impossibility of arithmetic weights is established.

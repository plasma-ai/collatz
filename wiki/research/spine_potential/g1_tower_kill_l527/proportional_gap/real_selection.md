---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/real_selection
desc: Real first-pair bounds and separate theta constraints lead to a flat-output construction whose uniform integral affine price remains open.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/real_selection

***

The target is one shortcut word, $d_i=10+i$ and
$g_i=\lceil3(11+i)/10\rceil$. No positive integer realizing that
word has been excluded. The complete argument below is conditional on
one source-specific integral affine estimate. It is not a result for all
$X_{1/10}$, for $K_c$, or for L527, and it does not consume L10558.
All auxiliary claims are author-recorded, tier 0.

## Complete sketch and the active gap

1. The original reset is
   $2^{g_i+d_{i+1}}m_{i+1}=a^{d_i}m_i+\eta(2^{g_i}-1)$.
   A positive integer realizer gives one fixed bank $M=\rho_2$ at
   every prefix, not a different finite realizer for each prefix.
2. [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|The direct deformation]]
   substitutes $q=ur$ before expanding the sources, retaining the factor
   $u^{S_\delta}$. Five formal descent equations give rational scalar
   polynomials $F_0,G_0$ with a coefficientwise dyadic remainder.
3. **Open supplier, FLAT.** At unbounded $h$, find integral inputs with
   degree $d=o(h^2)$ and coefficient log-height $\log_2H=o(h^2)$,
   satisfying those equations and
   $F_0(u)=C+u^gT(u)$, $C\in\mathbb Z\setminus\{0\}$,
   $g\ge\epsilon h^2$ for a fixed $\epsilon>0$.
4. [[theory/g1_tower/L10576_proportional_gap_flat_output_consumer/_index|The flat-output consumer]]
   proves $|F_0(1)|\ge1/2$ eventually, using the coefficient radial
   norm at $R=6/5$. Thus the useful coefficient has Taylor order zero.
5. [[theory/g1_tower/L10574_proportional_gap_real_first_pair/_index|The explicit real remainder bound]]
   makes $|F_0(1)\rho_\infty-G_0(1)|$ tend to zero exponentially in
   $h^2$. Since $-1/2<\rho_\infty<0$ at $\eta=1$, the same
   integer affine polynomial has nonzero value at every fixed positive
   integer for sufficiently large $h$.
6. [[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|The full multiplier and dyadic precision]]
   give the integer pair $2a^{E_{\max}}(F_0(1),G_0(1))$, with
   original precision $K_h$ and complete height
   $E_{\max}\log_2(3)+o(h^2)$. Their positive leading surplus is
   $111761/9000-(4673/600)\log_2(3)=0.0736726124\ldots$.
7. If the fixed integer $M$ realized the whole word, the nonzero
   integer pair value at $M$ would be smaller than its forced power of
   two. This contradiction is conditional on step 3.

The hardest open link is step 3, specifically its integral coefficient
price with nonzero constant. The constant must be paid; rational
normalization to $C=1$ is not allowed. Its relation in logical strength
to the tape exclusion is unknown, not independently confirmed as a strict
keystone. The real bank is used only to separate values, never to
replace the dyadic bank or the fixed positive integer.

The full integral-price attack is continued in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|the coordinate selection sketch]].
It records an actual-source obstruction to globally constant cheap outputs,
a full finite integer-kernel completion, and a fixed-cost equivalent chart
whose projection-prime shift defect disappears at the tested order. The
finite-gap supplier above remains open.

## What the real first-pair theorem settles

For general cheap direct inputs, the first scalar order is $j=O(h)$ by
L10572. With $k_0=m+h+1$ and
$\kappa=\binom{k_0}{2}-h(h+1)-(D+1)^2$, the paid real remainder
has decay coefficient
$\tau_a=(8597/900)(\log_2a-13/10)$.
At $a=3$ this is $2.7220251318\ldots$.
The exact bound includes the input norm, the $h^j$ Cauchy factor,
both theta contributions and the complete original normalizer.

For the three direct $h=6$ first pairs, rational majorants prove that
the real error is smaller than the denominator. The diagnostic logs of
the certified ratios are approximately $-55.99,-58.74,-57.81$.
Their coefficient signs independently prove positive-integer
nonvanishing. Their dyadic height margins are negative. These facts
test the guard, not a cofinal coefficient-price theorem.

The radial multiplicity theorem cannot supply the guard on its own.
L10574 constructs integer polynomials with exactly the same dyadic
coefficient staircase, radial norm $O(N)$, nonzero constant and zero
order zero at $1/3$, but value $3^{-10N}$. A bound on the number of
zeros does not bound their distances from the evaluation point.
This counterfamily has not been realized by cheap source inputs, and
therefore leaves a source-specific value estimate open.

The actual $h=6$ polynomials pass exact Rouché tests after their first
root at $1$ is removed: no further zeros occur in discs of radii
$1/12,1/6,1/6$, respectively. The tail-to-first-coefficient ratios are
below $0.184,0.525,0.305$. Principal-part functionals
$\pi\sum U_\delta$, coming from $P_\delta(0)=1$, are nonzero on
the corresponding first jets. Their logarithmic sizes before the common
normalization are:

| Input | First scalar coefficient | Principal-part coefficient |
| --- | ---: | ---: |
| zero scalar at order zero | 1098.763 | 1098.815 |
| full kernel | 245.024 | 245.043 |
| contact order five | 264.939 | 264.927 |

These are finite diagnostic comparisons, not a uniform conditioning
theorem or a lower bound from a Gram-Schmidt basis. Flat outputs replace
the value estimate by an explicit coefficient constraint.

## Two transfers that fail, and their exact repairs

The theta heat identity
$D_q\Theta_q(z)=(D_z^2-D_z)\Theta_q(z)/2$ is valid. Applying it to
the source polynomial without differentiating the moving source nodes
is false. At $h=6,\delta=0$, the first nonconstant source term has
one selected node $K=m+1=22$, $q$ exponent $K-1=21$, and node degree
$1$. The true $D_q$ multiplier is $21$; the theta-only operator gives
zero.

Give each node an independent variable $y_\alpha$ and index
$K_\alpha$. With $E=\sum D_{y_\alpha}$ and
$L=\sum K_\alpha D_{y_\alpha}$, the normalized source is

```text
P(q;y)=sum_I (-1)^|I|
  q^[sum_(alpha in I)K_alpha-binomial(|I|+1,2)] product_(alpha in I)y_alpha,
D_q P=[L-(E^2+E)/2]P.
```

This corrected identity follows term by term. A separate theta variable
adds its own heat operator. The weighted node moments $L$ cannot be
recovered from the two unweighted group Euler operators. A useful
Wronskian selector or coefficient estimate is still missing.

The grouped unit model of
[[theory/g1_tower/L10570_proportional_gap_unit_parameter_supplier/_index|L10570]]
also cannot be transferred to the direct $q=ur$ deformation merely by
$U_\delta(u)=t^{e_\delta}V_\delta(u^{10})$. Both retained degree-four
unit tuples at $h=12$ give five nonzero direct residual polynomials,
each beginning at degree $40$ and ending at degree $928$. All residuals
vanish at $u=1$. Thus their original evaluated pairs retain their
standing, while formal direct descent fails. Their complete scalar
contents must also be restored before comparing a primitive output with
the raw input price. No direct $h=6,h=12$ growth law follows from these
grouped witnesses.

## Low output degree: conditional consumer and finite obstruction

L10574 pays the rational denominator of a first scalar coefficient by
$2^{10}a^{B_h+\ell}$ when $\deg F_0\le\ell$ and
$B_h=11(m+D+1)+10$. Hence cheap nonzero outputs of degree
$\ell\le\sigma h^2$ give real separation whenever
$\sigma<1.7174066456\ldots$. A quadratic rank gain between the
degree-cut coefficient matrix and its full scalar augmentation would
select cheap nonzero outputs by the proved avoidance count.

This remains a conditional route. In
[[theory/g1_tower/L10575_proportional_gap_two_theta_constraints/_index|L10575]],
the two separate theta terms each impose a Padé zero interval. Exact
good-reduction certificates exclude nonzero $F_0$ of degree at most
$\lfloor1.7h^2\rfloor$ for $d=10h$ at
$h=18,24,30,60,120$, for both $a=3,5$. The small cases have defects,
so counting the necessary equations is not a normality proof.
The finite exclusions do not rule out an unbounded subsequence or
another fixed linear input degree. They do justify testing the flat
initial block, which permits high-degree scalar terms.

## Finite source-module profile

The evidence also keeps the finite field scope of the full six-output
matrix. All ranks in this paragraph are over $\mathbb F_p$,
$p=1000000007$, unless a rational consequence is explicitly stated.
Here $L=2hm-h^2$ is the largest source degree.

| $h$ | $d$ | Full output rows | Rank | Deficit |
| ---: | ---: | ---: | ---: | ---: |
| 6 | 20 | 1422 | 1333 | 89 |
| 6 | 40 | 1542 | 1493 | 49 |
| 6 | 60 | 1662 | 1652 | 10 |
| 12 | 120 | 6054 | 5750 | 304 |
| 12 | 180 | 6414 | 6230 | 184 |

At $h=6,d=60$, cutoffs $36,54,61$ give full-row-rank cut matrices
of ranks $1625,1607,1600$. These certify rational low-output image
dimensions at least $27,45,52$. At $h=12,d=120$, the cutoffs
$144,216,244$ all give rank $5750$ modulo $p$. Equality with a
deficient modular full rank proves no rational nonexistence. At
$h=12,d=180$, the full rational rank is at least $6230$; the row
counts after cutting at $216,244$ are at most $6197,6169$.
Thus rational output dimensions at least $33,61$ follow there, without
an integer-height conclusion.

A polynomial kernel basis with distinct leading positions and degrees
$\mu_i$ has the predictable dimension formula

```text
rank M_(<=d)=n(d+1)-sum_i max(0,d-mu_i+1).
```

The source leading coefficient matrix has rank six. The polynomial
image is full: at $h=6$ a convolution matrix already has full row rank
at $d=70$; at $h=12$ six constant image rows have explicitly checked
polynomial lifts of degrees $5243,6127,5242,5241,5240,5239$.
Together these facts give $\sum\mu_i=6L$ and deficit
$C(d)=\sum_i\max(0,\mu_i-d-1)$: for sufficiently large $d$,
leading-term elimination followed by a fixed polynomial right inverse
fills all targets of degree at most $L+d$.

At $h=6$, extra ranks at $d=59,61,69,70$ are
$1645,1659,1715,1722$. Nonincreasing rank increments and the deficits
show that two exceptional indices are $60,71$, and all others are at
most $59$. At $h=12$, rank $5742$ at $d=119$ gives exactly two indices
greater than $120$; $C(120)=304$ and $C(180)=184$ show that both exceed
$180$ and their sum is $546$. These are finite-field statements only.

If $Z$ is the left kernel of the full coefficient matrix, elementary
annihilator duality gives the exact degree-cut image dimension

```text
Delta=ell+1-rank(projection of Z onto the low F0 positions).
```

The separate theta equations expose particular such relations. A
uniform rational projection bound or normality theorem remains open.
Large-degree polynomial image surjectivity is not a cheap integer lift.

## Flat-lattice arithmetic and the next estimate

L10576 gives two actual integer $h=6,d=14$ inputs with gap $36$ and
exact constant dominance at $1$. Their primitive margins are $-387$
and $-396$. It also proves rational affine feasibility for
$h=12,d=120,g=144$ by full row rank. Neither test gives a useful
cofinal height.

The complete integer $h=6$ kernel, not a search sublattice, has
constant-image generator of $54$ bits after imposing gap $36$, versus
$437$ and $438$ bits in the selected input norms. The exact generator
and the full basis are retained. The gap equations themselves are
feasible; the unresolved issue is the price of a nonzero-constant
representative. The gap-$72$ lattice at this same small degree is zero,
which only limits that finite domain.

For $d=10h,g=h^2$, the homogeneous row count still supplies cheap
nonzero inputs. The constant can vanish. A generic affine avoidance
bound for its single functional loses a cubic log-height, and the chain
$x_{i+1}=2^hx_i$ with $h^2$ links proves why arbitrary extra kernel
dimensions do not remove that loss.

The next estimate must use the actual source structure: derive a
recurrence for the full flat lattice, or an affine covering bound that
pays its constant-image divisor and coefficient norm together. The
finite image calculation and affine rank test are first tests of this
mechanism. They have not refuted it. Principal-part selection remains
another source-specific option, with favorable finite real tests but
the same missing integral price. No uniform supplier is asserted.

## Failure log and scope

| Proposed implication | Exact failure or remaining input | Standing and possible repair |
| --- | --- | --- |
| Small radial norm gives a useful value lower bound | Bounded-digit family in L10574 | False generically; actual source structure is required. |
| Theta heat differentiates the source | Moving source nodes and twisting exponents | False; the weighted-node Euler identity is valid, but supplies no selector. |
| Grouped unit tuples give direct formal descent | Five nonzero degree-928 residuals | False for both retained tuples; evaluated membership remains valid. |
| Low output degree at all $d=10h$ orders | Two separate theta zero intervals | False at five stated orders; no cofinal impossibility established. |
| Rational rank or cheap homogeneous inputs gives cheap nonzero constant | Integral affine price | False generically; open for the actual full flat lattice. |
| Finite positive or negative prices settle the tape | Uniform original-bank surplus | Unproved; no finite table is used as a limiting argument. |

The controls retain their correct bank charts and bounded-depth cyclic
roots. The $a=5$ dyadic surplus stays negative. The real bounds may hold
for the $3x-1$ increasing-depth tape without excluding its cycles.
No strict-keystone classification, target proof, or tier promotion is
claimed.

---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/reverse_pade
desc: Growing-degree reverse Padé contact has exact original-bank values; complete cofinal primitive coefficient height is missing.
tags: []
sources: []
created: '2026-10-28T00:40:00Z'
updated: 2026-10-28T03:55:13Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/reverse_pade

***

## Exact construction in the original bank

This repair changes the parameter degree, evading
[[theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier/_index|the fixed rational-recipe barrier]].
It still targets only $d_i=10+i$, $g_i=\lceil3(11+i)/10\rceil$.
Use $F=\mathbb Q(t)$, $t^{20}=2$, $r=t^{26}/a$,
$z_0=t^{295}/a^{11}$, $z_1=t^{275}/a^{10}$, $b=(a/2)^{10}$,
and the six-coordinate projection $\pi$ of
[[theory/g1_tower/L3663_proportional_gap_rational_image/_index|the original-bank field representation]].

Write $m=10n+s$, $0\le s<10$, $Z=(a^{10}/2^{13})^n$,
$T=8^n$, $\sigma_s=(13s^2+282s)\bmod20$, and
$\gamma_m=2^{\lfloor(13m^2+282m)/20\rfloor}/a^{m(m+21)/2}$.
Define the formal series

$$F_s(Z)=\sum_{k\ge0}\frac{\eta}{a^{10}}
 \pi(t^{\sigma_s}r^{k(k+1)/2-sk}z_0^{-k})Z^k,$$

$$G_s(Z)=\sum_{k\ge0}\frac{\eta b}{a^{10}}(a/2)^s
 \pi(t^{\sigma_s}r^{k(k+1)/2-sk}z_1^{-k})Z^k.$$

The finite source $f_m=\pi(X_m)$ obeys the exact reversed identity

$$f_m/\gamma_m=F_{s,\le m}(Z)-TZG_{s,\le m}(Z)
                   +\eta/(2^{10}\gamma_m).$$

These are formal expansions at primes dividing $a$, not convergent
infinite sums there. No real or formal evaluation replaces the dyadic
bank $\rho$. Put $\Phi_s=F_s-TZG_s$ and substitute the actual
rational $T=8^n$ into its coefficients. Choose rational polynomials
$A,B$ of degrees at most $q,p$ satisfying

$$A\Phi_s-B=O(Z^{p+q+1}).$$

The finite homogeneous contact system always has a nonzero solution
with $A\ne0$. A singular solve normalized by $A(0)=1$ does not
prove nonexistence: use the homogeneous kernel, allowing $A(0)=0$.
An evaluated pair that gives zero output is discarded.

Set

$$Q_{\rm raw}(x)=A(Z)x-[A(Z)f_m-\gamma_m B(Z)].$$

Clear all rational denominators and divide the full integer coefficient
gcd, including primes outside $2a$. Write $Q=cQ_{\rm raw}$ for the
resulting primitive form. At $k=m+1$ the original-bank tail bound is

$$\tau_m=\left\lceil
 \frac{26\binom{k}{2}+275k-200-3}{20}\right\rceil.$$

Indeed the second source has the smaller field valuation, and
projection loses at most $3/20$ relative to that valuation. The
ultrametric inequality applied to
$Q_{\rm raw}(\rho)=A(Z)(\rho-f_m)+\gamma_mB(Z)$ gives

$$v_2(Q(\rho))\ge K:=v_2(c)+
 \min\{v_2(A(Z))+\tau_m,\ v_2(\gamma_mB(Z))\}.$$

Zero terms are omitted from the minimum. This pays the dyadic cost
of the reverse contact. The contact alone does not improve $K$.
For arbitrary contact pairs, nonvanishing at the same proposed M remains
a separate condition; a negative root or a prime dividing the leading
coefficient but not the constant can certify it. In the standard degree
range below the exact bank value already certifies it under M=rho. Then
[[theory/g1_tower/L3684_proportional_gap_full_content_certificate/_index|the same-integer value-height argument]]
applies. The precise cofinal supplier is
[[theory/g1_tower/L3687_proportional_gap_reverse_pade_supplier/_index|L3687, open]].

## Exact values, common factors and adjacent outputs

[[theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_index|L3688 proves normality and exact original-bank nonvanishing]]
when $p\ge q\ge1$, $m\ge p+q+2$. Define

$$\alpha(j)=\left\lceil\frac{13j^2+282j-3}{20}\right\rceil,
\qquad D(j)=\alpha(j)-\alpha(j-1).$$

The fully primitive output has both coefficients odd and

$$v_2(Q(\rho))=\alpha(m-p)+qD(m-p)<\infty.$$

This is a value after the actual rational projection. A separate root
avoidance premise is unnecessary if the same positive integer $M$ equals
$\rho$. Replacing $(m,p)$ by $(m+10,p+10)$ gives exactly the same evaluated
pair; one may restrict to $q\le p\le q+9$ in this family. Parameter shifts
alone do not supply new short outputs.

[[theory/g1_tower/L3689_proportional_gap_reverse_cofactor_divisor/_index|L3689 supplies an all-order common cofactor divisor]]
with full multiplicity,

$$D_q(x)=\prod_{j=1}^{\lfloor(q-1)/20\rfloor}
(x^{10j}-2^{13j})^{q-20j}.$$

After this divisor and the forced monomial are removed, maximal formal
degree is $13q^3/80+O(q^2)$. Exact modular gcd certificates show the
rational-polynomial content is complete at the ten listed orders through
60. Specialized full integer gcds and the final output gcds are also paid.
At $(m,p,q)=(160,32,32),(200,40,40)$, actual $(V,H,V-H)$ are
$(18215,25459,-7244)$ and $(27736,42464,-14728)$. Formal degree is not
an ordinary-height lower bound; these tests do not refute a cofinal theorem.

[[theory/g1_tower/L3690_proportional_gap_reverse_adjacent_pair/_index|L3690 proves the adjacent-output determinant identity]]
for numerator degrees $p,p+1$. With $w=m-p$, its exact dyadic order is
$K=\alpha(w-1)+qD(w-1)$. The odd saturation of the two-output span is
exactly $L_K(\rho)$, and the odd determinant part supplies an actual integral
lift of every vector there. Full primitive division cancels that odd cost.
Two independent reduced outputs cannot both vanish at the same $M$.
Their cofinal ordinary second minimum remains the irrationality issue of
[[theory/g1_tower/L3683_proportional_gap_second_minimum/_index|L3683]].

## Reciprocal degree range and its exact exception

[[theory/g1_tower/L3691_proportional_gap_reciprocal_barrier/_index|L3691 treats the triangular family p=0]].
Its reciprocal coefficients are positive and its exact primitive bank value
is $\tau_m=\alpha(m)+g_m$, independent of $q$. If
$A(Z)=N/2^{qD(m)}$, $S_j=j(j+21)/2+10$, and $P_m=a^{S_m}f_m$, the
complete gcd is

$$G=\gcd\bigl(a^{S_m},\,N P_m-\eta2^{\alpha(m)+qD(m)}\bigr).$$

No prime outside the multiplier can supply further content. For prime
$a=3,5$, $q<m$, write $w=m-q-1$, $r=v_a(2^{g_w}-1)$. If $q>r$, the
primitive leading coefficient is exactly $N a^{S_w-r}$, yielding the
actual upper margin

$$\left(\frac{13}{20}-\frac{\log_2 a}{2}\right)m^2+O_a(m),$$

which is negative cofinally. The endpoint $q=m$ also fails by positivity.
This is a necessary height obstruction for this recipe, not a negative
sufficient estimate for all constructions.

At $a=3$ the remaining range $1\le q\le r$ forces $q=O(\log m)$.
The extra-content example $(m,q)=(53,3)$ has remaining ternary order 1721
instead of the unjustified first-term prediction 1722. Its full margin is
$2593-3085=-492$. Twelve deliberately exceptional examples and an
independent 444-case scan leave this growing-degree exception open.

With $t=v_3(NP_m-\eta2^{\alpha(m)+qD(m)})$, useful margins there would
require on the same sequence

$$t\ge\left(\frac12-\frac{13}{20\log_2 3}\right)m^2+o(m^2).
\tag{RECIP-3}$$

The complete norm differs from
$\log_2 N+[S_m-\min(S_m,t)]\log_2 3$ by less than one bit, and
$\log_2N=O(mq)=o(m^2)$ on that exception. Thus (RECIP-3) isolates an
explicit arithmetic cancellation question. Fixed $q$ retains L3686's
Subspace-Theorem-based obstruction; growing logarithmic $q$ is separate.

## Exact first tests and repairs

All heights below are the bit length of the full primitive coefficient
one-norm. The saved positive witnesses at $a=3,\eta=1$, $m=20$ give
$(K,H)=(528,499)$ at $p=q=4$, and $(517,487)$ at $p=q=6$.
Independent replay reconstructs contact and $Q$ without a Padé solve.
Both have the actual nonzero bank value equal to the proved $K$.
These are first tests and do not improve the stronger finite exclusions
from the quotient construction.

The sign control at $(m,p,q)=(20,4,4)$ has margin 29, with a positive
but nonintegral root. The multiplier-five control has margin $-191$.
Their correct charts are $y=(a-2)x+\eta=2^dm$, including the
modulo-three chart restriction for $a=5$. Constant-depth control
cycles lie outside this growing tape and are not excluded.

| $m$ | $p=q$ | proved $K$ | primitive $H$ | $K-H$ |
|---:|---:|---:|---:|---:|
| 40 | 8 | 1557 | 1568 | -11 |
| 80 | 16 | 5117 | 5829 | -712 |
| 120 | 24 | 10656 | 13512 | -2856 |

Unbalanced degrees at $m=80$ improve $(p,q)=(8,8)$'s margin $-324$
to $-223$ at $(16,8)$; the opposite choice $(8,16)$ gives $-1402$.
No cofinal degree optimum follows from these tests.

A shared denominator of even degree $q$, numerator degrees $p=q-1$,
and $q/2$ further contact equations for each of $F_s,G_s$ removes
$T$ from the denominator coefficients. Combining the numerators
then gives degree at most $p+1$. At $(m,q)=(40,8),(80,16),(120,24)$,
the full margins are $-116,-692,-2019$. The singular constant-one
normalization at $q=4$ is repaired by the homogeneous integer kernel;
it gives margins $-176,-445,-826$ at $m=40,60,80$.

After rowwise primitive clearing, the diagonal $q=8,16,24$ systems
have largest cofactor sizes $380,2988,13185$ bits before common
content and $259,1594,4894$ bits afterwards. The parts of the common
content outside $2a$ have $1,1,66$ bits. For the corresponding shared
systems the primitive cofactor sizes are $105,599,1982$ bits and the
outside contents have $6,5,125$ bits. All coefficient gcds are already
paid in the displayed margins; an omitted gcd does not repair them.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The retained evidence]]
recomputes these contacts, primitive forms, complete cofactor content,
original-bank values and controls. Its four saved Padé coefficient
witnesses are independently replayed without solving the system.

## Exact remaining link

The generic Cramer estimate costs
$O(q(p+q)^2+qm)$ in coefficient logarithmic height. Evaluation adds
$O((p+q)m)$. For $p,q$ proportional to $m$ this is only a cubic
upper bound, insufficient for a positive quadratic value-height rate.
The missing input in the standard range is

$$\alpha(m-p)+qD(m-p)-\log_2\|Q_{m,p,q}\|_1\longrightarrow+\infty.
\tag{HEIGHT}$$

The norm must be that of the same fully primitive evaluated output. An
upper cofactor-height bound is one possible sufficient input; nonvanishing
is already proved by L3688. It is unknown here, not refuted by the finite negative
margins or by the fixed rational-degree theorem.

The common symbolic factor is proved by L3689; its residual ordinary
norm after specialization remains open. The reciprocal exception isolates
RECIP-3 as a different tested arithmetic continuation. The separate
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/fixed_window|source quotient-minimum route]]
also remains live. Neither route currently excludes the fixed tape.

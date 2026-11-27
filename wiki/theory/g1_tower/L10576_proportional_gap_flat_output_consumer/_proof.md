---
name: theory/g1_tower/L10576_proportional_gap_flat_output_consumer/_proof
desc: A nonzero integral scalar constant followed by a quadratic coefficient gap suffices at subquadratic input price; the uniform affine supplier remains open.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10576_proportional_gap_flat_output_consumer/_proof

***

## Conditional statement

Use the direct normalized sources and five descent equations of
[[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563]],
with $a=3$, $h\ge6$, $m=\lfloor18h/5\rfloor$,
$D=\lfloor h/6\rfloor$, and the notation $F_0,G_0$ of
[[theory/g1_tower/L10574_proportional_gap_real_first_pair/_index|L10574]].
Suppose, for unbounded $h$, integer tuples $U_\delta\in\mathbb Z[t][u]$
satisfy those five identities and

```text
F0(u)=C+u^g T(u), C in Z, C!=0, T in Q[u],
g>=epsilon h^2 for a fixed epsilon>0,
d=o(h^2), log2 H=o(h^2),                              (FLAT)
```

where $d$ bounds the input degree and $H$ is its total power-basis
coefficient one-norm. Then no positive integer realizes the entire
shortcut parity word $d_i=10+i$,
$g_i=\lceil3(11+i)/10\rceil$. This statement is conditional:
the existence and coefficient-price assertion in (FLAT) is open.

The constant is automatically integral because $P_\delta(0)=1$,
so $C=\pi\sum U_\delta(0)$. One cannot set $C=1$ by rational
rescaling and still claim integer inputs at the same price.

## Complete consumer proof

Choose $R=6/5$. The inequality $R2^{13/10}/3<1$ follows exactly from
$2^{23}<5^{10}$ and holds also for $a=5$. In the weighted field norm
of L10574, every coefficient monomial of $P_\delta$ has nonnegative
$q$ exponent and a product of selected $z_s$ factors. Each $z_s$ has
norm below $1/3$. Therefore the coefficient radial norm is at most
$(4/3)^{2h}$, by the elementary-symmetric expansion over $2h$ nodes.
The input and projection costs give

```text
||F0||_R <= 4H R^d (4/3)^(2h),
|F0(1)-C| <= 4H R^(d-g) (4/3)^(2h).                  (4)
```

Under (FLAT), the right side tends to zero. Since $|C|\ge1$,
$|F_0(1)|\ge1/2$ for sufficiently large $h$. The useful pair is
thus the zeroth Taylor pair; there is no extraction order or lower
numerator-jet condition to pay.

The real remainder theorem of L10574 at $j=0$ gives

```text
|F0(1) rho_infty-G0(1)| <= 2^(-tau_3 h^2+o(h^2)),
tau_3=(8597/900)(log2(3)-13/10)>0.                    (5)
```

The original common multiplier cancels in this ratio, but remains
fully paid in the integer pair

```text
(f,g0)=2a^Emax (F0(1),G0(1)).                         (6)
```

[[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|L10562 supplies the original normalization]], and
[[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|L10572 supplies its integer coefficient bounds and dyadic precision]].
At $j=0$ there is no binomial differentiation factor, so

```text
log2(|f|+|g0|) <= Emax log2(3)+log2 H+O(h)
                 = Emax log2(3)+o(h^2),
v2(f rho_2-g0) >= K_h,
K_h-Emax log2(3) = gamma_* h^2+O(h),
gamma_*=111761/9000-(4673/600)log2(3)>0.               (7)
```

Equivalently, the ordinary bound at order zero follows by multiplying
the coefficient one-norms of the sources by $H$; input degree itself
does not increase evaluation at $u=1$. Thus the relaxed subquadratic
degree and log-height assumptions in (FLAT) are legitimate.

For $\eta=1$, [[theory/g1_tower/L3682_proportional_gap_real_slope/_index|the real reset bound]]
puts $\rho_\infty$ in $(-1/2,0)$. By (4)-(5), $g_0/f$ tends to
that number. Hence $fM-g_0\ne0$ for any fixed positive integer $M$
at sufficiently large $h$. If this same $M$ realized every prefix,
then $M=\rho_2$ dyadically. Equation (7) would imply that the
nonzero integer $fM-g_0$ is divisible by $2^{K_h}$, while

```text
log2 |fM-g0| <= log2(|f|+|g0|)+log2 max(1,M)<K_h
```

eventually, a contradiction. The fixed integer hypothesis is used at
this step. No real bank is identified with $M$ and no family of finite
realizers is substituted. Dividing the complete scalar gcd cannot
weaken valuation minus ordinary log-height.

Negating $\eta$ negates the numerator and bank. The real bank is then
in $(0,1/2)$ and the same eventual separation applies to this tape.
The bounded-depth $3x-1$ cycle is outside (FLAT)'s increasing-depth
source family. At $a=5$ the analytic estimate holds but $\gamma_*<0$,
so this consumer gives no $5x+1$ exclusion. Its correct chart is
$2^dM\equiv\eta\pmod3$; the cyclic identities are $8=9-1$ and
$32=25+7$.

## Exact finite tests

At $h=6,a=3,d=14,g=36$, the evidence retains two entire integral
input tuples. It substitutes them into all five rational polynomial
descent identities, every coefficient-gap equation, both scalar outputs,
and the original dyadic bank.

| Quantity | First tuple | Second tuple |
| --- | ---: | ---: |
| $\deg F_0$ | 230 | 230 |
| Input coefficient one-norm bits | 438 | 437 |
| Nonzero constant bits | 421 | 426 |
| $E_{\max}$ | 508 | 508 |
| Primitive original-bank valuation | 814 | 812 |
| Primitive scalar pair one-norm bits | 1201 | 1208 |
| Valuation minus bit height | -387 | -396 |

For each tuple $\sum_{k\ge36}|[u^k]F_0|<|C|$ exactly, and the
first pair has opposite signs. The coarse uniform bound (4) is not
small enough in these finite cases; the exact coefficient sum proves
their real guard. Their dyadic margins remain negative.

At $h=12,a=3,d=120,g=144$, append the scalar coefficients of degrees
$0$ through $143$ to the five descent systems. The resulting matrix
has $5189$ rows and $14520$ columns, with rank $5189$ modulo
$1000000007$. Its rational row rank is therefore full. This proves
rational feasibility of the affine system with constant $1$ and the
other $143$ coefficients zero. Clearing denominators gives an integer
input with a nonzero constant, but the test gives no useful coefficient
price.

## Full finite integer constant image

The retained degree-$14$ kernel basis has $65$ rows and $1200$
columns. The evidence checks all five identities for every row. The
coefficient matrix has exactly $1135$ nonzero rows and that same rank
at the test prime, proving rational kernel dimension $65$. Exact column
Hermite reduction of the retained row basis reaches the identity in
$\mathbb Z^{65}$, proving that its row lattice is primitive.
Consequently these rows generate the entire integer kernel, not just
a finite-index search sublattice.

For each gap, an integer Hermite reduction with unimodular transform
computes the full subkernel of the coefficient-gap equations. The gcd
of the constant functional on that basis is the positive generator of
its image in $\mathbb Z$:

| Gap $g$ | Full flat-lattice rank | Constant generator bit length | Its $v_3$ |
| ---: | ---: | ---: | ---: |
| 1 | 65 | 29 | 16 |
| 18 | 51 | 50 | 17 |
| 36 | 34 | 54 | 19 |
| 54 | 16 | 66 | 23 |
| 72 | 0 | zero image | — |

For $g=1$ the generator is $10\cdot3^{16}$; for $g=36$ it is
the integer with hexadecimal expansion $2501571cd63848$.
The complete generators and necessary basis are retained with the
evidence. In particular $C=1$ is impossible in this actual finite
integer kernel. The $54$-bit image obstruction is much smaller than
the $437$- and $438$-bit input witnesses. An image divisor alone does
not bound the cost of a representative. Since $|C|\le2H$, it gives
only a finite lower bound on $H$ here. The zero lattice at $g=72$
does not refute a cofinal supplier at different orders and degrees.

## The precise remaining gap

The missing input is a source-specific integral affine estimate:
produce a nonzero-constant representative in the full flat lattice with
$g\ge\epsilon h^2$ and $d,\log_2H=o(h^2)$ for unbounded $h$.
The statement is not classified as strictly weaker than the tape target.

For the concrete choice $d=10h$, $g=h^2$, the number of variables $n$
and the coefficient-row bound $r$ satisfy

```text
n>=20(h+1)(10h+1)/3, r<=32h^2+50h+4,
n-2r >= (8h^2-80h-4)/3>0 for h>=11.
```

The row scaling of L10563 gives entries of logarithmic size $O(h)$,
including the additional scalar rows. Homogeneous box counting supplies
a nonzero flat-lattice input with $\log H=O(h)$, but its constant
may be zero. Every formal-null tuple from
[[theory/g1_tower/L10573_proportional_gap_formal_null_family/_index|L10573]]
that lies within the chosen degree domain still satisfies these equations.
The finite full-row-rank certificate supplies only rational escape.

Using the avoidance lemma of L10574 for a single constant functional
has rank gain $1$, giving only $\log H=O(h^3)$ by that estimate.
This cannot be generically repaired from a large nullity: impose
$x_{i+1}=Bx_i$ for $0\le i<r$, $B=2^h$, and add any number of
free coordinates. There are arbitrarily many unit kernel vectors,
yet $x_0\ne0$ forces $H\ge B^r=2^{h^3}$ when $r=h^2$.
This is a generic countermodel, not an actual source counterexample.

The next required estimate must use the source recurrences or affine
lattice geometry and pay both the constant-image divisor and coefficient
norm. The finite tests leave this approach open. The conditional
consumer is an author-recorded auxiliary result, not a proof of the tape
exclusion or of L527.

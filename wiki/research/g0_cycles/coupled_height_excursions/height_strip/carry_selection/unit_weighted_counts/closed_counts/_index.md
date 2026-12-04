---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts
desc: "Closed-source splices, trace and seam weights retain exact limits; joint contents split the forcing without supplying a half target."
tags: []
sources: []
created: 2026-10-27T19:49:07Z
updated: 2026-10-27T20:20:44Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/evidence/_index|evidence/]]: Exact complete splice cells, conductor controls, trace and seam weights, joint contents and endpoint collisions.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/seam_characters|seam_characters]]: Seam ratios telescope in both conductors; valuation and regularizer repairs leave the target count open, while joint contents retain a forcing-factor split.

***

The target and consumer are those of
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|the unit weighted-count sketch]].
A globally least nontrivial primitive positive ordinary unit source has
length $2t$, exponent total $2a$, nonconstant absolute half-height, and
$3^t<2^a<4^t$. Put $A=3^t$, $T=2^a$, $D=T-A$, $M=T+A$.
For a positive exponent word $w=(k_1,\ldots,k_n)$ write

$$
N(w)=\sum_{j=0}^{n-1}3^{n-1-j}2^{k_1+\cdots+k_j}.
$$

Let $W_{t,a}$ be all positive length-$t$ words of total $a$, and let
$\mathcal T_d=\{v\in W_{t,a}:D\mid dN(v)\}$.
The missing implication is that the same ordinary literal-unit source
forces $\mathcal T_1\ne\varnothing$. The consumer gives a positive
ordinary cycle of primitive period dividing $t$, avoiding one since
$a<2t$; global leastness then gives a contradiction. Thus this supplier
on globally least sources is equivalent to their absence. This is an
author strength argument, with no independent strict-strength ruling.

The constructions below are author-recorded research calculations.
They neither prove this supplier nor rule out all arithmetic weights.
Their finite evidence is in [evidence/main.py](evidence/main.py).

The [seam-character analysis](seam_characters.md) proves that adjacent
antiperiodic ratios telescope in both conductors, including after removing
conductor valuations. Its fixed-term regularizer leaves the target count
unknown. In contrast,
[[theory/g0_cycles/L2851_joint_seam_content_split/_index|L2851 retains integer arithmetic in the joint sum/difference contents]],
locating the two forcing factors up to explicit height contents. Neither
this necessary condition nor the character extensions construct a legal
periodic half word.

## Selected halves and their exact scope

At a balanced cut of an ordinary positive $3x+d$ cycle, write $x,y$ for
the antipodal values, $e,f\in W_{t,a}$ for its halves, and $U=x-y$.
The actual seams give $Ty=Ax+dN(e)$ and $Tx=Ay+dN(f)$. Hence the two
periodic half points are

$$
x_e=\frac{dN(e)}D=x-\frac{TU}D=y-\frac{AU}D,
\qquad
x_f=\frac{dN(f)}D=y+\frac{TU}D=x+\frac{AU}D.
$$

Since $x,y$ are integers and $\gcd(T,D)=1$, both reduced denominators
are $D/\gcd(D,U)$. A selected half is a target exactly when $D\mid U$.
The numerator extrema are

$$
N_{\min}=A-2^t,\qquad
N_{\max}=A/3+2^{a-t}(2A/3-2^t).
$$

Moving all excess exponent to the last or first letter gives these
extrema. Since $MU=-d(N(e)-N(f))$,

$$
|U|\le \frac{d(2^{a-t}-1)(2A/3-2^t)}M
 <\frac{d2^{a-t}}3.
$$

At unit forcing $U$ is nonzero and even on a primitive source. If
$D\ge2^{a-t}/3$, neither selected half can be a target. A supplier must
therefore allow a different word. These identities do not exclude a
source or improve the last-atom exclusion of L2846.

Balanced cuts are not automatic from nonconstant absolute height. The
forcing-59 word $(1,1,1,2,1,4)$ has half heights
$(-2,-1,-1,2,1,1)$ and no balanced cut. It is a changed-forcing control,
not a counterexample to a unit-specific balanced-cut theorem.
For all cuts the genuinely antiperiodic integer difference is

$$
\widehat U_i=2^{\max(-h_i,0)}x_i-2^{\max(h_i,0)}x_{i+t},
\qquad \widehat U_{i+t}=-\widehat U_i.
$$

The unnormalized expression $x_i-2^{h_i}x_{i+t}$ instead changes to
$-2^{-h_i}$ times itself at the antipodal cut.

## CRT splices and a false unit parity identity

Put $L=2TA$. Define the least positive representative $Z_d(u,v)<L$ by

$$
DZ_d(u,v)\equiv dN(u)\pmod{2T},\qquad
DZ_d(u,v)\equiv dN(v)\pmod A.
$$

The moduli are coprime and $D$ is a unit for both. These are exactly
the odd forward itinerary $u$ and the integral odd backward itinerary
$v$. Successive reduction modulo three proves backward integrality at
each step. At $d=1$, every integral inverse step from a positive odd
integer is positive. This positivity does not hold for general $d$:
at $(t,a,d)=(3,5,1729)$, $u=v=(1,1,3)$ and $Z=695$, the backward path
is $695,1277,275,-393$. The forward endpoint is 1613.

If $0<dN(v)<L$, congruence modulo $L$ gives

$$
DZ_d(v,v)<L\quad\Longleftrightarrow\quad
DZ_d(v,v)=dN(v)\quad\Longleftrightarrow\quad v\in\mathcal T_d.
$$

The size hypothesis always holds at $d=1$. For a balanced ordinary
unit source, $Dx=N(w)/M$ and the suffix-sum bound gives
$0<Dx/L<(T/M)(3/4)^t/2<1$. Therefore both source values are their
least CRT representatives and are sub-threshold. This uses actual full
closure and unit forcing. The converse needs both chained seams.

Let $\Sigma_d=\#\{(u,v)\in W_{t,a}^2:DZ_d(u,v)<L\}$.
Complete exact counts give:

| $(t,a,d)$ | $\#W$ | targets | sub diagonal | sub off diagonal | symmetric off-diagonal pairs | chained orientations | all balanced full roots |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $(3,5,1)$ | 6 | 0 | 0 | 8 | 1 | 0 | 0 |
| $(3,5,59)$ | 6 | 0 | 1 | 2 | 1 | 2 | 8 |
| $(4,7,1)$ | 20 | 0 | 0 | 10 | 0 | 0 | 0 |
| $(4,7,11)$ | 20 | 0 | 0 | 10 | 1 | 2 | 2 |
| $(4,7,19)$ | 20 | 0 | 0 | 7 | 0 | 0 | 0 |

The unit symmetric pair has words $(1,2,2),(3,1,1)$ and representatives
107,253; its first forward endpoint is 91, so it does not chain.
The forcing-59 diagonal $(2,2,1)$ has $59N=2183>L=1728$ and $Z=91$;
it is not a target. Its chained sub-threshold pair is 301,289.
The other balanced pairs 361,347; 353,355; and 481,463 lie outside the
threshold. Full forcing-59 counts are 36 rootings, only eight balanced,
and 30 with nonconstant absolute half-height. These domains differ.

The proposed unconditional identity
$\Sigma_1\equiv\#\mathcal T_1\pmod2$ is false:

| $(t,a)$ | $\#W$ | $\Sigma_1$ | $\#\mathcal T_1$ |
| --- | ---: | ---: | ---: |
| $(3,5)$ | 6 | 8 | 0 |
| $(4,7)$ | 20 | 10 | 0 |
| $(5,8)$ | 35 | 95 | 0 |
| $(5,9)$ | 70 | 15 | 0 |
| $(6,10)$ | 126 | 56 | 0 |
| $(6,11)$ | 252 | 48 | 0 |
| $(7,12)$ | 462 | 101 | 0 |
| $(7,13)$ | 924 | 142 | 0 |

This disproves the displayed identity, not a source-conditioned
supplier: these unit cells contain no ordinary full source.
Requiring both $F_u(Z(u,v))=Z(v,u)$ and $F_v(Z(v,u))=Z(u,v)$, where
$F_u(x)=(Ax+dN(u))/T$, recovers actual full closure. At unit forcing
the resulting count is exactly the balanced full-source count. Its
distinct paired words still supply no diagonal term. No universal
one-direction seam implication is used.

## What the residue and size tests do not rule out

Define $n_{c,b}=\#\{v:N(v)\equiv c\pmod D,N(v)\equiv b\pmod M\}$.
Since $N(ef)=AN(e)+TN(f)$, the balanced full count is

$$
\sum_b n_{0,b}^2+\sum_b\sum_{c\ne0}n_{c,b}n_{-c,b},
$$

whereas the half count is $\sum_b n_{0,b}$. An arbitrary nonnegative
array can have off-block mass and zero target block. But realizable word
histograms are constrained. In the cells $(3,5),(4,7)$ the numerator
ranges are $[19,49],[65,331]$, shorter than $DM=295,9823$, and the
residue-pair map is injective on the words. Thus no general prohibition
on residue-dependent arithmetic weights follows from this quadratic form.

At an oriented cut $h\ge0$, put $q=2^h$, $B=2^{a-t}$ and
$G=N(e)-qN(f)$. The extrema above, with half totals $a+h,a-h$, give

$$
N_{\min}-qN_{\max}(a-h)\le G\le N_{\max}(a+h)-qN_{\min}.
$$

Both endpoints lie strictly inside $(-qBM/3,qBM/3)$. For the upper
endpoint the positive difference is
$qB(T-A)/3+(q-1/3)A+q(B-1)2^t$; for the negative lower endpoint
$M>2A$ gives a difference greater than
$[2B(q-1)-q+3]A/3+(B-1)2^t>0$. Consequently

$$
|\widehat U_i|<d2^{a-t+|h_i|}/3.
$$

At unit forcing the ordinary difference is odd for $h\ne0$ and even
for $h=0$, and nonzero on a primitive source. The size inequality itself
also holds for rational word cycles. Complete control cells give:

| $(t,a,d)$ | $\gcd(d,D)$ | $\gcd(d,M)$ | balanced $|U|$ | full/half minimum cutoff | full roots | half targets |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| $(3,5,59)$ | 1 | 59 | 2,12,14,18 | 337 | 36 | 0 |
| $(4,7,11)$ | 1 | 11 | 4 | 30 | 8 | 0 |
| $(8,15,67)$ | 1 | 67 | 358 | 100 | 16 | 0 |
| $(12,23,191)$ | 191 | 1 | 382 | 246 | 24 | 0 |

After dividing values by $d$, the first three controls lack ordinary
$U$. The forcing-191 control has full $M$ and partial $D$, ordinary $U$
and nonordinary $S$. The rational unit controls W1016 and W2337 have
primitive totals $(20,32),(46,74)$, minima $54185/6487>8$ and
$255759507371/43295774645>5$, integral $U$ at every cut and nonordinary
$S$. They pass every displayed unit size bound but are outside the
ordinary source domain.

For minimum $m>0$ of a full positive cycle,
$2^{2a}\le(3+d/m)^{2t}$ is exactly the half-cell inequality after a
positive square root. Thus the integer cutoff
$\max\{z\ge0:(3z+d)^t\ge2^az^t\}$ is identical for full and half
cells. The exact half-window identity is

$$
\prod_{j=i}^{i+t-1}\left(1+\frac d{3x_j}\right)
=\frac TA\frac{q x_{i+t}}{x_i}=\frac TA(1-U/x_i).
$$

Replacing every value by a uniform minimum supplies no sharper bound.
This defeats that estimate, not every joint size-and-lattice argument.
No external convergence cutoff is assumed.

If $x>y$ at a balanced cut, the selected halves satisfy
$x_e<y<x<x_f$. Continuous interpolation supplies no legal word between
the source values. In the four forcing-59 balanced intervals no legal
rational half point lies inside. In the forcing-11 interval $(31,35)$
the only such points are $1463/47$ and $1573/47$, both nonordinary.

## Unit trace weights and their forcing response

Choose a finite set $V$ of positive odd integers containing all candidate
cycles in both fixed cells; numerator bounds make this possible. Let
$P(u)_{x,y}=u^k$ when $3x+1=2^ky$, and zero otherwise.
Then $[u^K]\operatorname{tr}P(u)^n$ counts rooted ordinary closed paths
of $n$ odd-map steps and total exponent $K$, including repeated periods.
The source and target remain different traces, without a balanced-cut
assumption.

With $b(x)=3+1/x$, $Q(u)_{x,y}=b(x)P(u)_{x,y}$ and
$X=\operatorname{diag}(x)$, the literal unit equation gives

$$
b(x)=2^ky/x,\qquad Q(u)=X^{-1}P(2u)X.
$$

Every state is odd, so the similarity is valid over
$\mathbb Z_{(2)}$, the rationals with odd denominator. In particular

$$
[u^K]\operatorname{tr}Q(u)^n
=2^K[u^K]\operatorname{tr}P(u)^n.
$$

The unit weight supplies exactly the constant clock factor. Basic
mod-two trace pairing, after this substitution and valid normalization,
returns the old parity relation. Dividing its modulus by an unproved
extra power of two is invalid.

On a primitive length-$2t$ source, put $\lambda=2^{2a}$. Its contribution
to the trace at length $2^rt$ is zero for $r=0$ and
$2t\lambda^{2^{r-1}}$ otherwise. Clock normalization gives
$0,2t,2t,\ldots$. For $r\ge2$ the successive weighted difference has
valuation $v_2(2t)+(2a)2^{r-2}\ge r$. All these congruences are compatible
with absence of a half loop in the source component.

The actual half-path products are
$\alpha=2^{a+h}y/x$, $\beta=2^{a-h}x/y$, with
$\alpha\beta=2^{2a}$. The off-diagonal two-state matrix $B$ therefore
has zero trace and

$$
\det(I-zB)=1-2^{2a}z^2=(1-2^az)(1+2^az).
$$

A positive eigenvalue or the first factor does not certify a target
loop. For unbalanced cuts the two edges carry clock monomials
$u^{a+h},u^{a-h}$; their product still has total $2a$.

To retain the actual values, vary the weights on the fixed unit graph:

$$
\Lambda_w(c)=\prod_i(3+c/x_i),\qquad
R(w)=\frac{\Lambda_w'(1)}{\Lambda_w(1)}
=\sum_i\frac1{3x_i+1}>0.
$$

For $c\ne1$ this is a weight probe, not an asserted $3x+c$ orbit.
Differentiation leaves graph support unchanged: the source component's
length-$t$ trace is identically zero, and its full trace is
$2t\Lambda_w(c)$. The normalized derivative at length $2^rt$ is
$2t\,2^{r-1}R(w)$ for $r\ge1$, with no half term.

Also, the coefficient of $s^j$ in $\Lambda_w(1+s)$ lies in
$2^{2t-j}\mathbb Z_{(2)}$, term by term, since $3+1/x_i$ is even and
$1/x_i$ is a unit. The identical argument works for odd-denominator
rational units, or over $\mathbb Z_2$. This bound does not distinguish
ordinary sources. For the normalized forcing-11 eight-cycle,
$R=82997303741/97266810550$ has valuation $-1$, although
$2^{14}R=\Lambda_w'(1)$ is two-adically integral.

Complete natural weighted full counts for the four changed-forcing
cells above are respectively 36864, 131072, 17179869184 and
1688849860263936, each exactly $2^{2a}$ times its root count; all half
counts are zero. The unit cells $(3,5),(4,7)$ are empty. On a $3x+d$
control the natural weight $3+d/x$ is the literal-unit weight of its
rational normalization $x/d$. The literal weight directly on the
unnormalized integers differs, but on any actual unit source the exact
similarity still forces cancellation. The empty unit rows are not the
reason for the failure.

The trace calculation exposes the component issue of L2133 with an
explicit unit weight. It does not prohibit a separate arithmetic
identity coupling realizable components. That missing identity remains
unknown.

## Endpoint compression fails

Canonical endpoints do not determine their half words. In $(t,a)=(6,10)$,
126 words have only 122 different canonical endpoints. For example:

```text
(1,3,1,1,1,3), N=1445:
595 -> 893 -> 335 -> 503 -> 755 -> 1133 -> 425
(2,3,1,1,2,1), N=2903:
593 -> 445 -> 167 -> 251 -> 377 -> 283 -> 425
```

Both starts are least positive itinerary representatives modulo 2048,
and both paths have total ten. Their numerator difference is $2\cdot3^6$.
The inverse-digit endpoint codes coincide, but the words do not. This
pair does not have complementary sum closure: $595+593\ne425+425$.
It refutes endpoint-only encoding, not L2831 or the full-source supplier.

## Remaining link and controls

Both ordinary conductors, the same connected positive source and the
actual exchanged seam remain essential. The trace formulation covers
unbalanced cuts but creates no cross-component target term. The
splice, size, order, derivative and encoding tests leave that term open.
No general impossibility of residue weights, joint estimates or arithmetic
word operations follows. No concrete replacement supplier is constructed.

For multiplier $m$ and forcing $d$, the natural product identity
$m+d/x=2^ky/x$ holds on every actual cycle. Exact native controls are
$3x-1$ through 5 and 17, totals $(2,3),(7,11)$; and $5x+1$ through
1,13,17, totals $(2,5),(3,7),(3,7)$. They lie outside the primitive
even-even source domain; repetitions lose primitivity. L1077 supplies
its specified padded-family target, whereas L1078 refutes a different
padding rule. Neither supplies arbitrary half-word coverage.

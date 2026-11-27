---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/arithmetic_selection
desc: |
  Exact continued-fraction and composition tests, reduced-clock factors,
  count-ratio counterexamples, and the remaining arithmetic selection gap.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/arithmetic_selection

***

The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/inverse_complements|one-run
complement interface]] leaves two separate obligations: selecting a sufficiently
small integer source cofactor, and decoding the entire proposed partner.
Write $Q=q^d$, $A=2^h$, $H=2^E$, $N=hu+E$, $X=2^N$, $Y=Q^u$.
At three-map depth at least 256,
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773]] forces
$z$ to be the least positive residue of $sY^{-1}\pmod H$, and bounds it by

$$Z=\frac{(H-1)Q^{u-1}(Q+AH)}{|X^2-Y^2|}.$$

The bank congruence, next binary digit and complete decoder still matter.
The constructions below neither supply nor uniformly exclude those inputs.

## Continued fractions retain an endpoint term

Among the two finite continued fractions of $Y/H$, choose the one whose
penultimate convergent $p/z$ has $Yz-Hp=s$. The determinant identity gives
the least inverse. If $a$ is the final partial quotient and $z'$ the
preceding denominator, with $z'=0$ for a two-term expansion, then

$$H=az+z',\qquad 0\le z'\le z,\qquad
\frac zH<\frac1C\ \Longleftrightarrow\ a+z'/z>C. \tag{1}$$

The exact next binary digit is $p$ odd. The weaker condition $a+1>C$
is necessary, but not sufficient. For $Y/H=9/4=[2;4]$ and $s=1$,
$z=1,z'=0$. Taking $C=3\sqrt2$ gives $a+1>C$ while $z/H>1/C$.
These parameters have $Q=3,h=1,u=2,E=2$ and satisfy the integer product
window $9<16\le16$. They refute the threshold equivalence, not the
integer-cycle theorem. Using $H/z$ keeps the endpoint exact.

The approximation error is $|Y/H-p/z|=1/(Hz)$. This identity alone is
not a finiteness theorem for moving $Y,H,p,z$. No general Ridout or
Subspace conclusion for that moving inverse problem is assumed here.

## Inverse products sometimes compose

If $Y_jz_j=s+H_jw_j$, exact expansion gives

$$Y_1Y_2(sz_1z_2)-s
 =H_1w_1+H_2w_2+sH_1H_2w_1w_2. \tag{2}$$

For odd $w_1,w_2$ and unequal $E_j$ with $H_j=2^{E_j}$, its valuation
is $\min(E_1,E_2)$. Without the oddness hypothesis this need not hold:
$Y_1=Y_2=3$, $H_1=4,H_2=8$, $z_1=z_2=3$ give defect 80, of
valuation four, whereas $E_1+v_2(w_1)=3$.

A universal prohibition on composition is also false. With
$Y_1=3,Y_2=3^5,H_1=4,H_2=8,z_1=z_2=3$, the product 9 is the inverse
of $3^6$ modulo 32. Even exact odd quotients can compose at equal clocks:
$Y_1=3,Y_2=3^{13},H_1=H_2=8,z_1=z_2=3$ have
$w_1=1,w_2=597871$ and product inverse 9 modulo 64. These are modular
examples, not integer-cycle constructions satisfying the product window.

There is a useful exact exclusion of pure repetition. If $E\ge2$ and
$Yz=s+2^Ew$ with $w$ odd, the candidate for $r$ repetitions is
$s^{r+1}z^r$. For $r\ge2$, lifting at $sYz\equiv1\pmod4$ gives

$$v_2\bigl(Y^rs^{r+1}z^r-s\bigr)=E+v_2(r)<rE. \tag{3}$$

Thus that product is not an inverse modulo $H^r$. Fresh corrections and
different factors remain outside (3).

## What the reduced clock factor requires

For a word of length $t$ and total clock $N$, put
$G=\gcd(N,dt)$, $N_0=N/G$, $k_0=dt/G$. The factor

$$F=|2^{N_0}-3^{k_0}|$$

divides $|2^N-3^{dt}|$, so integer closure requires $F\mid S$.
For the native sign, the product window and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's separation]]
give

$$k_0^{143/10}>\frac{d3^d\log2}{360},\qquad
F>\frac{3^{k_0}\log2}{360k_0^{133/10}}. \tag{4}$$

Indeed $0<N_0/k_0-\log_2 3<1/(d3^d\log2)$; apply L328 and then
$e^x-1>x$. At unbounded $d$, both $k_0$ and $F$ tend to infinity.
This does not say that a new factor occurs at every individual depth.

For negative three the corresponding valid bounds are

$$k_0^{143/10}>\frac{d(3^d-1)\log2}{360},\qquad
F>\frac{3^{k_0}\log2}{720k_0^{133/10}}.$$

The second uses $1-e^{-x}>x/2$ for $0<x<1$.

The bivariate polynomial $x^{N_0}-y^{k_0}$ cannot divide the positive
word numerator $S(x,y)=\sum_i x^{a_i}y^{d(t-1-i)}$: at $(1,1)$ the
former vanishes and the latter equals $t>0$. This is only bivariate
polynomial nondivisibility. It does not exclude arithmetic specialization,
changing parameters or signed combinations of numerators.

The specialization $y=x+1$ also excludes divisibility natively: $N_0>k_0$
gives a positive root of the denominator, where the numerator is positive.
The specialization $y=x^2-1$ requires $N_0<2k_0$ and then has such a
root at $x>1$. The native fixed point is an exception to that condition:
$N_0=2,k_0=1$ yields the constant denominator 1. These specializations
cannot justify a prohibition on every formal construction.

One exact growing-period obstruction concerns a single changed block.
Take $r\ge3$ equal-clock blocks with multipliers $X_0=2^{n_0}$ and
$Y_0=Q^{t_0}$. If all equal $B$ except one $B'$, put $D=S_{B'}-S_B$.
Cancellation of

$$\Psi=\frac{X_0^r-Y_0^r}{X_0-Y_0}$$

requires $\Psi\mid D$, since its coefficient in the total numerator is
a unit modulo $\Psi$. But
$|D|<S_{\max}<Y_0+X_0Y_0<\Psi$: bound each prefix by $X_0$ and the
remaining $Q$ powers by their geometric sum. Therefore $D=0$, and the
complete numerator decoder gives $B'=B$. Many coordinated changes are not
excluded. Cancelling $F$ or $\Psi$ alone also leaves all other factors and
their shared prime valuations to be checked against the full denominator.

## Small word-count ratios do not exclude cycles

At floor one the number of words at a clock is $W(t,N)=\binom{N-1}{t-1}$.
The negative-three fixed point repeated six times has $W=1$ and
$|\Delta|=665$, so $W/|\Delta|<1/256$. The following retained controls
also satisfy $256W<|\Delta|$ exactly:

| multiplier, toll | base word | repetitions | source |
| --- | --- | ---: | ---: |
| $3,+1$ | $(2)$ | 8192 | 1 |
| $5,+1$ | $(1,4)$ | 64 | 1 |
| $9,-1$ | $(3)$ | 20 | 1 |
| $181,+1$ | $(3,12)$ | 3 | 27 |

For the last row $W=1086008$ and $\Delta=22543761751$.
These are not new primitive cycles or growing-depth families.

In fact every positive-sign cycle has repetitions with ratio tending to
zero. If its clock is $X=2^N>Y=Q^t$, then

$$\frac{W(rt,rN)}{X^r-Y^r}
 =O(r^{-1/2})\bigl(1-(Y/X)^r\bigr)^{-1}\longrightarrow0.$$

The elementary binomial bound follows by induction from
$c_m=\binom{2m}{m}/4^m$,
$c_{m+1}/c_m=(2m+1)/(2m+2)$ and $c_m\le1/\sqrt{m+1}$; odd orders
follow from adjacent even orders. Thus an unrestricted count/modulus
calibration fails. Even a primitive-cycle calibration would need a separate
argument controlling arithmetic correlations; a small ratio is not absence.

## Finite tests and the actual missing input

`evidence/assets/arithmetic_clocks.json` retains 321 explicit clock/floor
inputs. They were proposed using 100-digit continued fractions and intermediate
convergents of $\log_2 q$ with denominator at most 100000, depth divisors
$1\le d\le16$, and floors in $\{1,2,3,4\}$. Every admitted product window
is checked by integer powers. No completeness claim about real continued
fractions beyond that proposal precision is made.

| system | inputs | inverse passes $Z$ | bank and next bit also pass | decoder passes |
| --- | ---: | ---: | ---: | ---: |
| native three | 229 | 1 | 1 | 1 |
| negative three | 44 | 4 | 3 | 3 |
| natural five | 48 | 2 | 2 | 2 |

The only native success is $d=h=u=1,N=2$. A negative-three near miss is
$Q=27,h=1,u=4,N=19,E=15$: the least inverse is $z=2799$, its next-bit
quotient is $(Yz+1)/H=45395$, but $(16z+1)\bmod25=10$ fails the bank
condition. The successes recover the retained $(1,2)$, $(3)$, $(1,4)$
and $(1,1,5)$ control words. These finite failures do not refute the
universal convergent-clock selection problem.

A second exact test uses short relations. For
$D=|2^N-Q^t|$ and $g=\gcd(D,|2^\ell-Q^j|)$, elimination gives

$$g\mid 2^{|Nj-\ell t|}-1\quad\text{if }Nj\ne\ell t. \tag{5}$$

Both bases are units modulo $g$. Proportional shorter clocks give no bound
from (5). For each sign/base pair $(3,1),(3,-1),(5,1)$ and $2\le d\le6$,
take at most the first eight admitted nearest signed clocks with
$2\le t\le256$. Use $1\le j<t$ and both adjacent binary exponents of
$Q^j$, taking the least common multiple of the resulting gcds.
None of the 115 clocks has its full denominator covered. The covered
logarithmic fraction ranges from zero to about $0.656$, with median about
$0.0200$. These are descriptive logarithms of exact divisors; the checks
of divisibility and full coverage are integer comparisons. At native
$Q=27,t=18,N=86$ the reduced-clock factor is fully covered, so a blanket
claim that these relations always cover only tiny factors would also fail.

Factor coverage does not cancel the numerator. The missing input is a
structural choice of all floor-safe prefixes that cancels every required
factor, with its valuations and residual cofactor, at unbounded depth.
The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/norm_repairs|norm
repairs]] test a different mechanism for selecting the same integer data.
The supplier and its full decoder remain open. All proofs and checks here
are author-recorded; the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|evidence
page]] gives complete finite domains and rerun commands.

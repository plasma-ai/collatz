---
name: research/g0_cycles/global_large_reversal_returns
desc: "Coupled ordinary returns at constant half-height: family exclusions, signed-sum lattice reductions, and the unresolved global integer return."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-27T02:23:44Z
---

# research/g0_cycles/global_large_reversal_returns

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/global_large_reversal_returns/arithmetic_obstructions|arithmetic_obstructions]]: Exact failures of automatic compensation and a rational large-minimum family; the surviving ordinary sum-integrality gap.

[[research/g0_cycles/global_large_reversal_returns/evidence/_index|evidence/]]: Exact executable author evidence for L2056--L2062 and the arithmetic obstruction witnesses.

[[research/g0_cycles/global_large_reversal_returns/joint_conductors/_index|joint_conductors/]]: Joint ordinary-source conductors: exact return correction, fixed-word projective rigidity, and the open varying-itinerary coupling.

[[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|signed_sum_lattice/]]: Signed ordinary sums, exact local cost failures, and conditional finite-lattice control of complete reversal returns.

[[research/g0_cycles/global_large_reversal_returns/winding_order/_index|winding_order/]]: Two simultaneous winding divisors, the unequal-order integer control, and the remaining unit-source return gap.

***

The target is to exclude a positive ordinary-integer source whose cyclic
half-period discrepancies have constant nonzero magnitude. It supplies one
case of the cycle-exclusion sketch, not the full cycle pillar. Its strength
relative to that pillar has not been independently established. The complete
constant-height supplier remains open.

The held reduction using this supplier and the changing-height case concerns
a globally least primitive countercycle whose number of odd phases and
exponent total are both even. Primitive sources with odd gcd, including
coprime totals, remain outside until a bridge to that restricted class is
proved. No converse from this restricted exclusion to L526 is asserted.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/twisted_differences|The twisted-difference sketch]]
explains why difference closure alone is insufficient.
[[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|L1084 excludes closure using only small crossing seeds]],
but a large positive reversal output remains to be paid for. This approach
retains both ordinary source values throughout that return.

## Failure log to read first

| Proposed link | Standing and exact obstruction | Needed repair |
|---|---|---|
| Every complete local large-output segment decreases the smaller value | False: at $H=5$, output $543$ to $-1097$ over 19 steps with total 29 sends $Y=906510847$ to $1962487859$ | Global closure and arithmetic of one source |
| Rational closure and a positive minimum give descent | False: the height-3 word below closes with all phases above 19 | Ordinary integrality, not a rational minimum |
| A fixed positive exponential envelope margin works for every odd count | False on the geometric family below | Actual numerators and conductor arithmetic |
| Actual digits, exact conductors and values above one force some normalized difference below one | False by L2054: all differences exceed 32 and all phases exceed $10^{17}$ | A divisibility contradiction |
| Integral normalized differences leave an independent inverse congruence | False as an independence claim: L2051 proves it automatic | Exclude integrality of the normalized difference itself |
| Mechanical coprimality extends to all binary block totals | False: $57+(0,0,0,1,1,0,1)$ at $n=36$ gives gcd 7 | Bound the divisor instead of asserting it is one |
| Lower-height reconstruction always gives a smaller integer source | Unproved; requires $2^h=2^H\pmod\delta$ | A reason for a smaller admissible height; forcing 59 has none |
| Arbitrary one-anchor offsets are positive | False on $(1,2,1^8,4,4,4)$ at $H=3$ | Terminal rational references with their exact residue cost |
| Integral difference closure and all digital clocks force $a\ge2t$ | False on the height-31 loop, where $a=2t-116$ | Ordinary sum integrality |
| The weighted actual-root cancellation cost is automatically small | False at $H=5,n=20,m=33$ | Exact gcd control or integer digit compensation |
| The equal-denominator digit quotient survives unequal denominators | False: remainder $47128960$ modulo $68024448$ | A compensation of the baseline determinant |
| Positive rational minima and all clock magnitudes suffice | False at $H=37,t=4591,a=7277$ | Exact integer residues; the retained example fails them |
| Every positive integer difference entry is rejected or strictly descends | False: the height-31 loop has entry $1\mapsto1$ | Signed ordinary-return control after entry |
| Each integer entry block pays its letter cost by a fixed endpoint power $0,1,2$ | False: L2065 gives local ordinary integer witnesses at heights 11 and 47 | Reachability or a different global potential |
| A finite projection modulo powers of two and three restores the cost potential | False: L2067 has a locally liftable negative-cost cycle | Actual integer values and global closure |
| Fixed-return winding divisibility settles arbitrary winding choices | Unproved: its divisor changes with the remaining word | Simultaneous component control |
| The product of two normal-run defects controls unequal runs | False for the non-unit ordinary integer cycle of L2070, through a numerator cancellation at 19 | Actual cyclic-order elimination together with unit-forcing restrictions |
| Finite ordinary-value residues and common positive lifts recover exact closure | False as a sufficient substitute by L2071; odd repetitions close modulo every fixed modulus while endpoints descend | Actual bounded values, a global minimum, or the unbounded divisor |
| An independent minus shadow reaches the dangerous seed event | False by L2072; the common clock ends first | A joint invariant retaining the high and low parts |


The [arithmetic obstruction page](arithmetic_obstructions.md) gives the exact witnesses and tested repairs. No local or rational witness refutes the ordinary-integer target.
The [[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|signed-sum lattice sketch]]
retains the global repair, the local cost counterexamples and its complete
forcing-59 component test.
The [[research/g0_cycles/global_large_reversal_returns/winding_order/_index|winding-order analysis]]
extends the divisor to two grouped counts and a symmetric two-run family,
and retains the exact unequal-run and shadow obstructions.

The
[[research/g0_cycles/global_large_reversal_returns/joint_conductors/_index|joint-conductor analysis]]
separates automatic denominator clearing from ordinary integrality,
retains the signed correction on arbitrary odd returns, and proves an
exact projective period theorem for each fixed exponent itinerary.
The uniform coupling as the primitive itinerary varies remains open.

## Exact returns and the arithmetic gap

Write $B=2^H$, $b=3^{v_3(B-1)}$, $c=(B-1)/b$,
$S=X+BY$ and $X=BY+bW$. At a normal edge with normalized exponent $\alpha$,

$$Y'=(3Y+1)/2^\alpha,\qquad W'=(3W-c)/2^\alpha.$$

At a reversal the second rule changes sign and
$Y'=(3Y+1)/2^\alpha-bW'/B$.
For a block from reversal output $r$ to the next output $s$, with length $n$,
total $A$, actual numerator $R$ and $\mu=3^n/2^A$,

$$cR=3^n r+2^A s,\qquad
Y'=\mu Y+\frac{\mu r+s/B}{c}. \tag{1}$$

This permits every size and sign of output. At a minimum returned $Y$, it
gives only $(1-\mu)Y\le(\mu r+s/B)/c$.
For a complete normalized half-period beginning at phase $i$, let the
reversal outputs $r_j$ occur at relative times $q_j\in(0,t]$, and let
$A_q$ be the exponent sum through time $q$. Put
$\Omega_i=\sum_j3^{t-q_j}2^{A_{q_j}}r_j$ and $D=2^a-3^t$.
Affine composition, using the sum and signed-difference rules, gives

$$Y_i=\frac{(B+1)\Omega_i-BD W_i}{BcD}. \tag{2}$$

[[theory/g0_cycles/L2051_constant_height_integer_difference_return/evidence/_index|The complete-return evidence]]
checks these identities at every phase of 391 fixed rational words.
The more useful paired block form, proved in
[[theory/g0_cycles/L2051_constant_height_integer_difference_return/_index|L2051]], is

$$2^{A_i-H}X_{i+1}=3^{n_i}Y_i+R_i,\qquad
2^{A_i+H}Y_{i+1}=3^{n_i}X_i+R_i. \tag{3}$$

Set $M=2^a+3^t$, $g=\gcd(D,B+1)$, $p=\gcd(M,B-1)$, $G=gp$,
$L=(B^2-1)/G$ and $\zeta_i=(X_i-Y_i)/(L2^{A_i-H})$. Then

$$2^{A_i+A_{i+1}}\zeta_{i+1}
 =3^{n_{i-1}+n_i}\zeta_{i-1}+GR_i, \tag{4}$$
$$Y_i=\frac{3^{n_{i-1}}\zeta_{i-1}+2^{A_i-H}\zeta_i}{G}. \tag{5}$$

All $\zeta_i>0$. One integral $\zeta_i$ is equivalent to full ordinary
source integrality, and the reduced denominators are equal. In that case all
$\zeta_i$ are odd positive integers prime to 3. The inverse congruence in
(5) follows automatically from the odd reversal parity and both conductor
relations. It is not an additional unused constraint.

Define $p_i=3^{n_{i-1}+n_i}/2^{A_i+A_{i+1}}$,
$f_i=GR_i/2^{A_i+A_{i+1}}$, $\beta=3^{2t}/2^{2a}<1$ and
$i_q=j+1+2q\pmod k$. The exact full return is

$$\zeta_j=\frac{N_j}{1-\beta},\qquad
N_j=\sum_{q<k}f_{i_q}\prod_{\ell>q}p_{i_\ell}. \tag{6}$$

An integer contradiction would follow from $\min_jN_j<1-\beta$.
This inequality is false on positive rational actual-word sources in general.
Under ordinary integrality it is unproved for the residual class; another
divisibility contradiction could replace it.

## Held links and remaining scope

1. [[theory/g0_cycles/L2050_constant_height_one_reversal_exclusion/_index|L2050 excludes one reversal per half period]]
   at every height, using both conductors and $a<2t$ from source integrality.
2. [[theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion/_index|L2052 excludes three and five reversals]]
   using an analytic three-row bound and a complete exact five-row certificate.
3. [[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|L1082 excludes heights one through twenty]]
   uniformly in count; no extension of its scope is assumed.
4. [[theory/g0_cycles/L2053_balanced_block_source_exclusion/_index|L2053 excludes mechanical equal-length all-one-prefix blocks]]
   for every odd count, by rotation divisibility.
5. [[theory/g0_cycles/L2056_constant_height_one_run_exclusion/_index|L2056 excludes one normal ones-run per block]],
   wherever that run occurs. [[theory/g0_cycles/L2058_constant_height_mixed_motif_exclusion/_index|L2058 excludes mixed repetitions of the three negative integer-cycle motifs]] at $H\ge5$.
6. [[theory/g0_cycles/L2059_actual_root_rotation_divisor/_index|L2059 cancels degree at the actual arithmetic root]]
   and excludes nonconstant totals with a common normal prefix when every block contracts.
   [[theory/g0_cycles/L2060_constant_height_integral_residue_trap/_index|L2060 extends the arithmetic through a common residue trap]],
   covering $9^n\le2^{2m+n}$ and every common prefix with two separated ones-runs and nonconstant totals.
7. [[theory/g0_cycles/L2061_constant_height_digit_compensation/_index|L2061 excludes small numerator-digit alphabets with equal denominators]]
   at arbitrary count and cyclic order. Its unchanged quotient fails for unequal denominators.
8. [[theory/g0_cycles/L2062_constant_height_positive_integer_entry/_index|L2062 supplies terminal-shadow residue restrictions and a unique positive integer entry per block]].
   It can reject whole arbitrary-count alphabets; it does not control the ordinary sum after a surviving entry.
9. [[theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction/_index|L2063 reduces a finite contracting difference component to a finite ordinary lattice graph]],
   keeping all normal windings and both signs of reversal output.
   [[theory/g0_cycles/L2064_constant_height_fixed_winding_divisor/_index|L2064 bounds repetitions of one normal winding when the remaining odd return is fixed]].
   Neither proves its needed component hypotheses uniformly across heights.
10. [[theory/g0_cycles/L2068_constant_height_grouped_winding_divisor/_index|L2068 bounds two grouped winding counts]],
    and [[theory/g0_cycles/L2069_constant_height_two_run_divisor/_index|L2069 handles two equal normal runs in their actual order]].
    Their complete first tests use non-unit forcing and do not enlarge height coverage.
    [[theory/g0_cycles/L2070_constant_height_order_free_divisor/_index|The tested unequal-run extension is false]].
11. **Open:** exclude every remaining integral actual-word source through its complete signed ordinary return.
   The earlier independent bounds here leave $H\ge21$ and odd $k\ge7$;
   the joint residual guards from L2001, L2002, L2004 and L2007 narrow their scoped complement to
   $H\ge37$, $H\notin\{39,43\}$, and odd $k\ge19$.
   Their qualifications and gcd scopes are not enlarged here.

The tails consume
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's logarithm bound]]
with its qualification: the normalization is independently reviewed, while
Rhin's published source proof is not verified in the corpus. All the family results
above are author-recorded, tier 0; the new digital and residue criteria do not consume the logarithm bound.

## The two failures of a size-only argument

For $r=\log_2 3$ and odd $k$, put

$$q=\frac{r-1}{r^k-1},\quad x_i=qr^i,\quad
y_0=x_0+r-1,\quad y_i=x_i\ (i>0),\quad h=0.$$

Here $\sum x=1$, $\sum y=r$. Every logarithmic gain in (6)'s relaxed
envelope is zero, and the inhomogeneous exponent at block $i$ is $-x_i$.
Thus the best row margin is $-q\to0$. Scaling and rounding lengths with
fixed positive $H$ approaches this boundary; merely excluding $h=0$ does
not give a count-independent margin. A larger fixed-count selector census
does not resolve this limitation.

[[theory/g0_cycles/L2054_constant_height_rational_size_obstruction/_index|L2054 gives the stronger actual-digit counterexample]]:
$H=21,n=36,k=776043561,a=44279997952$, mechanical totals 57 or 58,
and block numerator $3^{36}-2^{36}$. It has $G=43$, every $\zeta_i>32$
and every source phase above $10^{17}$. Its sum conductor nevertheless
fails by the mechanical rotation lemma. That arithmetic is precisely what
the successful balanced-family repair adds.

A smaller closed rational guard is
$\alpha=(1^7,4,1,4,1,4,2,1^4)$, with reversals after indices $7,9,11$,
$H=3,t=17,a=27,D=5077565,M=263357891$. Every source phase exceeds 19;
its minimum returned $Y$ is followed by a larger value. The distinct local
integer guard $(213,35)\to(5,53)$ has exponents $(7,1)$ and, after
relabeling, $W=-67\to13$, $Y=35\to5$. Its next exponents break constant
height. Neither is a global integer source.

The height-31 word of
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|L1083 refutes uniform plus-conductor exclusion]],
but it has $k=1,t=11545611,a=23091106,g=1,p=2^{31}-1$ and a reconstructed
ordinary value below one. L2051's guard replays the entire difference path
in constant memory and checks the latter inequality exactly. L2050 excludes
a full ordinary source while leaving the difference-graph counterexample valid.
L2002's complete height-31 classification, together with L1084, already
excludes its arbitrary-count ordinary complement because every reversal
output is the small seed one. The short count and lattice certificates on
the signed-sum page recheck that held coverage; they do not add a new height.

## Actual-root arithmetic and unequal-block compensation

For equal lengths and binary totals $A_i=m+b_i$, let $N=3^n$,
$R=3^n-2^n$, $h=\sum b_i$, $s_j=\sum_{i<j}b_i$,
$Q(X)=\sum_j2^{s_j}X^{k-1-j}$ and
$\Omega=\operatorname{oddpart}|\operatorname{Res}(X^k-2^h,Q)|$.
[[theory/g0_cycles/L2055_sparse_block_resultant_bound/_index|L2055 proves the resultant divisor bound]]
and sufficient exclusion test

$$\frac{2^{mk+h}-N^k}{\gcd(2^{mk+h}-N^k,\Omega)}>(B+1)R. \tag{7}$$

The four exact first tests include common divisors 7, 71 and 1595, all
excluded by (7), and a mechanical control with divisor one.
The bound $\Omega^2\le k^k2^{2kw}$, where $w$ is prefix discrepancy width,
does not yet force (7) for unbounded count and discrepancy.

A direct unequal-block test uses $H=21$, $k=7,9,15$, initial length 64 or
128, $n_{i+1}=\operatorname{nearest}(rn_i-H)$ and
$a=\lceil r\sum n_i\rceil$. Set $A_i=n_i+H$ for $i>0$ and place all
remaining total in block zero, at either its first or last letter. All twelve
exact words have some $\zeta<1$. On their 118 all-one prefixes, the test checks

$$3^{n_i}(Y_i+1)=2^{n_i}(2^{A_i-H-n_i}X_{i+1}+1).$$

An integer source would make $(Y_i+1)/2^{n_i}$ positive integral: even
when $A_i=n_i+H$, odd otherwise. Each tested word has one such quotient
below one. Both placements have at most one normal ones-run per block, so L2056 excludes their whole family. The twelve calculations check the quotient identities; they are not the source of that uniform conclusion.

L2059 replaces the resultant norm by degree cancellation at the actual
arithmetic root. For a fixed repeated defect core, the resulting integer
divisor bound is independent of zero padding. L2060 repairs part of the
expanding complement through a common residue, and L2061 handles small
unequal-numerator alphabets with a common denominator. The
[obstruction page](arithmetic_obstructions.md) gives the exact failures of
extending these repairs automatically to unequal blocks.

The remaining complete-return gap can be stated without an artificial
inverse congruence. Use the unscaled difference $U=X-BY$, $c_0=B-1$,
$\lambda_i=3^{n_i}/2^{A_i}$, $\beta=\prod_i\lambda_i<1$ and
$Z_i=Y_i+U_i/c_0$. Direct elimination gives

$$Z_{i+1}=\lambda_iZ_i+\frac{B+1}{Bc_0}U_{i+1},$$
$$(1-\beta)(c_0Y_0+U_0)
 =\frac{B+1}{B}\sum_{j=1}^kU_j\prod_{\ell=j}^{k-1}\lambda_\ell. \tag{8}$$

L2062 forces a positive integer edge $u\mapsto v$ with
$c_0R=3^n u+2^A v$ and a unique candidate input modulo $2^A$.
If an ordinary minimum lies on that edge and $\lambda<1$, then
$Y\le(\lambda Bu+v)/(Bc_0(1-\lambda))$. No argument places the
minimum there, controls an expanding edge, or bounds the later negative
excursions in (8) strongly enough. The height-31 entry $u=v=1$ passes
the difference test and fails ordinary sum integrality.

The positive coordinate $F=(B-1)S/(B+1)+U=2B(X-Y)/(B+1)$ gives the
exact block rule $F_{i+1}=\lambda_iF_i+2U_{i+1}$. Normal edges have no
additive term. At an integer difference vertex $u$, ordinary sources occupy
the lattice $F=2B((B-1)Y+u)/(B+1)$ with positive odd $Y$. L2063 and L2064
use this lattice to control all periods in a finite contracting component
and all counts of a fixed normal winding, respectively. A complete
forcing-59 component test retains its known integer cycle, including
large positive outputs, positive normal edges and a negative reversal.

The broken link remains **unbounded sum-integrality control after an
admissible positive integer difference entry**. The tested replacement
requires an actual unit-forcing large-output component with exact winding
data, followed by uniform control of component reachability, cycle gains
and ordinary lattice cycles. These hypotheses and the direct unequal-block
sum-divisor contradiction remain open. The
[[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|complete conditional sketch and first tests]]
state the scope and remaining gaps.

## Literature and controls

[[../library/lagarias_1990_rational_cycles/_index|Lagarias's rational-cycle framework]]
provides the context for word fixed points and denominator clearing.
[[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|Halbeisen and Hungerbühler's word-bound framework]]
motivates separating rational size bounds from source integrality. No general
integer exclusion is imported from either; the affine formulas here are derived
directly.

For multiplier $m$ and forcing $d$, the literal formula is
$x'=m^Kx/2^A+d\rho_m(w)/2^A$, so closure requires
$x=d\rho_m(w)/(2^A-m^K)$. L2050's evidence re-derives it on the $3x-1$
cycles through 5 and 17, the $5x+1$ cycles through 13 and 17, and negative
$3x+1$ cycles through $-1,-5,-17$. Positive forcing 59 and 337 provide
constant-height integer controls too. The exclusions use literal forcing
one and the integer-source bound $x\ge1$; they do not exclude those controls.
The signed-sum evidence also checks $5x+1$ through 1. All named $3x-1$,
$5x+1$ and negative $3x+1$ controls have coprime primitive length and
exponent total, so they test the formulas but pass an even-even-only
argument vacuously. The forcing-59 cycle through 133 has primitive totals
$(6,10)$ and constant height two, and survives the lattice reduction.

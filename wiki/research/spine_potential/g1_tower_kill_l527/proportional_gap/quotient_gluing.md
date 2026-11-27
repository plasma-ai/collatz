---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing
desc: Exact quotient volumes, two A-null minimum bands and paid mixed-source congruences isolate the open integral interpolation bound for the A-lift cosets.
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T22:41:11Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing

***

## Target, construction and remaining implication

The target remains the one shortcut tape d_i=10+i,
g_i=ceil(3(11+i)/10). Its exclusion would settle one necessary calibration
of the X_(1/10) leg, not all such words or L527. All closed statements below
are author-recorded, tier0. There is no whole-tape proof or independent grade.

The construction retains one dyadic bank rho from
[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650's original-bank reset]],
represented as pi(X) over F=Q(t), t^20=2, by
[[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663's twenty-character field representation]].
The exact existing path to that reset is also recorded in the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/_index|fixed-tape overview]].

1. **Held:** use asymmetric node products H_delta with two truncation cutoffs
   m-delta and m+delta, degree2h. Their exact field remainder, full multiplier
   denominators and complete ordinary coordinate norm are
   [[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693's value and height formulas]].
2. **Held:** impose the five rational descent equations on the actual safely
   scaled integral forms. With k windows the input lattice Y has rank20k-5,
   and the full three-source null lattice K has rank20k-60. The quotient has
   rank55. Increasing k adds explicit null directions; dimension alone does
   not reduce the effective descent cost.
3. **Held:** choose m=floor(18h/5), D=floor(h/6), delta=-D,...,D+1.
   Local four-window relations give integer lifts from Y/K with cost kappa,
   where log2 kappa<=(37/120)log2(3)h^2+O(h+log h).
   [[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 proves the lifting theorem and exact quotient metric]].
4. **Open [Q55]:** prove log2 lambda55(Y/K)<=(8/15+o(1))h^2 in that same
   metric. This is the precise supplier
   [[theory/g1_tower/L3697_proportional_gap_macroscopic_quotient_bound/_index|L3697]].
   A sufficient decomposition would bound log2 covol(Y/K) by
   (88/3+o(1))h^2 and its last-minimum excess over the mean logarithmic
   covolume length by o(h^2).
   [[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_index|L3699 proves the covolume bound]],
   with coefficient (53/3)log2(3)<88/3. [[theory/g1_tower/L10546_proportional_gap_quotient_layers/_index|L10546 gives the matching lower bound and exact quotient layers]]. The shape estimate remains open.
   This decomposition is sufficient, not equivalent: the rank55 diagonal
   lattice diag(1,...,1,2^(h^2/2)) satisfies Q55 and COV, while its
   last-minimum excess over the mean is 27h^2/55.
5. **Held conditional implication:** Q55 would give a full rational span of
   actual outputs, hence two independent affine integer polynomials. Their
   complete primitive value-minus-height margins would exceed
   (41/9000+o(1))h^2. For one fixed positive integer M=rho, one output is
   nonzero at M, contradicting its ordinary integer size. L3695 pays every
   input coordinate, both output coefficients and all gcd division.

This supplier would also exclude rational rho. Its strength relative to the
positive-integer target has no strict-weakness ruling. The independent-pair
problem for the odd-saturated *output-coordinate* lattice remains
[[theory/g1_tower/L3683_proportional_gap_second_minimum/_index|L3683's irrationality-equivalent obligation]];
no shape bound for that lattice has been imported into the source quotient.

## Descent on the tested power subfields

The five actual projection equations can be restricted to the power bases
of Q(t^d), d dividing20. Exact rational matrix ranks give:

| power subfield | degree | dimension of intersection with K5 | phases in the direct two-source split |
| --- | ---: | ---: | ---: |
| Q(t^10) | 2 | 2 | 20 |
| Q(t^5) | 4 | 2 | 10 |
| Q(t^4) | 5 | 1 | 4 |
| Q(t^2) | 10 | 6 | 4 |
| F | 20 | 15 | 2 |

For the last column put n=pj+ell in each theta series. Its new base and
argument are in Q(t^d) if d divides26p^2 and
26p*ell+13p^2+b*p for every0<=ell<p and b in{282,262}; the direct
decomposition then has2p phases. The displayed choices are checked with
these exact divisibilities. This is a count for this decomposition, not a
minimal source-count theorem. Among these power subfields only Q and
Q(t^10) are contained in K5. The calculation does not classify every
subfield of F and proves no universal descent dichotomy. The current
argument uses the five equations themselves.

## Why sublinear spread does not give this certificate

For m/h tending to c>=2 and D=o(h),
[[theory/g1_tower/L3694_proportional_gap_sublinear_window_barrier/_index|L3694 bounds the largest input minimum from below]],
relative to the rational finite-place Subspace Theorem already used in
[[theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_index|L3680's source-ideal estimate]].
Writing alpha=log2(3), its leading lower bound is
b(c)=alpha(2c-1)/11. The safe field surplus Delta(c,0) satisfies

```text
Delta(c,0)-b(c)<(-187c^2+1336c-2758)/1320<0.
```

Thus the safe full-spanning-set certificate fails cofinally at sublinear
spread. This does not bound actual selected output margins. For primitive
field forms it retains log2 G_h, where G_h is the lcm of the separate full
coordinate contents. A quadratic contribution from G_h could reopen that
certificate. Its subquadratic growth has not been proved; the common source
ideal of L3680 is a different object.

The exact scan at h=8,12,16,20,24,32,40,60, m=ceil(7h/2),
D=max(2,floor(3h/20)), delta=-D,...,D+1 gives lcm bit lengths
1,1,1,3,3,3,11,15. At h60, G_h=30875. This refutes setting all contents to
one and supplies no asymptotic estimate.

## The exact metric and its finite tests

Use the first three safely scaled source triples as an F-basis. Let C be
the rational 20k-by60 matrix of all input coordinates, M=dC its full integer
clearing, B a row HNF basis of its integral image, and M=ZB. The five
descent constraints on B give a matrix D_B; let R be a basis of its saturated
rank55 kernel. If W repeats each bit-length weight twenty times, the exact
Gram matrix is

```text
G_Q=R(Z^T W^(-2)Z)^(-1)R^T.
```

This metric minimizes the original weighted input norm. A reduction in a
different norm on source coordinates would not prove Q55.

The independently derived determinant/image-index formula in L3695 gives
the following rounded descriptive logarithms. The calculations use exact
integer determinants and indices before taking logarithms.

| h | log2 covol(Q) | necessary logarithmic input lower bound | safe uniform input budget |
| ---: | ---: | ---: | ---: |
| 6 | 2877.65628 | 49.16006 | — |
| 12 | 7529.74561 | 133.45102 | — |
| 18 | 13924.68102 | 249.51505 | — |
| 24 | 22644.87088 | 407.90300 | — |
| 30 | 33470.53057 | 604.60166 | 652 |
| 36 | 45843.16597 | 829.44747 | 905 |
| 48 | 77086.80166 | 1397.33229 | 1536 |

The lower bound is log2(covol Q)/55-log2(20k)/2; it is necessary only.
A determinant-one lattice with diagonal basis 2^(-54J),2^J,...,2^J has an
arbitrarily large last minimum. Covolume alone therefore cannot close Q55.

The retained quotient implementation proposes unimodular changes using a
scaled Gram matrix rounded to512bits, plus55 times the identity. The
rounding error has operator norm at most55/2, so the proposal is positive
definite. Every transformation is checked exactly, and every reported
length and final certificate uses the original rational Gram matrix.
The pass cap is an explicit parameter; the optional h36 replay allows
seventy passes and stops on a positive exact certificate. A narrow range of
returned lengths is not an acceptance condition.

At h6 and h12 the returned log-length ranges are
53.87914--54.30291 and138.22029--138.74573. A six-pass h36 reduction
returns1140.05459--1140.68659 and a failed certificate-236. That output
is unconverged and gives no lower bound on lambda55. At h36, continuing
the same exact-metric reduction reaches log-lengths901.96141--902.71558.
The saturated local relation cover has log2 kappa<891.36754, and the
complete integer input bound has903bits. The fully paid certificate is
V=18324, height bound18322, margin+2. This certifies a finite useful pair
via L3695's rank and lifting argument; it does not prove a cofinal margin.
The same implementation has margins-32,-29 at h6,h12 and-418 in the
a5,h6 control. An implementation's returned basis is not a
successive-minimum theorem.

There is a separate positive finite certificate: at h24,m86 and
delta=-4,...,5, the ambient weighted lattice gives independent actual
outputs with fully paid triangle margins27 and30. Two integer inputs
are retained explicitly in the evidence, so checking this pair requires
no large reduction. The full ambient basis had95 positive outputs of
output rank2; its best max-coordinate margins were43 and41. This does not
assert that those two best rows are themselves independent, and their
max-coordinate heights are not substituted for the paid one-norm certificate.

## Transfer arithmetic and exact failed shortcuts

The local source connection has the factorized determinant and telescoped
product in L3693. Two long mixed products remain after telescoping. At h48,
the complete safe transfer denominator has16707bits and its cleared
numerator17047bits; its largest ordinary field coefficient one-norm has
logarithm341.23311. The raw transfer denominator has16931bits despite a
largest coefficient one-norm logarithm14.45615. Paying only that last
ordinary norm omits the arithmetic denominator.

Rather than clear the whole transfer, one can compute its integral source
image and compare maximal-minor ideals in O=Z[t]. Exact additive O-ideal
HNF gives these counterexamples, with column indices0,...,k-1.
[[theory/g1_tower/L3698_proportional_gap_endpoint_minor_ideal/_index|L3698 records the exact-equality refutation and the complete ideal comparison]]:

| proposed generating minors | exact failed instance | index in the full maximal-minor ideal |
| --- | --- | ---: |
| adjacent triples only | h6,m21,D1,a3 | 2^54 times126735288001 |
| adjacent plus (0,j,k-1) | h30,m108,D5,a3 | 49 |
| these plus (0,j,k-2) and (1,j,k-1) | h36,m129,D6,a3 | 49 |

The first endpoint family equals the full ideal at h6,12,18,24; it misses49
at h30,36. The shifted endpoint family gives equality at h24,30 and misses49
at h36. For a5,h6,12 adjacency also fails and the first endpoint repair
passes. These failures invalidate exact equality, not every useful bound
on the full ideal.

The selected-ideal equality after inverting7 is still unproved. The
omitted seven-primary index, however, is at most exp(O(h)): a single
adjacent determinant contains only O(h) nonzero mixed factors, and the
maximum-valuation argument plus fixed-prime LTE bounds their total
seven-order. This proves the cost bound without presuming ideal equality.
The ordinary coefficients of a global gluing are a separate open input.

## The residual module closes the covolume link

[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_index|L3699 gives the complete residual-index and covolume theorem]].
Its source determinant formula factors the common three-source basis
exactly. For l=2D+1, the residual polynomials form the split family

```text
U_j(v)=prod_(i<=j)(v-u_i) prod_(i>j)(v-v_i),
u_i/v_j=beta q^(i+j-l),  j=0,...,l.
```

After degree-three source reduction, their actual module Gamma has
residual index R_h away from2a. A linear-sized product
B_l=prod_(n=2-l..l)(1-beta q^n) kills its cokernel. Formal removal of
one collision and the exact left-extension determinant bound each local
length by

```text
12 floor(K/ell) min(v(q^ell-1), max_n v(1-beta q^n))
  +12 v_p(floor(K/ell)!),  K=h+D+1.
```

The actual identity q^10 beta^10=8 converts the minimum into the
fixed-base gcd gcd(a^(3ell)-1,2^(3ell)-1). Summing gives
log2 R_h=o(h^2), relative to the exact fixed-base theorem and with the
exceptional five-primary part paid. Weighted Cauchy--Binet and the five
descent equations then give

```text
log2 covol(Q_h) <= (53/3)log2(3) h^2+o(h^2) < (88/3)h^2+o(h^2).
```

This uses the actual full image, not a proposed subset of maximal minors.
Finite actual-image checks have R_12=49 and
R_24=1527618936371880625=5^4*7^2*13^4*23^4*79^2; these numbers do not
supply the growth law. The proof supplies no ordinary inverse-coefficient
bound and leaves Q55 open.

## Local repairs and their exact limits

[[theory/g1_tower/L3696_proportional_gap_mixed_factor_bezout/_index|L3696 supplies uniform scalar-seven Bezout identities]].
At a3 the stronger adjacent and next-nearest mixed-factor ideals are
both units in O[1/6]. Writing A_n=(q^n-1)/(q-1),
B_n=(q^(2n)-1)/(q^2-1) as finite Laurent sums gives

```text
J1=(1+beta q A_n)F_n-beta A_n F_(n+1)=1-beta,
J2=(1+beta q^n+beta^2 q^2 B_n)F_n-beta^2 B_n F_(n+2)=1-beta^2.
```

Then -2J1=1 and -12J2+2(sum_(j=0..4)t^(12j))(1-t^12)=1.
The [[theory/g1_tower/L3699_proportional_gap_quotient_covolume/source_determinants|source determinant lemmas]]
give the full source-factor identities and a5 controls. In particular,
the a5 next-nearest unit assertion is false at p7,t=3: q=beta=6 and
F1=F3=0. Local units alone do not identify the global minor ideal or
price its ordinary inverse coefficients.

The conic repair is also false. At h12, p65537,t=20326 with t^20=2,
the six projective source rows have quadratic-evaluation determinant6186.
The evidence reconstructs those rows from the actual four-window
connection. A conic/Vandermonde argument cannot give the desired gluing.

## The remaining integral dual estimate

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/archimedean_source_modes|The three-mode analysis gives a regular central archimedean frame]].
Its tail separation costs O(h) after keeping all quadratic global source
scales. The bare count of twenty embeddings against five descent
parameters is false: arbitrary real coefficients
(-Theta0 v-Theta1 w,v,w) give a forty-dimensional family of two-tail
solutions. Both B components must be retained.

The exact finite dual-component tests at h12 and24 also retain nonzero
B components in all55 tested short dual vectors. Their minimum-norm
extensions and integral ambient extensions have exactly the same B
coefficients. Fractional dual coefficients are not algebraic integers;
an unpriced Liouville lower bound cannot force them to vanish. These
examples refute that finite forcing assertion, not an eventual bound
with an explicit denominator threshold.

The live input is quantitative separation of the integral source dual
from the two-tail-mode space, after minimizing over the five real
descent corrections. It must give weighted Euclidean norm at least
2^(-(8/15+o(1))h^2) for every nonzero restricted dual functional.
The exact metric uses the l2 norm; an l1 substitution needs its own
finite conversion even though it costs only O(log h) asymptotically.
Local residual-index control does not yet give that separation.

## Arithmetic A-lift cosets retain the remaining gap

Literal transfer elimination cannot supply the missing nonzero value.
If a source row is the exact combination sum c_j U_j of three basis
rows, every dual source evaluation satisfies the same relation, so the
proposed transfer difference is identically zero. Keeping an A-normalized
pair difference instead retains a nonzero value in the h12 andh24 tests,
but the complete common coordinate denominator has72524--72714 and
257563--258173 bits, respectively. The small ordinary transfer norm
does not pay those inverses. These finite prices do not refute a
cofinal pair construction with a sharper denominator argument.

[[theory/g1_tower/L10542_proportional_gap_first_source_ideal/_index|L10542 pays the first-source ideal and proves the pure-A dual estimate]].
For I_A=sum O A_delta and its least positive rational integer n_A,
log2 n_A=(log2 a)K0+o(h^2), K0=(m-2h)(m-2h+21)/2+10.
This uses the actual residual image and the stated fixed-base gcd theorem,
not a selected minor ideal. Every nonzero pure-A restricted functional has
norm at least 2^([(31/5)log2 a+o(1)]h^2).

[[theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_index|L10543 rules out cheap A-only elimination with a nonzero full source]].
Such an integral input costs at least
(373/180)log2(a)h^2-O(h+log h) bits. This auxiliary barrier uses both
remainders and all twenty ordinary embeddings and needs no gcd theorem.
It does not bound quotient directions with A nonzero.

Let N be the full physical integral source image and
T={(b0,b1):(0,b0,b1) in N}. The exact sequence and metric identity in
[[theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/_index|L10544 isolate the arithmetic lift condition]]:

```text
0 -> I_A^vee -> N^vee -> T^vee -> 0,
min_(integral lifts of beta) ||z||^2
  = ||s(beta)||^2 + dist(delta(beta),Lambda_A)^2.
```

Here s is the least real lift, Lambda_A the rank15 pure-A lattice, and
delta is the allowed A-lift coset. The pair
beta=2^-n_h(1/20,1/20) belongs to the FULL T^vee, where n_h is the
integer uniform dyadic remainder value. Its real relaxed norm is at most
2^[-(373/180)log2(a)h^2+O(h+log h)]. Thus dropping the arithmetic A lift
fails cofinally, even after all projected B denominators are retained.
This countermodel does not give a short integral lift or refute Q55.

The uniform lower estimate for these exact cosets over all nonzero B pairs
with small real lifts is **[GAP GLUING]**. It is the coupled hard case in a
form exposing the missing arithmetic quantity, not a strict weakening.
The canonical one-component and two-component pairs have exact finite
gluing lower certificates at a3,h6/12 and a5,h6. At a3,h12 the coupled
pair's relaxed log norm is about -661.217, while every integral lift's log
norm is above1802.566. The [[theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/finite_tests|finite certificates]]
apply only to their specified pairs. They are not a uniform bound.

[[theory/g1_tower/L10545_proportional_gap_taylor_line_cost/_index|L10545 tests a finite-theta shear repair through an all-order cost bound]].
Twenty-one consecutive shears jointly span rank55. Every nonzero individual
actual source (A,A Theta_0,[n0],A Theta_1,[n1]), including unequal cutoffs
and legitimate primitive source division, costs at least
[19357/1800-(31/5)log2(3)]h^2-o(h^2), about0.927121h^2 at a3.
This exceeds8/15h^2. The failed link is its price, not its span.
Combinations that leave the Taylor-line condition and other rational
auxiliaries are outside the barrier.

## The exact layers and the remaining two-field-line gap

[[theory/g1_tower/L10546_proportional_gap_quotient_layers/_index|L10546 makes both volume rates exact and proves the A factor flat]].
Writing alpha=log2(a), P=Q/Q0 and Lambda_A=P_dual,

```text
log2 lambda_j(P)=-(31/5)alpha h^2+o(h^2), j=1,...,15,
log2 covol Q=(53/3)alpha h^2+o(h^2),
log2 covol Q0=(332/3)alpha h^2+o(h^2).
```

The exact first-source ideal sandwich gives the A factor. The full source
index and matching lower and upper weighted Gram bounds give the volume
identities, with the same fixed-base gcd premise as L3699 and L10542.
No selected-minor equality is used.

[[theory/g1_tower/L10547_proportional_gap_source_divisors/_index|L10547 extracts both coordinate dividends from the actual A-null module]].
Put r=h-D, Pi_s=product_(j=1..r-s)(a^j-t^(26j)), and let d_h be the
away-2a part of the least positive rational integer n_A in I_A. Then

```text
d_h b_s in 2^n_h Pi_s O for every (b0,b1) in T,
log2 lambda1(Q0)>=(871/360)alpha h^2-o(h^2),
log2 lambda40(Q0)<=(1121/360)alpha h^2+o(h^2).
```

Multiplication by each t^j, 0<=j<20, has operator norm at most2 in the
original weighted input metric and descends to Q0. Hence its forty minima
lie in two bands of twenty, each of width at most a factor2. Their extreme
logarithms sum to (83/15)alpha h^2+o(h^2). The remaining distance from
flatness is at most (25/72)alpha h^2 in either direction. This field action
does not preserve K5, so it supplies no analogous rank55 band theorem.

The divided integral O-module
T_prime={(d_h b0/(2^n_h Pi_0),d_h b1/(2^n_h Pi_1)):b in T}
has log covolume20alpha r^2+o(h^2). For any projective F-line w, let
L0=Fw intersect O^2 and Lh=Fw intersect T_prime. Uniformly over every w,

```text
log2 lambda1(T_prime)
 =inf_w [log2 covol(L0)+log2[L0:Lh]]/20+O(1).
```

**[GAP NULL]** A lower bound alpha r^2/2-o(h^2) for this paid tradeoff
would close flatness of Q0. The retained rational interpolation tests pay
both terms, and leave this uniform bound open. Even flat P and flat Q0
with these exact covolumes do not imply Q55: their orthogonal direct sum
has last-minimum rate (83/30)alpha. The actual A-dependent graph must enter.

The primal short-lift condition also includes both terms
||p||_P^2+dist(phibar(p),Q0)^2<=R^2. A distance-only Bohr condition is
insufficient: for the lattice generated by (epsilon,b/K),(0,b), choose
b/K<R, epsilon<R, K epsilon>R and R<b. The projections p=1,K have small
torus distance and independent nearest lifts, but the latter lift is long.
A short dual vector likewise does not imply a lower first primal minimum:
diag(1,2^J) has a 2^-J dual vector and first primal minimum1.

## The actual mixed graph and the integral interpolation gap

[[theory/g1_tower/L10548_proportional_gap_scalar_exponent_barriers/_index|L10548 rules out two common-scalar reductions at cofinal scope]].
For the dyadic canonical B-dual family, the scalar supplier lambda1(L_C)/E
has logarithmic rate at most -(337/660)alpha. Including both Pi_s improves
that cap to -(183/440)alpha; it remains below -8/15 at a3. These barriers
leave direction-sensitive use of the finite quotient open.

[[theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/_index|L10549 retains the A term and every mixed-factor multiplicity]].
For 1-r<=k<=r, all actual sources satisfy

```text
B1-c_k B0-U_k A in (1-beta q^k) O[1/(2a)].
```

The local graph data have representatives of logarithmic height O(h).
They admit exact global product interpolation after a grid factorial is
paid; the full-grid integral denominator has per-embedding leading cost
2alpha r^2, or alpha r^2 on each parity grid. Local residue conditions
alone would not justify the product congruence at common prime divisors.
The proof uses the formal collision identities before specialization.
The A term cannot be dropped: at a3,h6,k1,delta0 the resulting quotient
has away-2a denominator7. The homogeneous moment recurrence also ends at
an explicit cutoff, followed by a nonzero monomial forcing term.

[[theory/g1_tower/L10550_proportional_gap_integral_interpolation_price/_index|L10550 prices the full integral interpolation and its A-image loss]].
A polynomial-module basis over F[X] is exact, but its three individually
saturated actual source lines need not generate the full source lattice.
The exact descended index is
[Y:Y_prime]=[N:N_prime]/[D(N):D(N_prime)]. If every A in N_prime is in
2^ell O, any Q55 supplier of this form must have
limsup ell/h^2<=(88-53log2(3))/45, approximately0.088822. This necessary
condition does not infer a cofinal failure from the measured finite orders.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_interpolation|The complete interpolation attempt and its repairs]]
retain the rational and parity-line tests, the full A-dependent polynomial
basis, joint saturation at2a, Taylor shears, residual-ideal pivot selection
and explicit Bezout witnesses. A short generator of the residual ideal
exists with bounded principal-ideal index, but it need not have cheap
Bezout coefficients or preserve the least available row degree.
The actual ten-stage witnesses survive exact checks and expose those costs;
their displayed coefficients are witness costs, not universal lower bounds.

**[GAP GLUING]** The uniform integral A-lift inequality remains open.
The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/joint_completion|full integral coefficient-module construction]]
repairs the finite source loss: at a3,h6,D5 the entire original source
has integral polynomial representatives, with the paid bound
2^789||u||_Q+2^105 in
[[theory/g1_tower/L10554_proportional_gap_finite_joint_completion/_index|L10554]].
[[theory/g1_tower/L10555_primitive_polynomial_evaluation_kernel/_index|L10555 identifies its exact primitive kernel]] and
[[theory/g1_tower/L10556_normalized_geometric_grid_inverse/_index|L10556 prices the real full-grid right inverse uniformly]].
Cofinal source containment, integral-kernel covering and useful original-Q
source directions remain separate open inputs. Finite equality is not a
uniform source theorem, and polynomial coefficient norm does not replace Q.

A second supplier is one-vector escape. The exact quotient volume gives
a source radius with exponent(53/165)log2(3), strictly below the useful
value-height radius. It does not force a nonzero A projection or local
root avoidance. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/directional_escape|The exact output argument]]
retains these gaps, the large forced raw A content, the saturated output
pencil and finite local-prime escape tests. All tested reduced vectors
are finite evidence, not an exhaustive cone search or cofinal theorem.

Recognized published open-problem implication: the Periodicity Conjecture
implies irrationality of this nonperiodic tape's compatible bank, hence its
positive-integer exclusion. Q55 or an independent-output family would also
exclude rational banks. No converse to the Periodicity Conjecture, no
strict-weakness ruling and no external theorem closing gluing is asserted.
The directional account states the sources and exact reading scope.

## Controls and distinct open obligations

Replacing eta by-1 reverses C and preserves the kernels, gcds and norm
identities. The known bounded-depth3x-1 cycles are outside this growing tape.
For a5 the correct bank chart is2^d M=eta modulo3, and the complete field
value-height budget on this sequence is negative. The retained cyclic
controls are in the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/hp_descent|field-descent construction]].

The final contradiction requires one original positive integer M equal to
rho at every prefix. Changing finite realizers, rational or2-adic banks,
and real theta evaluation do not supply that premise. No classification of
all subfields of Q(t) is used: the five actual descent equations suffice.

The original-output HEIGHT supplier, the odd-saturated PAIR supplier and
the exceptional growing reciprocal range q<=v3(2^g-1) remain open at the
exact scopes in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/reverse_pade|the reverse-contact sketch]].
The four inspected published independence thresholds and the different
three-phase tape give no automatic estimate for this quotient.

## Evidence

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|exact evidence suite]]
reconstructs the finite source forms, denominator and content formulas,
local and global transfer identities, all three minor counterexamples,
the integer multiplier ideals, quotient metrics and finite certificates.
No cached success log or disposable file is an input. Finite tests do not
prove the remaining cofinal norm estimate in Q55.

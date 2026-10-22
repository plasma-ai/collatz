---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection
title: Integer selection and the evaluation alternative
desc: |
  A modular kernel residue need not lift. A full short integer span
  conditionally gives bounded saturation and an evaluation alternative.
  A separate conductor counterfamily refutes uniform short spanning
  at the prescribed degree; rational-exception coverage remains open.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T15:24:48Z
---

# Integer selection and the evaluation alternative

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/evidence/_index|evidence/]]: Exact modular-lift controls and a retained 130-vector kernel span,
with polynomial contact, arithmetic selection and actual height checks.

***

This is an author-recorded construction by Plasma AI, without independent
review. It composes the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|uniform
single-row height bound and cleared-form estimates]] with an exact
integer-selection and evaluation alternative. A passing modular kernel
residue can fail to lift at every height. Working with the true integer
kernel repairs that inference, subject to two additional hypotheses:
a full short coefficient span, and a nonvanishing certificate.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/leading_profile/_index|leading-profile
counterfamily]] shows that the depth-valued top-coefficient test need
not be available, even in the two-dimensional evaluation case.
It has a different small periodic certificate. The separate
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/conductor_obstruction|conductor
counterfamily]] refutes uniform short spanning at the prescribed
degree. The full-span assertions below are conditional implications,
not a proposed universal height theorem. No universal arithmetic
test or exclusion of all remaining rational exceptions is proved here.
The arbitrary-choice logarithmic-depth family and
[[theory/spine_potential/L527_g1_tower_kill/_index|the full L527 target]]
remain open.

## 1. Common objects and the conditional exclusion

Write alpha=log_2 3. The residual family has
d_j=floor(log_2(j+1))+6 and gaps
g_j=floor((alpha-1)d_j)-epsilon_j, where epsilon_j is independently
1 or 2. Its literal DIV*/TENDING membership, subcriticality and bound
B_k<3k+2 are the author-recorded inputs in
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824,
Sections 1 and 6]]. No integer realization is assumed.

On M runs of a single depth d, put

```text
G=floor((alpha-1)d)-2,  a=d+G,  D=3^d,  x=2^a,
q=x/D in (1/8,1/4),  u_d=2^d/D,
b_i=2-epsilon_(k+i),  s_i=sum_(j<i)b_j,  c_i=2^s_i,
H_M(z)=sum_(i<M)c_i z^i.
```

The shifted seed is y=Z_k-1 in L824's notation, namely the ordinary
literal orbit value at the run start. Its exact identity is

```text
y=-(1-u_d)H_M(q)+q^M c_M y_after,                   (1)
```

where y_after is odd in Z_2. For a hypothetical fixed rational original
seed nu, the reduced odd denominator of y divides that of nu and
H(y)<=C_nu 2^B_k.

Take M>=8, L=floor(5M/8), r=M-L-1, and u=L+1. Define

```text
A_(h,j)=c_(L+1+h-j)/c_(L+1-j),  0<=h<r, 0<=j<=L,
Lambda=ker_Z A,
Q_j=[c_(L+1)/c_(L+1-j)]W_j,  P=(QH_M)_(<=L).        (2)
```

For W in Lambda, QH_M-P is divisible by z^M and
C=max|coeff(P,Q)| <= u c_(L+1)||W||_infinity. These formulas refer
to the row before cancelling its joint content. Such cancellation
cannot increase the coefficient height.

For y=A_0/B_0 in lowest terms, homogenize both entries to degree L:

```text
P^h=D^L P(q),  Q^h=D^L Q(q),
I=B_0(D-2^d)P^h+A_0 DQ^h,
v_2(I)>=aM,  |I|<=2H(y)(L+1)C D^(L+1).             (3)
```

The bounds and actual-error calculation are proved on the parent
approximation page. Thus a nonzero such I with log_2 C=O(M) gives
the needed contradiction on sufficiently late windows of length
M=ceil(8k/d). The fixed constant C_nu is absorbed eventually.
One short vector is known uniformly; selecting a nonzero form is open.

Because A's first row is all ones, its top numerator is

```text
P_L=-(c_(L+1)/2)f(W),  f(W)=sum_(j=0)^L b_(L-j)W_j. (4)
```

For an eventually 3-integral y, the sufficient test is
f(W) nonzero modulo 3^d. Then deg P=L and v_3(P_L)<d.
The first summand of I in (3) has that valuation, while the second
has valuation at least d. All lower homogeneous terms contain 3^d.
The form cannot vanish. A unit modulo 3 is sufficient but unnecessary.

## 2. Modular selection can fail before height is considered

Set b_0=0 and b_i=1 precisely when i mod 5 is 0 or 4, for i>=1.
Then (c_1,...,c_5)=(1,1,1,1,2), and c_(i+5)=4c_i for i>=1.
For every M>=14, the normalized matrix has at least five rows.
Its columns, indexed by n=L+1-j, repeat with period five, and
R_(h+5)=4R_h. The first five rows at n=1,...,5 form

```text
B = 1 1 1 1 1
    1 1 1 2 2
    1 1 2 4 2
    1 2 4 4 2
    2 4 4 4 2.
```

Its determinant is 6 and its leading four-by-four minor is -1.
The full matrix therefore has rank five over Q and four over F_3.
Let v be supported at those five n-values, with entries
(1,1,1,1,-1). Then Av=0 modulo 3 and fv=-1. But

```text
-4R_0+8R_1-4R_2+2R_3-R_4
  =6 times the indicator of {L+1-j=0 mod 5}.         (5)
```

Every integer kernel vector has zero sum on that phase class,
whereas every lift of v has phase sum -1 modulo 3. The selected
modular vector has no integer kernel lift, regardless of height.
The failure persists at arbitrarily large M. It does not imply
that every modular residue fails or that the word has no certificate.

The same family has the explicit replacement

```text
P=1+z+z^2+z^3+z^4-2z^5,  Q=1-4z^5.               (6)
```

Multiplication of the infinite coefficient series by Q gives P.
This proves order-M contact for every M, with coefficient height four
and a 3-unit leading numerator. It passes (3)'s nonvanishing test.

Even the true integer image need not contain a unit. At M=14, L=8,
take the thirteen consumed bits 0111010111010. The normalized A is

```text
1 1 1 1 1 1 1 1 1
2 2 2 1 2 1 2 2 2
2 4 4 2 2 2 2 4 4
4 4 8 4 4 2 4 4 8
4 8 8 8 8 4 4 8 8.
```

Here f=(1,1,0,1,0,1,1,1,0) and
f=R_0-R_1-R_2-R_3-R_4 modulo 3. The vector
W=(1,1,-1,2,-2,-2,1,0,0) satisfies AW=0 and fW=3.
Consequently f(Lambda)=3Z exactly. The corresponding row is

```text
P=1+3z+12z^3-8z^5-96z^8,
Q=1+2z-4z^2+8z^3-16z^4-16z^5+16z^6.
```

It has coefficient height 96, order at least fourteen, and leading
numerator valuation one. It passes the depth test for d>1.
Together with the order-fourteen row
(1+z+2z^2+4z^3+8z^4+8z^5, 1-16z^6), it has determinant
-1536z^14, so its evaluation space is two-dimensional.

## 3. Bounded saturation from a full short span

Suppose U_1,...,U_t are independent integer vectors spanning
Lambda over Q, with ||U_i||_infinity<=H. They need not generate
Lambda over Z. For any integer functional f and modulus m>=2,
if f(Lambda) is not contained in mZ, some W in Lambda satisfies

```text
fW nonzero mod m,  ||W||_infinity<=max(1,t/2)H.      (7)
```

If some U_i already passes, take it. Otherwise choose v in Lambda
with fv nonzero modulo m, write v=sum alpha_i U_i over Q, and
choose nearest integers n_i to alpha_i. Then
W=v-sum n_i U_i is still integral, its functional value is
unchanged modulo m, and its norm is at most tH/2. This proves (7).

For m=3^d, a full span of height H=2^O(M) therefore supplies a
row of coefficient height
(L+1)c_(L+1)max(1,t/2)H=2^O(M), whenever the true functional
image has a nonzero residue. The single-vector pigeonhole theorem
does not supply this full-span hypothesis.

There is also a terminating procedure to decide the 3-primary
functional image from any full-rank integer sublattice. If its basis
has dependent reductions modulo 3, choose a nonzero relation with
coefficients in {-1,0,1}, divide that combination by 3, and replace
a basis vector whose coefficient is 1 or -1. The new lattice
contains the old one with index three. Its finite index in Lambda
strictly decreases, so eventually that index is prime to 3.
The functional ideal on this final sublattice has the same
3-valuation as f(Lambda), including the identically zero case.

When an original U_i passes modulo 3^d, no saturation is needed.
Otherwise a passing vector from the saturated sublattice can be
reduced in the original parallelepiped as in (7). The original
functional values are then all zero modulo 3^d, so that reduction
preserves its useful residue. Intermediate bases need not be short;
no complexity bound is asserted.

The graph lattice {(W,T AW): W in Z^(L+1)} gives a concrete
candidate construction: reduce the rows (e_j,T A e_j), retain
rows with zero final coordinates, and check the rational rank of
their W-parts against (L+1)-rank_Q A. Check functional values,
heights and reconstructed polynomials separately. Lattice reduction
or an increase of T does not prove any of these conditions.

## 4. A full coefficient span resolves evaluated proportionality

Consider the polynomial module

```text
Mcal={(P,Q) in Q[z]^2: QH_M-P=0 mod z^M},
V_L={R in Mcal: deg R<=L},  deg(P,Q)=max(deg P,deg Q).
```

The reconstruction (2) is a linear isomorphism from ker_Q A to V_L.
The module has basis (z^M,0),(H_M,1) and determinant z^M.
When the two leading row vectors are dependent, cancel one by
a polynomial multiple of the other. Each cancellation decreases
one row degree, preserving the module and its determinant up to
a nonzero constant. Eventually the leading vectors are independent.
Let the resulting degrees be lambda_0<=lambda_1. Independence gives

```text
lambda_0+lambda_1=M,
deg(f_0 R_0+f_1 R_1)
 =max(deg f_0+lambda_0, deg f_1+lambda_1),            (8)
```

with zero summands omitted. The leading determinant coefficient
proves the first equality; the independent leading vectors prevent
cancellation in the second.

If lambda_1<=L, both basis rows belong to V_L and their determinant
at every q nonzero is a nonzero constant times q^M. Hence every
coefficient-spanning family for V_L contains two rows with
independent evaluated pairs. If that family is short, both rows are
short. Their two forms (3) cannot both vanish, for any rational y.
This conclusion needs neither a top-functional residue nor an
individual sign assertion.

If lambda_1>L, then lambda_0=M-lambda_1<M-L. Equation (8) says
that every row in V_L is a polynomial multiple of R_0.
The two components of R_0 have no common factor except z^v,
since their gcd divides the basis determinant. After cancelling
that power, write the reduced row as (P_*,Q_*). Then

```text
Q_*(0) nonzero,
delta=max(deg P_*,deg Q_*)<M-L-v,
Q_*H_M-P_*=0 mod z^(M-v).                          (9)
```

Indeed division by z^v gives the contact assertion; since its order
exceeds delta, Q_*(0)=0 would imply P_*(0)=0, contradicting
coprimality. At a nonzero q the evaluated space has dimension one,
never zero. A full coefficient span therefore contains a row with
nonzero evaluated pair.

The top numerator functional vanishes identically on V_L exactly
when this second case holds and P_*/Q_* is proper. In the first
case at least one independent leading vector has nonzero numerator
coordinate and can be shifted to degree L. In the second, this
shift works precisely when the numerator has the full row degree.
This classifies the zero functional, not a highly divisible
nonzero integer image.

The high-profile periodic family has M=L+p, M>=2p, and reduced
periodic row (A_p,B_p) of degree p. Any order-M row of degree
less than p would satisfy QA_p-PB_p=0: its degree is at most
2p-1<M. Coprimality would force it to be a polynomial multiple
of (A_p,B_p), which is impossible at that degree. Thus lambda_0=p,
lambda_1=L for those windows. Their evaluation space is
two-dimensional even where every nonzero P_L has valuation at
least d. Large leading valuation does not imply the exceptional
one-dimensional branch.

Formal independence of two arbitrary polynomial rows remains
insufficient. The retained example with determinant 2z^4(x-Dz)
vanishes at q=x/D. Such a pair is not a full coefficient span.
Do not cancel z-powers separately in the module basis above:
that changes its order-M module. After selection, common-factor
cancellation may be priced by the parent approximation estimates.

## 5. Rational denominators and the price of a preceding run

For original seed A/B with B odd, at a literal position r the
ordinary orbit value is

```text
Y_r=(3^O_r A+B C_r)/(B 2^r),                       (10)
```

where O_r counts preceding ones, C_0=0, and
C_(r+1)=3^omega_r C_r+omega_r 2^r for parity bit omega_r.
At run starts Y_(r_k)=Z_k-1=y, so (10) has exactly the
shift used in (1). The powers of two cancel by literal compatibility.
The remaining denominator divides B/3^min(O_r,v_3(B)).
Since O_r tends to infinity, y and its preceding orbit value are
eventually 3-integral for every fixed rational original seed.

At the usual plateau start k=2^n-1 the preceding run has a different
depth. Instead take k=N=2^n and d=n+6. The previous run now has
the same depth, and its exact map gives

```text
3^d(y_-+1)=2^d(1+2^(G+b_-)y),
y=-2^(-G-b_-) mod 3^d in Z_(3).                   (11)
```

Thus y is a 3-unit. For n>=4, (d-8)N>=d, so
M=ceil(8N/d)<=N-1 and the moved interval fits. The universal
prefix bound changes by only three, from 3(N-1)+2 to 3N+2.
For any fixed uniform logarithmic coefficient-height constant,

```text
aM-(L+1)d alpha-log_2(2(L+1)C)
 >=3 alpha N-o(N)>3N+2.                           (12)
```

This proves the asymptotic height interface, not nonvanishing.
If a different preceding depth is used, (11) has that depth's
modulus; the one-run move must not be omitted.

For P,Q nonzero with leading valuations nu_P,nu_Q<d, put
xi=-(1-2^d/D)P(q)/Q(q). Homogenizing each to its own degree
gives unique least-valuation leading terms and

```text
v_3(xi)=d(deg Q-deg P-1)+nu_P-nu_Q.                (13)
```

A nonzero value excludes the 3-unit y. The only zero-valuation
case has deg Q=deg P+1 and nu_P=nu_Q=nu. Put
a_P=lc(P)/3^nu and a_Q=lc(Q)/3^nu. Division by that common
power reduces the available modulus:

```text
xi=2^(-G)a_P/a_Q mod 3^(d-nu).
```

Consequently 3^(d-nu) not dividing 2^b_- a_P+a_Q certifies
nonvanishing. Keeping modulus 3^d after division would be false.

## 6. Complete sufficient branches and the gaps

A full short integer coefficient span has the following rigorous
uses. Its genuine functional image may pass the depth test, in
which case Section 3 selects a bounded row. If the evaluated space
is two-dimensional, Section 4 selects two bounded rows without
requiring that test. If it is one-dimensional, (9) identifies the
single reduced rational function F=P_*/Q_*.

In the last case, Q_*(q)=0 implies P_*(q) nonzero and immediately
excludes a zero form for a spanning row with nonzero evaluation.
Otherwise one may apply (11)-(13). For a positive integer realizer,
P_*(q)Q_*(q)>0 is another certificate, since its approximant is
negative. This sign inference does not exclude a signed rational seed.

A periodic choice prefix of period p<=L has an explicit row

```text
P=sum_(i<p)c_i z^i,  Q=1-c_p z^p,  C<=2^p.         (14)
```

It has full contact and positive ratio at q, since c_p q^p<1.
Moreover its approximant is the 2-adic seed of the infinite
fixed-depth periodic block word. It differs from the actual
unbounded-depth tail even for signed rational seeds. Indeed the
parity-seed formula
-sum_(t>=0) omega_t 2^t/3^O_(t+1) is injective: at the first
differing bit t its difference has valuation exactly t.
Constant choices give the special rows (1,1-z) and (1,1-2z).

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/dyadic_contact|quadratic
continuation criterion]] gives another signed-rational certificate.
If the reduced F is proper with denominator degree h and its
contact supplies K>=h(h+1)/2+1 valid initial coefficients, all
successive Taylor quotients remain 1 or 2. The convergent 2-adic
series at q then codes an infinite fixed-depth word. Injectivity
again excludes the unbounded-depth tail. This uses the proved
quadratic threshold; linear exact continuation is false.

After certifying non-equality of F's value, use an original spanning
row whose evaluated pair is nonzero. This keeps its height bound
without needing a new bound for extracting the reduced rational
function. If none of these tests applies, the function, its degree,
contact and arithmetic profile remain an explicit unresolved
exception. These are sufficient tests, not a coverage theorem.

The two-dimensional case does not always admit a full integer
kernel span of norm at most 2^(kappa M), for an absolute kappa.
The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/conductor_obstruction|exact
conductor lower bound]] forces logarithmic height Omega(M^2)
for some spanning vector, and for some row of every independently
evaluated pair at this degree. This bounds every possible span;
it is not failure of a particular reduction algorithm.

Allowing sublinear extra degree changes the problem. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/_index|nonconstant
residual construction]] repairs every two-run periodic model of period p=M-L.
For the general two-dimensional branch it also supplies short
formally independent rows by a degree-slack count.
Selection or correction of their evaluated image must use
additional binary structure and remains open.

Precisely, a residual word with infinitely many shifted plateau windows
in the two-dimensional case and a fixed bound H<=2^(kappa M) on
their full integer spans has irrational seed. For any hypothetical
fixed rational seed, (12) eventually beats its height constant,
while two of the bounded rows give independent evaluated forms.
At least one is nonzero, contradicting (3). If only finitely many
windows are two-dimensional, this argument leaves the eventual
one-dimensional case below.

The same alternative also accepts the larger height budget in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/real_escape/_index|relative
real-error account, Height and normalization]]. Take shifted starts
k=N=2^n, d=n+6, and M=ceil(16N/d), keeping L=floor(5M/8).
For n>=11, (d-16)N>=d, so M<=N-1 and the preceding run has
the same depth. A full coefficient-kernel span of norm at most
D^(M/4)2^(kappa M), for a fixed kappa, reconstructs rows with
log_2 C<=(M/4)d alpha+O(M). The factor (L+1)c_(L+1) in
(2) costs only O(M) additional bits. Consequently

```text
aM-(L+1)d alpha-log_2(2(L+1)C)
 >=(M/8)d alpha-O(M+d)
 =2 alpha N-o(N)>3N+2.
```

Infinitely many two-dimensional windows with such full spans
would therefore already imply irrationality, by the same two-form
argument. This enlarges the sufficient height allowance; it proves
no uniform bound for the last successive minimum. On a
one-dimensional window, a nonzero evaluated spanning row retains
this budget, but equality of its rational function with the literal
seed still needs a separate certificate. The relative real-error
test supplies one only for positive realizers.

The one-dimensional case separately owes nonvanishing of (9)
when the available arithmetic, sign and literal-continuation tests
fail. Its degree can be of order M, so its linear contact cannot
be assumed to meet the quadratic criterion. The high-profile
periodic witnesses are already covered by (14); repeating their
top-functional test cannot settle either remaining question.
Extension beyond the logarithmic-depth residual to all surviving
DIV*/TENDING words is a further obligation.

## Evidence and standing

The accompanying
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/evidence/_index|exact
evidence]] retains the changing-bias M=512 choice word, 130 integer
kernel vectors and the selected row. Their rational and mod-3
ranks are 130; rank_Q A=191. The vectors have at most 70 coefficient
bits and 83 pass the unit-functional test. The selected pair has
degrees (320,320), 189 coefficient bits and leading valuation zero.
Its remainder and tail valuations are 11945 and 12057; its formal
and actual reduced margin floors are 3608 and 3777, against the
short-gap prefix floor B_1024=2606.

That finite comparison does not absorb the unknown fixed seed-height
constant for all seeds at that single window. Uniform short spanning
is not inferred from it. The evidence also checks the two lift
controls, constant-choice spans and the earlier determinant, sign,
contact and height failures. The general module and saturation
arguments are the elementary proofs above, not consequences of
finite enumeration.

The failed modular lift has a tested replacement on its full
counterfamily; the unit-top failure has an exact depth-valued
replacement; the latter test is conditional in view of the
leading-profile obstruction. These results and the combined
conditional construction remain at author standing. No claim
here repairs L765, consumes L699, or promotes L821-L824.

---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width
title: Relative width of the dyadic contact kernel
desc: |
  A structural search for an affordable integer contact row whose
  evaluated denominator exceeds its weighted real remainder.
  The literal height interface is explicit; uniform selection
  remains open.
tags: []
sources: []
created: 2026-10-20T20:00:29Z
updated: 2026-10-21T10:46:44Z
---

# Relative width of the dyadic contact kernel

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/_index|binary_feedback/]]: Arbitrary feedback blocks give explicit affordable relative rows with
general poles. Exact overlapping words rule out immediate cone renewal;
the full binary selector and its integer price remain open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_model_bridge|binary_model_bridge]]: A symmetric-square recurrence proves continuation only at
quadratic contact length. Explicit affordable models disprove
the linear-contact continuation shortcut needed by this route.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/coupled_clock_control|coupled_clock_control]]: Two coprime clocks give a proper, inexpensive rational model
with a quadratic binary prefix. A tested unstable coupling
either breaks the binary rule early or exceeds the degree cap.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/evidence/_index|evidence/]]: Two retained coprime bad-relative rows, constant-word factor
removal, parameter price bounds and delayed-prefix controls.
Finite author checks, with the runtime closure retained.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/positive_cones/_index|positive_cones/]]: Two explicit polynomial cones supply a robust relative margin.
Their sum has one exact separating functional, including every
leading valuation; intersection with the affordable span is open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/proof_map|proof_map]]: The signed renewal and primitive-model routes, their exact held
links and failed bridges, and the simultaneous price-and-escape
statement still needed for arbitrary logarithmic-depth words.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_correction/_index|reciprocal_correction/]]: A fixed low numerator jet can miss the entire affordable span.
The conductor family gives the exact contiguous-jet threshold.
Two sparse exceptions also repair it cheaply; uniform free
short-span selection remains unproved.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_selection/_index|reciprocal_selection/]]: A uniform reciprocal coefficient bound transfers a positive-prefix
numerator into relative escape at the same height. The condition
strictly enlarges denominator-prefix selection; affordable membership
for arbitrary binary words remains open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/_index|renewal_selection/]]: Survival coefficients expose a signed feedback construction.
Nonnegative feedback cannot cover all words; a canonical signed
row can pass relative escape at an unaffordable price.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/replacement_attacks|replacement_attacks]]: Exact failure of a dimension-only slab supplier, limits of
primitive reduction, and rigidity of coupled changes to a
fixed delayed prefix. The uniform selection problem stays open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/short_span_rounding/_index|short_span_rounding/]]: A real direction with a fixed relative margin in the span of short
integer contact rows can be rounded at exponential additional cost.
Membership of a good direction in that span remains open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/_index|signed_selection/]]: A weaker signed coefficient cone, an explicit three-run relative
construction, and exact failures of stronger cones, nonnegative
recurrence weights and binomial divisor coverage.

***

This is an author-recorded research argument by Plasma AI. It attacks
the uniform selection gap in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|the
primitive interval construction]]. Its conclusion, if the supplier
below is proved, concerns positive realizers of the logarithmic-depth
family. It does not assert irrationality for signed rational seeds or
resolve [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].

## Exact target and available height

Write alpha=log_2(3), and let epsilon_j be arbitrary independent
choices in {1,2}. Set

```text
d_j=floor(log_2(j+1))+6,
g_j=floor((alpha-1)d_j)-epsilon_j.
```

At shifted indices k=2^n use

```text
d=n+6, G=floor((alpha-1)d)-2, a=d+G,
D=3^d, x=2^a, q=x/D in (1/8,1/4),
M=ceil(16k/d), L=floor(5M/8).
```

For n>=11 the window fits the depth plateau and its preceding run
has that same depth. Put b_i=2-epsilon_(k+i), c_0=1,
c_(i+1)=2^b_i c_i and H_M=sum_(i<M)c_i z^i.
The target is to supply cofinally many such windows, for every
infinite choice word, with nonzero integer Q and integer P satisfying

```text
deg P,deg Q<=L, QH_M-P=0 mod z^M,
C=max|coeff(P,Q)|<=D^(M/4) exp(O(M)),
|Q(q)|>N(Q)(2q)^M/(1-2q),
N(Q)=sum_j |Q_j|2^(-j).
```

The coefficient constant must be uniform in the window and choices.
A theorem for every sufficiently late finite window is stronger than
this target. Failure at selected finite windows does not refute a
cofinal supplier.

The literal value is y=Z_k-1, with

```text
y=-(1-2^d/D)H_M(q)+q^M c_M y_after.
```

The fixed-denominator and height fragments of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824,
Sections 1 and 6]] are used within that claim's accepted tier-1
scope: under a fixed rational original seed, the denominator of y
divides a fixed odd integer and H(y)<=C_nu 2^(3k+2). A positive realizer has y>0.
That claim also supplies DIV* and literal TENDING for every choice
sequence. Its seed-value theorem does not cover this family.

For contact K, degree ell and y=A_y/B_y, homogenize at (x,D):

```text
I=B_y(D-2^d)P^h+A_y DQ^h,
v_2(I)>=aK,
|I|<=2H(y)(ell+1)C D^(ell+1).
```

Extending the dyadic coefficients arbitrarily gives a real series
F(q)>=1 and
|Q(q)F(q)-P(q)|<=N(Q)(2q)^K/(1-2q). The strict relative
inequality therefore gives P(q)/Q(q)>0 and I nonzero for y>0.
The displayed height budget leaves eventual margin
(2alpha-3)k-o(k), which absorbs the fixed seed constant.

Joint integer content may be removed. Cancelling a common z^v
changes K=M to M-v and ell to ell-v; the relative ratio is unchanged,
and the precision-minus-degree margin improves by
v(log_2 D-a). If Q(q)=0 and
(L+1)CD^L<2^(aM), the valuation and size of P(q) force
P(q)=0. The primitive factor Dz-x then divides both entries.
Backward coefficient division lowers height by at least D-x and
preserves contact. This removes exact zeros, without bounding
nonzero values.

For clarity, the invariant ratio under monomial cancellation is
|Q(q)| divided by N(Q)(2q)^K/(1-2q), including its contact
factor. The quotient |Q(q)|/N(Q) alone is not invariant.

## Kernel geometry and the failed dimension bridge

Set r=M-L-1, U=L+1, t=U-r and

```text
A_(h,j)=c_(L+1+h-j)/c_(L+1-j),
beta_j=c_(L+1)/c_(L+1-j),
W in ker_Z A, Q_j=beta_j W_j, P=(QH_M)_(<=L).
```

The coefficient bound is C<=U c_(L+1)||W||_infinity.
Counting each row separately supplies a nonzero vector whenever
H^t>(2U)^r 2^(r(r-1)/2), but gives no directional width.

Conversely any integral contact pair can be represented in this
normalized integer kernel after a common scale c_(L+1): set
W_j=c_(L+1-j)Q_j. Then beta_j W_j=c_(L+1)Q_j and AW=0.
This costs at most 2^(L+1) in coefficient height, preserves the
relative ratio, and fits the permitted exp(O(M)) factor. It applies
in particular to the explicitly constructed rows below.

The first proposed bridge separates the relative-error slab from
an affordable integer kernel vector. Its weighted real geometry is

```text
w_j=beta_j 2^(-j), e_j=beta_j q^j=w_j(2q)^j,
sup_(AW=0, sum w_j|W_j|<=1)|e dot W|
  =inf_lambda max_j |e_j-(A^t lambda)_j|/w_j.
```

A useful dual estimate must also price its integer realization.
The full short-span hypothesis is unavailable.

The intermediate assertion that an arbitrary affordable subspace
of dimension t-O(M/d) must leave the relative slab is false.
[[theory/g1_tower/L749_relative_slab_subspaces/_index|L749]]
constructs such a bad subspace for every binary word, at the
actual parameter scales, by imposing the near-evaluation factor
(Dz-x+1)^h with h=ceil((2M+2)/a). Its failure persists
through the common z and Dz-x cancellations. This is an
exact failure of that separation principle, not a failure of
escape from the full affordable kernel.

## Priced primitive replacement

[[theory/g1_tower/L750_primitive_pole_certificate/_index|L750]]
allows all common polynomial factors to be removed at coefficient
price at most 2^L sqrt(L+1). A factor of degree g and order
v at zero leaves contact M-v and degree at most L-g.
Its degree saving pays the contact loss; the remaining
exponential coefficient price fits the stated allowance.
The relative inequality is retested after this operation.

Primitive reduction alone is not a selector: the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/evidence/_index|exact
finite controls]] include coprime bad-relative rows of both
signs. Their formal parameters do not refute an eventual
supplier at the commissioned scales.

There is a complete conditional branch. Suppose affordable
rows span dimension at least t-E and share one rational
function, meaning every polynomial determinant P_i Q_j-P_j Q_i
vanishes identically. A primitive representative can then be
priced with contact K=M-v and maximum degree delta satisfying

```text
delta+v<=M-L-1+E.
```

If every root of its denominator has modulus at least 2/5,
L750 proves relative escape whenever

```text
2^(M-1)>=6^(M-L-1+E).
```

This holds eventually for E=O(M/d), since 6^3<2^8.
No properness assumption is needed for the root estimate;
delta is the maximum of the numerator and denominator degrees.

The cofinal target permits a weaker sufficient root bound.
The evaluation points q_n lie in (1/8,251/2000) cofinally,
by the elementary irrational-rotation argument in L750.
On this band, denominator roots of modulus at least 1/7
suffice under the eventual inequality

```text
(749/1000)(27/1000)^(M-L-1+E)>(251/1000)^M.
```

Its positive asymptotic margin follows from
27^3 1000^5>251^8. Thus the root radius 1/7, on this
fixed band, is the weaker condition to attack. It leaves
every binary choice free. The structural hypotheses must
hold cofinally within the band; the intersection of
unrelated cofinal sets is not supplied.

The common-function and root hypotheses remain unproved.
Equality of evaluated ratios at q does not establish the
polynomial-determinant hypothesis.

## Remaining attack

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/replacement_attacks|replacement
account]] retains the exact failures and their reopening
conditions. Coupling recurrences while preserving the complete
delayed prefix cannot change its rational function within the
available degree, by the contact uniqueness inequality.
Inflating either inherited wrong-sign row by any fixed binary
block cannot reach the required contact-to-degree range, even
after all cancellations.

The uniform supplier remains open. The one-jump absolute-bound
failure, modular nonliftability, large leading valuations,
fixed-degree conductors, delayed quadratic continuation and proper
wrong-sign rows remain controls at their stated scopes. No finite
recurrence census supplies the missing implication.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/_index|signed
selection replacement]] supplies a different sufficient condition:
after monomial cancellation, an integral final denominator with
positive constant coefficient and

```text
sum_(j>=1)|Q_j|7^(-j)<=Q(0)
```

passes relative escape throughout the chosen cofinal band, uniformly
in the permitted valuation for M>=32. This follows directly from
its coefficient norm; it needs no formal-common-function premise.
Its real feasibility is equivalent to one of the scaled consecutive
coefficient windows belonging to the absolute convex hull of its
predecessors. Universal feasibility and the required integer height
are both open. General common-factor removal requires testing the
final row again.

The stronger constant-dominance test at radius 1/2 fails exactly.
[[theory/g1_tower/L752_three_run_relative_rows/_index|L752]] gives,
for every M>=64, a prescribed three-run binary window on which
all admissible rows fail that test. The same window has an explicit
coprime relative row of height at most 3*2^ceil((M-1)/3),
with N(Q)=6 and Q(q)>=3/8 for every 0<q<=1/4.
Thus the failed selector is stronger than the needed conclusion.
The displayed family also passes the weaker radius-1/7 cone.

[[theory/g1_tower/L751_binomial_relative_rows/_index|L751]] prices
relative escape for all normalized rational divisors of products
of 1-2^s z^p, including after all common-factor removals, on a
cofinal band. Its joint height is at most 4^L, improving to
4^(L-g) after a gcd of degree g. L752 gives an explicit
divisor with a stronger full-interval relative margin. However,
[[theory/g1_tower/L753_binomial_divisor_coverage/_index|L753]]
proves that even all low-degree rational divisors of arbitrarily
large such products form a subexponential class. One infinite
choice word has no contact denominator in this entire class at
any sufficiently late window. A universal construction must
therefore allow more general denominators.

[[theory/g1_tower/L754_binary_feedback_relative_rows/_index|L754]]
constructs affordable relative rows outside that entire divisor
class. An arbitrary short binary feedback polynomial B gives
Q=(1-2z^2)(1-(2z^2)^h B(2z^2)), with a priced numerator
and a long prescribed binary contact prefix. Its height is
exp(O(M)), N(Q)<2, and Q(q)>=55/64 throughout the allowed
q interval. A positive pole derived from an algebraic unit
survives every competing row and cannot be a root of an allowed binomial.
This is a family of general denominators, not a decomposition
of arbitrary full words into feedback blocks. Maintaining its
strong radius-1/2 cone cannot supply the L752 windows.

The geometric issue is the radius-1/7 convex-hull condition,
with its height price, using the exact binary transitions and the
overlap of the coefficient windows. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/overlap_controls|exact
overlap control]] refutes stopping at the first linear dependence
or one degree later. Both next-bit continuations then have cheap
primitive cone rows. Thus a constructive repair argument must
bound its total delay within the permitted degree slack, as well
as its integer height; the finite failed shortcuts do not refute
the full geometric condition. A continuously ratio-bounded
degree-two counterexample defeats the corresponding relaxed
geometry and root assertion, even at the permitted height. It
is explicitly not binary. The alternative primitive-model branch
still owes both formal common-function reduction and its binary
root estimate. Neither the prescribed successful families nor the
failure results settle the uniform relative supplier.

The [proof map](proof_map.md) states the complete remaining chains.
The [signed renewal construction](renewal_selection/_index.md)
uses S_M=1-(1-2z)H_M and seeks V S_M-U of order M;
P=V-U, Q=(1-2z)V then gives the original contact. A weak
cone for V supplies relative escape on the same cofinal band.
Nonnegative feedback is insufficient at every valuation on some
words, while a retained signed row succeeds at the actual M=1928
scale with all contact, gcd, relative and normalized-kernel prices
checked. That finite word is not an arbitrary-word supplier.

[[theory/g1_tower/L755_rotated_renewal_conductor/_index|L755]]
shows that the canonical first renewal row can pass a fixed strict
cone and full-interval relative escape while retaining quadratic
logarithmic height after all cancellations. Its period successor
is cheap. [[theory/g1_tower/L756_renewal_degree_price/_index|L756]]
gives the stronger degree-price interface: for every binary word,
O(M/d) extra renewal degrees recover an affordable integer row;
some words require Omega(M/d) extra degrees at every valuation.
The price upper bound is 9Md/128+O(M) in base-two logarithms.
It does not ensure real escape for the selected short row.

The [short-span rounding lemma](short_span_rounding/_index.md)
provides a price-preserving implication: a good real direction in
the span of actual short integer contact rows gives a good integer
row at an additional exp(O(M)) cost. It uses no full short basis
and need not preserve the real direction's leading valuation. The
signed cone has the fixed margin required by this rounding.

The uniform missing step is to place such a direction inside the
affordable span within the full degree allowance. Real feasibility
in the whole kernel and an unrelated count of short rows do not
supply that membership. The derived
[two-row determinant criterion](renewal_selection/determinant_bridge.md)
is valid, but the available counting norm bound cannot certify it
at any degree slack. The alternative primitive-model route cannot
replace its finite-window root theorem by infinite binary continuation:
[coupled clocks](coupled_clock_control.md) have a proper inexpensive
model with a quadratic-length binary prefix and a later ratio three.
Their own poles are harmless. A direct binary root or sign estimate
and the formal common-function alternative remain open, alongside
the signed selection construction.

The [positive-generator construction](positive_cones/_index.md)
enlarges the sufficient real-direction class. It takes the sum K
of the scaled-prefix cone C_7, generated by z^j(1-7z) and
z^L, and the Bernstein cone B_4, generated by
z^j(1-4z)^(L-j). Every nonzero direction in K has the
factor-two relative margin required by rounding on the same band.
The previous weak cone is contained in C_7; a retained coprime
binary row lies in both new cones and outside that weak cone.

The remaining sufficient theorem is S_H intersect K != {0},
where S_H is the span of all affordable integer contact pairs.
Failure is equivalent to one annihilator positive on every
generator of both cones, automatically including every valuation.
In the full contact kernel this becomes the simultaneous conditions
F_i>7F_(i-1) and Delta_4^p F_0>0 for a convolution of the
binary coefficients. The affordable space may have extra
annihilators, so a full-kernel argument alone is still insufficient.

The [exact failed suppliers](positive_cones/failed_suppliers.md)
exclude rational globally nonnegative denominators and positive
binomial-square mixtures on periodic binary windows. L752's
three-run family also excludes the entire critical cone C_2.
Both families retain cheap primitive relative rows in the new
cones. Generic cofactor transfer does not control the accumulated
height, and an exponentially small positive backward residual
does not imply exact feasibility under mere ratio bounds. The
new cones and dual sharpen the selection problem; its uniform
affordable-span assertion remains unproved.

The [reciprocal numerator construction](reciprocal_selection/_index.md)
gives another test on the same affordable contact space. The inverse
series G=1/H has |g_n|<=2^n, so the weighted norms of P and Q
differ by at most L+1. A numerator in C_7 therefore gives
Q(q)>2N(Q)(2q)^M/(1-2q), with no new height before rounding.
Denominator C_7 implies this numerator condition. Explicit primitive
binary rows of height below 2^(5M) satisfy it while their
denominators lie outside C_7+B_4.

The same reciprocal comparison gives a conditional numerator-root
certificate after priced cancellation. In the common-function
branch, numerator root radius 1/7 is sufficient on the fixed band
with an additional polynomial factor in the numerical inequality.
The required arbitrary-word root bound remains open.

This enlargement of usable directions does not establish uniform
membership: those example words also have cheap older cone rows.
Every nonnegative-coefficient numerator is excluded on L752's
three-run family, whereas its prefix replacement survives. An exact
nonbinary control satisfies both reciprocal norm bounds and all
positive ratio bounds while the entire numerator contact space
misses C_7. The remaining theorem must use the literal binary
transitions to put a numerator-prefix direction in the actual
affordable span, or construct its integral reciprocal relation at
the stated price. The two coordinate cones are not added before
contact without a separate composition proof.

The [numerator correction test](reciprocal_correction/_index.md)
shows why fixing the low numerator coefficients to those of P=1
does not supply this membership. On L756's period family the
affordable span consists of (A T,B T), with deg T<=m=L-p.
The functional `[z^(m+1)](P/A)` annihilates that span and
excludes every nonzero constant numerator jet through m+1.
Starting with the square correction jet J=L-r therefore requires
shortening that contiguous jet by at least p-r=Omega(M/d)
degrees. The truncated inverse T=(1/A)_(<=m) gives a sharp, inexpensive
positive-prefix repair, with all cancellations priced. This
is not a lower bound on arbitrary exceptions: the multiplier
(1-z)(1-2z) gives a cheap C_7 repair changing just two
positions inside the original low jet. The family already had
a cheap period row, so these repairs add no
arbitrary-word coverage. Free selection inside an explicitly
short span has a retained finite certificate; its uniform
binary feasibility and price remain the missing theorem.

---
name: research/models_computation/native_source_modules/face_transport
title: "Complete price transport between native head problems"
desc: "An exact dual update pays new columns, face departure and removed rows; native certificates refute free face propagation and separately minimizing its departure."
tags: []
sources: []
created: 2026-10-30T02:52:13Z
updated: 2026-10-30T02:52:13Z
---

# Complete price transport between native head problems

This is an author-recorded argument and a finite exact test of the
[source-conditioned head supplier](first_odd.md). It gives no cofinal
upper bound or independent verification tier. The construction acts on
actual minimizing contacts, so the
[slow-sign examples for arbitrary contacts](quotient_metric.md) are not
used as counterexamples to a theorem about those minimizers.

The proposed route is to propagate cheap native heads through growing
windows, pay each boundary correction, and telescope a useful bound at
one unchanged ordinary source. Preserving a recorded optimal dual face
fails at two tested transitions. Increasing degree repairs one such
failure, but retaining the face costs more than the unrestricted optimum.
Minimizing departure from the face separately also fails to minimize the
full price. The exact coupled problem below remains open at the required
source scale. These failures decide between concrete versions of the
propagation route; they do not obstruct all source-conditioned selectors.

## The exact update, including both kinds of boundary

Use the literal positive ternary orbit from N and

```text
g_i=2^i e_i/3^o_(i+1),  t_i=N+sum_(j<i)g_j.
d=D+1, b=M-D-1, G_(r,s)=g_(s+r), 0<=r<b, 1<=s<=d.
q=min{||a||_1:Ga=0, sum a=1}.
```

The head is in chronological window-start order. Polynomial coefficients
are recovered in the reverse order, as below. Assume the constraint set
is nonempty. Let a be a minimizer and let a complete optimal dual be

```text
sigma_s=lambda+sum_(0<=r<b)mu_r g_(s+r),
|sigma_s|<=1, lambda=q, sigma_s a_s=|a_s|.             (T1)
```

The last equality follows term by term from primal-dual equality and
nonnegative defects |a_s|-sigma_s a_s. The equations also provide an
elementary certificate of optimality, without any assumption about the
discovery algorithm.

Take a new native cut with d'>=d, window length b', and the same original
N. Write any new normalized head as (alpha,z), separating its first d
columns from the new columns. Set c=min(b,b') and define

```text
eta_s=lambda+sum_(0<=r<c)mu_r g_(s+r),  d<s<=d',
Psi(alpha)=sum_(s<=d)(|alpha_s|-sigma_s alpha_s)>=0,
R(alpha)=sum_(c<=r<b)mu_r sum_(s<=d)alpha_s g_(s+r).
```

Then the entire new head price is exactly

```text
||(alpha,z)||_1-q
 = sum_(d<s<=d')(|z_s|-eta_s z_s)+Psi(alpha)+R(alpha). (T2)
```

To prove (T2), replace |alpha_s| by sigma_s alpha_s plus its defect,
substitute (T1), and use the new zero-convolution equations for r<c.
Their old-column part equals minus their new-column part. The sum
constraint gives sum alpha=1-sum z. The unused old rows give precisely
R. No new coefficient beyond the new cut is used: R reads only the old
columns of old rows. In particular R=0 when b'>=b.

The added rows remain constraints, even though they are absent from
the displayed dual objective. Put u=alpha-a. For b<=r<b' they require

```text
sum_(s<=d)u_s g_(s+r)+sum_(d<s<=d')z_s g_(s+r)=-e_r,
e_r=sum_(s<=d)a_s g_(s+r).                            (T3)
```

The shared rows have zero right side, and sum u+sum z=0. Thus a small
boundary residual e is not a free correction. Equations (T2)-(T3)
retain its complete cost and all signs. Adding columns at fixed b can
only lower q; adding rows at fixed d can only raise it. A path changing
both has no monotonicity consequence.

The zero-departure face is explicit. Psi(alpha)=0 precisely when each
old coordinate with |sigma_s|<1 is zero, while coordinates with
sigma_s=1 or -1 have the corresponding weak sign. This includes the
old zero coordinates: giving one the wrong sign has positive cost even
when no old nonzero coefficient changes sign. Consequently the complete
zero-departure continuation is a finite cone problem in these old signed
columns and both signs of every new column. A functional nonnegative on
all those columns and negative on the required sum-one image proves
infeasibility.

## Complete boundary elimination and its missing estimate

For b'>=b one may eliminate the old coefficients exactly. Augment the old
G by its sum row, choose an invertible column basis B containing the
support of a basic old optimum, and call all remaining new-system
columns T, including unused old columns. In those coordinates let

```text
a_B=B^(-1)(0,...,0,1)^t, V=B^(-1)H_T,
S=R_T-R_B V, e=R_B a_B,
```

where R contains all added rows. The complete new problem is

```text
min { ||a_B-Vz||_1+||z||_1 : Sz=-e }.              (T4)
```

This follows by solving the shared rows and sum row before the added
rows. No support restriction on T is allowed. Singular intermediate
orders cause no problem if a valid old basis exists; if rank changes
require a different basis, that basis and its full inverse must be paid.
Equation (T4) is a usable exact construction, not a bound for that inverse.

Even the best departure alone is insufficient. Define

```text
delta=min{Psi(alpha): G'(alpha,z)=0, sum(alpha,z)=1}. (T5)
```

Its linear program allows every new column and all old signs. The
finite tests below certify its minima, including a positive one and
an attained zero at a wider degree. The full problem (T2) still couples
Psi with the signed new-column term and any removed rows. An optimizer
of (T5) need not minimize their sum.

Nor does small absolute boundary error bound delta without a condition
number. Replacing every g_i by tau*g_i, tau>0, leaves all head spaces,
sigma, eta, Psi and delta unchanged when mu is divided by tau; e is
multiplied by tau. Thus no scale-independent estimate delta<=C||e||
can follow from this algebra. This rescaling is an algebraic control,
not another literal orbit at N. It does not refute an estimate using
the full arithmetic of one fixed source. The exact failure point of
the analytic repair is the cost of solving (T3) or (T4) in the coupled
signed metric; summability of g supplies no such bound.

## Exact finite decisions at unchanged sources

All inputs are rational certificates, reconstructed from native integer
orbits by `evidence/main.py --part face_transport`. The five original
head optima are the three in `assets/joint_contacts.json` and the
source-63728127 head certificates at (198,107) and (254,142) in
`assets/first_odd_contacts/`. Every entire prefix is nonrepeating and
every high window contains an actual odd input. The first three share
the single original

```text
N=14038596381612258492094717403681371.
```

The following decimals display exact rational equalities in (T2).

| Old (M,D) | New (M,D) | New-column term | Departure Psi | Removed rows | Change in q |
| --- | --- | --- | --- | --- | --- |
| (98,57) | (126,71) | -0.3599077594 | 0.0259738481 | 0 | -0.3339339112 |
| (98,57) | (126,79) | -0.3428952389 | 0.0011427216 | 0 | -0.3417525173 |
| (126,71) | (126,79) | -0.0124919115 | 0.0100177558 | -0.0053444504 | -0.0078186061 |
| (198,107) | (254,142) | -0.4742491186 | 1.0493249372 | 0 | 0.5750758186 |

The last row uses N=63728127. Its new-column term itself contains
reward about 0.6427359585 and cost about 0.1684868399. It activates
15 old zeros and reverses 18 old nonzero signs. The positive departure
more than consumes the net new-column gain. This explains the retained
increase from about 2.36378 to 2.93885 without assuming monotonicity.

Two exact Farkas vectors refute zero-departure continuation for the
recorded old duals at (98,57)->(126,71) and
(198,107)->(254,142). At the first original, increasing the new degree
to 79 gives a complete face-preserving repair. Its exact restricted
minimum is

```text
731411224710212344472521 / 712894608414184046453705
 = 1.0259738481...,
```

strictly above the unrestricted new optimum 1.0181552420.... The
same face can therefore survive at a wider degree, without attaining
the improved full minimum. This is not a no-propagation theorem.

The full departure minima (T5) for those three transitions, in the
order narrower first original, wider first original, source 63728127,
are respectively

```text
0.0259738481361474..., 0, 0.4556511521762917....
```

For the first, delta=q_(126,71)-1 exactly, and its retained minimizer
also minimizes the whole head norm. For the last, the retained
departure minimizer instead has head norm 4.0997621527..., larger than
the full optimum 2.9388516901.... Optimizing the departure separately
therefore does not preserve the full optimum. No claim that every
departure minimizer has that larger norm is needed or made.

The old dual is part of the scope of a face statement. It need not be
unique. Adaptive reselection must keep all old dual inequalities and
the old objective; arbitrary reassignment of zero-coordinate signs
does not define another optimal dual. The retained test of reselection
uses the exact old and new optimizing heads. At each first-original
transition from (98,57), a seven-term rational Farkas certificate rules
out every old optimal dual that would have zero departure on the
retained new optimal head. At source 63728127, one old nonzero
coordinate already has opposite signs in the two retained heads,
which rules out such a common subgradient directly. This excludes
zero-cost dual reselection for those specified head pairs, not all
adaptively chosen heads at future cuts. The wider face-preserving
head above is a concrete surviving alternative with its larger norm.

## Full original price and the unresolved consumers

For a chronological normalized head a_s, put

```text
A_j=a_(D+1-j)/2^j,
P_i=2^(-i) sum_(j<=i) a_(D+1-j) g_(i-j),
Z=N A(2)+P(2), W=N sum|2^j A_j|+sum|2^i P_i|.
```

Every new retained head is checked against the full contact AE-P=0
modulo X^M. Least clearing and division by the entire original affine
content give value 2^K v, v odd. Its divisor price is |v|W/|Z|. None
of the small displayed head norms refunds v. For example the wider
face repair has K=131 and odd endpoint 3676373154709897797.

The [first-odd argument](first_odd.md) compares q-1 and W/Z-1 at the
same asymptotic scale, paying every low coefficient. Under hypothetical
literal divergence it requires a cofinal upper q-1=o(1/X_D), or the
sufficient o((2/3)^D), at guarded cuts with M-D tending to infinity.
The native lower remains positive at that scale. The needed universal
upper is L529-equivalent by contradiction and vacuity, not a confirmed
strictly weaker keystone. Its relation to the entire seven-interface
source-tool target is unknown. The acting tool supplied here is (T2)
or its complete boundary formulation (T4), together with exact dual
separators for proposed continuation rules.

The update identity is algebraic and excludes none of the control
cycles. The 3x-1 cycles at 5 and 17 lack positive deposition; the
5x+1 cycles at 13 and 17 do not supply bounded divergent ternary
completion or its eventual balanced guard. The positive ceiling-3/2
source spends a ternary factor at an even step and fails the literal
first-odd clock. All three positive zero fixtures retain zero source
evaluation; a changed coefficient face cannot make them useful. The
normal slow-sign family has moving originals and supplies arbitrary
contacts, not these optima. Its scoped contraction failure persists.

No bound on GE root credit, infinite exclusion at any of the three
ratios, cumulative mixed-block phase, whole growing reset, fixed-u0
stabilization, originally paid re-entry, or common-endpoint population
follows. Those applications retain their native charts, all coefficients
and denominators, primitive content, root credit and nonunit endpoints.
Full C additionally needs admissible generation and universal occurrence
of a nonzero primitive an+b at unchanged n with both
v2(an+b)>=K and |an+b|<2^K. Those suppliers remain open.

Post-mortem: fixed-face propagation is false at its stated finite scope;
degree enlargement and paid departure both repair existence. Neither
provides a source-conditioned rate. The next useful estimate must
couple the new-column reward to the cost of satisfying every boundary
row, with adaptively selected old duals if needed. The present tests
give no quantitative inequality for that coupling on a hypothetical
infinite ordinary source. Repeating finite minima or using absolute
tail smallness would leave this same gap unpaid.

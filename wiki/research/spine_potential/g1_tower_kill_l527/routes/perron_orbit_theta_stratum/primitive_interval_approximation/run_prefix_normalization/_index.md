---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization
title: Run-prefix normalization for arbitrary depths
desc: |
  An exact integer contact matrix for variable run depths, with
  simultaneous literal error and affine-orbit height bounds.
  Refinement to individual odd steps removes the varying odd
  denominator profile. Uniform selection and nonvanishing remain open.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T18:24:31Z
---

# Run-prefix normalization for arbitrary depths

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/evidence/_index|evidence/]]: Literal inverse iteration, integral contact, valuation, height,
denominator cancellation and odd-step refinement are checked on
explicit ordered windows, with an actual zero-form control.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/odd_step_refinement|odd_step_refinement]]: Splitting every run into single odd steps turns the variable-depth
contact matrix into a dyadic matrix. Sliding zero-gap discrepancy
prices its short vectors and gives a positive margin under explicit
balanced-window hypotheses. Evaluated escape remains separate.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/word_scope_controls|word_scope_controls]]: Exact DIV*/TENDING constructions have no depth plateaus, or have
arbitrarily long bursts of depth six between deep pd anchors.
They fence off an all-runs depth inference in the variable-depth
approximation program; no integer realization is asserted.

***

This author-recorded construction by Plasma AI extends the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|constant-depth
integer-form interface]] to arbitrary ordered blocks. It proves an
exact sufficient certificate criterion, not a supplier of such
certificates on every DIV*/TENDING word. Its
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/odd_step_refinement|odd-step
refinement]] removes the varying powers of 3 from the contact matrix.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/word_scope_controls|scope
controls]] show why bounded-depth blocks must remain in the domain.

## 1. Exact ordered coefficients

Take M successive blocks `1^(d_i)0^(g_i)`, with d_i>=1 and
g_i>=0, beginning at an odd position and ending at the next odd
position after the last block. For maximal one-runs, g_i>=1.
Allowing g_i=0 permits splitting a run into smaller blocks;
it changes neither the word nor its seed. Write

```text
a_i=d_i+g_i,  A_i=sum_(j<i)a_j,  D_i=sum_(j<i)d_j,
t_i=A_i-i,   v_i=1-2^(d_i)/3^(d_i),
f_i=2^(t_i)(3^(d_i)-2^(d_i))/3^(D_(i+1)),
F_M(z)=sum_(i<M)f_i z^i.
```

For the literal shifted seed y, inverse iteration of each block gives

```text
y=-F_M(2)+(2^(A_M)/3^(D_M)) y_after,                 (1)
```

where y_after is odd in Z_2. This is an identity for the actual
word, including its order. Every f_i has an odd denominator and
v_2(f_i)=t_i. In particular no aggregate numerator is called a unit.

## 2. Integral contact without an unpriced denominator

Choose integers M/2<ell<M-1, and put u=ell+1, r=M-ell-1.
The index b below runs from 1 to u. For an integer vector
W=(W_0,...,W_ell), set

```text
b=u-j,
Q_j=2^(t_u-t_b) 3^(D_b) W_j,
Q(z)=sum_(j<=ell)Q_j z^j,
P(z)=trunc_(<=ell)[Q(z)F_M(z)].                     (2)
```

Every coefficient of P is integral. Indeed a term contributing
to its coefficient n<=ell has i=n-j<=b-1, so D_(i+1)<=D_b;
the displayed factor 3^(D_b) clears its entire denominator.
All powers of 2 in (2) are nonnegative because a_i>=1.

For h=0,...,r-1 define

```text
L_h=max_(1<=b<=u)(D_(b+h+1)-D_b),
U_(h,j)=2^(t_(b+h)-t_b) (3^(d_(b+h))-2^(d_(b+h)))
        *3^[L_h-D_(b+h+1)+D_b],    b=u-j.
```

Let V be obtained by dividing each positive integer row of U
by its exact gcd. Then

```text
VW=0  iff  Q F_M-P=0 mod z^M.                     (3)
```

To check (3), consider the coefficient n=u+h of QF_M.
Divide it by 2^(t_u) and multiply by 3^(L_h). The resulting
coefficient is precisely the h-th row of U applied to W.
Only nonzero rational scalars were removed. Thus (2) is a
rational linear isomorphism from ker_Q V onto the space of
order-M rows of degree at most ell. It also sends integer
kernel vectors to integer rows. Surjectivity over integers
is neither asserted nor needed.

If v_h=max_j V_(h,j), an integer H>=1 satisfying

```text
H^(u-r) > (2u)^r product_(h<r) v_h                 (4)
```

supplies a nonzero W in ker_Z V with ||W||_infinity<=H.
More generally replace u-r by u-r-s to obtain W outside
any prescribed rational subspace of dimension at most s,
provided u-r-s>0. This is the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/degree_slack|cube-fiber
counting argument]], with each row's actual range retained:
the image of [0,H]^u has at most
`(2u)^r(H+1)^r product v_h` points, and a fiber contained
in a translate of an s-dimensional space has at most
(H+1)^s points. Equation (4) contradicts that bound if every
short kernel difference lay in that space.

The factors 3^(L_h) are an actual price in this coarse
matrix. Treating them as harmless would be an error.
The odd-step refinement below removes them by an exact
change of block partition, rather than by omitting their height.

## 3. Precision and height in the same coordinates

Define the interval gain and the local affine orbit

```text
K_r=min_(1<=b<=u)(A_(b+r)-A_b),
S_b=sum_(i<b) (2^(A_i)/3^(D_i))v_i,
X_b=(3^(D_b)/2^(A_b))(1+S_b),
X_sum=sum_(b=1)^u X_b.                             (5)
```

All X_b are positive. They are the word-prescribed affine
orbit of the real starting value 1 at the stated block
boundaries. For y=N_y/B_y rational in lowest terms, B_y>0
odd, and an integer kernel vector W, put

```text
I=B_y P(2)+N_y Q(2),   H(y)=max(|N_y|,B_y).
```

The two simultaneous bounds are

```text
v_2(I)>=A_u+K_r,                                   (6)
|I|<=H(y) ||W||_infinity 2^(A_u) X_sum.             (7)
```

The valuation inequality includes I=0, with infinite valuation;
it does not establish nonvanishing.

For (6), a term of `(QF_M-P)(2)` at degree n>=M with
i=n-j and b=u-j has valuation at least

```text
(t_u-t_b)+t_i+n = A_u+A_i-A_b
                 >=A_u+K_r.
```

Here i=b+n-u>=b+r. Every omitted term in the literal
tail has valuation at least A_M+v_2(Q(2)), which is also
at least A_u+K_r: Q(2) is an integer and the choice b=u
in (5) gives K_r<=A_M-A_u. Equation (1) now proves (6).

For (7), evaluate (2) at 2 before taking absolute values:

```text
Q_j 2^j = W_j 2^(A_u-A_b)3^(D_b),
P(2) = sum_(j<=ell) W_j 2^(A_u-A_b)3^(D_b) S_b.
```

The triangle inequality therefore gives
`|P(2)|+|Q(2)|<=||W||_infinity 2^(A_u)X_sum`.
Multiplying by H(y) proves (7). Consequently a nonzero
I is impossible whenever

```text
2^(K_r) > H(y) ||W||_infinity X_sum.                (8)
```

The prefix factor 2^(A_u) cancels because it occurs on
both sides of proved bounds. No denominator is discarded.

There is also an exact finite error test. Set

```text
E=Q(2)F_M(2)-P(2),
e=v_2(E),       tau=A_M+v_2(Q(2)).
```

For E and Q(2) nonzero with e!=tau, the actual valuation
of I is min(e,tau), since B_y and y_after are odd.
A tie gives only a lower bound. Zero terms are handled
separately, never assigned a finite valuation.

Let c=gcd(P(2),Q(2))>0. Dividing the integer form by c
reduces its valuation by v_2(c) and its size bound by c.
The 2-part is paid on both sides; only the odd part can
improve the comparison. Criterion (8), which ignores this
possible improvement, is sufficient.

## 4. Literal nonvanishing and the full-word obligation

For a hypothetical fixed rational seed nu, every actual
shifted odd value y has denominator dividing the fixed odd
denominator of nu. The cylinder identity gives

```text
H(y)<=C_nu(1+X_start),                             (9)
```

where X_start is the global word-prescribed affine orbit
starting at 1, at the chosen window start. The constant
depends only on nu. This is the fixed-denominator argument
of [[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824]],
and also follows by clearing the cylinder's 2-power using
y in Z_2. No assumption of an integer realization is used.

Thus cofinally many windows with

```text
K_r-log_2||W||_infinity-log_2 X_sum
   -log_2(1+X_start) -> +infinity                   (10)
```

exclude a rational nu if each supplies a nonzero literal form.
Two rows whose evaluated pairs `(P(2),Q(2))` are linearly
independent supply such a form, using the larger of their
two weight bounds in (10). For positive realizers, a single
row with P(2)Q(2)>0 suffices. Formal polynomial independence
alone does not suffice.

The signed equality control is exact: the periodic word
`(1^6 0)^infinity` has seed `-665/601`, and its model row
has a zero literal form. Contact and a short weight vector
cannot be promoted to nonvanishing. This word is not a
TENDING counterexample.

The construction covers every word with infinitely many
ones, after any finite opening zero segment. In the
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]
target, words with finitely many ones fail DIV*: their
positive affine orbit eventually halves forever. The
construction therefore loses no DIV*/TENDING word.

What remains open is a **supplier**: use actual TENDING
and DIV*, or extra arithmetic of a literal rational
realizer, to obtain (10) and evaluated nonvanishing.
The refined matrix gives a concrete successor for that
task. Neither TENDING nor DIV* has been shown to imply
the required discrepancy bounds or an evaluated escape.

The starting height and the local orbit can also be kept
correlated. If the window starts at global position s and
y_s=N_s/B_s, evaluation before taking absolute values gives

```text
I=B_s 2^(A_u) sum_j W_j y_(s+A_(u-j)).
```

For a fixed rational original seed nu=a/c, c>0 odd,
the denominator B_s divides c and
`|y_t|<=max(|nu|,1) X_t`. Hence the alternative sufficient
margin is

```text
K_r-log_2[sum_j |W_j| X_(s+A_(u-j))] -> infinity.   (11)
```

The fixed factor H(nu)=max(|a|,c) is absorbed eventually.
This can save a local recovery that (10) charges again
after a global height drop. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|chronological
construction]] proves this identity, retains every parity
position in a different integral matrix, and reduces its
height supplier to an explicit bounded-increment profile
inequality. Its
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/tending_controls|literal
controls]] refute balance and a universal upper zero-gap
slope as consequences of TENDING. They still have positive
actual height margins. Neither (11) nor the chronological
alternative has a proved universal supplier or evaluated escape.

## 5. Exact specialization and evidence

For constant d and a_i=a+b_i, b_i in {0,1}, put
D=3^d, c_i=2^(sum_(j<i)b_j), and let (P_old,Q_old)
be the parent normalized row from the same W. Equations
(2) give exactly

```text
Q(z)=D^(ell+1) Q_old((2^(a-1)/D)z),
P(z)=(D-2^d)D^ell P_old((2^(a-1)/D)z).
```

At z=2 these are `DQ_old^h` and
`(D-2^d)P_old^h`, with both old entries homogenized to
degree ell. The literal integer form is exactly the
parent form, including every power of 3. The primitive
contact matrices also coincide row by row. This is
composition with the arbitrary-order polynomial, not
a count-only replacement for it.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/evidence/_index|exact
checker]] reconstructs that specialization, varying-depth
rows, odd-step refinements, actual errors, gcd prices
and the signed equality control. Its finite cases do
not establish the universal supplier in Section 4.

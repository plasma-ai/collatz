---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact
title: Chronological contact and the correlated global height
desc: |
  Retaining every parity position gives an integral contact matrix
  with entries zero or powers of three. An exact evaluation identity
  pays the global affine height directly. L849 supplies affordable
  rows for every DIV* word by rectangular counting. L850 supplies
  a nonzero evaluated pair at limiting growth; literal escape remains open.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-21T04:46:49Z
---

# Chronological contact and the correlated global height

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/_index|evaluated_escape/]]: Odd content supplies a nonzero evaluated row for every DIV* word
with a limiting growth rate, including all logarithmic-depth
choices. Two-column selection fails on an admissible family.
A higher-derivative shortcut fails on an actual orbit prefix;
the correct certificate uses all lower denominator jets, and
weight-lattice saturation preserves its price and can strengthen it.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evidence/_index|evidence/]]: Exact ordered contact, primitive and zero equations, integer
reconstruction, literal precision, correlated global height,
denominator loss and a signed equality control.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/rectangular_supplier|rectangular_supplier]]: A limsup contact profile and a correlated deficit integral give
affordable chronological rows for every DIV* word, recorded as L849.
Evaluated escape at that price remains the exact missing link.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/tending_controls|tending_controls]]: Two arbitrary-choice DIV*/TENDING families refute balanced-window
and bounded-gap-slope suppliers. A future large run shields a
zero-gap slope of ten while every fixed-cluster ratio remains
below its exclusion threshold. Explicit affordable windows show
why neither control refutes the actual contact price.

***

This is an author-recorded construction by Plasma AI toward
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. It supplies
an all-word integer-form interface and a different contact matrix.
[[theory/g1_tower/L849_chronological_height_supplier/_index|L849]]
supplies cofinal affordable rows for every DIV* word at author
standing. [[theory/g1_tower/L850_limiting_growth_evaluated_rows/_index|L850]]
also supplies a nonzero evaluated pair when the growth rate has a
limit. Literal nonvanishing and all-word realizer exclusion remain open.
It retains every parity position. Its coefficients are not compressed
according to gap counts, and no near-unit theorem is used.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/_index|run-prefix
construction]] remains available. Two stronger proposed suppliers for
that construction are false: balanced windows with negligible starting
height, and a universal upper zero-gap slope of 3/2. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/tending_controls|literal
controls]] prove both failures, without asserting that the actual
optimized height price fails. Chronological contact requires
neither premise. Its remaining obligation is evaluated nonvanishing
within the supplied height price.

## 1. Keep the complete ordered parity window

Let w be any infinite parity word. Let X_t be its positive real affine
orbit starting at X_0=1, using the branch prescribed by w at every
position. Thus X_t is exactly the symbolic height in
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]], at tier 0.
Assume temporarily that its literal 2-adic seed is a rational number
nu=a/c in lowest terms, c>0 odd. Write y_t for the rational affine
orbit starting at nu. The parity-seed identity makes y_t a 2-adic
integer, so its reduced denominator divides c. It also gives

```text
|y_t| <= max(|nu|,1) X_t.                           (1)
```

Indeed y_t=P_t(nu+S_t), X_t=P_t(1+S_t), with P_t>0 and
S_t>=0. This is a bound at the real place, not an identification of
a real infinite series with its 2-adic sum.

Choose a window starting at position s, with N parity letters
epsilon_i=w_(s+i). Set

```text
O_i=sum_(j<i)epsilon_j,
S_b=sum_(i<b) epsilon_i 2^i/3^(O_(i+1)),
F_N(z)=sum_(i<N) epsilon_i z^i/3^(O_(i+1)).
```

The literal identity and the local affine transport are

```text
y_s=-F_N(2)+(2^N/3^(O_N))y_(s+N),
y_(s+b)=(3^(O_b)/2^b)(y_s+S_b).                   (2)
```

Zeros in F_N are actual zero coefficients. There is no assumption
that s or s+N is odd. The endpoint's parity will matter if an exact,
rather than lower, valuation is claimed.

Choose 0<=ell<N-1, put u=ell+1 and r=N-u, and index columns by
b=u-j, 0<=j<=ell. For integer weights W_j define

```text
Q_j=3^(O_b) W_j,
Q(z)=sum_(j<=ell) Q_j z^j,
P(z)=trunc_(<=ell)[Q(z)F_N(z)].                    (3)
```

Both P and Q are integral. For a nonzero contribution to P_n,
i=n-j<b, so O_(i+1)<=O_b and its denominator divides 3^(O_b).
In particular their coefficient height satisfies

```text
max(||P||_infinity,||Q||_infinity)
 <=u 3^(O_u) ||W||_infinity.                      (4)
```

Equation (4) is an explicit coefficient bound. The sharper evaluation
bound below does not replace it by an unpriced primitive normalization.

## 2. The primitive matrix has zeros and powers of three

For each h=0,...,r-1 and b=1,...,u set

```text
J_h={b:epsilon_(b+h)=1},
a_(h,b)=O_(b+h+1)-O_b.
```

If J_h is empty, that contact equation is identically zero and is
discarded. Otherwise put

```text
L_h=max_(b in J_h) a_(h,b),
m_h=min_(b in J_h) a_(h,b),  Delta_h=L_h-m_h,
V_(h,j)=epsilon_(b+h) 3^[L_h-a_(h,b)],  b=u-j.      (5)
```

Each retained row has gcd 1 and maximum 3^(Delta_h), because a
column attaining L_h has entry 1. Moreover

```text
VW=0  iff  QF_N-P=0 mod z^N.                      (6)
```

For the coefficient at n=u+h, multiply the contact equation by
3^(L_h). Equation (3) gives exactly the row (5). All other
coefficients below order N are already removed by the truncation.
The map from ker_Q V to the contact space is a rational linear
isomorphism and sends integral weights to integral polynomials.
No integral-surjectivity assertion is needed.

The zero positions in (5) and the ordered differences of O are both
essential. Replacing them by the total number of ones changes the
matrix. This is a different contact module from the odd-step module:
the formal degree now counts elapsed parity positions.

Let R be a subset of retained rows spanning their rational row space,
and q=|R|. Taking all retained rows is allowed without a rank
calculation. If u>q, the cube count supplies a nonzero integer W of
norm at most 2^B whenever

```text
B(u-q)>q log_2(2u)+alpha sum_(h in R) Delta_h,
alpha=log_2(3).                                   (7)
```

If row selection is used, its spanning property must be established;
counting only some equations without that property is invalid. For
ell>N/2 one has u>r>=q automatically.

A version allowing different column sizes is also exact. For a
nonempty column set J and positive integers H_j, restrict V to those
columns and choose rows R spanning the restricted row space. If

```text
product_(j in J)(H_j+1)
 >product_(h in R)[1+sum_(j in J)V_(h,j)H_j],        (8)
```

two points of the integer box have the same image. Their difference
is a nonzero kernel vector supported on J, with |W_j|<=H_j.
The corresponding height price is the weighted sum in (10), not
max H_j times an unrelated local height. No lattice search or
unproved last-successive-minimum estimate is hidden in (7) or (8).

## 3. Precision and global height of the same integer

Write y_s=A_s/B_s in lowest terms, B_s>0 odd, and form

```text
I=B_s P(2)+A_s Q(2).
```

The literal tail and (6) give v_2(I)>=N. Evaluating (3) before
taking absolute values gives a stronger identity:

```text
I=B_s 2^u sum_(j<=ell) W_j y_(s+u-j).              (9)
```

To verify it, Q_j 2^j=2^u W_j 3^(O_b)/2^b and
P(2)=2^u sum_j W_j 3^(O_b)S_b/2^b. Apply (2).
Because B_s divides c, (1) yields the simultaneous bounds

```text
v_2(I)>=N=u+r,
|I|<=H(nu) 2^u sum_(j<=ell)|W_j| X_(s+u-j),
H(nu)=max(|a|,c).                                 (10)
```

Thus a cofinal supply of nonzero literal forms with

```text
r-log_2[sum_j |W_j| X_(s+u-j)] -> +infinity         (11)
```

excludes a fixed rational nu. A sufficient cube-price version is

```text
r-B-log_2[sum_(b=1)^u X_(s+b)] -> +infinity,        (12)
```

with B satisfying (7). For a positive integer realizer, a row with
P(2)Q(2)>0 makes I nonzero. Two rows with independent evaluated
pairs also suffice, using a bound valid for both. A formal pair is
insufficient, and a zero evaluated pair is never a certificate.

The same calculation sharpens the run-prefix interface. In that
notation the exact identity is

```text
I=B_s 2^(A_u) sum_j W_j y_(s+A_(u-j)).
```

Consequently its height cost can be replaced by
`H(nu) sum_j |W_j| X_(s+A_(u-j))`, after cancelling 2^(A_u),
while retaining its proved interval gain K_r. This avoids separately
charging the starting height and a later local recovery from a height
drop. Both upper bounds are valid; the global one is always at least
as strong up to the fixed constant. Indeed, if X_b^loc is the affine
orbit started at 1 at s, then

```text
X_(s+A_b) <= max(1,X_s) X_b^loc.
```

All denominators are still paid. For c_0=gcd(P(2),Q(2))>0,
division by c_0 lowers the valuation by v_2(c_0) and the size
bound by c_0. For an exact finite error, set

```text
E=Q(2)F_N(2)-P(2),
tau=N+v_2(Q(2))+v_2(y_(s+N)).
```

When the terms are nonzero and v_2(E)!=tau, the valuation of I
is their minimum. A tie gives only a lower bound. If the endpoint
is odd then v_2(y_(s+N))=0; otherwise that term cannot be dropped.
Zero terms are handled separately. The periodic signed rational
control in the evidence shows why (11) cannot omit nonvanishing.

## 4. A bounded-increment profile problem

Here the chronological coordinate offers a concrete new operation:
macroscopic profiles lie in a compact class with bounded increments,
even when odd-step zero gaps have no bounded slope. This uses DIV*
and does not presume a limiting parity density or an H1 depth bound.

For the global real orbit X_t starting at 1, now write
O_n=sum_(t<n)w_t for the global odd count, and put

```text
E_n=sum_(t<n,w_t=1) log_2(1+1/(3X_t)).
log_2 X_n=alpha O_n-n+E_n.                         (13)
```

This follows from each prescribed affine step. If DIV* holds then
X_t tends to infinity, so E_n=o(n), by the elementary arithmetic-mean
limit for a sequence tending to zero. E is increasing, so its error
is uniform on every bounded multiple of n. Also the all-one affine
orbit bounds X_t above: X_t<=2(3/2)^t-1.

Piecewise linear interpolations of O_(floor(Tt))/T are 1-Lipschitz.
Along any sequence T tending to infinity, a subsequence therefore
converges uniformly on bounded t intervals. This compactness follows
directly by selecting convergent values on successively finer finite
rational grids and using the Lipschitz bound between grid points.
Equation (13) identifies the corresponding height profile U:

```text
U(t)=alpha lim O_(floor(Tt))/T-t,
U(0)=0, U(t)>=0,
-(t-s)<=U(t)-U(s)<=kappa(t-s)  for s<=t,
kappa=alpha-1.                                    (14)
```

The lower bound U>=0 uses eventual X_t>=1; the finite opening
positions contribute o(T). These are necessary profile conditions,
not a characterization of rational realizers or of TENDING words.

There is a sufficient, explicitly priced profile inequality. Choose
sigma>=0, u>r>0 with sigma+u+r in the profile's interval
of definition. Put

```text
D(h)=max_(sigma<=b<=sigma+u)[U(b+h)-U(b)]
     -min_(sigma<=b<=sigma+u)[U(b+h)-U(b)],
J(U;sigma,u,r)
 =r-max_(sigma<=b<=sigma+u)U(b)
    -(1/(u-r)) integral_0^r D(h) dh.               (15)
```

If J>0, take chronological windows whose scaled start, u and r
converge to these parameters. In (5), taking maxima and minima over
all columns instead of only J_h enlarges the range. Uniform profile
convergence and (13) therefore give

```text
alpha Delta_h <= T D((h+1)/T)+o(T)
```

uniformly in the contact rows. The term alpha sum Delta_h in
(7) is at most
`T^2 integral_0^r D(h)dh+o(T^2)`. The counting logarithms are
O(T log T), and division by u_T-r_T gives O(log T), not a
linear price. Finally

```text
log_2 sum_(b=1)^(u_T) X_(s_T+b)
 =T max_(sigma<=b<=sigma+u) U(b)+o(T).
```

Use all r_T equations, retaining zero ones with a unit factor when
convenient. Equations (7) and (15) now prove (12) with margin at
least T J-o(T). Endpoint rounding changes only o(T). This is a
proved conditional supplier for the chronological construction.

The universal validity of the cube condition (15) is unproved and
is not needed by the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/rectangular_supplier|rectangular
supplier]]. Select scales attaining d=limsup (log_2 X_n)/n.
Their limit additionally has U(t)<=dt and U(1)=d. Writing
V=dt-U, K=3/5 and a=K-d, the bound
`integral_0^u V-r max V>=-a r^2` for u+r=1,u>r correlates
the input volume and image cost. With

```text
r=(1+d)/(29/5-3d), u=1-r, L=r-1/200, B=L-dr,
f(b)=min(B+db,L)-U(b),
```

the continuous rectangle surplus is at least 79/23200 and
`r-max_b(U+f)=1/200`. Transferring these widths to (8) proves
[[theory/g1_tower/L849_chronological_height_supplier/_index|L849's
all-DIV* height supply]]:

```text
sum_b |W_b|X_b<=2^(r_N-N/400)
```

for cofinally many prefixes, with integral P,Q, formal contact N
and coefficient height at most 2^(2N). This keeps every ordered
letter and requires neither TENDING nor a limiting parity density.
The proof is the infinite argument; a finite grid establishes
neither this supplier nor the stronger cube condition (15).

## 5. Current sketch and contribution interface

The held links are (2), the integral reconstruction (3)-(6), the
exact counts (7)-(8), and the simultaneous literal bounds (9)-(10).
They apply to every ordered parity word under the specified rational
seed hypothesis. L849 supplies the height part of (11) for every
DIV* word, at author standing and without assuming that the literal
form is nonzero. Its positive margin is at least N/400.

For words with a limiting growth rate,
[[theory/g1_tower/L850_limiting_growth_evaluated_rows/_index|L850]]
pays common-root removal using an additional power of three. It gives
contact order N, coefficient height at most 2^(5N/6), weighted price
at most 2^(11N/12), and a nonzero evaluated pair. Every arbitrary
choice in the logarithmic-depth family has growth rate zero and
admits the stronger price 2^(2N/3). The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/_index|evaluated-escape
account]] keeps its precise scope, a two-column failure inside that
family, and the correct lower-jet divisor consumer for repeated roots.

Actual literal nonvanishing within the supplied price remains a gap.
The logarithmic-depth binary-ratio construction evaluates at
2^a/3^d; this one evaluates at 2, and its matrix has zeros and powers
of three. A result about that binary-ratio kernel is not automatically
a selector for (5). Such an extension must preserve the formal
contact, coefficient height, global-height price, actual denominator
loss and evaluated nonvanishing together.

The controls below show that neither a global limiting gap average
nor a bound on every immediate next gap follows from TENDING.
Their actual height prices are positive on explicitly supplied
windows, so they are not counterexamples to the intended supplier.
The cube profile test remains an optional sufficient condition;
the rectangular supplier closes the required height link.
Literal escape at this price is the remaining mathematical question.
Nonlimiting growth also retains the evaluated-pair supplier gap.
No whole-target conclusion, independent tier or repair of L765 is
claimed. L699 is not a premise.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evidence/_index|exact
evidence]] checks the finite algebra, both endpoint parities,
global transport, zero-row handling and the signed equality control.
The arguments above, rather than those finite checks, establish
the stated universal conditional interfaces.

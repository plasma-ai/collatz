---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/geometric_centers
desc: Signed extrapolation has explicit valuation guards, but its fully paid primitive residual exceeds the clock on regular and burst words.
tags: []
sources: []
created: 2026-10-28T08:12:46Z
updated: 2026-10-28T08:12:46Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/geometric_centers

These are author-recorded arguments and finite controls, with no independent
review or tier promotion. The [entry point](evidence/_index.md) recomputes every
stated finite domain using exact integer and rational arithmetic. It does not
prove an infinite path exclusion or an unspecified theorem constant.

Use the notation and W14 in [the drift argument](drift.md).
For each finite prefix write 2^N_j m_j=3^S_j M+B_j. These center prices use
[[theory/g1_tower/L3784_rational_center_residual_charge/_index|L3784's joint
source-height charge]], with a=log_2(3), out removing powers of two and
three, and rational height H(u/v)=max(|u|,v) in lowest terms, v>0.

## Signed geometric centers and nonzero evaluations

This repair is not a past prefix center. For e with two available
increments set

```text
r_e=t_(e+1)/t_e,
A_e=U_e+t_e/(1-r_e).
```

The denominator is nonzero: v2(r_e)=K_e>=1. Write A_e=p_e/q_e
in lowest terms, q_e>0. The actual point and infinity forms are

```text
X_j=(2^{N_j}m_j,3^{S_j}),
L_(e,j)(Y,Z)=q_e Y-p_e Z, and Z.
```

At two and three use the coordinate forms. Point height is
h(X_j)=N_j+log m_j; primitive target height is h(A_e). The exact
form-normalized place product before point normalization is

```text
Pi_(e,j)=(3^{S_j}/2^{N_j})
                   |U_j-A_e|/max(1,|A_e|).     (P7)
```

A fixed positive proximity surplus requires Pi_(e,j)<=H(X_j)^(-delta)
for some fixed delta>0. Small target height alone is not that condition.

Here are two useful arithmetic guards. Put

```text
Z_e=3^{D_(e+1)} C_e-2^{K_e} C_(e+1).
```

It is odd and prime to three. Direct use of the TWO original integer
edges gives

```text
A_e=2^{N_(e+1)}
   [3^{D_(e+1)} C_e m_(e+1)-3^{D_e} C_(e+1)m_e]
   /(3^{S_(e+1)} Z_e).
```

The bracket is even. Thus, when A_e!=0,

```text
v2(A_e)>=N_(e+1)+1,   h(A_e)>=N_(e+1)+1.       (P8)
```

Independently, the expression

```text
A_e=2^{N_e}
  [3^{D_e}m_e Z_e+3^{D_(e+1)}C_e^2]
  /(3^{S_(e+1)}Z_e)
```

shows that the exponent of three in its reduced denominator is at most
S_e+max(D_e-D_(e+1),0)<S_(e+1). In contrast U_j has reduced denominator
exactly 3^{S_j}. Therefore A_e!=U_j for EVERY j>=e+1. This proves
nonzero evaluation, including A_e=0. A zero center merely gives
Pi=m_j>=1, not a small value. Neither guard is a proof of coherent
nondegeneracy for a moving-target theorem, which is not invoked.

The full source-one control tests all 32,640 pairs e+2<=j<=256.
Every evaluation is nonzero. There are 545 positive-surplus pairs,
but none among the 2,184 pairs with the EXACT height test
H(A_e)^20<=H(X_j). The best low-height diagnostic has e=1,j=52,
a target-height ratio below .045 and a negative surplus ratio.
These are finite tests, not a uniform theorem about arbitrary words.

## Curvature and the full primitive price on two complete-word families

The precise remainder is

```text
(1-r_e)(A_e-U_j)
  =r_e t_(j-1)+sum_(n=e+2..j-1)(r_e t_(n-1)-t_n). (P9)
```

If all future ratios satisfy 0<r_i<1 and r_(i+1)<=theta r_i for
one fixed theta<1, comparison with the geometric series proves

```text
(1-theta)t_e r_e^2 <= A_e-U_j
                  <=t_e r_e^2/(1-r_e), j>=e+2. (P10)
```

Thus early extrapolation has a strictly positive error, not just a
first-term error estimate. Together with (P8), W14, E_j=o(N_j), and
the cumulative growth bound, (P10) rules out simultaneous sublinear
target height and a fixed positive surplus in (P7), when the chosen
indices lie in this ratio regime. Indeed h(A_e)=o(N_j) forces
N_(e+1)=o(N_j), W14 gives N_(e+2)=o(N_j), and the lower bound in
(P10) is at least 2^{-o(N_j)}. Then Pi>=2^{-o(N_j)}. Bounded choices
of e in the ratio regime have a fixed positive lower error instead.
This is a scoped obstruction, not a general tail theorem.

Both named actual-word families satisfy (P10) with exact ratios.
For regular depths d_i=8+i and one even stretch letter,

```text
D_i=8+i, K_i=10+i, C_i=1,
r_i=(2^10/3^9)(2/3)^i, theta=2/3.
```

For depths d_i=10+6i and stretch 0(110)^{5+2i},

```text
D_i=20+10i, K_i=32+12i,
C_i=9^{6+2i}-8^{6+2i},
u_i=(8/9)^{6+2i},
r_i=(2^32/3^26)(2^12/3^10)^i (1-(8/9)^2 u_i)/(1-u_i).
```

The ratio r_(i+1)/r_i is less than theta=4096/59049 because
(1-u)(1-q^2 u)<(1-q u)^2 for 0<u,q<1. Every shallow letter is retained.
The exact 32-edge tests check 496 remainder bounds for each family.

Linear-height payment is a genuine further repair after the failure of
small targets. It must use the coefficient one from L3784.
Choose boundary centers q_0=A_e-M and q_k=0. The source shift q_0
is word-derived and positive, and is less than one for both families.
Indeed their first increment and first ratio are both below 1/8;
Q_e<=t_0/(1-r_0) and t_e/(1-r_e)<=t_0/(1-r_0), so q_0<2/7.
Write it as u/L in lowest terms. Put R=L B_j-3^{S_j}u and
g=gcd(3^{S_j}(LM+u),R), and let Q=R/g. These are the ACTUAL
centered residual and its COMPLETE primitive content, not a product
of separate curvature coefficients.

For e>=1 the exponent of three in L is exactly S_e. Its other
factors have log height O(e+1), so

```text
h(q_0)>=aS_e,    h(q_0)=aS_e+O(e+1).
```

For e=0 the corresponding bounds hold with a bounded error. These
facts follow directly from

```text
q_0=[B_e Z_e+2^{N_e}3^{D_(e+1)-D_e}C_e^2]
                                       /(3^{S_e}Z_e):
```

B_e is prime to three, D_(e+1)>D_e, and Z_e is prime to six. All
remaining local exponents and toll heights are O(e+1).

Increasing K makes the first curvature in (P9) the unique term of
least binary valuation. Indeed v2(r_e t_(n-1))=K_e+N_(n-1),
while v2(t_n)=N_(n-1)+K_(n-1)>K_e+N_(n-1). For j=e+2 use the terminal term. Consequently

```text
v2(R)=N_e+2K_e,   v3(R)=v3(L),
log out(R)=a(S_j-S_e)+O(e+1).                  (P11)
```

The last estimate follows from both sides of (P10), after multiplying
by L3^{S_j} and removing these EXACT smooth factors. All constants
depend only on the displayed family, not on M,e,j.

Because N_j>N_e+2K_e and the endpoint is an odd INTEGER,
v2(LM+u)=N_e+2K_e. Even allowing every outside prime shared with the
terminal bank, out(g)<=out(LM+u)<=(M+1)L/2^{N_e+2K_e}. Thus the
one-charge quantity required by L3784,

```text
J=log((M+1)H(q_0)out(Q)),
```

satisfies simultaneously

```text
J>=aS_e-O(1),
J>=N_e+2K_e+log out(R)
   >=aS_j-(a-lambda)S_e-O(j+1),                (P12)
```

where lambda=1 for the regular family and lambda=6/5 for the burst
family; N_i=lambda S_i+O(i). Optimize these two affine lower bounds
in S_e. Uniformly over EVERY allowed cut e,

```text
J >= [a^2/(lambda(2a-lambda))] N_j-O(j+1).      (P13)
```

The coefficient is greater than one, since its excess is
(a-lambda)^2/[lambda(2a-lambda)]. It is approximately 1.157692...
for the regular family and 1.062691... for the burst family. As
j=o(N_j) on these words, (P13) leaves no positive linear loss budget
for these centers, even with L3784, even with optimal primitive gcd
saving, and with the entire ordinary source paid. It does NOT exclude
the words or prove that every center construction has this price.

The regular case admits an especially transparent exact check. Here
Z_e=3^{D_(e+1)}-2^{K_e}, L=3^{S_e}Z_e, and

```text
((1-r_e)/3)*3^{S_j-S_(e+2)}
      <=out(R)<=3^{S_j-S_(e+2)}.               (P14)
```

Yet the individual curvature coefficients are only
3^{n-e-1}-2^{n-e-1}. At j=32,e=16 their product has log height approximately
162.579, whereas the actual residual's outside part has log height approximately
719.573. At j=128,e=64 these are 3091.580 and 10267.387.
For e/j tending to one half, h(q_0) plus that coefficient-product
height is asymptotic to (a/2)N_j<N_j. Thus the one-charge consumer
really makes this tempting INPUT budget favorable; (P13) shows why
it is not the actual primitive OUTPUT budget.
Replacing the outside part of their SUM by the product of those
coefficients is false. This is precisely the additional compression
claim a tempting favorable coefficient-only budget would conceal.

This failure also has exact ordinary-integer controls with out(g)=1.
For the regular words gcd(L,out(R))=1. Start from a complete finite
realizer M_0, and choose t modulo out(R) so that

```text
L(M_0+2^{N_j+1}t)+u=1 mod out(R).
```

Then choose a positive lift prime to three. It preserves every parity
letter and every original toll, and forces the outside gcd to one.
The original source varies with the finite word and its full height
is reported; this is not a fixed-source infinite path or a refutation
of an H1-specific upper bound. At j=32 and 128 the half-cut control
sources have respectively 1536 and 19677 bits.

## An actual finite word violating the curvature premise

The source-one floor control has 82 ratios greater than one and 128
adjacent ratio increases. A complete ACTUAL finite word also provides
a cheap counterexample to inferring (P10) from complete-word data,
large selected depths, the floor, and the coarse exit inequality alone:

```text
depths [10,11,100,101,102,103],
stretch lengths [1,100,1,1,1], all stretch letters even.
```

Its least positive source bank is 522 bits. After retaining the exact
ternary bank normalization, the edges are

```text
(10,12,1),
(10,200,(2^100-1)/3),
(101,102,1),(101,103,1),(102,104,1).
```

All banks and tolls are positive units modulo six, every floor holds,
and 3*d_(i+1)-2G_i>=1 at every displayed exit. The first ratio has
log_2 r_0>94, and r_2>r_1. The full parity word and source
were checked, with no omitted shallow step. No assertion is made that
these listed anchors satisfy every cofinal pd hypothesis or that this
finite word extends to an infinite H1 integer orbit.

Thus the geometric prediction repair cannot acquire a curvature sign
from those data alone. On unrestricted complete H1 words, a signed
curvature sum could still cancel. Its exact nonzero evaluations are
known from the valuation guards above, but no useful upper bound for
its primitive outside part, or coherent moving-target application, is proved here.

## Integrality and controls

Integrality enters the fixed-pair theorem through ordinary integer
coordinates, and enters (P8), (P11) and (P12) through the actual
odd banks from ONE original M. The finite realizers and the gcd-free
source lifts above are controls only. The source is never replaced
inside a claimed infinite path.

Negative tolls invalidate the ordered positive shadows, the positive
theta in the reciprocal-product bound, and the geometric remainder
comparison (P10).
The algebraic content accounting itself is not ternary exclusion.
Replacing three by five gives analogous algebra and height prices,
but reverses the decisive upstream .99-.6*log_2(3)>0 margin.
Seed seven is explicitly retained both as a complete-word control
and in the sharpness family for L3784. Its admissible source root is
not declared nonzero by an unrelated reciprocal construction.

The repeated-cycle filter is passed literally. The consumer still
requires its nonzero centered residual and pays the centers. A repeated
floor loop (D,K,C)=(2,4,7), m_i=1, has A_e=0 at every tested index,
Pi=1, and no proximity surplus. The sharpness family has eta asymptotic
to N. No universal cycle upper bound, no uniform finite-path loss from
these controls, and no L3789 supplier is asserted.

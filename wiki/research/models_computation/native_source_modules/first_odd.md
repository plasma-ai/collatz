---
name: research/models_computation/native_source_modules/first_odd
title: "First-odd source separation and the complete head kernel"
desc: "The literal even rule gives a degree-scale or original odd-part-height separation; a signed head kernel has the same asymptotic price rate as the complete native contact."
tags: []
sources: []
created: 2026-10-29T20:25:00Z
updated: 2026-10-30T02:52:13Z
---

# First-odd source separation and the complete head kernel

These are author-recorded proofs and exact finite certificates. They supply
no independent standing or uniform upper theorem. They continue the
[complete surplus-degree construction](surplus_degree.md) at one unchanged
positive ordinary ternary source N. Every coefficient, original image,
clearing and affine content remains part of the price.

The target implication is: hypothetical literal divergence supplies a bounded
positive completion and cofinal unit orders; an affordable surplus degree
supplies nonzero high windows; the native even rule gives a strict signed
separation; **[GAP F1]** a contradictory cofinal upper on the actual head
kernel would exclude divergence. The upper may now be tested against
(2/3)^D, or against the reciprocal of an actual original-orbit height,
where D is the degree. A cut-scale upper o((2/3)^M) is unnecessary.
Universalized over hypothetical divergent originals, the remaining supplier
is still L529-equivalent by its consumer and vacuity. It is not a confirmed
strictly weaker keystone. Its acting tool is the complete signed head kernel,
or equivalently radial overlap of the positive high-window columns.

## The first odd state pays the delay with powers of two

Use the literal shortcut orbit and write

```text
e_i=x_i mod 2, o_i=sum_(j<i)e_j,
f_i=e_i/3^o_(i+1), g_i=2^i f_i,
t_i=2^i x_i/3^o_i=N+sum_(j<i)g_j.
```

For a degree-D contact AE-P=0 modulo X^M, with D<M-1, set
b=M-D-1. Its high windows have starts s=1,...,D+1 and length b.
Assume that each contains an odd input. One sufficient original-source
guard, proved in the surplus-degree construction, is

```text
3^(D+1)(N+1)<2^M.                                 (F1)
```

Let v_s=v2(x_s), h_s=odd(x_s)=x_s/2^v_s. The first odd input in the
window is at i=s+v_s. The intervening steps are literal halvings, so
o_i=o_s, t_i=t_s and x_i=h_s. Consequently

```text
g_(s+v_s)=t_s/(3h_s)=2^(s+v_s)/3^(o_s+1)
          >= (1/3)(2/3)^s.                         (F2)
```

The delay does not spend an additional power of three. Define the actual
same-source quantities

```text
alpha_D=min_(1<=s<=D+1) t_s/(3 odd(x_s)),
X_D=max_(1<=s<=D+1) odd(x_s),
r_j=sum_(i=D+1-j)^(M-1-j)g_i, 0<=j<=D.
```

Every r_j includes its first odd increment. Thus

```text
min r_j >= alpha_D
           >= max{N/(3X_D), (1/3)(2/3)^(D+1)}.     (F3)
```

This is a degree-scale estimate with the actual early ordinary states. It
does not replace them by independent positive lifts or by a q-adic word.
The all-window hypothesis remains essential: if a first odd state is beyond
the retained high window, its increment cannot be charged to that window.

Put a_j=2^j A_j, Z=N A(2)+P(2)>0 and
W=N sum |a_j|+sum |2^j P_j|. The complete signed estimate gives

```text
W/Z-1 >= 2N min r_j/(t_M max r_j)
        >= 2N alpha_D/[t_M(t_M-N)].               (F4)
```

Under hypothetical literal divergence the
[distinct-path completion bound](boundary_compactness.md) gives
t_i increasing to finite L>N. Hence

```text
W/Z-1 >= 2N^2/[3L(L-N)X_D],
W/Z-1 >= [4N/(9L(L-N))](2/3)^D.                  (F5)
```

The constants depend only on the unchanged source through N and L.
For any fixed 1/2<c<log_3 2, D=floor(cM) satisfies (F1) eventually.
A cofinal upper o(1/X_D), or the sufficient upper o((2/3)^D), would
contradict (F5). Neither upper is proved here.
On a divergent path X_D tends to infinity: bounded odd states would force
a repeated odd state, and hence an actual cycle.

For any rational contact, clear all coefficients by H and divide the entire
original affine gcd h. If its nonzero primitive value is 2^K v, v odd,
the actual price divided by its dyadic divisor is

```text
H W/(h 2^K)=|v| W/|Z|.                            (F6)
```

Therefore every lower bound on W/|Z| is also a lower bound on the actual
primitive divisor price. An upper on W/|Z| alone still leaves |v| unpaid.
The contradiction in (F5) compares two real bounds on the same complete
contact; it does not silently turn a full-value upper into a divisor upper.

## The complete head kernel retains the asymptotic signed price

Let C have entries C_(k,j)=g_(k-j), D+1<=k<M, 0<=j<=D. Define

```text
q_(M,D)=min{sum |a_j| : C a=0, sum a_j=1},
nu_(M,D)=inf{W/Z : exact degree-D contact, Z>0}.
```

At the unit orders and surplus degrees under consideration the first
constraint set is nonempty: the complete image basis supplies A(2)=1.
The finite-dimensional minimum is attained and is rational. Write
q=q_(M,D), kappa=(q-1)/2, t_-=t_(M-D) and Delta=t_M-t_-.
Then

```text
nu-1 >= N(q-1)/(t_M+Delta(q-1)/2).                (F7)
```

To prove it, let U=sum a_j and let R=sum max(-a_j,0). The definition
of q gives R>=kappa U, including U<0, where the assertion is automatic.
The full endpoint satisfies

```text
Z=sum a_j t_(M-j) <= t_M U+Delta R,
W-Z >= 2N R.
```

For kappa>0, substitute U<=R/kappa. This proves (F7); q=1 gives its
zero lower bound directly. No low coefficient or original endpoint was
dropped from the price.

Conversely take a minimizing head with U=1 and R=kappa, and reconstruct
the entire low convolution P. Positivity of g gives

```text
Z >= t_- - Delta kappa,
sum max(-2^j P_j,0) <= (t_M-N)kappa,
W-Z <= 2t_M kappa.
```

Whenever t_--Delta kappa>0, this proves the constructive upper

```text
nu-1 <= t_M(q-1)/(t_- - Delta(q-1)/2).             (F8)
```

Under bounded completion and M-D tending to infinity, t_- tends to L and
Delta tends to zero. For any positive scale epsilon_M tending to zero,
(F7)-(F8) give the exact equivalence

```text
nu-1=o(epsilon_M) iff q-1=o(epsilon_M).            (F9)
```

For the reverse implication solve (F7) for q-1 once
N-(nu-1)Delta/2>0. For the forward construction, q-1 tending to zero
makes the denominator in (F8) positive. Thus controlling the complete
tail coefficients and the chosen endpoint normalization is unnecessary
for this real-rate supplier: the head kernel alone suffices, with their
full cost explicitly restored by (F8). This supplies no odd endpoint
refund for other consumers.

The first-odd bound also acts directly on q. A minimizing head has positive
mass 1+kappa and negative mass kappa. From C a=0,

```text
min r_j (1+kappa)<=max r_j kappa,
q-1 >= 2 alpha_D/(t_M-N).                         (F10)
```

The slightly stronger denominator max r_j-min r_j may be retained when
desired. If those extrema coincide and are positive, a head of sum one
cannot exist. Equations (F3) and (F10) are the native separation that a
useful upper on q must beat.

There is a precise geometric version. Let K be the convex hull of the
columns of C and put

```text
rho=min{r in [0,1]: K intersects rK}.
q=(1+rho)/(1-rho).                               (F11)
```

The formula applies when the head constraint is nonempty, so rho<1.
Divide the positive and negative parts of a feasible head by their masses:
they give two points of K on the same ray with ratio R/(1+R).
Conversely two such convex combinations give a head of sum one with norm
at most (1+rho)/(1-rho). Applying the first direction to an optimizer
proves equality. Nonzero positive columns keep the origin out of K, so
rho>0. Small column norms alone do not supply the required common ray.
Multiplying every column by a common small scalar does not change q.

The [complete dual transport](face_transport.md) pays the change in q
when window rows and columns change. Its exact face and departure tests
separate the column gain from the cost of satisfying new boundary rows.
Neither a preserved optimal face nor separately minimizing its departure
supplies the required cofinal upper.

## Exact direct coordinates and first tests

For a contact with Z=1 set b_j=N2^j A_j. Let B_(i,j)=g_(i-j)/N for
i>=j and zero otherwise, with 0<=i,j<=D, and let
v_j=t_(M-j)/N. The complete problem is exactly

```text
min ||(b,Bb)||_1 subject to Cb=0 and v.b=1.        (F12)
```

A finite dual certificate consists of |sigma_i|<=1 and

```text
[I;B]^t sigma=C^t mu+lambda v.                   (F13)
```

It proves the lower lambda. Equality with an exact feasible norm proves
the minimum of the entire degree-D space, regardless of the chosen image
basis. The head-only version replaces [I;B] by I and v by the all-ones
vector. The retained replay reconstructs these systems from the ordinary
source and checks every rational equality, without a numerical optimizer.

Nine nonrepeating prefixes have complete primal-dual certificates. Six also
have complete head-only certificates; in those six finite cases the head
minimizer happens to attain the full real minimum after normalization.
No general equality of the two minimizing rays is asserted.

| N | M | D | Complete real minimum W/|Z|, approximately |
| --- | --- | --- | --- |
| 27 | 64 | 36 | 1.9431695675 |
| 871 | 96 | 52 | 3.0482197215 |
| 63728127 | 96 | 52 | 9.4088107397 |
| 63728127 | 198 | 107 | 2.3637758671 |
| 63728127 | 254 | 142 | 2.9388516892 |
| 63728127 | 302 | 173 | 2.8467910132 |
| 63728127 | 400 | 235 | 1.5772951525 |
| 63728127 | 484 | 288 | 1.3622951687 |
| 63728127 | 564 | 338 | 1.2842028988 |

Eight meet (F1); the degree-52, cut-96 case at the large source instead
checks all actual windows. Every balanced parity order is a unit. None
of these prefixes contains a repeated state. The large source first
repeats later, at times 591 and 593. Its prices at cuts 198 and 254
refute monotone improvement from this increasing surplus allocation.
The large-source excess is dominated by negative head mass; for example
at cut 198 it is about 0.681887925 in the head and 8.62*10^(-9) in the
tail, before multiplying their sum by two. All exact original clearings,
primitive contents and odd endpoints are reconstructed. The table gives
full-value minima, not unit-endpoint divisor upper bounds.

A positive geometric repair reaches only the same-order benchmark.
For the all-odd correction g_i=(1/3)r^i, r=2/3, the entire high kernel
has sum a_j r^(-j)=0. Its exact head minimum is

```text
q=(1+r^D)/(1-r^D), q-1=2r^D/(1-r^D).             (F14)
```

Use the head supported at 0,D with coefficients
1/(1-r^D), -r^D/(1-r^D). The dual values
q-2r^(-j)/(r^(-D)-1) lie in [-1,1], proving optimality.
Thus positivity and geometric decay do not give the required little-o
estimate. These are not fixed positive native counterexamples: the finite
all-odd prefix is realized by the moving source N=2^M-1, with
x_j=3^j 2^(M-j)-1, which fails (F1). An infinite ordinary all-odd
original would have N+1 divisible by every power of two, hence N=-1.
The failed repair is the generic geometric estimate; the missing positive
ordinary-source coupling is explicit.

## Controls, scope and next link

The fixed ceiling path z_(i+1)=ceil(3z_i/2) has bounded positive normalized
boundary and cofinal parity unit orders, but fails the new first-odd
clock. At source one its states begin 1,2,3; from s=1 its first odd
increment is 4/27, smaller than (1/3)(2/3)^1. It spends a power of three
at the even step. Consequently it does not refute (F2), whose exact
native-even hypothesis it violates.

For the 3x-1 cycles through 5 and 17 the first increment has the opposite
sign, so the positive-window and signed-mass deductions do not apply.
The 5x+1 cycles through 13 and 17 satisfy the finite first-odd identity
with five replacing three. They supply neither a bounded divergent
completion nor an eventual balanced-degree ceiling 5^(D+1)(N+1)<2^M.
No cycle is excluded. The [portable evidence](evidence/_index.md), part
`first_odd`, tests the literal identities, all four controls, the ceiling
failure, five geometric controls, and every complete certificate above.

The next attack is specifically on a source-dependent common-ray overlap
of the complete high-window columns, at scale o(1/X_D), or the sufficient
scale o((2/3)^D). This is a tested reformulation with a weaker quantitative
requirement, not an available upper theorem. Native first-odd prices give
a lower separation; they do not generate the matching useful upper.
Absolute compactness, scalar tail decay and the finite minima do not pay
that missing estimate. No external input is needed to begin a construction
using the actual odd-part heights and all window columns.

The [matched-word and ordered-cone tests](window_cones.md) evaluate that
construction directly. Separate word-class cancellations reduce to the
best pair and are unavailable at the guarded nonrepeating cuts. Exact
separators reject one chronological sign change at four specified cuts.
Wider actual guarded contacts supply genuine cross-word relations, with
their full low coefficients, conductor losses and odd endpoints paid;
they leave the cofinal rate unproved. Thus repeated-word pairing is not
the next supplier, while the complete cross-word kernel remains open.

**[GAP F2]** The beta-two argument has no proved transfer to GE_bin root
credit, the three constant-ratio languages, the cumulative mixed-block
phase, the full growing reset with its nonunit endpoint and arbitrary H1,
fixed-u0 phase acquisition, originally paid native re-entry, or
common-endpoint population tails. Their original prices and uniformity conditions
remain in the [complete application sketch](argument.md).
**[GAP F3]** Admissible generation and universal occurrence, including
nontrivial cycles for a full-C consumer, remain open. No result here closes
the program's uniform seven-interface target.

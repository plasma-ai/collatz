---
name: theory/g2_divergence/L4389_bounded_gap_source_basis/_proof
title: "Proof: A uniformly bounded saturated source basis on bounded gaps"
desc: "Bounded legal gaps admit a saturated source-and-sum basis with an explicit bound independent of bank length; all original rows have bounded carry images."
tags: []
sources: []
created: 2026-10-27T11:13:00Z
updated: 2026-10-27T11:13:00Z
---

# Proof: A uniformly bounded saturated source basis on bounded gaps

***

## Conventions

Use the positive shortcut map x odd ->(3x+1)/2, x even ->x/2, and z=x+1.
The prefix identity is 2^t z_t=3^O(t)z_0+E_t. Put P_t=3^O(t),
c_t=E_t/P_t, ell_t=floor(log_3((P_t+E_t)/2^t)), k_t=O(t)-ell_t.
At a common refinement h>=0 use J_t=ell_t-h in [0,O(t)],
M_t=3^J_t, r_t=z_t mod M_t, u_t=(z_t-r_t)/M_t.
Original pd means a suffix maximum of 3v_2(z_t)-2t over the whole future.
For finite horizon N put xi_N=z_0+c_N and f_t=(P_t/2^t)(c_N-c_t).
For selected starts align v_i(s)=3^(Omega_s-k_(t_i+s)+k_(t_i))u_(t_i+s),
where Omega_s is the maximum modified count on the stated start set.
The innovation row is delta_s=2v(s+1)-3^(Omega_(s+1)-Omega_s)v(s).
For a selected vector N_s=gamma.v(s), T=max starts,
A=sum gamma_i 3^(h+k_(t_i))2^(T-t_i), B=2^T N_0-z_0 A.
Full primitive division always uses gcd(A,B); zero evaluation is never
assigned a finite precision or consumed.

## Argument

The bounded-gap issue can be repaired directly on the selected pd columns,
without solving a growing non-pd mask and without asserting that primitive
adjacent three-column circuits are saturated.

Let t_0<...<t_(n-1) be selected starts, with

```text
g_i=t_(i+1)-t_i in [1,G],
a_i=k_(t_(i+1))-k_(t_i) in [0,g_i],
A_i=3^(k_(t_i)-k_(t_0)) 2^(t_(n-1)-t_i).
```

The common omitted factor in the actual source is an odd power of three.
Define an (n-1)-row matrix C whose row i has just two nonzero entries,

```text
C_i=3^a_i e_i-2^g_i e_(i+1).
```

**First exact step:** C is a Z-basis of ker_Z A. Each row annihilates A.
For surjectivity, take gamma in that kernel. Reduction modulo 3^a_0
forces gamma_0 to be divisible by 3^a_0, since A_0 is a power of two
and every later A_i is divisible by 3^a_0. Subtract
(gamma_0/3^a_0)C_0. The leading coordinate vanishes; divide the remaining
source equation by 3^a_0 and repeat. The final coordinate vanishes by
the last nonzero source. This gives an integral expansion. The leading
coordinates give independence. Equivalently the two extreme maximal
minors are powers of two and three and their gcd is one.

The coefficient sum of C_i is the bounded odd integer

```text
D_i=3^a_i-2^g_i !=0.
```

Therefore the desired full lattice is exactly

```text
ker_Z[ones;A]={lambda C: lambda in ker_Z D}.
```

This reduction preserves integrality rather than retaining only a rational
span. It moves the large source row into one bounded row. It is a different
operation from taking primitive adjacent triples.

For completeness, here is a uniform bound for the latter row kernel.
Let D=max_i |D_i|, so D<=D_G=3^G-2^G. Start with a signed coordinate
vector v with D.v=g>0, where g is the absolute value of the first selected
entry. When adding entry d, put g'=gcd(g,d) and choose integers r,s with
rg+sd=g'. On the two coordinates consisting of v and the new unit vector,
replace them by

```text
v'=r v+s e_new,
b=-(d/g')v+(g/g')e_new.
```

This two-by-two transformation has determinant one. Keep b as a kernel
vector and continue with v'. If g divides d, choose r=1,s=0, so v does
not grow. On every strict gcd drop, the extended Euclidean coefficients
can be chosen with |r|,|s|<=D; the l1 norm of v grows by at most 2D.
There are at most floor(log_2 D) strict drops. Every resulting kernel
basis vector has l1 norm at most

```text
L_D=(2D)^(1+floor(log_2 D)).
```

The transformations are unimodular, so these are a basis of the full
integer kernel, not merely bounded generators of a finite-index part.
Mapping them by C gives a saturated basis B of ker_Z[ones;A] with

```text
||B_j||_1 <= F_G,
F_G=(3^G+2^G)(2D_G)^(1+floor(log_2 D_G)).
```

This is uniform in n, the absolute times, the seed, and the particular
legal clock. It can be large as a function of G. If a defect is +/-1,
one can keep that coordinate as the Bezout representative and instead
use the sharper alpha-basis bound D+1. Rounding real coordinates in B
then has l1 error at most (n-2)F_G/2. No such bound is yet asserted
after the innovation equations and selected parity are imposed.

**Full aligned row cost:** use the common refinement and alignment maximum
over every interior position from the first selected start to the last,
including every shift used. Assume the common refinement is available at all these positions and shifts. The spatial identity from L4384 is

```text
2 v_(t+1)(s)=3^(k_(t+1)-k_t) v_t(s)+eta_t(s),
|eta_t(s)|<=3^(Delta_s+1),
Delta_s=max_t(k_(t+s)-k_t)-min_t(k_(t+s)-k_t).
```

Iterate across gap g_i. The homogeneous part cancels in C_i, and

```text
C_i.v(s)=-sum_(l=0)^(g_i-1)
  2^l 3^(k_(t_(i+1))-k_(t_i+l+1)) eta_(t_i+l)(s).
```

Thus

```text
|C_i.v(s)| <= 3^(Delta_s+1)(3^g_i-2^g_i),
|B_j.v(s)| <= L_D 3^(Delta_s+1)(3^G-2^G).
```

This includes s=0, the whole integer period. Auxiliary interior positions
only establish the formula and bounds; the final basis has exactly the
original selected pd support. It does not require finite deposits or a
clean shadow. Changing a selected-only maximum to the interior maximum
multiplies each innovation row by a power of three, preserving its exact
zero equation and next parity.

On x_0=8^150-5, the 67 actual global pd starts in [150,249] give the
old index 5^8. The new direct basis has index one, maximum l1 norm 28,
and covering bound 345. No LLL reduction was used to obtain this bound.
On the ten pd starts 374--383 of the other retained seed, the direct
basis has maximum l1 norm ten and covering bound 37; five basis vectors
have nonzero original constant image. All aligned rows through shift nine
were checked against the written carry bound.

The construction works for any odd multiplier p>=3 after replacing 3^a
by p^a. The quinary sources (8,4,10,5) still have old primitive-triple
index three, but the new full basis is

```text
(-1,2,1,-2),  (3,-1,-2,0).
```

This does not erase the earlier ternary-specific adjacent-triple theorem:
that theorem has its own stronger locality and small constant. It does
show that the present broader saturation repair is not, by itself, a
ternary orbit-exclusion argument.

## An actual normal-order obstruction

The 67-start bank need not have a source-null vector with a nonzero full constant:
on that bank, at h=0, every original single-column pair is

```text
F_t=3^(O(t)-ell_t)(1,4)-(0,2^t).
```

Consequently every sum-zero completion at common endpoint T=249 has

```text
(A,B)=A(1,4),
N_0=2^(450-T) A=2^201 A,
z_0=2^450-4.
```

Every source-null completion has the entire pair zero there. Conversely
the difference of the last two columns has odd A, so the gcd of all
sum-zero period values has exact two-valuation 201. Therefore **no
odd-next class exists on this original pd bank at any order m<201**,
irrespective of how well the source lattice has been saturated. In
particular orders of size half the number of columns are not forced by
the bounded gap and small basis assertions.

This is an actual completed positive integer trajectory, not a supplied
pd mask on a formal word. The bank is also in a repeated 110 prefix and
its primitive direction (1,4) has precision 450. The repetition branch
therefore has a real finite witness, but its precision is paid by this
seed's size. There is no inference of a changing-seed or infinite
fixed-seed supplier. The general rational-center calculation is
z_t+a_t=2^(3r-t)3^O(t) for z_0=2^(3r)-4; when the available residual
modulus exceeds a_t, its literal residue is that modulus minus a_t and
the displayed single-column formula follows. Only the specified r=150
instance's whole-future pd labels are claimed here.

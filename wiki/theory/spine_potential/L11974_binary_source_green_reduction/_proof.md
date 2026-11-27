---
name: theory/spine_potential/L11974_binary_source_green_reduction/_proof
desc: "Complete author argument for L11974 at its stated scope."
tags: []
sources: []
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T10:50:00Z
---

# theory/spine_potential/L11974_binary_source_green_reduction/_proof

***

[[theory/spine_potential/L11974_binary_source_green_reduction/_index|Claim L11974]]. All standing is author tier 0.

Use T, f_t, H_n, B_K, beta_K, G and P_q as defined in
[[theory/spine_potential/L11969_partial_sum_green_consumer/_index|L11969]].
Write a=2^(-1/4), b=(3/2)^(1/4), r=a/2. For an odd x set

```text
N=v_2(x+1),  v=(x+1)/2^N  (v odd).
C = {odd x : 3^N v=1 mod 4},
R = {odd x : 3^N v=3 mod 4}.
```

Also put E0={x:4 divides x}, E2={x:x=2 mod 4}. For every band K>=2,
each of E0,E2,C,R contains exactly one quarter of its original integers.
No equality of their Green masses or future laws is assumed.

### One-bit deletion, including its prefix charge

If x in C and z=(x-1)/2, direct guarded iteration gives

```text
T^(N+2)(x)=T^(N+1)(z)=(3^N v-1)/4,
o_(N+2)(x)=o_(N+1)(z)=N.                               (P6.1)
```

The x path has N initial odd steps followed by two even steps. The z path
has N-1 initial odd steps, then one even and one odd step. The congruence
3^N v=1 mod 4 proves both last guards. This remains correct for N=1,
where z starts even. Consequently, with g(x)=sum_(t>=0)f_t(x),

```text
g(x)=D_N+a g(z),
D_N=(1-a) sum_(j=0..N-2)b^j + A b^(N-1),
A=1-a-a^2+(1+a)b.                                     (P6.2)
```

The finite sum is empty when N=1. The identity is valid with infinite
values too: only finite prefixes are subtracted in computing D_N, never
infinity minus infinity. The finite-prefix inequality needed by the
consumer is stronger than a formal infinite identity:

```text
H_n(x) <= D_N+a H_(max(n-1,0))(z),  all n>=0,            (P6.3)
```

with equality for n>=N+2. Indeed H_n(x)-aH_(n-1)(z) increases to D_N:
until the merger its successive differences are positive multiples of
b-a, and after the merger they vanish. For even x=2z,
H_n(x)=1+aH_(n-1)(z) for n>=1. All referenced z are positive and strictly
smaller than x. Neither identity presumes descent of x itself before its
clock: (P6.1) may merge at a very large state.

### Uniform source charge for the odd deletion

Put d_K=2^(-K) sum_(x in B_K intersect C)D_(N(x)). Then
**d_K<1 for every K>=1**. This is a finite-source arithmetic charge,
not an estimate on an unknown future. Here is a full bound.

Write e=(1-a)/(b-1), D_*=A+e, so D_N=D_* b^(N-1)-e. For K>=2 the exact
multiplicities are 2^(K-N-2) for 1<=N<=K-2, plus one source with N=K-1
when K is even, or N=K+1 when K is odd. For K=1, d_1=D_2/2.
For 1<=N<=K-2, the odd v values form complete residue blocks
modulo 4, and exactly one of their two odd classes passes the C
guard. At N=K-1 the only eligible source has v=3, passing precisely
for even K. There is no source with N=K; at N=K+1 the endpoint
x=2^(K+1)-1 has v=1 and passes precisely for odd K. Summing these
multiplicities gives |B_K intersect C|=2^(K-2); the other odd
quarter is R. The E0 and E2 counts are immediate.
The infinite geometric sum is

```text
L=sum_(N>=1)2^(-N-2)D_N=(A+1-a)/(4(2-b)).
```

For even K, d_K=L-2^(-K)D_* b^(K-2)(b-1)/(2-b)<L.
For odd K>=3,

```text
d_K=L+2^(-K)D_* b^(K-2)[b^2-1/(2-b)].
```

Use 4/5<a<7/8, 11/10<b<9/8. They give A<8/5, e<2,
D_*<18/5, L<18/35, and d_1<1. The positive part of the odd correction
decreases by b^2/4 as K increases by two. At K=3 it is less than
2754/20480, so every d_K<18/35+2754/20480<1.

### The four-class transfer and its complete consumer

Let F_X^n(K)=2^(-K) sum_(x in B_K intersect X)H_n(x), X in {E0,E2,C,R}.
The exact parent-type rules are

```text
2z is E0 iff z is E0 or E2;
2z is E2 iff z is C or R;
2z+1 is C iff z is R or E2.                            (P6.4)
```

For the last rule, if z is odd its run exponent increases by one and its
guard is multiplied by 3 modulo 4. If z is even, the new odd source is
in C exactly for z=2 mod 4. Applying (P6.3), for K>=2 and n>=1 gives

```text
F_E0^n(K) <= 1/4+r(F_E0^(n-1)+F_E2^(n-1))(K-1),
F_E2^n(K) <= 1/4+r(F_C^(n-1)+F_R^(n-1))(K-1),
F_C^n(K)  <= d_K+r(F_R^(n-1)+F_E2^(n-1))(K-1).          (P6.5)
```

The first two are equalities. These are actual positive source transfers,
not complete-residue averages of their futures. The lower original is
always z=floor(x/2), with the exact mask (P6.4) retained.

Since a<27/32, r<27/64. The following budget arithmetic is strict:

```text
1/4+(27/64)(70+95) <70,
1/4+(27/64)(96+128)<95,
1  +(27/64)(95+128)<96,
70+95+96+128=389<400.                                  (P6.6)
```

Thus a bound F_R^n(K)<=128 theta^K, theta>=1, together with the finite
base, permits the budgets 70 theta^K,95 theta^K,96 theta^K for E0,E2,C.
Their clocks are all n-1. The constants in (P6.5) fit because theta>=1;
no larger source or future clock is substituted for z.

Here is the precise new supplier, **SR**, sufficient for L529. For every
K>8 choose finite H_K>=1, a finite positive combination of stopped
reference laws R(J_i,tau_i) with tau_i(x)<H_K, and coefficients a_i>=0.
Set beta_K^R=2^(-K)1_(B_K intersect R), with no renormalization. Require

```text
P^H_K beta_K^R <= sum_i a_i R(J_i,tau_i),
W_K=<beta_K^R,H_H_K> <=128 theta^K,
W_K+sum_i a_i[400 theta^J_i-C(J_i,tau_i)]<=128 theta^K,
0<=C(J_i,tau_i)<=400 theta^J_i.                         (SR)
```

Ordinary-time induction proves the four budgets simultaneously. At n=0
all are zero. For K<=8 use the finite base of L11973. For K>8 the three reducible
classes use (P6.5) at n-1. If n<H_K the residual uses its paid W_K;
otherwise it uses the earlier-clock identity of L11971 and the already proved complete reference bounds
G^(n-1)(J)<=400 theta^J. Every residual prefix and every comparator future
is charged. This proves G^n(K)<=389 theta^K for all K,n and hence G(K)
finite, reaching L529 through the held consumer.

The complete base G(K)<70 for K<=8 is
[[theory/spine_potential/L11973_finite_green_cut_certificates/_index|L11973]].
It pays each of the four type budgets, including the smallest 70.
The supplier SR is precisely
[[theory/spine_potential/L11975_residual_stopped_green_supplier/_index|L11975]],
which remains open. In the induction at n=H the future prefix has
length zero; for n<H the full residual prefix is bounded by W_K.
The three reducible classes always use earlier clock n-1, so no
unpaid full-band window is presumed.

The charge bound uses only exact source multiplicities. For the
estimate A<8/5, its expression decreases with a on the displayed
rectangle and increases with b; substituting a>4/5,b<9/8 gives
A<317/200<8/5. The positive odd correction is at most
(1/8)(18/5)(9/8)(17/64)=2754/20480 at K=3. Its geometric decrease
then pays all larger odd K. Thus no numerical approximation of d_K
is used for the all-K assertion.

The finite-prefix defect starts at zero for n=0, is 1 at n=1,
and for n>=2 its increment is
2^(-(n-1)/4)[3^(o_(n-1)(x)/4)-3^(o_(n-2)(z)/4)].
The displayed guarded words make the odd-count difference
nonnegative until the merger and zero afterwards. This proves
monotonicity directly, including the N=1 case, without treating an
infinite Green identity as a finite-prefix bound.

The retained controls stay visible: 13 is in C, 20 in E0, and
27,31,63728127,81809,319804831 are all in R. The moving original
2^(K+1)-1 is in C for odd K and in R for even K. Native minus has
infinite Green mass at 1 and on 5,7,10; 1 and 7 belong to R under
these masks, so its residual/base hypotheses fail. The deletion
identity itself uses the exact +1 carry. Native five has neither
that identity nor the quarter-moment free contraction. All
references here are the actual positive z=floor(x/2), and every
future remains paid. The original valuation-weight norm is not a
consequence of these finite source identities.

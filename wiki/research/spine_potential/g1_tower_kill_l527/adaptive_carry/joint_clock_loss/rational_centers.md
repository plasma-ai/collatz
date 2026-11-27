---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/rational_centers
desc: Fully primitive rational-center residuals, the fixed-pair coefficient floor, and the exact missing upper charge against complete word tolls.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-28T08:12:46Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/rational_centers

The target remains L527. This construction allows cancellation among center
defects while keeping one ordinary integer source and a fixed number of
output coordinates. It constructs the arithmetic object, not the needed
word-dependent upper estimate.

For a complete prefix write 2^K m=3^D M+E, with positive odd integer
banks M,m. For q=u/v reduced with v>0 put H(q)=max(|u|,v) and
h(q)=log_2 H(q). Choose rational q_0,q_k with M+q_0>0 and m+q_k>0,
and define

```text
eta=h(q_0)+h(q_k),   L=lcm(den(q_0),den(q_k)),
U=L(M+q_0),         V=L(m+q_k),
A=3^D U,           Z=2^K V,          R=Z-A.         (1)
```

If R=0,
[[theory/g1_tower/L3783_rational_center_boundary_height/_index|L3783 charges
the full clock to the two boundary heights]]:
eta+log_2(M+1)>=K. The zero centered source q_0=-M is excluded by
positivity, not declared impossible. It is the admissible root, including
seed seven's bank one. If a nonzero source has
eta+log_2(M+1)<K, the uncleared defect has precisely the dyadic valuation
of M+q_0.

For R!=0 divide by the full gcd:

```text
g=gcd(A,R), P=A/g, Q=R/g,
c_P=out(P), c_Q=out(Q), N=v2(Z/g),
Phi=N-log_2 c_P-log_2 c_Q.                           (2)
```

Here out removes powers of two and three from the absolute value. All
nonempty subsums of the signed pair P,Q are nonzero: P>0, Q!=0,
P+Q>0. Its exact outside common content is
out(g)=gcd(out(U),out(V)). This is not an unnormalized grouping.

## The lower charge is known; the upper charge is missing

Let a=log_2(3), B=eta+log_2(M+1), and let d_0 be the original depth.
[[theory/g1_tower/L3784_rational_center_residual_charge/_index|L3784 proves]]

```text
c_P<=2^B,     N>=K-B,
h_y:=log_2 max(|P|,|Q|)<=a(K+d_0)+B,
log_2 c_Q >= (1-a epsilon)K-(1+epsilon)B
                         -epsilon a d_0-C_epsilon.  (3)
```

The joint accounting behind (3) is

```text
2^v2(g) out(P)<=U<=2^B.
```

The binary content and the outside source part use one height charge.
For an upper residual price .951K+o(K), any fixed eta/K<.049 with
positive slack fits (3) after choosing a sufficiently small fixed epsilon.
The [signed-predictor account](two_place/geometric_centers.md) tests this
linear-height repair with the complete primitive gcd. On its two prescribed
word families the actual paid price exceeds K; the individual-curvature
coefficient product cannot replace the outside part of the sum.

The constant comes from the fixed two-summand specialization of Evertse
1984, Theorem 2. It is independent of the word and centers. No growing
dimension or moving-target theorem is used. For one fixed M,d_0 and
eta=o(K), R is eventually nonzero and liminf log_2 c_Q/K>=1. The
smooth point height is at most h_y<=aK+o(K). Thus cheap rational centers
alone do not give small primitive targets with a useful residual clock.

This lower bound holds on actual fixed-source paths. It does not refute
the assertion that hypothetical H1 paths force a contradictory upper
bound: proving that assertion would prove L527. The distinction matters
because the following upper bound would suffice and is weaker than asking
for c_Q=2^o(K):

```text
[OPEN] On one hypothetical divergent H1 source, cofinally choose centers
with positive centered endpoints, eta=o(K), and

    log_2 c_Q <= sum_(i<k) log_2 A_i + o(K).         (4)
```

Every A_i is the complete intervening toll, including every shallow step;
g in (2) is the full primitive gcd. The source coefficient costs o(K).
The [whole-target sketch](_index.md) supplies from L1453
F=sum_(i=1..k)d_i>2K/5 and, by the positive toll envelope,

```text
sum_i log_2 A_i <= a sum_i G_i=a(K-F)<(3a/5)K.
```

Equation (3) with epsilon=1/100 instead gives
log_2 c_Q>=(1-a/100)K-o(K). The coefficients differ by
1-61a/100>0, equivalently 3^61<2^100. Thus (4) would exclude H1.
This closes the conditional argument end to end, but leaves (4) open.
It is not classified as a strictly weaker keystone. Rephrasing the
conditional exclusion does not supply its estimate.

The decisive distinction is ternary and positive: multiplier five
reverses this closing coefficient, while negative tolls invalidate the
positive toll and source-share comparisons. Rational-center algebra
alone does not distinguish those controls.

## Exact simultaneous approximation requirements

Put S=E/3^D and theta=S+(2^K/3^D)q_k. If
K>v2(U) and v3(V)<D+v3(U), unequal valuations in (1) give

```text
v2(R)=v2(U),     v3(R)=v3(V),
r=D+v3(U)-v3(V)>0,
P=c_P 3^r,      |Q|=c_Q,
c_Q/(c_P 3^r)=|theta-q_0|/(M+q_0).                 (5)
```

The primitive smooth point is exactly (3^r,1). Ternary cancellation
and real approximation are not independent free gains.

On a divergent fixed-source orbit define
lambda=log_2(2^K m/(3^D M)). At an odd shortcut step y=x+1 multiplies
by 3/2; at an even step it multiplies by (1/2)(1+1/y). Hence lambda
is the sum of log_2(1+1/y) over the intervening even steps. Divergence
makes those summands tend to zero. Their total number is at most
K+d_0, so lambda=o(K), without any assertion about a real carry limit.

If eta=o(K), then v2(U)<=B<K eventually. Since
V<=(m+1)2^eta<=2m 2^eta and
log_2 m=aD-K+log_2 M+lambda,

```text
a r >= K-eta-lambda-log_2(2M)>0                    (6)
```

eventually. Thus the other valuation condition in (5) also holds.
In particular a putative c_Q=2^o(K) would require
|S+(2^K/3^D)q_k-q_0|<=2^(-K+o(K)). This is a necessary accuracy
condition, not a construction, and does not assume convergence or
algebraicity of S.

When q_k=0 and (5) holds, write q_0=u/b reduced, U=bM+u,
sigma(z)=z/out(z), g*=out(g), and A_cf=1/(b^2|S-q_0|). Substitution
of the exact valuations in (2) gives

```text
2^Phi = [2^K 3^(v3(m)-D)/(M+q_0)]
          A_cf sigma(b) sigma(U) (g*)^2.             (7)
```

The factor b^2 charges both denominator contributions. Ordinary
continued-fraction error of size 1/b^2 gives no gain by itself; the
smooth content and common outside content are displayed separately.
If eta=o(K), their logarithms are o(K). An exceptional real
approximation or a different word-dependent constraint remains needed.

## Tested constructions and remaining scope

The [center constructions](center_constructions.md) retain local fixed
points, finite lookahead, backward toll centers, mixed real/ternary
approximation, full endpoint-bank extraction, large structured centers
and exact periodic centers. Every named construction has an exact finite
test. The [evidence entry point](evidence/_index.md) also exhausts the
height-eight rational box on the two prescribed words and actual integer
controls. Positive finite margins are preserved; none is promoted to an
asymptotic supplier.

**Standing.** Equations (1)-(3) and (5)-(7), with their stated hypotheses,
are author-recorded arguments. Equation (4) is the exact open link.
General signed or interleaved grouping and an H1-specific selection of
remainder parameters remain outside the scoped failures. The alternative
actual-word growing-support loss estimate also remains open. Increasing a
finite search box, extracting an arbitrary endpoint bank, or choosing a
rounding parameter from the exponent ratio alone has supplied neither
upper estimate.

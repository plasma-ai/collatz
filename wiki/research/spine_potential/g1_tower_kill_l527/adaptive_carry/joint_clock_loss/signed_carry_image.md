---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/signed_carry_image
desc: Exact signed carry synthesis with local coefficient bounds, a paid endpoint-content quotient, and its remaining primitive-output height.
tags: []
sources: []
created: 2026-10-27T12:25:00Z
updated: 2026-10-27T12:25:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/signed_carry_image

***

The [whole-target sketch](_index.md) seeks a bounded-dimensional
compression with a useful margin after all outside coefficients have
been paid. The construction here solves the integer coefficient problem
under explicit bounds on the normalized gaps and tolls. It does not
solve the primitive-output problem or prove L527. All arguments have
author standing.

## Exact synthesis in the carry ideal

For any positive integers t_1,...,t_t, t>=2, put

```text
h_i=gcd(t_i,...,t_t),
Q_i=h_(i+1)/h_i,                 a_i=t_i/h_i.
```

Then gcd(a_i,Q_i)=1. Every integer T divisible by h_1 has an
explicit representation T=sum_i c_i t_i. Start with residual R_1=T.
At step i<t choose c_i in the residue class

```text
c_i a_i = R_i/h_i (mod Q_i)
```

nearest to R_i/t_i, and put R_(i+1)=R_i-c_i t_i. This residual
is divisible by h_(i+1), and the spacing Q_i of the coefficient
class gives |R_(i+1)|<=Q_i t_i/2. At the last step take
c_t=R_t/t_t. In particular

```text
|c_1| <= |T|/t_1+Q_1/2,
|c_i| <= (a_(i-1)/a_i+Q_i)/2       (1<i<t),
|c_t| <= a_(t-1)/(2a_t).                            (1)
```

These are exact, constructive bounds. An exact zero in the kernel
does not substitute for a nonzero value: the prescribed T itself is
recovered, with its sign and magnitude checked.

For [[theory/g1_tower/L3780_original_source_normal_form/_index|L3780's
paid normalized complete row]] write

```text
X=2^N 3^p_t B=tau_0+sum_(i=1..t)t_i,
tau_0=3^p_0 C_0, t_i=2^b_i 3^p_i C_i,
p_0>...>p_t, 0=b_1<...<b_t<N,       B=out(X).
```

All C_i are prime to 6. Set G_i=gcd(C_i,...,C_t) and L=G_1.
The actual tail gcds, including their odd contents, are

```text
h_i=2^b_i 3^p_t G_i,
Q_i=2^(b_(i+1)-b_i) G_(i+1)/G_i,
a_(i-1)/a_i=3^(p_(i-1)-p_i) C_(i-1)G_i/(C_i G_(i-1)). (2)
```

Thus Q_i<=2^(b_(i+1)-b_i) C_(i+1), and
a_(i-1)/a_i<=3^(p_(i-1)-p_i) C_(i-1). No raw toll or joining
bank has disappeared from these estimates.

## A fixed-dimensional quotient retaining the original source

Choose any positive integer tuple (r_1,...,r_R), with fixed R>=2
and sum r_j=2^N. Apply the algorithm to

```text
T_j=h_1 B r_j                   (j<R).
```

Each of the first R-1 output rows uses only signed carry coefficients.
Take the last row to be L times the entire original row minus those
rows. Its source coefficient is L, and its carry coefficients are
L-sum_(j<R)c_(j,i). The outputs are exactly

```text
(h_1 B r_1,...,h_1 B r_R).                          (3)
```

They are positive. The original source occurs in precisely one row;
the transformation has not restarted at an independent bank. After
the full common gcd is divided out, its primitive point is precisely
the primitive tuple associated with (r_1,...,r_R). In particular the
entire endpoint outside factor B is removed, with every integer
coefficient of the transformation included in (1)-(2).

The first-coordinate cost is also paid: T_j<LX, so
|c_(j,1)|<=LX/t_1+Q_1/2. With lambda=log2(X/tau_0),

```text
log2(LX/t_1)
 = log2 L+lambda+log2(3)(p_0-p_1)+log2(C_0/C_1).     (4)
```

For one fixed original source, p_0-p_1 is bounded as well. If J is
the absorbed raw prefix, put Delta_J=sum_(h<J)D_h. The first remaining
block starts at J and has p_1>=D-Delta_J-D_J, while
p_0=D-Delta_J+v3(m_J). Therefore p_0-p_1<=D_J+v3(m_J).
L3780 bounds the absorbed clock, so only finitely many J can occur
on the same integer orbit. This pays (4) by log2 L+lambda plus a
fixed source-dependent constant; no moving joining bank is free.

Suppose along a sequence of complete normalized rows that N tends
to infinity, lambda=o(N), log2 C_0=o(N), and all of

```text
max_i log2 C_i,
max_(1<=i<t)(b_(i+1)-b_i),
max_(0<=i<t)(p_i-p_(i+1))
```

are o(N). Equations (1)-(4) prove that the integer matrix in (3)
has height o(N). The same is true of L, since L divides each C_i.
For a fixed R, summing its R-1 rows adds only a fixed logarithmic
cost. On the hypothetical H1 chain the source coefficient is bounded
by the one original bank, and
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|the complete-gap
carry estimate]] supplies lambda=o(N).
The displayed internal maximum-gap and maximum-toll hypotheses are additional:
they are not asserted for every H1 chain or supplied by a short-terminal
reset selector.

The regular deep ramp and the complete shallow-burst word
d_i=7+6i, stretch_i=0(110)^((d_i+8)/3), have these local scales
relative to their growing total clock, if a fixed original source
were retained. For the latter word

```text
G_i=d_i+9,     Q_clearance,i=3d_(i+1)-2G_i=d_i,
A_i=9^((d_i+11)/3)-8^((d_i+11)/3).
```

Its deep anchors are pd: their scores decrease by 4d_i, and the
next deep anchor dominates every intervening depth-two anchor as
in [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453's
shallow-burst calculation]]. Inside a deep run the score
falls by five at each step, so every pd time there has remaining
depth at least ceil(d_i/5). The pd depths therefore tend to
infinity. This is a positional word, not an infinite integer
realizer. Each finite control uses its actual least parity-cylinder
source. Those sources vary, and their heights are paid in (4);
they do not witness the fixed-source asymptotic.

## The output height remains unpaid

The image calculation gives every positive integer decomposition of
2^N, not a small outside-factor product. This freedom loses the
word restriction a useful estimate still needs.

For example, take (r_1,r_2)=(1,2^N-1). The primitive smooth
point and outside coefficients are

```text
u=(1,3^v),       c=(1,(2^N-1)/3^v),
v=v3(2^N-1)=0 if N is odd, and 1+v3(N) if N is even.
```

The valuation formula follows by factoring 4^j-1 and the elementary
3-adic lifting identity. Hence

```text
log2(H/W)=log2(2^N/(2^N-1))+v log2 3=O(log N),
h(c)=N-O(log N),             h(u)=O(log N).           (5)
```

For odd N the smooth point is constant. Otherwise even an unbounded
smooth-point height is much smaller than the target height. The small
target hypothesis fails, despite the cheap signed input matrix and the
complete removal of B. Finite tests confirm the exact valuations and
outside factors, not just a floating height ratio.

A repair chooses r_1=3^e, the largest such power below 2^N.
Now u=(3^e,1) has height comparable to N. But r_2=2^N-3^e
is prime to 6, so its whole value is an outside coefficient. The
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|fixed-dimensional
Evertse estimate retained in the sketch]]
implies log2 r_2>=N-o(N): apply it to
2^N=3^e+r_2 and let its fixed epsilon tend to zero after taking
the limit. Thus h(c)/h(u) tends to one, not zero. Choosing a
dyadic factor in r_1 only moves that common factor into the lost
binary clock. Neither choice supplies useful small targets.

For a bounded number of other positive outputs the same fixed-term
inequality bounds their margin by o(N). This is not an all-H1
obstruction or an estimate for increasing dimension. A proof of L527
would have to derive an incompatible output property from the actual
word; the surjective image (3) supplies none. With growing dimension,
[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457's
unrestricted smooth decompositions]] remain available, which
is why removing the endpoint content does not establish uniform U.

## Earlier prefix cuts and gcd transport

For a complete prefix cut after bank m_j, the two groups are
2^K_j 3^D_tail m_j and 2^K_j E_tail. Their common outside part is

```text
gcd(out(m_j),out(E_tail))=gcd(out(m_j),out(m_k)).       (6)
```

This follows from the exact complete subword equation
2^K_tail m_k=3^D_tail m_j+E_tail. More generally, at every prime,

```text
product_(r=1..q) gcd(a,b_r)
 divides a product_(r<s) gcd(b_r,b_s).                (7)
```

To prove (7), order the prime exponents of the b_r in decreasing
order. The largest contributes at most v_p(a); each remaining
min(v_p(a),v_p(b_r)) is at most its common exponent with the
largest b_r. The other pair factors can be dropped. Applying (7)
to one earlier bank and several later endpoints, every pairwise
outside gcd divides its composed positive toll. A fixed short
terminal window with log toll=o(N) therefore limits reuse of one
earlier bank's prime inventory.

This does not construct a large gcd, or bound long bridges by their
individual tolls. For constant depth theta>=2 and gaps one, put
a=3^theta, b=2^(theta+1). A q-reset bridge has toll

```text
E_q=(a^q-b^q)/(a-b),                  out(E_q)=E_q.
```

Choose an actual finite parity-cylinder source M=E_q c. Such a
source exists because E_q is odd. Then
m_q=E_q(a^q c+1)/b^q and gcd(M,m_q)=E_q, while every adjacent
bank gcd is one. These are finite controls with changing M.
They refute a bound of the long-range gcd by the product of the
individual tolls, which is one. They do not refute an asymptotic
statement about one fixed source under H1.

An adaptive source cut can move to a different earlier bank, and a
general interleaved source group is not a prefix bank at all.
Consequently (7) does not provide the earlier-ending supplier.
The missing input is an arithmetic restriction on those adaptive
outputs, strong enough to pay both the endpoint cofactor and the
remaining carry coefficients. The constructive image theorem and
the transport identity do not establish that restriction.

## Evidence and controls

The [shared entry point](evidence/_index.md) checks the integer
coefficient congruences, every residual bound in (1), the output and
full-content identities, and the remaining coefficient heights.
It retains complete regular and shallow-burst words, seed seven,
seed 27 and the bank-one interleaved example. It also checks the
two- and three-output balance inequalities from the
[fractional-mixing argument](positive_compression.md), the gcd
inventory identity and the long-bridge family.

The carry-ideal algorithm alone is arithmetic, with no ternary
positive exclusion. Positive outputs and the one-source height
bound are explicit hypotheses. Negative tolls do not inherit their
positive row comparisons, and multiplier five does not inherit
L1453's favorable closing coefficient or the 27<32 carry discount.
Seed seven remains admissible. No independent tier or whole-target
conclusion is assigned to these author-produced tests.

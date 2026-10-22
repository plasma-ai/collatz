---
name: research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/periodic_scales
desc: |
  A near-critical periodic denominator makes every real contact angle
  small. One free DIV*/TENDING word realizes cofinally many such paid
  scales, while repeated windows exclude its fixed natural realization.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/periodic_scales

This author-recorded control tests the
[[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/_index|chronological
selector]]. It refutes conditioning at every admitted scale from DIV*,
TENDING and rectangular surplus alone. It does not refute the
existential-cofinal selector on natural H1 orbits. Its word has no fixed
positive natural realizer, as proved below; no finite real series sum is
assumed for it.

## A denominator forced by contact

Suppose a prefix of length N agrees with an eventually periodic word of
preperiod s and period p containing k>0 ones, with gcd(k,p)=1. The
chronological series of that continuation is

```text
F(z)=A(z)/D(z),       D(z)=3^k-z^p,       deg A<=s+p-1.
```

The expression is reduced over Q. Indeed z^p-3^k is irreducible:
every root over an algebraic closure of Q_3 has valuation k/p. A monic
rational factor of degree e would have constant-term valuation ek/p,
an integer, forcing p|e. Modulo D, A is a nonzero scalar times z^s
times the nonzero one-period numerator of degree less than p.

If deg P,deg Q<u, N=u+r, and

```text
QF-P=0 mod z^N,             r>=s+p,                    (1)
```

then QA-PD has degree less than N and vanishes modulo z^N.
It is zero, so D divides Q. Only the actual prefix is needed for this
conclusion; no assumed continuation beyond it enters the contact test.

Put q=3^k/2^p and lambda=3^(k/p). For
Q=sum_(j=0)^d q_jz^j, let c_j=q_j2^j and t=lambda/2=q^(1/p).
Since sum c_jt^j=0, comparison with the constant function on
{1,t,...,t^d} gives

```text
|Q(2)|/sum |q_j|2^j
 <= tanh(d |ln q|/(2p)).                              (2)
```

For t>=1, subtract 2/(1+t^d) times the zero sum; the largest error
is (t^d-1)/(t^d+1). For t<1 exchange the endpoints. The left side is
exactly the angle theta(W) in the owning route. This bound applies to
the entire real kernel, before any lattice rounding or height cost.

## A single word with bad cofinal scales

Write alpha=log_2 3 and kappa=alpha-1. Upper continued-fraction
convergents to the irrational alpha supply arbitrarily large coprime
positive pairs (k,p) with

```text
0<delta=alpha k-p<1/k.                                (3)
```

Let m_j=j+100 and L_0=0. Inductively choose such a pair (k_j,p_j) with k_j>=2m_j,
p_j>exp(j^3), p_j>100m_(j+1), and
p_j>(L_(j-1)+100)^4, where L_(j-1) is the length already written.
Partition k_j into depths d_i in [m_j,2m_j): take runs of depth m_j
and add the remainder to the last run. With K_i their cumulative sum,
set

```text
G_i=floor(kappa K_i),       g_i=G_i-G_(i-1),
B_j=1^d_1 0^g_1 ... 1^d_J 0^g_J.                     (4)
```

All gaps are positive. Since 0<delta_j<1,
G_J=p_j-k_j; hence B_j has length p_j and k_j ones.
Its homogeneous multiplier at each run-pair endpoint is
2^(kappa K_i-G_i) in [1,2). Inside a run pair it first increases
and then decreases to that endpoint. Thus throughout one period

```text
1<=a_local<=2(3/2)^(2m_j),       a_local(p_j)=2^delta_j>1. (5)
```

Set s_1=0 and start with eight copies of B_1. For j>=2, pad with complete copies
of B_(j-1) until the written length is at least sqrt(p_j); call this
length s_j. Append eight copies of B_j and put L_j=s_j+8p_j.
The selection of p_j ensures

```text
sqrt(p_j)<=s_j<sqrt(p_j)+p_(j-1),       s_j/p_j -> 0.   (6)
```

All switches occur at period boundaries. This specifies one infinite
binary word, including its long pads; later scales do not replace
earlier letters.

### Divergence and the zero contact profile

Every affine value inside a period is at least its value at the start,
by (5) and positivity of the additive term. At an endpoint the additive
increase is at least k_j/[6(3/2)^(2m_j)], since each odd term in S_p is
1/(3a_i). This exceeds one eventually. Infinitely many periods therefore
give X_t tending to infinity, including times inside the periods.

Let A_t=alpha O_t-t. Complete periods of type j add delta_j at
average rate O(p_j^(-2)); a partial period has excursion between 0
and 1+2kappa m_j. After any fixed stage the complete-period rates
are uniformly small. The partial excursion divided by the current
time also tends to zero, by (6) and the growth of L_j. Hence
A_t>=0 and A_t/t tends to zero. Since a_t>=1,

```text
0<=S_t<=t/3,
log_2 X_t=A_t+log_2(1+S_t)=o(t).                      (7)
```

Thus the limsup growth parameter in L849 is d=0 and its macroscopic
profile is U=0. The scales below genuinely attain that limsup.

### TENDING and its full-future floor

Every run in a period of type j, including the pad preceding stage
j+1, has depth in [m_j,2m_j) and gap g<=2kappa m_j+1. The next
run has depth at least m_j. From the current run exit its score gives

```text
Q>=3m_j-2g>=(7-4alpha)m_j-2>(3/5)m_j-2.               (8)
```

At a point with remaining one-depth h, pd requires 5h>=Q. Since
m_j>=100, every such pd point has h>=m_j/10. A zero-gap position
is not pd: that same next run has positive score from it. This lower
bound is valid even when a more distant anchor gives a larger maximum.

Suffix score maxima exist. Run depths grow at most linearly in j,
whereas their positions grow faster than exp(j^3). Therefore
3d(t)-2t tends to minus infinity. The literal TENDING condition follows,
with recurring pd points rather than a vacuity convention.

There is a pd anchor of depth less than 2m_j in the fourth copy of B_j:
choose a maximum-depth run there. Later runs of the same type have no
larger depth. A run of type j+1 begins more than 3p_j steps later;
a run of type ell>=j+2 begins more than p_(ell-1) steps later.
The bound p_i>100m_(i+1) makes every such later score smaller. Thus
the chosen anchor is a genuine whole-future pd point.

Set

```text
T_j=s_j+8p_j,      u_j=floor(24T_j/29),
r_j=floor(5T_j/29),       N_j=u_j+r_j in {T_j-1,T_j}.
```

Time r_j+1 is inside the current periodic stage before a middle-copy
pd anchor. Its full-future floor M_j=m(r_j+1) consequently satisfies

```text
m_j/10<=M_j<2m_j.                                    (9)
```

### Small angle with the actual box and its surplus

For large j, r_j>=s_j+p_j and u_j<9p_j. Equation (1) applies to
the continuation B_j repeated forever. Equations (2)--(3) imply

```text
theta(W)<10/p_j                                      (10)
```

for every real contact row. By (9) and p_j>exp(j^3), this is smaller
than (1+M_j)^(-c) eventually for every fixed finite c>0.

Let beta=5/29-1/200 and H_b=floor(2^(beta T_j)), exactly the
d=0 rectangle in L849. Uniformly on the prefix, (7) gives
log_2 X_b=o(T_j). Moreover

```text
(log_2 3) K_(b,h+1)=h+1+A_(b+h+1)-A_b.
```

Thus every nonzero integer contact entry V_(h,b) is 2^(o(T_j)).
The logarithmic box surplus is at least

```text
log_2 product_b(H_b+1)
 - log_2 product_h(1+sum_b V_(h,b)H_b)
 >= beta(19/29)T_j^2+o(T_j^2)>0.                     (11)
```

The same rectangle satisfies

```text
sum_b H_bX_b <=2^(beta T_j+o(T_j))
             <=2^(r_j-N_j/400).                      (12)
```

Hence neither more collisions nor easier integer rounding supplies a
real angle absent from the full kernel. This refutes only the stronger
every-admitted-scale free-word inference stated at the start.

## Literal escape repairs this control

Two equal length-r windows at b,c give identical columns and the row
e_b-e_c. On an actual natural prefix, 2^r divides x_b-x_c. If
n(X_b+X_c)<2^r, those states coincide. Divergent natural orbits have
distinct states, so any such paid repetition already gives a
contradiction without using its angle.

Individual columns are paid at L849's scales: its positive integer box
widths have sum H_bX_b<=2^(r-N/400), so X_b is at most that bound.
Any fixed number of bounded coefficients therefore also fits a budget
with a linear margin tending to infinity. In particular the repeated
pair is affordable for the fixed-seed divisibility argument.

For the constructed word take b=s_j+1 and c=b+p_j. Their complete
length-r_j windows agree. The period multiplier is greater than one
and its carry positive, so x_c>x_b for every prescribed positive
initial value. Any natural seed realizing this prefix must satisfy

```text
x_c-x_b>=2^r_j,
n>=2^r_j/X_c=2^(r_j-o(N_j)).                          (13)
```

No fixed positive integer realizes the entire word. This is a direct
literal exclusion of this specified family, not a natural H1
counterexample or an exclusion of all H1 words.

If a plateau lasts much longer, columns lp apart additionally have
angle tanh(l|ln q|/2). Constant angle requires persistence on the
scale p/|ln q|; (3) gives an upper bound on |ln q| and cannot be
reversed to assert a sufficient p^2 duration.

## Remaining defect correction

The forced-denominator proof relies on r>=s+p and leaves repeated
columns. Moving finitely many defects while ending them before r-p
keeps this mechanism and its repeated suffix. To remove the repeats,
defects must enter the late contact window; then the degree argument
no longer forces D to divide Q. A corrected row needs integral
coefficients, the original weighted price and a separately certified
nonzero literal value. No such general correction is supplied here.

The failed pure-angle attempt therefore has a precise repair and a
precise surviving gap. Retain direct literal escape beside real
conditioning, and attack the mixed-sign transports in
[[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/ordered_transport|the
ordered matrix]]. Repeated windows, surplus and a rational denominator
alone do not supply that next step.

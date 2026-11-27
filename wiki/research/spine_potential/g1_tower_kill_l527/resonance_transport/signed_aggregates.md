---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/signed_aggregates
desc: |
  Signed pole families defeat a centered maximum and two specified
  aggregates on universal reset drift. The full-spectrum estimates
  retain weak queries, exponent tails, and the exact scope of failure.
tags: []
sources: []
created: 2026-10-26T18:11:00Z
updated: 2026-10-26T18:20:42Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/signed_aggregates

The following author derivations test three particular ways of compressing
the ordered record set. None rules out an H1-specific matching. They are
not premises of
[[theory/g1_tower/L3531_clock_bounded_signed_packets/_index|L3531's
finite packet theorem]]. That theorem retains signed decompositions
which these aggregates discard. Its proof and the
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/_index|whole-target
sketch]] remain separate from the asymptotics below.

Let r_M(a,K) be the unique odd integer in (-2^K,2^K) such that
v2(3^a M+r_M(a,K))=K. The sum is a positive odd multiple of 2^K.
For fixed kappa>0 put omega=K-log2|r|-kappa*a and alpha=log2 3.
The two-term specialization of
[[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2]]
makes the strong set omega>1 finite at a fixed positive integer bank.
The published theorem is an external premise; all varying-parameter
specializations used here are stated below.

## The full high-quality spectrum

Fix h>=0, odd C>0 with 3 not dividing C, and sigma=1 or -1. Consider
positive odd integer members

```
M_N=(2^N+sigma*C)/3^h.
```

For sufficiently large N, the maximum centered quality, or 1 if there
are no strong records, is exactly

```
Q_kappa(M_N)=N-log2 C-kappa*h.                                  (1)
```

The resonance occurs at a=h+b, K=N, c=-sigma*C*3^b for b>=0 while
the offset remains centered. Its qualities are
N-log2 C-kappa*h-(alpha+kappa)*b.

For a nonresonant strong query, |c|<3^a M_N. Apply Theorem 2 over Q,
S={infinity,2,3}, T={2}, to the three integer coordinates

```
(3^a 2^N, sigma*C*3^a, c*3^h).
```

The outside-prime product is at most C|c|, the height is at most
2*3^a*2^N for large N, and the largest dyadic norm is one. Every
nonempty subsum is nonzero: cancellation of the two constant terms is
the excluded resonance; cancellation of the first term with the last
is impossible by parity; and the other sums are nonzero by the bank
identity and the exact valuation. Hence

```
omega <= epsilon*N+(epsilon*alpha-kappa)*a+O_(C,h,epsilon)(1).     (2)
```

Choose epsilon<min(1,kappa/alpha). This proves (1) uniformly over all
exponents. Choosing epsilon smaller than any prescribed tau>0 also
shows that every query of quality at least tau*N lies on the displayed
resonant progression for large N. A truncated maximum is not used in
this conclusion.

## Two opposite jumps at one fixed reset depth

Fix d>=2 and k=d+1. For increases choose arbitrarily large h>=1 and
set C=3^h+2^k. Choose L in the progression
2^L=1+3^h/2^k modulo 3^(h+d), then let L grow in that progression.
The banks

```
M_0=(2^(L+k)-C)/3^(h+d),     M_1=(2^L-1)/3^h
```

are positive odd integers and satisfy 2^k M_1=3^d M_0+1. The equation
also implies 3^d M_0-1=2*(2^d M_1-1), so it is an actual depth-d,
gap-one, depth-d reset. Equation (1) gives

```
Q(M_1)-Q(M_0)=log2(3^h+2^k)-k+kappa*d -> +infinity.              (3)
```

For decreases take h=2^(d-1) times a positive odd integer, so
v2(3^h-1)=k, and put B=(3^h-1)/2^k. Choose L a large multiple of
2*3^(h+d-1). Now

```
M_0=(2^L-1)/3^(h+d),     M_1=(2^(L-k)+B)/3^h
```

give the same actual reset and

```
Q(M_1)-Q(M_0)=kappa*d-k-log2 B -> -infinity.                     (4)
```

At each matched index b of the high-quality progression, the same
shift occurs. Matching only these large scores therefore gives no
additional saving. The limits take L to infinity for each fixed h,
before letting h grow. The
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/evidence/_index|finite
checker]] constructs the two families and their exact signed images;
it does not substitute a scan for (1).

In particular a potential beta*Q(M)+lambda*log2 M+mu*d+b(d,M), with
b bounded at each fixed depth and the potential bounded below there,
cannot have a uniform strictly negative forward drift on every
sufficiently deep fixed-depth, gap-one reset. For beta nonzero, choose
the sign of the unbounded jump; log2(M_1/M_0) approaches alpha*d-k.
For beta=0, boundedness below forces lambda>=0. Arbitrarily long
constant-depth positive chains with A=3^d>B=2^(d+1) have height gain
at least r*log2(A/B); a bounded correction cannot give a uniform
negative drift, including when lambda=0.

These families are finite actual integer trajectories, not H1 orbits.
The conclusion is about a universal reset drift, not every
depth-sensitive or H1-specific potential.

## Summing every strong excess

One aggregate retains all strong records instead of their maximum:

```
Phi(M)=sum_(a>=0,K>=1) (omega_M(a,K)-1)_+,
v=alpha+kappa,     R(M)=sqrt(2*v*Phi(M)).
```

For l>=1 and t>=0 define

```
beta_l(t) = 1/(2*3^(l-1)) *
  sum_(u odd, |u|<3^l, 3 not dividing u)
                   (log2(3^l/|u|)-t-1)_+,
B_h = sum_(a=0..h-1) beta_(h-a)(kappa*a),
Q_N = N-log2 C-kappa*h-1.
```

With h,C,sigma fixed and N tending along the integer family,

```
Phi(M_N)=Q_N^2/(2*v)+Q_N/2+N*B_h+O(1),                         (5)
R(M_N)=N-log2 C-kappa*h-1+v*(1/2+B_h)+o(1).                     (6)
```

To control all exponents a=h+b>=h, set W=sigma*C*3^b+c. The
resonance W=0 contributes sum_b(Q_N-v*b)_+, namely
Q_N^2/(2*v)+Q_N/2+O(1). Outside that resonance, b is bounded
independently of N, as follows.

If v2(W)<N, then K=v2(W). Strength forces |c|<C*3^b, for otherwise
2^K<=|W|<=2|c|. Applying the two-term inequality to sigma*C*3^b,c
bounds b. If N<=alpha*b+log2 C+1, (2) bounds b when
epsilon<kappa/(2*alpha). In the remaining regime 2^N>2*C*3^b,
write W=t*2^N with t a nonzero integer. Then
|c|>=2^(N-1)|t|, and 3^b+t>0 by positivity of the exact total, so

```
omega <= 1+v2(3^b+t)-log2|t|-kappa*(h+b).
```

If |t|>=3^b the right side is at most 2-kappa*(h+b). Otherwise
the two-term bound for 3^b,t again bounds b. For each such bounded b,
the queries with K<N have bounded c and K. Queries with K>=N have
finitely many possible nonzero t, because |c|<3^b*(2^N+sigma*C);
their qualities remain bounded. Their total excess is O(1).

For each a<h set l=h-a. Outside a bounded initial range of K<N,

```
r=(2^K*u_K-sigma*C)/3^l,
u_K odd, |u_K|<3^l,     2^K*u_K=sigma*C mod 3^l.
```

The order of 2 modulo 3^l is 2*3^(l-1), so u_K runs once through
all the odd representatives prime to 3 in that interval per period.
Its quality differs from log2(3^l/|u_K|)-kappa*a by O(C*2^-K).
These errors remain summable after taking positive parts. There is
no strong query with a<h,K>=N for large N: then
sigma*C+3^l*c=t*2^N, while |c|<(2^N+sigma*C)/3^l forces t into
{-1,0,1}. The value -1 gives zero total, and 0 and 1 contradict
reduction modulo 3, using 2^N+sigma*C=0 modulo 3. This proves (5);
expanding the square root gives (6).

Comparison with the integral of log(Y/u) for
Y=3^l*2^(-t-1) gives beta_l(t)<=3*2^(-t-1)/ln2. Consequently B_h
is uniformly bounded. The residue Riemann sums give
beta_l(t) tending to 2^(-t-1)/ln2; dominated geometric summation gives

```
B_h -> 1/(2*ln2*(1-2^-kappa)).
```

Thus (3)-(4) persist for R: the additional correction
v*(B_h-B_(h+d)) is bounded and tends to zero. This aggregate fails
the same universal affine-drift test. It does not discard all possible
joint matching rules.

## Summable weak carriers

The actual banks 1,7,3 at seed seven carry the same original query as
(11,10,5), (8,8,-103), (7,5,-1). At kappa=1/2 their qualities are
strong, weak, strong. Deleting every weak intermediate query therefore
loses a later survivor. Both exact wraps are checked in L3531's evidence.

A second aggregate keeps even weak queries:

```
Xi_t(M) = sum_(a>=0,K>=1) 2^(-t*kappa*a)
                         *((2^K/|r_M(a,K)|)^t-1),      t>0.      (7)
```

Every term is positive, and the sum is finite. When
K>log2(3^a M)+2, r=2^K-3^a M and the bracket is
O_t(3^a M/2^K). Sum that tail first. In the remaining
O(a+log M) queries, the two-term estimate gives
omega<=(epsilon*alpha-kappa)*a+O_(M,epsilon)(1) whenever |r|<3^a M.
Choose epsilon*alpha<kappa. Exponential decay in a controls the
number of queries. Cases |r|>=3^a M have unpriced quality at most
one and are controlled by the same far-tail split.

On the pole family the aggregate satisfies

```
(1/t)*log2 Xi_t(M_N)
 = N-log2 C-kappa*h
      -(1/t)*log2(1-2^(-t*(alpha+kappa)))+o(1).                  (8)
```

The resonant progression supplies the geometric sum; its centered
cutoff, omitted tail, and baseline subtractions change it by a bounded
amount. For nonresonant queries, (2), with epsilon small enough that
epsilon*alpha<kappa, bounds the contribution by
O(N*2^(t*epsilon*N))+O(1). Count only the O(a+N) near queries at
each exponent and sum the geometric a-tail; the dyadic far tails are
handled separately. Taking epsilon<1 makes this negligible relative
to 2^(t*N). This proves (8).

The additive constant in (8) is independent of h,C,sigma. Both pole
jumps therefore persist. Keeping weak queries repairs the deletion
problem, but this particular weighted sum supplies no universal drift.

The repair left open by these failures is to retain short signed
representations themselves. For example, writing
B=(3^h-1)/2^k preserves the cancellation in
2^k*3^h*M_1-3^h+1=2^L. The original packet is
3^(h+d)*M_0+1=2^L, with coefficient product one on both sides. L3531
prices this representation rather than the merged offset B. Its
remaining difficulty is varying-reset normalization, not any of the
three scalar summaries analyzed here.

---
name: theory/models_computation/non_well_founded_loop_exclusion/L5372_stochastic_phase_remainder_obstruction/_proof
desc: "A uniformly integrable martingale and fixed-suffix comparisons force a constant boundary potential and exact observable carries."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5372_stochastic_phase_remainder_obstruction/_proof

Use all of L5368's coefficient inequalities and positivity assumptions.
Let I denote the phase coordinates and O the remainder. Put

    S=F+T=((P+Q,p),(0,U)), p=p0+p1, U=U0+U1,
    V=A+B+C, D=VS-SV>=0.

The stationary probability row of P is denoted pi_P. The even row
restricted to I is r_I P-r_I>=0; summing its entries makes it zero.
If r_I=0, then r_O U0>=r_O and rho(U0)<1 force r_O=0, which is
excluded. Thus r_I=t*pi_P for t>0. Also

    r_O <= r_I p0 (I-U0)^(-1).                         (1)

## 1. A scalar boundary limit

Read independent fair binary digits after the leading unit, merely
to average all integer numerals at each length. Write the phase and
remainder states as x_j,z_j. Then

    x_(j+1)=P_b x_j+p_b z_j, z_(j+1)=U_b z_j,
    E z_j=(U/2)^j a_O.

The expected sum of norm_1(z_j) is finite because rho(U)<2.
Consequently that sum is finite almost surely and is integrable.
Since P,Q are stochastic, the phase coordinates are bounded above by
norm_infinity(a_I) plus a fixed multiple of this sum. Also z_j->0
in L1 and almost surely.

Let pi be the stationary probability row of (P+Q)/2 and set

    h=(pi, pi*p*(2I-U)^(-1)), hS=2h.

The nonnegative process M_j=hX(n_j) is a martingale under fair
binary continuation. It is dominated by a fixed integrable random
variable by the preceding bound. Thus it converges almost surely
and in L1 to an integrable phi.

For every fixed k, L1 convergence gives
E|M_(j+k)-M_j|->0. Conditional on the next k digits being zero,
M_(j+k)=hF^k X(n_j); that event has probability 2^(-k) independently
of the prefix. Hence

    E|hF^k X(n_j)-hX(n_j)|
        <= 2^k E|M_(j+k)-M_j| -> 0.

For fixed k the remainder terms tend to zero in L1. Therefore
E|(pi P^k-pi)x_j|->0. Average this identity over 0<=k<N.
Irreducibility of P gives the Cesaro limit
N^(-1) sum_(k<N) P^k -> 1*pi_P, including when P is periodic.
The uniform bound on E norm_infinity(x_j), first letting j tend to
infinity at fixed N and then N tend to infinity, yields

    (pi_P-pi)x_j -> 0 in L1.

Since r_I=t*pi_P and z_j->0 in L1, it follows that

    H(n_j)-t*M_j -> 0 in L1, hence H(n_j)->t*phi in L1.

This also justifies forcing the last digit to one. Indeed conditioning
the preceding difference on that digit bounds
E|(r-t*h)T X(n_(j-1))| by twice its unconditioned L1 norm.
Conditioning the martingale increment similarly gives
hT X(n_(j-1))-hX(n_(j-1))->0 in L1. The odd-forced output therefore
has the same limit t*phi. No coordinatewise consensus has been used.

The exact odd comparisons on integers now induce
phi(x)>=phi(R(x)) almost everywhere on binary mantissas. Here R is
multiplication by 3/2 followed by binary normalization. The justification
for passage to the limit is exactly the bounded-density sampling argument
in L5368, proof Section 1: the discrete odd-image maps have densities at
most four and converge to R outside one shrinking cut cell. It requires
L1 convergence, not a continuous limit. Integration with respect to
dx/((1+x) log 2), followed by irrational-rotation ergodicity, gives

    phi=c almost everywhere, c>0.                     (2)

## 2. Observable conservation

Uniform integrability of the martingale implies
M_j=E(phi | the first j binary digits). With (2), every fixed
positive-measure prefix cylinder therefore gives

    hX(n)=c for every n>=1, ha=c.                      (3)

Let K be the support of h. It consists of all phase coordinates and
every coordinate binary-reachable from them in the row graph.
Equation (1) puts r in K.

## 3. Return edges and phase carries

For every k, VS^k-S^kV>=0. Its II block is

    V_II (P+Q)^k-(P+Q)^k V_II-(S^k)_IO V_OI.

Pair it with pi on the left and 1 on the right. The commutator
vanishes and the remaining term is nonpositive, so it is zero.
Positivity of pi and reachability show V_jI=0 for every j in K\I.
The II block of every carry is exact, and V_II commutes with P+Q.

The exact relation A_II P=P A_II gives A_II*1=P A_II*1.
Irreducibility of P implies A_II*1=c1*1 for some c1>=0. The exact
relations B_II P=Q A_II and C_II P=P B_II then give
B_II*1=C_II*1=c1*1. Commutation with P+Q and uniqueness of its
stationary row give

    pi V_II=3c1*pi.

Apply the odd dynamic row to the column which is 1 on I and zero
on O. Its nonnegativity and r_I*1>0 imply c1<=1; contributions from
r_O C_OI can only strengthen this inequality.

Put w=hV. The return-edge result gives w_I=3c1*pi. The O coordinates
of hD=wS-2w>=0 yield

    w_O(2I-U)<=3c1*pi*p, hence w<=3c1*h.

On the other hand, the three boundary comparisons and (3) give
hVa>=h(T+F^2+TF)a=3c. Since ha=c>0, this forces c1>=1. Thus c1=1
and equality on a>0 forces hV=3h.

## 4. Exactness and removal of the remainder

As in L5368, hD=0 makes every carry row in K exact. The identity
hV=3h makes K closed under all ternary letters. The sum of the
boundary residuals has zero h-weight, so all three boundaries are
exact on K as well. Thus every canonical coordinate in K is both
2-regular and 3-regular.

The simultaneous-base argument in L5368, proof Section 5, now applies:
the published Adamczewski--Bell theorem makes each coordinate's
generating series rational. Each remainder coordinate in K is
nonnegative and bounded by (3), and its dyadic mean tends to zero
because (U/2)^k a_O->0. The rational-sequence mean-square argument
makes its ordinary limit zero; rationality and finite 2-kernel span
then make it eventually zero. This contradicts positivity of every
canonical state. Hence K=I, so p0=p1=0.

Equation (1) now gives r_O=0. The even row vanishes because r_I P=r_I.
The odd row is supported in I and is nonnegative, with entry sum
r_I(Q-C_II)*1=0. It too vanishes. This proves the claim.

## A weak branching calibration

The phase hypothesis permits genuinely different stationary rows.
Let pi,tau be distinct positive probability rows, P=1*pi, Q=1*tau.
Then P,Q are positive stochastic matrices, and the phase-only choices
A=P, B=I, C=Q, a=1, r=pi satisfy every weak comparison. Their dynamic
rows are zero. A subcritical clock can be adjoined as an unobserved
separate block with its own weak completion. The theorem rules out
coupling that clock into the observed phase, not the weak calibration.

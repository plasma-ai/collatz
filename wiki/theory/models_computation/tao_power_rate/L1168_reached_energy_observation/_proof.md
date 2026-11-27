---
name: theory/models_computation/tao_power_rate/L1168_reached_energy_observation/_proof
title: Reached energy loss and a conditional mixing criterion
desc: Exact inverse-filter identities, a height cutoff, and a failure profile for the actual joint Fourier law.
tags: []
sources: []
created: '2026-10-24T19:38:39Z'
updated: '2026-10-24T19:38:39Z'
---

# Reached energy loss and a conditional mixing criterion

***

## 1. Exact definitions

Fix a conductor n and a primitive integer frequency xi modulo 3^n. For
independent P(a_j=a)=2^(-a), a>=1, write A_j=a_1+...+a_j and

    Y_j=sum_(i=1)^j 3^(i-1) 2^(-A_i) mod 3^n,
    c_j(A)=E[e(-xi Y_j/3^n) 1_(A_j=A)],
    p_j(A)=P(A_j=A),
    g_j(A)=e(-xi 2^(-A)/3^(n-j+1)).

All sequences are on Z, extended by zero where their heights are impossible.
The phases g_j are defined at every integer height by modular inversion.
Let S v(A)=v(A+1), D=S-I, and

    (K v)(A)=sum_(a>=1) 2^(-a) v(A-a).

Then, exactly,

    c_0=1_{A=0},   z_j=K c_(j-1),   c_j=g_j z_j,
    E_j=||c_j||_2^2=||z_j||_2^2,
    V_j(A)=|1-g_j(A)|^2,
    W_j=sum_A V_j(A)|c_j(A)|^2.                         (1)

The actual size twist is c_j(A) exp(i tau A). It does not change E_j.
In particular no restriction to tau=0 is made when E_j bounds the final
output. We have |c_j(A)|<=p_j(A), 0<E_j<=E_(j-1)<=1, and 0<=W_j<=4E_j.
Strict positivity follows already from the single word with A_j=j.

## 2. Exact filter dissipation and two-step phase coercivity

**Proved.** For every v in l2(Z), z=Kv satisfies v=2Sz-z. Consequently

    ||v||_2^2-||Kv||_2^2=2||D Kv||_2^2.                (2)

Indeed, expansion gives ||2Sz-z||^2=5||z||^2-4 Re<Sz,z>,
and ||Dz||^2=2||z||^2-2 Re<Sz,z>. No probabilistic approximation
enters (2).

For every 1<=j<n, the actual phases also satisfy

    W_j <= 5(E_(j-1)-E_(j+1)).                         (3)

Proof. The modular relation g_j(A+1)^2=g_j(A) gives

    |g_j(A+1)-g_j(A)|=|1-g_j(A+1)|.

The product rule

    D(g_j z_j)=g_j D z_j+(Sg_j-g_j)S z_j

therefore implies sqrt(W_j)<=||D c_j||+||D z_j||. Put w=Kc_j.
The inverse-filter identity gives ||Dc_j||=||2S Dw-Dw||<=3||Dw||.
Writing d_-=E_(j-1)-E_j and d_+=E_j-E_(j+1), equation (2) yields

    sqrt(W_j) <= (sqrt(d_-)+3sqrt(d_+))/sqrt(2),
    W_j <= ((1^2+3^2)/2)(d_-+d_+).

This proves (3). The constant 5 follows from the displayed Cauchy--Schwarz step; no
numerical estimate enters it.

The immediate absolute estimate sum_(j=1)^(n-1) W_j<=10 is insufficient:
it is an upper bound on total phase mass, not a lower bound on energy loss.
It cannot be reversed. Reachability has not yet been used in (2)--(3),
apart from applying them to the actual c_j.

## 3. Exponential reached energy is enough for the whole joint law

**Proved.** At any split 0<=k<=n, independence of the remaining letters gives

    Phi_n(xi,tau)=sum_A c_k(A)e^(i tau A)
                              Phi_(n-k)(xi 2^(-A),tau),

where the suffix frequency is reduced modulo 3^(n-k). Thus for an integer
height cutoff H,

    |Phi_n(xi,tau)| <= sqrt(H+1) sqrt(E_k)+P(A_k>H).   (4)

For H=5n, the moment generating function at t=log(4/3) gives

    P(A_k>5n) <= 2^k (3/4)^(5n)
               <= exp(-c_0 n),
    c_0=5 log(4/3)-log 2>0.                          (5)

Consequently a uniform E_k<=C exp(-mu n), at any allowed split k=k(n),
implies (H) with every exponent gamma<min(mu/2,c_0). Polynomial factors
are absorbed into the constant after decreasing the exponent. At k=n,
Parseval in the size twist gives the reverse implication

    E_n=(1/(2pi)) integral_(-pi)^pi |Phi_n(xi,tau)|^2 dt.

Existence of a uniform positive exponential rate for E_n is therefore
equivalent to existence of one in (H). This is an equivalence of
positivity of rates, not an assertion of equality of their best rates.

### A concrete sufficient input

**Open, not refuted here.** Fix alpha with log_2(3)/2<alpha<1. Seek
delta,eta>0 and n_0 such that for every n>=n_0, every primitive xi,
and every ceil(alpha n)<=j<n,

    E_j>=exp(-eta n)  implies  W_j>=delta E_j.         (O)

The threshold permits frequencies whose energy is already exponentially
small to enter long phase traps. A version without the threshold is
stronger and unnecessary. Neither version is inferred from the samples.

**The conditional implication is proved.** If E_n<exp(-eta n), the
desired energy estimate already holds. Otherwise monotonicity makes
(O) applicable throughout the stated late interval. From (3),

    delta E_(j+1)<=delta E_j
                   <=5(E_(j-1)-E_(j+1)),
    E_(j+1)<=(1+delta/5)^(-1) E_(j-1).

Iteration on either parity gives, with a constant for the endpoints,

    E_n<=C exp(-mu n),
    mu=min(eta, ((1-alpha)/2) log(1+delta/5))>0.       (6)

Equations (4)--(6) then give (H). The antecedent (O) is
not proved. No claim of strict weakness relative to (H) or the density target is made.

A pointwise observation is also not essential. For example, (3) implies

    sum_(j=1)^(n-1) W_j/E_(j-1) <=10 log(1/E_n).      (7)

To see this, divide (3) by E_(j-1), use 1-x<=-log x, and telescope
the logarithms with a two-column displacement. A lower bound delta n
on the left of (7) would suffice as well. Such an accumulated observation
is another open input, not a consequence of (7).

## 4. An inverse consequence for actual failure of (H)

**Proved.** If (H) is false, there exist n tending to infinity and actual
primitive frequencies xi=xi_n for which

    L_n:=log(1/E_n)=o(n).                             (8)

Moreover, for those same frequencies and their actual reached vectors,

    sum_(j=1)^(n-1) W_j/E_j <=20 L_n,                 (9)
    sum_(j=1)^(n-1) ||D(c_j/sqrt(E_j))||_2^2
                                           <=(9/2)L_n.   (10)

For each fixed epsilon>0, uniformly over 1<=j<=n,

    sum_(|A-2j|>epsilon n) |c_j(A)|^2/E_j
                                             <=exp(-c_epsilon n+o(n)). (11)

Thus for all but o(n) columns, the reached normalized vector is nearly
unchanged by shifting the height by one, and almost all of its quadratic
mass is at phase close to zero. Its height is also 2j+o(n) in probability.
The same integer frequency xi governs every column. These are necessary
consequences of failure, not freely specifiable test vectors.

Proof of (8). Failure of every positive rate supplies a subsequence with
sup_tau |Phi_n(xi,tau)|>=exp(-epsilon_n n), epsilon_n->0. Applying (4)
at k=n and (5) gives E_n>=exp(-o(n)).

For (9), let u_j=log(E_(j-1)/E_(j+1)). By (3) and monotonicity,

    W_j/E_j <= min(4,5(exp(u_j)-1)) <=10 u_j.

For 0<=u<=log 2, use exp(u)-1<=2u; for u>=log 2, use 4<=10u.
The sum of u_j is at most 2L_n. For (10), apply the inverse-filter
bound to w=Kc_j and then (2):

    ||Dc_j||^2/E_j <=(9/2)(1-E_(j+1)/E_j)
                      <=(9/2)log(E_j/E_(j+1)).

For (11), |c_j|<=p_j and a geometric-sum Chernoff bound, uniform in j<=n,
give P(|A_j-2j|>epsilon n)<=C exp(-c_epsilon n). The sum of p_j(A)^2
over those heights is at most that probability squared. Divide by
E_j>=E_n=exp(-o(n)). Taking epsilon slowly to zero proves the stated
o(n) concentration. Finally, Markov's inequality in the column index
applied to (9)--(10) yields the almost-all-columns assertion. On the
set where the circle distance of xi 2^(-A)/3^(n-j+1) from zero is at
least epsilon, V_j(A)>=4sin^2(pi epsilon), so small W_j/E_j is exactly
the needed concentration near phase zero.

**Exact failure point.** We have not excluded an actual family satisfying
(8)--(11). Separate black points, different frequencies in different
columns, or arbitrary nearly constant input vectors do not test this
family. A proof must use the reached complex amplitudes and the common
frequency to rule out this simultaneous concentration, or establish a
quantitative observation such as (O). The estimates above supply no
amortized bound on transitions between the corresponding black triangles.
The inherited growing-chain obstruction therefore remains relevant.


## Scope and controls

The identity and conditional criterion retain one primitive xi and the
actual vectors reached from c_0. They do not assert a positive observation
for arbitrary starting vectors. The early-head obstruction is supplied by
[[theory/models_computation/tao_power_rate/L1169_coherent_early_heads/_index|an actual dyadic family]],
which is a comparison and is not consumed in this proof.

Negating xi conjugates every coefficient and leaves E_j and W_j unchanged.
The filter algebra holds at every odd base, including five; it therefore
does not by itself prove positive mixing. The
[[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_index|base-five rate obstruction]]
illustrates why the open observation must use the base-three arithmetic.
No single positive-integer orbit is constrained by these residue-law
statements. This is an author-recorded proof with no independent review.

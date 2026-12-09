---
name: theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/_proof
desc: "Author proof of L9030 with its precise domain and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/_proof

***

All prices are evaluated at the same original m. The coefficient
bound from
[[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003's primitive factors]]
and the factorization of
[[theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_index|L9017]]
give lambda_j<=(3/2)^N_j.

For a nonrepeating live prefix, positive affine carry makes every
state at least m. Put G_j=x_j/lambda_j. The finite estimate in
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000, including its terminal correction]],
at lower height m, gives

    G_j=m exp(e_j)<=B_m.

This uses only a finite segment of distinct actual positive integers.
It is not applied to repeated laps of a cycle. Since lambda_j>=1,

    (q/(3/2))^N_j <= q^N_j/lambda_j
                   <= C(G_j+1)<=C(B_m+1),
    lambda_j<=[C(B_m+1)]^r,
    x_j<=H_m.

There are at most floor(H_m) positive integer states of that height.
An infinite nonrepeating live prefix is therefore impossible. If the
coefficient dip occurs before any repeat, its time is at most
floor(H_m)+1.

## The repeated-state case

Suppose the first repeat occurs at t=s+p before the dip. Then
s+p<=floor(H_m); the subsequent cycle stays below H_m. If its odd
count is h and rho=3^h/2^p, positive native carry gives

    1=rho product_(odd cycle inputs x)(1+1/(3x)).

Thus h>=1 and rho<1. With d=-log(rho),

    d>=h/(3H_m+1)>=h/(4H_m),
    p log2=sum_(odd cycle inputs x)log(3+1/x)<=h log4,
    d>=p/(8H_m).

The first inequality uses log(1+y)>=y/(1+y). Also
lambda_s<=H_m/m. After
k=floor(log(lambda_s)/d)+1 complete laps,
lambda_(s+kp)=lambda_s exp(-kd)<1. Consequently

    sigma(m)<=s+kp<=s+p+8H_m log(lambda_s)
                     <=floor(H_m)+8H_m log(H_m/m).

This pays possible positive cycles instead of silently excluding them.
Combining the two cases proves the statement.

## Uniform consequence and the small ordinary moment

For q=8/5, r<7 by the exact inequality(16/15)^7>3/2.
Also B_m<=exp(K/3)m. If C is uniform in m, these bounds give
sigma(m)<=B_C m^8 log(m+1) for a finite B_C. A varying C_m does
not give this uniform conclusion.

Set a=483/500 and epsilon=log(500/483)/log2. The finite parity
coding gives, for T=floor(log2 X) and0<=t<=T,

    X^(-1)#{m<X:sigma(m)>t}<=(1+2^t/X)a^t<=2a^t.

For t>=1, a live word with h odd inputs has3^h>2^t. Multiplying
each eligible binomial term by3^(h/2)/2^(t/2)>1 bounds the word
count by((sqrt3+1)/sqrt2)^t<(2a)^t. There is one source residue
modulo2^t for each word, containing at most X/2^t+1 originals. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
The rational comparison follows by squaring and using
108289^2>3*62500^2. The t=0 case is immediate. This is an ordinary
finite-interval count.

For any p>0 use Y_X=B_C X^8 log(X+1) and sum the moment increments
through T, paying the remaining mass at Y_X:

    X^(-1)sum_(m<X)sigma(m)^p
      <=2 sum_(t>=0)((t+1)^p-t^p)a^t+2a^T Y_X^p
      <=constant_p+constant_(p,C)X^(8p-epsilon)log(X+1)^p.

The first series converges for every p>0. The second term is
uniformly bounded when8p<epsilon. For p=1/169 this follows from
2*(483/500)^21<1 and8/169<1/21.

This moment is conditional on the uniform price, just as the stopping
bound is. It is much smaller than the eighth moment needed to
contradict the exceptional populations of L9026. At p=8 the same
calculation leaves a growing power of X and proves no such bound.

## Controls and evidence

Positive native3x-1 at5,7,10 has rho=9/8, so the cycle-contraction
step fails. For native five the one-factor coefficient is5/2, above
q=8/5, and L6000's multiplier-three census is unavailable. Neither
control is excluded by this proof.

The eleven finite-optimum instances retain every original prefix
price. Their tests use the observed finite B=max G_j only to check
the finite algebra, not as an all-horizon upper certificate. The
universal bound here uses the stated L6000 premise at author standing.
The original source is never replaced by an endpoint or a changing
finite representative.

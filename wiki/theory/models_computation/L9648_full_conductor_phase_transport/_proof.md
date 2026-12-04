---
name: theory/models_computation/L9648_full_conductor_phase_transport/_proof
desc: "Exact argument, hypotheses, costs and limits."
tags: []
sources: []
created: 2026-10-28T10:43:46Z
updated: 2026-10-28T10:43:46Z
---

# theory/models_computation/L9648_full_conductor_phase_transport/_proof

***

## Prefixes over the original conductor

Let A_i be the sum of the first i exponents, A_0=0. The affine recurrence
gives the original numerator

    rho_0 = sum_(i=0)^(K-1) 3^(K-1-i) 2^A_i.                 (1)

All congruences below are modulo M=|D|, D=2^A-3^K, with M>1. Both 2
and 3 are units. Write K=gk, A=ga, gcd(k,a)=1. Choose k a'-k'a=1
with 0<=k'<k; for k=1 take k'=0,a'=1. Define

    tau=2^a 3^(-k), omega=2^a' 3^(-k'),
    n_i=k A_i-a i, t_i=a'i-k'A_i.

The determinant identity gives

    tau^g=1, omega^k=2 tau^k', omega^a=3 tau^a',
    a'n_i+a t_i=A_i, k'n_i+k t_i=i,
    omega^n_i tau^t_i=2^A_i 3^(-i).                         (2)

Let m=min_i n_i, and write n_i-m=k q_i+r_i with 0<=r_i<k. In the ring

    Z[X,Y]/(Y^g-1, X^k-2Y^k')

put

    C_r(Y)=sum_(r_i=r) 2^q_i Y^(t_i+k'q_i),
    P(X,Y)=sum_(r=0)^(k-1) C_r(Y)X^r,
    U=3^(K-1)omega^m.

Negative Y powers are reduced modulo g. Every coefficient is constructed
from one prefix of the original word. No conductor factor is discarded.
Equations (1)--(2) give rho_0=U P(omega,tau) modulo M.

## The two jumps and their equivalence

Reduce J_0=(X-1)P and J_1=(XY-1)P in that ring. Their constant
coefficients are respectively

    2Y^k' C_(k-1)-C_0,  2Y^(k'+1) C_(k-1)-C_0,

and their coefficient at X^r, r>=1, is respectively
C_(r-1)-C_r and Y C_(r-1)-C_r. Define

    d'=2^a'-3^k', d''=2^(a'+a)-3^(k'+k).

Since d'=3^k'(omega-1) and d''=3^(k'+k)(omega tau-1) modulo M,

    d' rho_0 = U 3^k' J_0(omega,tau),
    d''rho_0 = U 3^(k'+k) J_1(omega,tau).                    (3)

The two integer multipliers are coprime. First gcd(d',2^a-3^k)=1:
a prime dividing both is neither 2 nor 3, and in its residue field the
relations 2^a'=3^k' and 2^a=3^k imply

    2^(a'k-ak')=1,

so 2=1, an impossibility. Also

    d''=2^a d'+3^k'(2^a-3^k),

and gcd(d',3)=1. Thus gcd(d',d'')=1. All the other factors in (3)
are units modulo M. If D divides rho_0 then both jumps vanish; if both
jumps vanish, D divides d'rho_0 and d''rho_0, and Bezout gives
D|rho_0. This is an exact equivalence including prime powers.

A single multiplier need not be a unit modulo D when g>1. The retained
type (20,32) example has D=808182895, d'=5, d''=1631. Erasing phases
also changes the source: the primitive word (1,1,3,1,2,2) has D=295,
tau=176, omega=198, rho_0=1249 and jumps (216,81). Replacing every
C_r(Y) by C_r(1) gives the wrong residue. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/_index|exact word inputs and replay]] check both failures.

## Coprime specialization and literal Christoffel cost

When g=1, tau=1 and there is one prefix level per residue modulo K.
Rotate the word to a minimum level. Its normalized levels are
K m(r)+r, with m(r)>=0. Then P(X)=sum_r 2^m(r)X^r and

    J(X)=(X-1)P(X) mod (X^K-2),
    j_0=2^(m(K-1)+1)-2^m(0),
    j_r=2^m(r-1)-2^m(r)  for r>=1.

Writing K',A' for k',a', here gcd(D,2^A'-3^K')=1 by the same
determinant proof. At the chosen rotation,

    (2^A'-3^K')rho_min = 3^(K+K'-1)J(omega) mod D.            (4)

For the Christoffel word with prefixes A_i=ceil(iA/K), all normalized
levels lie in {0,...,K-1}, so m(r)=0 and J=1. Thus gcd(D,rho_0)=1.
In the range D>1 and K<A<2K, this word contains an exponent-one edge.
All exponents are 1 or 2. Each affine map sends [1,infinity) into itself,
so the full contracting map has f_W(1)>=1 and fixed point at least one.
Hence every rotation x_i>=1; equality at one rotation would force every
exponent to be 2. Hence x_0>1. With d'=2^A'-3^K', choose the nearest
odd integer t to d'x_0. It is unique since d'x_0 is nonintegral. At an
actual exponent-one edge j the vector

    u=-3e_j+2e_(j+1),  u dot x=1,  sum u=1,
    v=d'e_0-t u

has even coefficient sum, since d' and t are odd. The full original
numerator is N=d'rho_0-tD, with 0<|N|<D. Its costs are

    support(v)<=3,
    mass(v)<=|d'|+5|t|<=6|d'|x_0+5,
    height(v)<=|d'|+3|t|.                                   (5)

The bound uses |t|<|d'|x_0+1 and x_0>1. It cannot be quoted for an
arbitrary Christoffel slope: the word (3,2) has no exponent-one edge.

## Standing against cycle exclusion and controls

Equations (1)--(4) are identities, not a general nonvanishing theorem.
On a hypothetical ordinary source both jumps vanish exactly. Proving that
some jump is nonzero on every nonterminal 3x+1 word would still need the
ordinary-source exclusion input. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/transport_limits|short-order folding counterexample]] shows why
testing selected conductor factors does not supply that input.

The transport derivation uses the complete recurrence and its original
integer numerator. It is also available with an odd multiplier and signed
offset in (1); the four native 3x-1/5x+1 control cycles retain zero jumps.
Terminal 3x+1 repetitions retain both full-phase zeros. The finite dilute
tests reconstruct their original-D literal vectors and costs, but do not
turn (3) into a universal supplier. Ordinary integrality is used only when
D|rho_0 is interpreted as one integer cycle; positivity and closure must
still enter a successful nonvanishing argument.

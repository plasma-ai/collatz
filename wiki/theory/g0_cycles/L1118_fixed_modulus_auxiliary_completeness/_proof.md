---
name: theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/_proof
desc: "Round within a short homogeneous row system to obtain an explicit nonzero modular auxiliary, then bound its error at the transfer modulus."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/_proof

***

## The reduced lattice

Write g=gcd(abs(D),abs(rho_0)). The recurrence

\[
2\rho_{i+1}-m^{w_i}\rho_i=fDw_i
\]

and coprimality of D with 2m give a common reduced denominator
q=abs(D)/g and integer coordinates n_i=q rho_i/D. Each n_i is prime
to q. An odd row pairs with n to fq, so gcd_i(n_i)=1. These are the
reduced-coordinate facts of
[[theory/g0_cycles/L1113_auxiliary_height_criterion/_index|L1113]].

The matrix L is invertible, with determinant of absolute value abs(D).
Its even rows and consecutive differences between odd rows annihilate n.
Their coefficient rows form an independent system spanning
\(\{y:\sum_{i:w_i=1}y_i=0\}\); multiplication by L preserves
independence. Thus they form N-1 independent integral vectors b_j
spanning n-perp over the reals. Their l1 norms sum to Sigma, bounded
as in the statement.

They need not be a basis of the entire integer kernel. In fact their
row lattice has index g in that kernel. The maximal minors of their
coefficient matrix form the primitive normal w, and multiplication by
L changes the cofactor normal to
\(\pm\det(L)L^{-1}w=\pm\rho\), up to the forcing sign.
Its coordinate gcd is g, whereas n is primitive. For example w=1010
has rho=(7,14,7,14), giving index 7. The construction below uses only
real spanning and integrality, not saturation of this lattice.

## The coefficient rule

Choose s with abs(n_s)=A, and an odd row l. Choose integers alpha,beta
with alpha*A+beta*q=M. The row f*l pairs with n to q, so

\[
c^*=\alpha\operatorname{sign}(n_s)e_s+\beta f l,
\qquad p=\frac{M}{n_s}e_s
\]

satisfy c*.n=p.n=M and norm_1(p)=M/A. Expand
p-c*=sum_j t_j b_j and set

\[
c=c^*+\sum_j\operatorname{round}(t_j)b_j.
\]

Then c is integral, c.n=M, and
\(\|c-p\|_1\le\Sigma/2\). Multiplying the resulting norm bound
by X/M proves

\[
\frac{\|c\|_1X}{M}\le\frac1q+\frac{\Sigma X}{2M}.
\]

This is explicit: solve L^T y=p-c* using
\(y_i=(2y_{i-1}-(p-c^*)_i)/m^{w_i}\) and its cyclic closure.
The even coefficients are y_i; the odd-difference coefficients are
successive partial sums of y over the odd positions. No shortest-vector
oracle is needed.

The removed factor rho_i/n_i=sign(D)g is odd. Consequently M divides
c.rho exactly when it divides c.n, and the two dot products vanish
together. Every eligible nonzero dot product has abs(c.n)>=M, proving
the lower bound 1/q by the triangle inequality. The constructed dot
product is sign(D)gM, so it is nonzero and divisible by M.

In particular q=1 forbids a strict auxiliary. This also explains why
the signed and multiplier control cycles survive the construction.

## The fixed transfer modulus

Now specialize to positive 3x+1 words in the statement. Put

\[
U=\frac{2^{N-K}(3^K-2^K)}D,\quad B=\lfloor U\rfloor+1,
\quad S=3(N-K)+10(K-1).
\]

The ordered one positions obey p_j<=N-K+j, so every phase is at most
U and X<B. Since q is odd, q>1 implies q>=3. Therefore

\[
3SB\le4M                                             \tag{C}
\]

is sufficient for a strict auxiliary. The strictness comes from X<B
and Sigma>0 even when (C) is an equality.

The exact integer check over 3<=N<400, N/2<K<N and D>0 has 10,348
cells. The only failures of (C) are

| Cell | D | B | M | S |
| --- | ---: | ---: | ---: | ---: |
| (5,3) | 5 | 16 | 128 | 26 |
| (8,5) | 13 | 130 | 2048 | 49 |

Their 10 and 56 indexed primitive words are checked directly. Each
has q>1 and a strict vector from the displayed coefficient rule.
All other cells use (C); no enumeration of their individual words is
part of this reduction.

For a uniform sufficient condition write H=2^N and t=(3/2)^K.
Then U=H(t-1)/D, U>t-1>1, B<2U, S<10N, and
M>=H floor(t)>H(t-1)=DU. Thus D>=15N already gives

\[
3SB<60NU\le4DU<4M.
\]

The stated D>=30N condition is sufficient as well.

## Qualified tail

Consume exactly
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
measure]]: with eps=N-K log_2(3)>0,
eps>1/(360 K^(133/10)). The recorded derivation warrant for this
interface does not verify the published Rhin proof; that proposition
remains claims checked, proof unverified.

For 0<eps<=1, concavity gives 1-2^(-eps)>=eps/2. For eps>=1,
1-2^(-eps)>=1/2. Hence in either case

\[
D>\frac{2^N}{720N^{133/10}}.
\]

The exact inequalities
\(2^{4000}>21600^{10}400^{143}\) and
\(2^{10}400^{143}>401^{143}\) prove
\(2^N>21600N^{143/10}\) for N>=400: the ratio increases with N.
Thus D>30N throughout the tail. Combining this with the finite cell
check and the lower bound when q=1 proves the qualified equivalence.

No step establishes that every nontrivial word has q>1. The theorem
constructs a strict auxiliary from nonintegrality; it does not supply
that missing premise in a cycle-exclusion proof.

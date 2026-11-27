---
name: theory/g1_tower/L12239_fixed_positive_value_series/_proof
desc: "Complete author proof and exact scope of L12239."
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T20:50:00Z
---

# theory/g1_tower/L12239_fixed_positive_value_series/_proof

***

## Fixed integer and the two embeddings

Put $u_0=1$, $c_n=u_{n-1}\bmod2$ with representative in $\{0,1\}$,
and $u_n=(3u_{n-1}+c_n)/2$. Induction gives positive integers $u_n$.
For $q=2/3$, the recurrence implies

$$
2u_nq^n-2u_{n-1}q^{n-1}=c_nq^n.
$$

Telescoping gives

$$
2+\sum_{i=1}^n c_iq^i=2u_nq^n.
$$

In the real embedding the left side belongs to $[2,4]$ since
$0\le c_i\le1$ and $\sum_{i\ge1}q^i=2$.
In the binary embedding, the integral $u_n$ gives
$v_2(2u_nq^n)\ge n+1$, so the right side tends to zero.
Thus the integral series has $F(2/3)=-2$ in $\mathbb Q_2$ with one
unchanged ordinary positive integer $C=2$. Its real prefix is bounded,
which is stronger than the divergent-source prefix envelope alone.

It is visibly nonliteral. The recurrence starts
$c_1=1,c_2=0,c_3=1$. In an even-letter source a first nonzero
coefficient one uses one even step. Every later nonzero coefficient is
$2^E(2^r-1)$ with $E\ge1,r\ge1$, and hence is at least two.
There is no ordinary Collatz orbit or H1 realization claimed for this
series.

## Captured contacts in the finite first tests

For degree four and equal caps $D=\lfloor2N/5\rfloor$, form the full
integer kernel of $S(z,F)=0\pmod {z^N}$ and specialize
$J(X)=3^D S(2/3,-X)$. Use coefficient weights
$2^h3^{D-h}2^j$.
Exact weighted lattice reduction at $N=12,24,40$ produces respectively
$12,25,44$ independent contacts with coefficient price below $2^N$,
within full kernels of rank $13,26,45$. Every such row has nonzero
original polynomial and actual value zero. The checker reconstructs
the source and full kernels, verifies the lattice rows and each of these
inequalities, and does not treat lattice reduction as a proof of a
shortest-vector result.

Divisibility $2^N\mid J(2)$ follows directly from the integral source
and its binary value. Since $|J(2)|$ is bounded by the coefficient price,
each of these cheap contacts must be captured. The first examples include
$50+15X-20X^2$ at $N=12$ and
$4872+6748X+1232X^2-1632X^3-640X^4$ at $N=24$.

The example invalidates replacing the literal source law by fixed
ordinary $C$, integral bounded coefficients, binary evaluation and a real
prefix envelope alone. It is not a counterexample to L527 or to an
estimate using tending pd depths of one literal positive source.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence/_index|exact evidence entry point]] reconstructs every finite
input used above and checks the retained witness coordinates.

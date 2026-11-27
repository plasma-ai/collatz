---
name: theory/g1_tower/L11045_complete_paired_forcing/_proof
desc: "Complete author proof at the exact stated scope."
tags: []
sources: []
created: 2026-10-28T23:02:30Z
updated: 2026-10-28T23:02:30Z
---

# theory/g1_tower/L11045_complete_paired_forcing/_proof

[[theory/g1_tower/L11045_complete_paired_forcing/_index|Claim and standing]].



Use the literal prefix 1110 and blocks

    1^(7+5j+epsilon_j) 0(11010)^(5+j), epsilon_j=popcount(j) mod 2.

Retain the definitions from L10751:

    r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
    c0=-51/5, c1=(56/5)(32/27)^5, c=16r^7,
    E_j=sum_(i<=j)epsilon_i,
    f_j=r^E_j q^binom(j,2)(c0 z0^j+c1 z1^j),
    h_j=sum_(i<j)f_i, xi=-(35+c sum f_j)/27 in Q_2.

The real sum is a different completion. Put qbar=q^4, Q=1/qbar,
t_k=(-1)^epsilon_k, alpha=(1+r)/2 and beta=(1-r)/2. Define

    a0=rq z0^2, a1=rq z1^2, a2=rq^3 z0^2, a3=rq^3 z1^2,
    A_k=beta(c0 a0^k+c1 a1^k),
    B_k=alpha(c0 a0^k+c1 a1^k)+r c0 z0 a2^k+r c1 z1 a3^k,
    g_k=B_k+t_k A_k.

Since E_(2k)=k+epsilon_k and E_(2k+1)=k+1, exactly

    f_(2k)+f_(2k+1)=qbar^binom(k,2) g_k.                 (1)

Thus the complete original-source polynomials

    U_k(X)=Q^binom(k,2)(27X+35+c h_(2k))/c

satisfy U_(k+1)=Q^k(U_k+g_k). No new original bank or independent
branch value has been introduced. If

    G_k=sum_(ell>=k) qbar^[binom(ell,2)-binom(k,2)] g_ell,
    T_k=G_k-g_k=qbar^k G_(k+1),

then U_k(xi)=-G_k and U_k(xi)+B_k=-t_k A_k-T_k.

## Why the periodic finite-forcing lemma does not transfer

The sequence g is not eventually a finite exponential forcing, and in fact
has no eventual constant-coefficient linear recurrence over the real numbers.
This is an elementary obstruction to this proposed use of the finite-forcing
lemma, not an obstruction to every variable-coefficient or dyadic operator.

Indeed a1 is the strictly largest of the four positive nodes, and

    g_k/(c1 a1^k)=alpha+beta t_k+O(lambda^k), 0<lambda<1.

If sum_(j=0..s) p_j g_(k+j)=0 eventually, p_s nonzero, divide by
c1 a1^k. The sequence
sum p_j a1^j(alpha+beta t_(k+j)) takes only finitely many real values
and tends to zero exponentially. It must therefore be exactly zero
for all sufficiently large k. The two-valued sequence alpha+beta t_k
would satisfy a deterministic recurrence with a finite state space, and hence
be eventually periodic.

For completeness t cannot be eventually periodic. Removing the largest power
of two from a supposed period by t_(2n)=t_n gives an odd period 2h+1.
Applying it at even and odd indices gives both

    t_(n+h)=-t_n, t_(n+h+1)=-t_n

for all sufficiently large n. This would make t eventually constant,
contradicting t_(2n+1)=-t_(2n). This proves the assertion.

There is a direct coefficient face. Treat Q as independent while fixing the
four rational nodes, and unroll U_(k+1)=Q^k(U_k+g_k) from the original
linear head; the formal recurrence agrees with the original source at the
actual Q. The first two entries are exceptional:

    U_1=U_0+g_0, U_2=Q(U_0+g_0+g_1).

For k>=3 its least Q term is Q^(k-1)g_(k-1). Hence for
D_(N,a)=det U_(a+i+j), a>=3, the coefficient at

    Q^[N(a+N-2)]

is det(g_(a+i+j-1)). When this coefficient is nonzero, the displayed
order is exact. This formal coefficient identity does not bound odd content after rational specialization.

The complete source is in Z_2 and is odd: c has binary valuation11,
every f_j has odd denominator and nonnegative valuation, and 35 and27 are odd.
All real sums used for root bounds are separate from these two-adic sums.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/source|literal source calculation]]
retains the original seed and every shallow letter; it asserts no positive
integer realization and no arbitrary-H1 word selector.

---
name: theory/g1_tower/L3312_plateau_normal_degree_gaps/_proof
desc: Long literal constant-depth blocks force large continued-fraction jumps, and their explicit positive rational approximants pay the complete prefix.
created: 2026-10-27T22:10:23Z
updated: 2026-10-27T22:10:23Z
---

# theory/g1_tower/L3312_plateau_normal_degree_gaps/_proof

## The literal word

Start with p_0=0, J_2=P_2=0 and initial reset depth d_0=2.
For stage s>=2 put

$$
 D_2=2,\qquad D_s=P_s+1\ (s>2),\qquad
 m_s=\left\lceil\frac{D_s^2}{s}\right\rceil.
$$

Use the support gap Delta_j=s for J_s<=j<J_s+m_s. Then set
J_(s+1)=J_s+m_s and P_(s+1)=P_s+s m_s; thus P_s=p_(J_s).
The source is Phi(z)=sum 2^j z^p_j, and the reset depths after
the first are d_(j+1)=Delta_j. All even gaps are one.

Each stage is finite. The depths are nondecreasing with increments
zero or one and tend to infinity. Also
P_(s+1)>=P_s+D_s^2, and P_3=4, so P_s/s tends to infinity.
It follows that Delta_j/p_j tends to zero. Since p_j>=2j, the
source converges at z=2/3. Its radius is exactly one, and its
arbitrarily long zero blocks make it nonrational by the eventual
linear-recurrence criterion. For the radius assertion, Delta_j tending
to infinity gives j/p_j tending to zero, so the nonzero coefficient
roots 2^(j/p_j) tend to one.

The compatible dyadic reset word is formally H1. For completeness,
write tau_j for reset start times and use the score
3d_j-2tau_j. Consecutive start scores differ by
3(d_(j+1)-d_j)-2(d_j+1)<0. Inside each odd run the score drops by
five per step; its even exit is dominated by the following start.
Hence future score maxima exist. A point of remaining depth r
inside run j can be present-dominated only if it dominates the
next start, r+1 steps later:

$$
 3r\geq 3d_{j+1}-2(r+1),\qquad
 5r\geq3d_{j+1}-2.
$$

Every late present-dominated depth therefore tends to infinity.
These are properties of the formal word; no ordinary integer
realization has been assumed.

## Exact contact and normal degrees

At stage s put J=J_s, P=P_s, D=D_s, m=m_s, and
F=sum_(j<J)2^j z^p_j. Define

$$
 B(z)=1-2z^s,\qquad A(z)=B(z)F(z)+2^Jz^P,\qquad
 N=P+(m+1)s.
$$

For s=2, the maximum degree is two. For s>2, the last support
position before P is P-(s-1), so the highest term of BF has degree
P+1=D and cannot cancel the degree-P added monomial. Thus the
maximum degree is D. Modulo B, A is the nonzero monomial 2^J z^P,
and B(0)=1, so A and B are coprime.

The geometric tail 2^J z^P/B matches the true source through the
support at P+ms. The following predicted support is N=P+(m+1)s.
The actual next support is N+1, because the next stage has gap s+1.
Consequently

$$
 \operatorname{ord}_z(B\Phi-A)=N,\qquad
 \operatorname{coeff}_{z^N}(B\Phi-A)=-2^{J+m+1}.          \tag{1}
$$

Here N>2D. Reversing A,B at degree D gives coprime polynomials
p(X),q(X) with deg q=D and a rational approximant to Phi(1/X)
whose error has order N at infinity.

Use the formal continued-fraction error formula derived in
[[theory/g1_tower/L3309_endpoint_pade_rank/_proof|L3309]].
The elementary convergent test is as follows. Choose the
convergent p_i/q_i with denominator degree d_i<=D<d_(i+1).
It has error order d_i+d_(i+1). If p/q differs from p_i/q_i,
their nonzero determinant divided by q q_i has order at most
D+d_i. But their two approximation errors have orders greater
than D+d_i: for p/q this follows from N>2D, and for p_i/q_i
from d_(i+1)>D. This is a contradiction. Thus p/q is that
convergent. Coprimality forces d_i=D, and the exact error order
formula gives d_(i+1)=N-D.

Since N>=D^2+P+s, the ratios (N-D)/D tend to infinity. This
refutes a uniform ratio bound for the normal degrees of a literal
formal H1 source, without saying that every prescribed cut fails.

There is also an exact description between these endpoints. Let
D<E<N-D and let (A',B') have degree at most E and contact at least
2E. The polynomial BA'-AB' has degree at most D+E, but its order
at zero is at least min(2E,N)>D+E. It is therefore zero. Coprimality
forces (A',B')=H(A,B) for a polynomial H. Conversely, the multiple
z^k(A,B), with k=max(0,2E-N), has degree at most E and contact at
least 2E. Its evaluation at xi is nonzero, because xi and B(xi)
are nonzero. Thus the complete evaluated source has rank exactly
one throughout every such open interval. The endpoint assertion
of L3309 is not contradicted.

## The first-form repair retains the full prefix

Put xi=2/3 and n=D+2. Since every support gap is at least two,

$$
 \sum_{j\geq0}2^j\xi^{p_j}\leq
 \sum_{j\geq0}(8/9)^j=9.
$$

For the weighted norm |H|_xi=sum |H_k|xi^k, we have
|B|_xi<=17/9 and |A|_xi<=18. The complete graph is (B,z^2 A),
including F. Its cleared coefficient price satisfies

$$
 C=3^n|B|_\xi+4\,3^D|A|_\xi
 \leq\frac{89}{9}\,3^n<10\,3^{D+2}.                    \tag{2}
$$

Furthermore B(xi)>0 and A(xi)=B(xi)F(xi)+2^Jxi^P>0.
The cleared original-bank image

$$
 u=3^nB(\xi),\qquad v=3^n\xi^2 A(\xi)
$$

therefore consists of positive integers. If one fixed positive
integer Y realized the entire source, then f_2(xi)=-Y for
f=z^2 Phi. Equation (1) gives

$$
 uY+v=-3^n\xi^2(B\Phi-A)(\xi),\qquad
 v_2(uY+v)\geq N+2.
$$

Its ordinary integer value is strictly positive and at most YC.
Thus 2^(N+2)<=YC<10Y 3^(D+2), contradicting N/D tending to infinity.
No source content, multiplicity or original-bank root is discarded.

The sign condition matters. For the constant-depth minus-sign
control B=1-2z^2,A=1 and f=-z^2 Phi, the primitive form is
Y-4, which vanishes at the positive cyclic bank Y=4. The positivity
argument does not apply to that form. Specialization at 2/5 preserves
the formal source identity, but (2) changes its clearing base from
three to five. The growing contact still dominates a fixed clearing
base for this particular long-plateau family; no assertion about all
5x+1 orbits follows.

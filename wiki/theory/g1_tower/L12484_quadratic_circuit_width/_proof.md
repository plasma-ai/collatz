---
name: theory/g1_tower/L12484_quadratic_circuit_width/_proof
desc: "Author-recorded proof of the stated claim, with its exact scope."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# theory/g1_tower/L12484_quadratic_circuit_width/_proof

***

Use the shortcut map T(x)=x/2 on even inputs and (3x+1)/2 on
odd inputs, starting from one positive ordinary integer n. Write v_t=x_t+1.
A head is time zero or the time immediately after an even input. At head
tau_b write v_(tau_b)=2^d_b m_b with m_b odd, and L_b=d_b+1. Put

    chi(q)=product_p z_p^v_p(q), w=s chi(3/2),
    Q_b=v_(tau_b)(2/3)^tau_b, c_b=w^tau_b chi(Q_b),
    R_(h_J)=sum_(b<J)c_b(1-w^L_b),
    M(P)=integral log(1+|P|^2), m(P)=integral log|P|,
    d(P)=integral log^-|P|.

All circles have normalized Haar measure. Every head, time power and
endpoint belongs to that unchanged source. The complete derivation and
integer-polynomial Jensen argument are in [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/ledger|the analytic ledger]].

Put u_b=3^d_b m_b. The complete head equation implies
Q_(b+1)/Q_b=(1+1/u_b)/3. After restarting at a head, write
rho_l=2^l(2/3)^(d_1+...+d_l), rho_0=1. The affine forms for Q_i
are, up to a common positive factor, 3^(-i)(u+s_i), with
s_i=sum_(l<i)rho_l. A balanced relation Q_0 Q_(j+k)=Q_k Q_j
therefore gives (c-a)u=a(a+b), where
a=sum_(l<k)rho_l, b=sum_(k<=l<j)rho_l, c=sum_(j<=l<j+k)rho_l.
This is equation (P2); it includes every intervening depth and toll.

**Claim.** Put

    B_K=(K+3)(3^(K-1)-1),
    H_K=2*4^K*3^B_K,  K>=2.

If a nontrivial quadratic relation among the complete Q characters has
head span at most K, its earliest even-input label u is at most H_K.
Consequently, on any divergent positive ordinary orbit, every fixed
head width eventually contains no such relation.

Here a complete quadratic relation means an equality of two products of
two rational Q labels. It is not a relation merely modulo powers of 2
and 3. Conditioning those branch variables away would change the claim.
The statement also does not exclude higher-degree relations or prime
slices with no complete quadratic circuit.

Proof for balanced rectangles: restart at the first head. The span is
K=j+k, with the notation of (P2). Put F=c-a. After clearing 3^S_(K-1),
the numerator of F is odd: the rho_0 term has coefficient -1, and every
other rho_l has a numerator divisible by two. This proves F!=0, but by
itself gives only |F|>=3^(-S_(K-1)), with an unpaid depth dependence.
The following truncation pays that dependence.

If all intermediate depths obey

    d_h < 2(S_(h-1)+K+3),

then S_h<3S_(h-1)+2K+6, hence S_(K-1)<=B_K. If instead h is the first
depth at least that threshold, truncate F just before rho_h. The
truncated rational still has an odd numerator, so its absolute value is
at least 3^(-S_(h-1)). The omitted terms have total absolute value at most

    sum_(l=h)^(K-1) rho_l
      < 2^(K+S_(h-1))*3^(-S_(h-1))*(2/3)^d_h
      < (1/8)*3^(-S_(h-1)).

The last inequality uses (2/3)^2=4/9<1/2. The previous small depths give
S_(h-1)<=B_K. In either case

    |F| >= (1/2)*3^(-B_K).

Also rho_l<=2^l and a(a+b)<4^K. Equation (P2), with positive ordinary
u, now gives u<H_K. All shallow intervening depths occur in these sums;
the proof does not assume that the rectangle consists only of deep heads.

For completeness, an unbalanced quadratic relation can be written
Q_0 Q_l=Q_j Q_k with 0<j<=k<l after cancelling common factors: the Qs
strictly decrease, so the other ordered pairings are impossible. If
l!=j+k, the source-normalized products differ by 3^(l-j-k). All affine
offsets lie between zero and 2^K. Thus a ratio of at least three, in one
direction or the other, requires

    (1+2^K/u)^2>=3,
    u<=2^K/(sqrt(3)-1)<2^(K+1)<H_K.

This finishes the quadratic claim. A divergent positive integer orbit
has no repeated state and escapes every finite set; hence u_b tends to
infinity. For each fixed K it eventually exceeds H_K. This proves the
stated eventual exclusion. The displayed bound is deliberately coarse;
improving its constant would not pay the missing cofinal Mahler cost.

This is a native arithmetic restriction, not a generic-rank objection.
It explains a limitation of a proposed repair that repeatedly closes the
old graph by full quadratic circuits of bounded head width. Such a
closure cannot persist on the very divergent original the sketch assumes.
It does **not** preclude a repair using unbounded widths, higher-degree
circuits, or the full branch coefficients. No general impossibility of
native sublevel geometry is claimed.

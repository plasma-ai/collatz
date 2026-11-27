---
name: theory/g1_tower/L12063_toll_one_fixed_window_clock/_proof
desc: "Author proof: A tending toll-one positive integer chain satisfies an exact restart inequality and a local fixed-window clock bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12063_toll_one_fixed_window_clock/_proof

***

Let a=log2 3, sigma_l=sum_(h<=l)r_h, sigma_(-1)=0,
Y=X+1=2^r_0 M, c_l=2^(l+sigma_l)/3^sigma_l, and
C_J=log2(Y+sum_(l<J)c_l). For tending runs the real series converges,
so C_J is bounded. Exact elimination gives

    log2 m_J = a sigma_(J-1)-sigma_J-J+C_J.                 (1)

The source Y is fixed throughout.

For t=J+r put L=sigma_t-sigma_J+r. The eliminated right side has
r+1 positive input terms summing to 2^L m_t. Evertse (1984) Theorem 2,
display (14), with Q and places {infinity,2,3}, selected place {2}, gives

    L <= log2 m_J + epsilon log2(2^L m_t) + c_r(epsilon).   (2)

The maximum binary norm is one, the product of input S-norms is
out(m_J)<=m_J, and the largest input coordinate is at most the sum.
Positive subsums cannot vanish. The published fixed-dimensional theorem is the external premise; see [[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984)]].
The theorem has fixed dimension r+1; its exceptional-subspace induction
does not provide the desired rate for c_r as r grows.

Substitution of (1), with no unspecified O(epsilon), gives

    sigma_t+t <= a sigma_(J-1)+C_J
                 +epsilon[a sigma_(t-1)-sigma_J-J+C_t]
                 +c_r(epsilon).                          (3)

For fixed r, drop negative terms, use sigma_(t-1)<=sigma_t, then let
epsilon decrease through fixed positive values after taking J to infinity.
This proves

    limsup_(J->infinity) sigma_(J+r)/sigma_(J-1) <= a.      (4)

Constants are fixed before the orbit index tends to infinity.

An explicit sufficient uniform bound is available at epsilon=1/4.
Define R_epsilon=L-log2 m_J-epsilon log2(2^L m_t). Either

    R_(1/4)<=Cr+C,

or the pointwise word estimate

    R_(1/4)<=C sum_(l=J..t-1)log2(3+r_l+r_(l+1))+C          (5)

excludes every positive integer with tending runs. Take J=0 in (3).
Since a<8/5, 1-a/4>3/5, while Cr=o(sigma_t). For (5), use

    log2(3+u+v)<=log2 3+log2(1+u)+log2(1+v).

The sum is o(sigma_t) when all runs tend to infinity; no adjacent-run
ratio assumption is needed. The second estimate is pointwise and word-dependent, not a scalar supremum bound. The sufficient
implication is proved; the uniform pointwise bound is unknown.

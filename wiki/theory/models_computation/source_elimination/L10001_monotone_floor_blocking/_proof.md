---
name: theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_proof
desc: "Unrolling h=x+1, monotone E-sums, formal meeting, the no-cycle argument and a prefix-code Cantor set."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_proof

***

(i) Put h=x+1. An odd letter sends x to (3x+1)/2, so h to3h/2; an
even letter sends x to x/2, so h to(h+1)/2. Induction on t gives
h_t=mu_t(h_0+S_t): an odd letter multiplies both sides by3/2, and an
even letter at clock t adds2^t/3^(o_t) to S while halving mu.

(ii) With x_0+1=Y-9, (i) gives2^t*x_t=3^(o_t)(Y-9+S_t)-2^t, which is
the stated formula for c_t. Every summand of S is positive, so S is
nondecreasing and the set where S_t>=9 is upward closed.

(iii) If b_s=0 for some s<t, then1/mu_s is a summand of S_t, so
mu_s>1/9. For s<=t, either no even letter precedes s and mu_s>=1, or
the last even letter s'<s gives mu_s>=mu_(s')/2>1/18. Then
x_s+1=mu_s(Y-9+S_s)>=mu_s(Y-9)>(Y-9)/18.

(iv) Apply (i) to y_0=3^d*Y-1: 2^t*y_t=3^(p_t)(3^d*Y+S'_t)-2^t. The
two t-letter maps are affine in Y with coefficients3^(o_t)/2^t and
3^(d+p_t)/2^t. Given equal coefficients, the constants agree exactly
when3^(o_t)(S_t-9)=3^(p_t)S'_t, that is S'_t=3^d(S_t-9).

(v) Suppose x_(t+L)=x_t with L>=1, and let o' be the number of odd
letters in that period. By (i) at clocks t and t+L,

    2^L*(Y-9+S_t)=3^(o')*(Y-9+S_(t+L)).

Both brackets are positive and the second is not smaller, so
3^(o')<2^L, the equality case being impossible. The period contains an
even letter, and along the periodic orbit mu decreases by the factor
3^(o')/2^L each period, so the summands1/mu_s at its even letters grow
without bound and S_t exceeds9. Hence a forever-blocked positive source
is not eventually periodic. A positive integer orbit visiting any finite interval infinitely often
repeats a state and is eventually periodic. Therefore this orbit tends to
positive infinity.

(vi) Along (O^kE) repeated the even letters occur at clocks
(k+1)i+k with o=k(i+1), contributing (2/3)^k*(2^(k+1)/3^k)^i. The
ratio is below1 for k>=4, and the geometric sum is2^k/Q. Also
9-P/Q=2^k/Q.

(vii) After OOOO, mu=81/16. A block OOE multiplies mu by9/8 and a
block OOOE by27/16, both at least1, and the even letter of a block
sees at least9/4 times the block's initial mu. So the i-th block's even
letter contributes at most(16/81)(4/9)(8/9)^i and S stays below
(64/729)*9=576/729. The two blocks form a prefix code, so the set is
the attractor of two cylinder maps of ratios2^-3 and2^-4 with disjoint
images in the binary sequence space. The parity-vector map is an
isometry of the 2-adic integers onto that space, so the set has
similarity dimension s, the root of2^(-3s)+2^(-4s)=1.


(viii) If the source is blocked at t, part (iii) implies
o_t>p*t-C for p=1/log2(3)>1/2 and C=log2(18)/log2(3).
For z=p/(1-p)>1, the number of such length-t binary words is at most
z^C*(1+z)^t/z^(pt)=z^C*2^(H_2(p)*t). Requiring the initial
four O letters only decreases this number. Each parity cylinder is
a 2-adic ball of diameter 2^-t. Their total Haar measure tends to
zero, and for any d>H_2(p) the sum of diameter^d tends to zero.
This proves the measure and dimension upper bounds. It does not
exclude any particular nonnegative integer parameter from the set.

For the numerical lower bound in (vii), q=12207/10000 satisfies
q^4<q+1 and q^2500>2^719. The positive root of x^4-x-1 is
therefore greater than q>2^(719/2500), giving s>0.2876.

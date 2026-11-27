---
name: theory/g1_tower/L3590_normal_cut_root_geometry/_proof
desc: Central chords, a source lattice and an exact strip model identify relative root length as the missing volume condition.
tags: []
sources: []
created: 2026-10-27T03:17:04Z
updated: 2026-10-27T03:17:04Z
---

# theory/g1_tower/L3590_normal_cut_root_geometry/_proof

***

## The full coefficient norm and source lattice


Fix the original positive integer M and a cofinal normal cut N=2n. The
entire rational carry kernel maps isomorphically to affine images (a,b).
Write h_n(a,b) for the exact coefficient norm of its unique lift,
K_n={h_n<=1}, A_n=area(K_n), H_n for the complete original-prefix
precision, and D_n=2^H_n. In this page D_n denotes the lattice determinant,
not the polynomial coefficient norm. The source lattice is

    Lambda_n={(a,b) in Z^2: aM+b=0 mod D_n}.

It has determinant D_n and contains the primitive actual-root vector
r_M=(1,-M). Put r_n=h_n(r_M) and

    b_n=max_(z in K_n)|M a+b|.

If R^2 A_n>4D_n, the planar lattice argument gives a nonzero z in
Lambda_n with h_n(z)<R. To see this without an input theorem, translate
the pieces of (R/2)K_n into a fundamental parallelogram. Its area exceeds
the parallelogram's area, so two distinct points have the same lattice
class. Their difference lies in R K_n by convexity and symmetry.

If also r_n>=R, every such z is off the root line: an integer point on
that line is an integer multiple of r_M. Clearing its rational lift and
dividing its complete image gcd gives a nonzero primitive certificate.
If g=gcd(a,b), the guaranteed gain after this division is

    2^(H_n-v2(g))/(h_n(a,b)/g)
      = D_n odd(g)/h_n(a,b) >= D_n/h_n(a,b).

No uncharged denominator or primitive normalization appears here.
Letting R decrease to 2 sqrt(D_n/A_n), the proposed supplier would follow
from cofinal growth of V_n=D_n A_n together with

    A_n r_n^2 > 4D_n.                                      (R)

It would yield gains approaching at least sqrt(V_n)/2. The complete
universal H1-only supplier is target-equivalent by contradiction and
vacuity; no strict weakening or K certification is claimed.

## Exact area and root identity

For every norm h on R^2, with K={h<=1}, r=h(1,-M), and
b=max_K|Ma+b|, one has

    2b <= area(K) r <= 4b.                                (1)

Use coordinates z=t(1,-M)+u(0,1), whose determinant is one. The central
section u=0 has length 2/r, and the u-range is [-b,b]. Every parallel
chord has length at most the central chord: the midpoints of that chord
and its negative form a central interval of the same length. This gives
the upper bound. The convex hull of the two central endpoints and a
point attaining u=b and its negative has area 2b/r, giving the lower
bound. Both estimates allow a sheared body; no axis-alignment assumption
is used.

Consequently

    b^2/V <= A r^2/(4D) <= 4b^2/V,   V=DA.                (2)

Thus a bounded width and V tending to infinity force the relative root
test (R) to fail, even when the absolute root norm tends to infinity.
More strongly, every nonzero-evaluation lattice vector obeys

    h(z) >= D/b,                                         (3)

by ordinary integrality of Ma+b. When V>4b^2, this is larger than the
Minkowski radius 2 sqrt(D/A). Every vector supplied at that radius must
therefore lie on the actual-root line. The original integer is essential
both for that line to lie in the source lattice and for (3).

Whenever a separate original-source estimate bounds b_n uniformly, a
normal-cut area theorem alone cannot provide root-free gain: its short
vectors must be root vectors once its volume margin grows. This is a
barrier to this shortcut, not to a coefficient-sensitive arithmetic
contradiction. The exact scope of that application is kept in the
research argument.

The nonzero affine-slice repair exposes the same limit. Minimize h on
Ma+b=1 and call its minimum eta=1/b. Rounding the first coordinate of
D times an optimizer gives an integer vector with evaluation D
and cost at most D/b+r/2. Hence, for the minimum mu over nonzero-evaluation
vectors of Lambda,

    D/b <= mu <= D/b+r/2,
    b/(1+br/(2D)) <= D/mu <= b.                           (4)

This is the fixed-horizon specialization of L3184's paid dyadic rounding.
Optimizing this slice does not create gain above its real-width ceiling.
No odd-first-coordinate restriction is required for this consumer;
division by a common power of two is paid as displayed above.

## Positivity repair and its missing inequality

Let f have nonnegative coefficients c_j and be absolutely convergent at
theta=2/3. Put F=f(theta) and tau_L=sum_(j>=L)c_j theta^j. At any
kernel cut n<N, let a=3^n P(theta), b=3^n(P(theta)+B(theta)), with
Pf-B=O(q^N). Then

    |a| <= h(a,b),
    |b-(1+F)a| <= tau_(N-n) h(a,b).                       (5)

The second inequality follows by expanding the residual: the term with
P-degree i only meets f-degrees j>=N-i>=N-n. Summing absolute values
uses exactly the coefficient norm, not image height. In particular,

    r_n >= (M+1+F)/tau_n,   A_n <= 4 tau_n                (6)

at a normal cut. The direct finite-convolution bound also gives
b_n<=M+1+F. Equation (6) proves a growing absolute root cost when the
tail tends to zero, but supplies no lower bound on area and no useful
relative root cost. Substituting absolute growth for (R) is the failed
link. Convergence follows for the actual divergent orbit from the held
normalized-carry premise; it is a separate hypothesis for a formal word.

## A sharp abstract countermodel

Fix M=7, C=2, tau_n=(2/3)^n, D_n=2^(2n), and the rational norm

    h_n(a,b)=|a|+|b-Ca|/tau_n.

Then

    A_n=2 tau_n,
    r_n=1+(M+C)/tau_n,
    b_n=max(M+C,tau_n)=9.

Both A_n D_n=2(8/3)^n and r_n tend to infinity. Nevertheless every
nonzero-evaluation vector in the same fixed-source lattice has gain
D_n/h_n<=9. The relative root ratio is

    A_n r_n^2/(4D_n)=(tau_n+9)^2/(2D_n tau_n) -> 0.

This is a norm-and-lattice control, not a constructed carry series,
Collatz orbit, or H1 counterexample. It precisely refutes the inference
from separate area-margin and absolute-root growth, even with a positive
long-axis slope and a fixed positive integer source. It leaves all extra
word-coefficient constraints available for a repair.


## Controls and verification scope

The abstract strip is not an orbit. The actual 3x+1, 3x-1 and 5x+1 finite controls retain their source coordinates and roots in the exact evidence. For seed seven the original-coordinate determinant remains Delta(u)=9(u-7)/4096. The geometric lemma alone makes no assertion about any infinite integer orbit. The written proof establishes the infinite statements; the finite polygon replay checks the displayed applications.

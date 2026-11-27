---
name: theory/g1_tower/L3731_complete_signed_return/phase_symmetry
desc: Internal exponent lattices filter the fully weighted phase series, but a mixed ternary prefix with repeated adjacent parity has trivial rotation symmetry.
tags: []
sources: []
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# theory/g1_tower/L3731_complete_signed_return/phase_symmetry

Use the notation of L3731 and e_t=(t,x_t). Let

    L=span_Z{e_t-e_0:t<N}+span_Z{e_t-e_N:N<=t<M},
    d=e_N-e_0,

and let q be the order of d in Z^2/L, allowing q=infinity.
A torus rotation annihilating L multiplies F and B by separate constant
phases. It preserves D and rotates r by the character of d. Haar
invariance therefore kills integral r^j unless q divides j. Summing
the uniformly convergent series gives, for finite q,

    S=-(2/q)integral log|1-(-r)^q|,
    |S|<=-(2/q)log(1-rho_m^q).                         (1)

For q=infinity, S=0. This annihilator is exactly the group of rotations
preserving both separate magnitudes: each internal difference occurs
with a positive coefficient in the appropriate autocorrelation, so
preserving its Fourier polynomial forces its rotation factor to be one.
No assertion is made about other, nonlinear symmetries.

For N>=2 put delta=x_1-x_0 and

    g=gcd{x_(t+1)-x_t-delta: t<N-1 or N<=t<M-1}.

Internal consecutive differences generate the same lattice as all
internal differences, giving L=span_Z{(1,delta),(0,g)}. For g>0,
q=g/gcd(g,x_N-x_0-N delta). For g=0, q is one or infinity
according as this transverse coordinate is zero or nonzero.

## Actual mixed prefixes

Consider one positive ordinary shortcut orbit with odd a>=3 and toll
c in {-1,1}. Suppose its internal prefix steps include both parities
and two consecutive equal parities. Its internal g is positive and
divides a-2. Modulo g all increments equal delta. At an even step
2delta=-x_t, while at an odd step 2delta=(a-2)x_t+c.

Two consecutive even steps force delta=0. An even state and then all
states are zero modulo g, so the odd equation forces g|c and g=1.
Two consecutive odd steps force (a-2)delta=0. Every odd state differs
from an even state by an integer multiple of delta; comparing their
equations now gives 2delta=c modulo g. Multiplying by a-2 gives
g|(a-2)c, as claimed. If g were zero, the same equalities over the
integers would force c=0, impossible. For a=3 the lattice is Z^2,
so every later return has q=1. An actual H1 source eventually includes
an even step and a length-two odd run, and hence has this obstruction.

A complete deep return tests the coupled source equation directly.
Let a=3,c=1,n=2^D m-1 with D>=3 and m positive odd. The old D
odd rows have increments 2^(D-t-1)3^t m, whose difference gcd is
2m. Include in B the exit 3^D m-1, every halving row, and the next
odd endpoint y, so 3^D m-1=2^E y. The last return increment -y
is odd whereas the first old increment is even. Thus the combined g
is odd and divides m; it also divides y. The source equation forces
g=1. Replacing the toll by -1 gives the same argument for starting
source 2^D m+1 and exit 3^D m+1. The toll destroys this averaging
shortcut for either sign; it supplies no favorable norm contraction.

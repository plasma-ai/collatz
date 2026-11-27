---
name: theory/models_computation/non_well_founded_loop_exclusion/L5362_local_window_potential_obstruction/_proof
desc: "Finite periodic integer alignment, a doubling-graph coboundary, and Fourier telescoping prove the obstruction for every window length."
tags: []
sources: []
created: 2026-10-27T00:27:35Z
updated: 2026-10-27T00:27:35Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5362_local_window_potential_obstruction/_proof

Write T for the shortcut Collatz map in the statement. All inequalities
below concern positive integers at least as large as the specified
threshold; no comparison at the terminal odd step is used.

## Periodic integer alignment

Fix p>=k with p odd, and a p-bit word u of value 0<U<2^p-1. Define

    M=2^p-1, q=floor(3U/M), U'=3U-qM.

Then q is 0, 1 or 2, and 0<U'<M because 3 and M are coprime. Let u' be
the p-bit word of U'. Choose (Q,s,d) according to q:

| q | Q | s | d |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 1 | 0 | 0 | 2 |
| 2 | 1 | 0 | 1 |

Thus 3Q+d=2q+s. Interpret Q,s as single binary digits, fix a positive
integer prefix P, and set m_j=[P u^j Q], where brackets denote binary
concatenation. The finite geometric-series identity gives

    3m_j+d=[(3P+q) (u')^j s].

Indeed m_j=P*2^{jp+1}+2U*(2^{jp}-1)/M+Q, and substitution proves the
identity exactly. When d=2, the integer 2m_j+1 reaches 3m_j+2 in one
odd step. When d=1, the integer 4m_j+1 reaches 6m_j+2 and then 3m_j+1.
For all sufficiently large j all inputs in these one- or two-step
segments exceed N. Weak descent consequently compares their H values.

Let G(u) be the sum of the p cyclic k-window weights of u. The source
has a fixed prefix, j repeated copies of u, and a fixed suffix; its H
value is jG(u)+O(1). Its endpoint similarly has value jG(u')+O(1).
The constants are independent of j because the weights and the endpoint
tables have finite domains. Thus G(u)>=G(u'). Multiplication by 3
permutes the nonzero residues modulo M. Following its finite orbit gives

    G(u)=G(u')

for every odd p>=k and every 0<U<2^p-1.

## Local multiplication rigidity

We prove that this periodic identity forces

    g(a_1...a_k)=c+h(a_1...a_{k-1})-h(a_2...a_k)

for a real constant c and a real function h on (k-1)-bit words.

Put phi(x)=g(floor(2^k*x)) for 0<=x<1, identifying k-bit words with
their integer values, and extend phi periodically. Let D(x)=2x mod 1
and delta(x)=phi(x)-phi(3x mod 1). With m=3*2^k, delta is constant on
each interval I_i=[i/m,(i+1)/m), with value

    d_i=g(floor(i/3))-g(i mod 2^k).

The doubling Markov graph has vertices i modulo m and edges

    i -> 2i mod m,  i -> (2i+1) mod m,

both of weight d_i. It is strongly connected: after l steps the
reachable vertices from i are 2^l*i+j modulo m, 0<=j<2^l, which cover
every vertex when 2^l>=m.

A closed graph walk of odd length p other than the constant walks at 0
and m-1 codes an interior point x=U/(2^p-1) fixed by D^p, with
0<U<2^p-1. To justify the boundary assertion, inverse cylinders for
successive repetitions have lengths m^{-1}2^{-p}, m^{-1}2^{-2p}, and so
on, so their nested closures have a unique point. A periodic partition
boundary has denominator dividing both m and 2^p-1. These are coprime
when p is odd, so the only boundary is 0 on the circle. Its one-sided
itineraries are precisely the two constant walks just excluded.
For every other closed walk with p>=k its weight is

    sum_{j=0}^{p-1} delta(D^j x)=G(u)-G(u')=0.

Every graph cycle has weight zero, including even cycles and the two
constant exceptions. For a cycle C, fix connecting paths from a vertex
of C to 0, via vertex 1, and back to that vertex. For each positive
integer l form a closed walk from l repetitions of C, these paths, and
e_l in {0,1} extra copies of the self-loop at 0, chosen so the total
length is odd. For l large this length is at least k, and the walk is
not a constant exception. Its zero weight is

    l*weight(C)+B+e_l*d_0,

where B is fixed. Division by l and passage to the limit prove that
weight(C)=0.

Zero cycle weights give a vertex potential h_i satisfying d_i=h_i-h_j
on every edge i->j. For completeness, fix a base vertex and define h_i
as the weight of a path from i to the base. Any two choices have equal
weights after adjoining the same path back to i, since the resulting
closed walks have weight zero. The definition therefore is independent
of the path and gives the asserted edge identity. The step function
v(x)=h_i on I_i satisfies

    phi(x)-phi(3x)=v(x)-v(2x)

away from finitely many boundaries, hence almost everywhere.

## Fourier telescoping and the dyadic transfer

Use Fourier coefficients with exp(-2*pi*i*n*x). A step function f has
f_hat(n)=O(1/|n|) for nonzero n, by integration on its constant intervals.
For odd nonzero integers t define the absolutely convergent sum

    V(t)=sum_{j>=0} phi_hat(2^j*t).

The previous coboundary identity gives

    sum_{j=0}^J delta_hat(2^j*t)=v_hat(2^J*t) -> 0.

Composition with x->3x multiplies Fourier indices by 3. It follows that
V(t)=0 if 3 does not divide t, and V(t)=V(t/3) otherwise. Repeated
division by 3 terminates for every nonzero integer, so V(t)=0 for all
odd nonzero t. In this dyadic case the sum is finite: phi_hat(n)=0 for
every nonzero n divisible by 2^k.

Let c be the mean of phi, f=phi-c, and define the averaging operator

    (Lf)(x)=(f(x/2)+f((x+1)/2))/2.

It reduces dyadic depth by one, preserves the integral, and satisfies
L^k f=0 and L(v(2x))=v(x). Put

    psi=-sum_{j=1}^{k-1} L^j f,   R=f-psi+psi(2x).

The empty sum is zero when k=1. The function psi has dyadic depth at
most k-1. Direct telescoping gives LR=0, so R_hat(2n)=0 for every
integer n. For odd nonzero t,

    R_hat(t)=f_hat(t)-psi_hat(t)
            =sum_{j=0}^{k-1} phi_hat(2^j*t)=V(t)=0.

All Fourier coefficients of R vanish. Uniqueness of Fourier
coefficients in L^2 gives R=0 almost everywhere. Thus
phi=c+psi-psi(2x). These are dyadic step functions, so equality almost
everywhere gives equality on each cylinder interior. Their values
are exactly the stated constant-plus-coboundary formula for g.

## The length term and strictness

Summing the window coboundary telescopes. For all sufficiently large n,

    H(n)=c*len(bin(n))+B(n),

where B depends only on the first and last k-1 bits and takes finitely
many real values; a fixed additive constant is absorbed into B.

Fix n beyond the threshold. The even segment from 2^K*n to n gives
cK+O(1)>=0, hence c>=0. Conversely, for K large the exact all-odd
segment is

    T^j(2^K-1)=3^j*2^{K-j}-1, 0<=j<=K.

Its inputs are odd, exceed the threshold and increase. The difference
between endpoint and initial binary lengths is
K*(log_2 3-1)+O(1), which tends to infinity. Weak descent gives c<=0.
Therefore c=0 and H has finite range beyond the threshold.

If every sufficiently large step of one parity is strict, the finite
range supplies a positive minimum drop epsilon on that parity. The
arbitrarily long even segments, or the arbitrarily long all-odd segments
above, then require a drop at least K*epsilon from a bounded range.
This is impossible, proving the statement.

## Scope

All trajectory segments here are segments of actual finite positive
integers with their canonical leading-unit numerals. Periodic rational
points occur only as an auxiliary encoding of a finite graph; none is
asserted to be a Collatz orbit or an integer rewrite loop.

The result excludes a certificate class and proves no integer-cycle
exclusion. A genuine positive control cycle already contradicts weak
descent with an entire strict parity whenever the comparisons are required
on that cycle. No certificate for a control map is constructed here.
No bounded computation or unproved equidistribution assertion enters
the proof.

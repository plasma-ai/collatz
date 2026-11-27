---
name: theory/g0_cycles/L2293_bounded_kernel_compression_barrier/_proof
desc: "An explicit four-state construction defeats every prescribed short-combination bound while retaining a norm-one-fifth kernel value."
tags: []
sources: []
created: 2026-10-26T23:20:00Z
updated: 2026-10-26T23:20:00Z
---

# theory/g0_cycles/L2293_bounded_kernel_compression_barrier/_proof

[[theory/g0_cycles/L2293_bounded_kernel_compression_barrier/_index|..]]

***

Fix B>=1. Choose k>B with k=1 modulo 30 and k>1. For a sufficiently
large positive integer N in an arithmetic progression specified below,
put

\[
 (n_0,n_1,n_2,n_3)
 =(4kN+11,(4k+2)N+13,2kN+11,3kN+k+12),
 \qquad x_i=n_i/5.
\]

Choose N to be divisible by 30. The four numerators are odd, prime to
three, and congruent respectively to 1,3,1,3 modulo five. All fractions
therefore have reduced denominator five.

For arbitrarily large H one can choose N in any fixed integer
progression of positive multiples so that, with b=2^H,

\[
 b\le x_0<x_1<2b,\qquad b/2\le x_2<x_3<b.
\]

Indeed the leading-order interval for N is
(5b/(4k),5b/(3k)); its length tends to infinity, while the bounded
corrections from 11,13,k+12 only shorten its endpoints by constants.
For k>1 its conditions also give x_1<2b. Thus the literal heights are
(0,0,1,1), with lowbit column l=(1,1,2,2) and u_i=l_i*x_i. No height
is chosen independently of its state.

## Kernel and its value ideal

The two kernel equations for C are

\[
 c_0+c_1+c_2+c_3=0,
 \qquad c_0+c_1+2c_2+2c_3=0.
\]

Hence P=(-1,1,0,0) and Q=(0,0,-1,1) form an integer basis. Every
canonical triangle on the four vertices is P or Q up to sign: each
triple contains a repeated height and its primitive determinant is the
corresponding pair difference. In particular there is no equal-height
fallback triple. Any primitive combination of two canonical triangles
with multipliers bounded by B is either a pair basis vector or
pP+qQ with gcd(p,q)=1 and |p|,|q|<=B.

The two basis values satisfy

\[
 P\cdot u=\frac{2(N+1)}5,
 \qquad Q\cdot u=\frac{2(k(N+1)+1)}5,
 \qquad (Q-kP)\cdot u=\frac25.
\]

Their numerator gcd is exactly two. Thus the entire value ideal is
(2/5)Z and its least nonzero two-prime norm is 1/5. The strict value
2/5 is attained by the primitive vector (k,-k,-1,1). Its needed
multiplier k exceeds the prescribed bound.

## All bounded tests fail

For each primitive multiplier pair in the bounded square, the value
numerator is

\[
 5(pP+qQ)\cdot u
 =2(p+kq)N+2(p+(k+1)q).
\]

Both the coefficient of N and the constant term are nonzero whenever
(p,q)!=(0,0), since k>B. The six odd-coordinate pair-difference
numerators are also affine functions AN+c. Only n_0-n_2 has c=0;
its value 2kN/5 is a nonzero ordinary integer because five divides N.
Every other pair has nonzero slope and constant term.

There are finitely many nonzero constants c among these tested affine
forms. Choose integers M_2>max v_2(c) and M_3>max v_3(c), and require

\[
 N\equiv0\pmod {L},\qquad L=5\,2^{M_2}3^{M_3}.
\]

For each form with c!=0, the ultrametric valuation rule gives
v_2(AN+c)=v_2(c) and v_3(AN+c)=v_3(c). Meanwhile |AN+c| tends to
infinity along this progression. For sufficiently large N, simultaneously
for all these forms,

\[
 \frac{\operatorname{strip}_{2,3}(AN+c)}5>1.
\]

The norm formula is valid whether or not the numerator shares a factor
with five. The remaining pair is a nonzero integer and has norm at
least one. All tested values are nonzero. The progression can be
intersected with the binade interval above by taking H large enough.
This establishes every quantifier, including arbitrary prescribed B.

## Fixed-depth lookahead still needs the closed rows

The same construction blocks any prescribed number t of short canonical
additions based only on these four states, even if norm increases and
arbitrary overlaps are allowed. Start at a canonical vector, hence P or Q
up to sign. A primitive addition pC+qR with |p|,|q|<=3, R canonical,
changes the maximum absolute coefficient in the P,Q basis from at most
M to at most 3M+3. Dividing by the coefficient gcd cannot increase it.
Thus every state reached in at most t additions has coefficient height
at most

\[
 B_t=\frac{5\,3^t-3}{2}.
\]

Apply the construction with B=B_t. Every nonzero reachable vector then
has norm at least one, although an unrestricted larger combination has
norm 1/5. The two-prime norm values and literal binades therefore
cannot by themselves give a universal finite lookahead depth. This
corollary remains explicitly about nonclosed data and leaves a
closed-orbit-specific lookahead theorem open.

## Explicit first test and absence of closure

For B=3 take k=31,N=51840 and H=20. The four states have numerators

\[
 (6428171,6531853,3214091,4821163)
\]

over denominator five. There are sixteen primitive multiplier directions
up to overall sign, including the two basis directions. Every one passes,
as do all six ordinary pairs and all four canonical triangles. The
vector (31,-31,-1,1) gives 2/5, with norm 1/5. The replay recomputes
these statements and five other coefficient bounds from the formula.

Finally 3n_0+5=12kN+38 has exact two-adic valuation one. Its literal
3x+1 image is

\[
 \frac{3x_0+1}{2}=\frac{6kN+19}{5}>x_1=\max_i x_i.
\]

The constructed four states are therefore not closed. This is essential
scope, not an unproved step. The theorem is independent of a cycle
multiplier or offset, so it cannot itself be an exclusion distinguishing
3x+1 from the integer 3x-1 and 5x+1 controls.

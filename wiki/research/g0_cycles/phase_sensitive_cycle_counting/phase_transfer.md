---
name: research/g0_cycles/phase_sensitive_cycle_counting/phase_transfer
desc: "Balanced and mixed cyclic cuts give finite signed phase certificates; explicit collisions delimit the injectivity and drift suppliers."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# research/g0_cycles/phase_sensitive_cycle_counting/phase_transfer

***

Use the [numerator notation](./_index.md). Appending zero leaves \(\rho\)
unchanged, and appending one replaces it by \(3\rho+2^n\). Consequently

\[
P_{n+1,k}(X)=P_{n,k}(X)+X^{2^n}P_{n,k-1}(X^3),
\quad P_{0,0}=1,                                  \tag{PT}
\]

where \(P_{n,k}=\sum_{|w|=n,\ |w|_1=k}X^{\rho(w)}\).
This is exact in \(\mathbb Z[X]/(X^g-1)\) for every modulus \(g\).
It preserves phases, including multiplication of the frequency by three.
Tracking first and last bits and the number of \(1\)-to-\(0\)
transitions gives the corresponding exact cyclic block transfer.

## The complete three-block test

For \(N=2n,K=2k\), put \(A=2^n,Y=3^k,Q=A+Y\).
Every cyclic word admits a cut into halves \(u,v\) of equal weight \(k\):
the sliding half-window count changes by at most one, and complementary
counts sum to \(2k\). At that cut

\[
\rho(uv)=Y\rho(u)+A\rho(v)
\equiv Y(\rho(u)-\rho(v))\pmod Q.                  \tag{BH}
\]

Thus injectivity of the short-word numerator modulo \(Q\) would force
every word divisible by \(Q\) to be a square.
[[theory/g0_cycles/L1144_balanced_phase_split_certificates/_index|L1144]]
proves the implication and retains the finite support certificate:
at \((n,k)=(8,5)\), PT gives 56 distinct exponents modulo 499, each
with coefficient one. Therefore no primitive \((16,10)\) word closes
integrally. This covers all block counts without checking individual
long-word divisibility failures.

For the complete primitive three-block family the block transfer gives:

| Modulus | Indexed words | Zero coefficient | Sum of squared coefficients |
| --- | ---: | ---: | ---: |
| 13 | 1920 | 144 | 284616 |
| 499 | 1920 | 0 | 9692 |
| 6487 | 1920 | 0 | 2496 |

The full-conductor collision count is \(2496-1920=576\), exceeding
\(16\cdot15\), although the zero coefficient vanishes. This illustrates
why a successful signed coefficient certificate need not give a useful
total-collision bound.

## The coprime cell and both split equations

Let \(u,v\) have lengths \(a,b\) and weights \(k,l\), respectively.
Set \(A=2^a,Y=3^k,B_0=2^b,Z=3^l,D=AB_0-YZ>0\).
If the periodic rational start is \(x\), and the state at the cut is
\(x+t\), both affine equations are

\[
(A-Y)x+At=\rho(u),\qquad
(B_0-Z)x-Zt=\rho(v).                              \tag{MS}
\]

They imply
\(\rho(uv)=Z\rho(u)+A\rho(v)\) and
\(Dt=(B_0-Z)\rho(u)-(A-Y)\rho(v)\).
Integer closure requires that this coupled system have its actual
positive integer orbit, not merely its unique rational solution.

Every cyclic \((27,17)\) word has a length-13 window of weight eight,
because the average window count is \(221/27\) and successive counts
differ by at most one. For this split
\((a,k;b,l)=(13,8;14,9)\), \(A-Y=1631\), \(B_0-Z=-3299\), and
\(D=5077565=5\cdot71\cdot14303\). The sign \(t<0\) holds for all
positive rational words in this split, so it does not separate integers.

PT constructs the 1287-term and 2002-term short polynomials. Put
\(G=D/5=1015513\), retain product exponents divisible by \(G\), and keep
their quotient phases modulo five:

\[
H(V)=
\sum_{G\mid Zr+As}
[X^r]P_{13,8}\,[X^s]P_{14,9}
V^{(Zr+As)/G\bmod5}
=4V+6V^2+3V^3+4V^4.                              \tag{MC}
\]

The zero coefficient vanishes. For a primitive fifth root \(\zeta\),
\(H(1)=17\) and \(\sum_{j=1}^4H(\zeta^j)=-17\); taking absolute
values would discard the cancellation. This is a coupled short-support
certificate, not an independent-bit model or a full long-word census.
The recurrence is symbolic in the parameters, but MC is a finite
coefficient calculation. A uniform theorem cannot assume a convenient
factor of \(D\).

## Failed extensions of the split rule

Uniform balanced-half injectivity is false. At \((n,k)=(13,8)\),
\(Q=14753\), the distinct words

~~~text
u = 1111110100010,   rho(u) = 8417
v = 0111110001101,   rho(v) = 23170
~~~

have equal numerators modulo \(Q\). Their primitive concatenation has
\((N,K,m)=(26,16,5)\), numerator \(245032577\), and reduced denominator
1631. Divisibility by the plus factor is not full closure.

The remaining factor cannot be suppressed. Put \(d=A-Y\) and
\(t=(\rho(u)-\rho(v))/Q\). When \(Q\mid\rho(uv)\),

\[
\frac{\rho(uv)}Q=\rho(v)+Yt,\qquad
D\mid\rho(uv)\ \Longleftrightarrow\
d\mid\rho(v)+Yt.
\]

The two rational cut states are \(x=(\rho(v)+Yt)/d\) and \(x+t\).
These equations retain the lattice but do not bound its zero fiber.

A proposed strict sign for reflected endpoint drift is also false on
literal unit-forcing integer paths. The length-27, weight-17 words

~~~text
u = 000011011111010110111011110
v = 001111011011111100111100010
~~~

send 432 to 445 and 444 to 433, respectively. Both reflection errors
are \(+1\), and \(\rho(u)-\rho(v)=12(2^{27}+3^{17})\).
Their primitive concatenation is nonintegral, with initial rational
point \(432+134217728/5077565\). This refutes uniform negative drift,
not the desired exclusion of drift zero.

## Collision structure retained by the phases

[[theory/g0_cycles/L1146_rotation_collision_geometry/_index|L1146]] proves
that two phases at arc distance \(s\), containing \(t\) odd steps,
collide modulo \(D\) exactly when \(q\mid2^s-3^t\). Adjacent phases
therefore collide only for \(q=1\). Cross-word collisions with a nonzero
common residue propagate under joint rotation exactly through agreement
blocks; their boundaries stop the propagation.

Summing Fourier characters of exact order \(e\mid D\) gives
\[
\sum_{\operatorname{ord}\chi=e}\sum_{w\in F}\chi(\rho(w))
=N\sum_{\text{necklaces in }F}c_e(D/q).
\]
Here \(c_e\) is the Ramanujan sum and \(F\) is primitive and rotation
invariant. In the three-block test, the totals for \(e=1,13,499,6487\)
are \(1920,-48,-1920,48\). Their cancellation is exact; this identity
alone does not prohibit a zero fiber in other cells.

The normalized points \(qx_i\) lie in a coset of
\(\langle2,3\rangle\) modulo \(q\). Different necklaces with the same
denominator need not occupy the same coset. Any collision estimate must
retain these cosets or prove an additional common-coset hypothesis.
The composition-partitioned upper estimate remains open; the
[small-block calibration](calibration.md) does not establish its tail.

---
name: theory/models_computation/L5670_synchronized_carry_height_alternative/_proof
desc: "Carry-class conjugacy on its positive-tail domain and a sharp one-extra-digit height alternative."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# theory/models_computation/L5670_synchronized_carry_height_alternative/_proof

## Conjugacy and its domain

All indices are cyclic. The geometric sum defining the numerators gives
\(2^{e_i}x_{i+1}=3x_i+1\), so \(Mx=-\mathbf1\). The oddness of
\(D\) and every \(\rho_i\) makes \(y_i\) a rational with denominator
dividing \(D\); since \(3\nmid D\), all ternary residues are defined.
Subtracting the equations for \(x\) and \(r\) gives
\(k=Mz\). The representatives give integer carries
\(-2\le k_i<2^{e_i}\) and the stated initial row.

For a state \((e,k)\), put
\[
g(e,k)=(-k2^{-e})\bmod3\in\{0,1,2\},\qquad
\phi_e(k)=\frac{k+2^e g(e,k)}3.
\]
Reduction of \(k=Mz\) modulo three gives \(d_{i+1}=g(e_i,k_i)\).
The representative update therefore gives
\[
F(k)_i=\phi_{e_i}(k_i)-g(e_{i-1},k_{i-1}),\qquad
z'=(z-d)/3.
\]
For every carry in the box, \(0\le\phi_e(k)<2^e\), so the box is
invariant. The tail domain \(z_i>-1\) is also invariant.

Telescoping the positive weights gives the exact identity
\[
\Phi(Mz)=(3^K-2^A)z_0=-Dz_0.
\]
Consequently \(M\mathbb Z^K\) is in the kernel of \(\Phi\bmod D\).
The map is onto, because \(W_0=3^{K-1}\) is a unit modulo \(D\).
The lattice index is \(|\det M|=D\), so this containment is equality.
Applying the identity to \(F(k)=(k-Md)/3\) gives the stated class evolution.

If a row in the tail domain has zero class, then \(z\) is integral and
\(z_i>-1\) makes it nonnegative. Iterated digit shifts reach zero.
Conversely a zero reached after finitely many shifts reconstructs each
initial tail as a nonnegative integer. For the prescribed row,
\[
\Phi(k(0))=-Dy_0=(D-\rho_0)/2.
\]
As \(D\) is odd, its class vanishes exactly when \(D\mid\rho_0\).
One integral rotation makes all rotations integral: their denominators divide
the odd number \(D\), while the forward recurrence permits only powers of
two as new denominators. Their numerators and denominator are odd, so these
integer rotations are positive and odd.

The domain restriction is essential. On \(w=(3)\), \(D=5\), the allowed
formal row \(k=(5)\) has zero class but \(z=(-1)\); it is fixed and
never reaches zero. Nor does class transport force every monotone function
to factor through the class: \(\sum_i\max(z_i,0)\) is nonincreasing
and distinguishes different nonnegative integral tails in the zero class.

The terminal cube \(-1<z_i\le0\) is a half-open fundamental domain for
\(\mathbb Z^K\). Exactly \(D\) of its images under \(M\) are integral,
one per class, and all lie in the carry box. Their updates permute the classes
by \(3^{-1}\). Every tail in the domain eventually enters this cube. For
a nonintegral nonnegative rational tail, otherwise its increasing digit
truncations would remain bounded, become constant, and equal that rational,
a contradiction. Integral nonnegative tails eventually vanish.

## The sharp height alternative

A negative tail stays negative under the digit shift. Suppose all tails at
time \(T\) are nonnegative and one, \(z_i(T)\), is positive. Rotate the
weight identity to that coordinate. Its right side is negative and every
weight is positive, so some carry is negative. It is either \(-1\) or
\(-2\), and therefore emits a nonzero digit. The receiving representative
increases by at least \(2\cdot3^T\) and exceeds \(X=\max x_i\).
Its new tail is negative. The remaining case is \(z(T)=0\), equivalently
\(k(T)=0\). On an integer word every representative at time \(T\) already
equals its coordinate, proving both converses.

For sharpness take the word in the statement. Direct exact summation gives
\[
D=455612635061,\quad
x_{\min}=\frac{1378135377575}{D}>3,\quad
x_{\max}=\frac{2724889695541}{D}<6.
\]
It is primitive and has \((K,A)=(23,39)\), so \(T=1\). At that time the
representative is 5 immediately after an exponent one and 1 elsewhere.
After a one, \(x_{i+1}=(3x_i+1)/2>5\); elsewhere \(x_i>3>1\).
Thus every tail is positive. The carries are \((1,-2,0)\) on each
\(U\) and \((1,-2,0,0)\) on each \(V\). The height argument forces a
negative tail at the next time. These exact data are reproduced by the checker.

## The interval graph with one extra digit

Set \(q=(2^e s-3r-1)/(2Q)\in\mathbb Z\). Positivity of \(s\) and
\(r<H\) give \(q>-1\). Feasibility gives
\[
2Qq<3(H-r)\le3(H-1)<2Q.
\]
Hence \(q=0\). Conversely the exact integer edge is feasible by taking
\(x=r\). Since \(s\) is odd, its exponent is the exact valuation.
The same endpoint proof holds for odd \(p\ge3\), \(c\in\{-1,1\}\),
with \(H=2p^T\), \(Q=p^{T+1}\) and the equation \(2^e s=pr+c\).

These reductions do not exclude a zero row. Uniform noncollision of the
prescribed row on primitive nonterminal words is still exactly exclusion of
positive integer cycles. The interval graph is the ordinary bounded integer
graph, whose uniform cycle classification is equally open.

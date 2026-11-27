---
name: theory/spine_potential/L1540_strict_pole_green_classification/_proof
desc: |
  The word partition and forward occupation sum identify the exact strength of the strict pole supplier.
tags: []
sources: []
created: 2026-10-26T06:20:00Z
updated: 2026-10-26T06:20:00Z
---

# theory/spine_potential/L1540_strict_pole_green_classification/_proof

***

Write

\[
a=9/25,\quad b=63/100,\quad c=59/20,\quad q=99/100,
\quad s=3/2,\quad K(n)=c^{v_3(n+1)}.
\]


Let F0(x)=x/2 and F1(x)=(3x+1)/2. For every finite word omega,
including the empty word, let rho_omega be its image of -1 and let its
weight be a^{#0}b^{#1}. Define H(n) as the sum of these weights times
c^{v3(n-rho_omega)}. Every pole is a 3-adic unit. After the first zero
its reduced denominator is a power of two greater than one and its
numerator is odd, so no positive integer is a pole.

All identities below allow extended nonnegative values. No exchange uses
cancellation of infinities.

## The proposed resummation is exact

For \(t=v_3(n+1)\) and

\[
N_k=\frac{2^{k+1}(n+1)}{3^k}-2\qquad(0\le k\le t),
\]

partition words into those with no zero and those with arbitrary prefix,
last zero, then \(k\) ones. The transformed pole is

\[
-1+\frac{3^k}{2^{k+1}}(\rho_{\rm prefix}+2).
\]

For \(k\le t\) its contribution is \((bc)^k H(N_k)\). For \(k>t\),
the valuation equals \(t\) independently of the prefix. Therefore

\[
H(n)=\frac{c^t}{1-b}
+a\sum_{k=0}^t(bc)^kH(N_k)
+\frac{a c^t b^{t+1}}{(1-b)(1-q)}.
\tag{1}
\]

Every pole is a 3-adic unit: \(F_0\) preserves units and \(F_1\) maps
them into the residue 2. Hence \(H(3m)=1/(1-q)=100\) directly, without
assuming finiteness in a functional equation. For \(x\equiv1\pmod3\),
\(H(x)=64+aH(2x)\). In (1), \(N_k\equiv1\pmod3\) for \(k<t\).

## The full potential is an integer inverse-tree Green function

Define

\[
G(n)=K(n)+63\mathbf1_{n\not\equiv2\ (3)},
\qquad
(Af)(n)=a f(2n)+bc\mathbf1_{n\equiv2\ (3)}
 f\!\left(\frac{2n-1}{3}\right).
\]

The exact nonnegative identity is

\[
H=\sum_{\ell\ge0}A^\ell G.
\tag{2}
\]

To see this, read a pole word backwards from the positive integer target.
An inverse zero is always valid. An inverse one is valid precisely at the
residue 2 modulo 3, and then preserves positivity. Stop at the first invalid
inverse one. The unexamined prefix has total weight \(1/(1-q)\), and the
failed letter contributes \(b\), giving the 63 in \(G\). If no failure
occurs before the word ends, the remaining seed gives \(K\). This partitions
all finite words exactly and proves (2), including when either side is
infinite.

Let \(x_i=T^i(m)\), and let \(e_\ell(m),o_\ell(m)\) count even and odd
inputs before time \(\ell\). Put

\[
W_\ell(m)=a^{e_\ell(m)}(bc)^{o_\ell(m)}.
\]

Then

\[
H(n)=\sum_{\ell\ge0}\ \sum_{m:T^\ell(m)=n}W_\ell(m)G(m),
\tag{3}
\]

and its physical sum has the exact forward-orbit expression

\[
M_s:=\sum_{n\ge1}n^{-s}H(n)
=\sum_{m\ge1}G(m)m^{-s}\sum_{\ell\ge0}R_\ell(m),
\quad
R_\ell(m)=W_\ell(m)\left(\frac m{x_\ell}\right)^s.
\tag{4}
\]

The step factors of \(R\) are

\[
\lambda(x)=
\begin{cases}
a2^s,&x\text{ even},\\
bc\left(\dfrac{2x}{3x+1}\right)^s,&x\text{ odd}.
\end{cases}
\tag{5}
\]

Thus the unresolved summation over zero counts is an actual orbit-weighted
occupation sum. The 3-adic word expansion has not removed this supplier.

## A fixed surplus forces logarithmic stopping times

Take \(B=\{1,\ldots,99\}\) and \(r=201/200\). For every \(x\ge100\),

\[
\lambda(x)>r>1.
\tag{6}
\]

This uses only the exact comparisons

\[
8a^2=\frac{648}{625}>\left(\frac{201}{200}\right)^2,
\qquad
(bc)^2>\left(\frac{201}{200}\right)^2
\left(\frac{301}{200}\right)^3.
\]

The bounded check in `wiki/research/spine_potential/integer_flux/evidence/main.py` verifies these comparisons
and verifies that every member of \(B\) reaches 1 in at most 75 shortcut
steps; 97 attains 75. It uses exact integer and rational arithmetic.

Let \(\mathcal B_1\) denote the actual basin of 1, and let \(\tau_1(m)\)
be its first hitting time when defined. The cycle \(1\to2\to1\) has
weight

\[
\gamma=abc=33453/50000<1.
\]

Consequently (3) gives the particularly explicit identity

\[
H(1)=\frac1{1-\gamma}
\sum_{m\in\mathcal B_1}G(m)W_{\tau_1(m)}(m).
\tag{7}
\]

Suppose \(H(1)<\infty\). For any \(m\in\mathcal B_1\), let
\(\tau_B(m)\) be its first entrance into \(B\). Before entrance, (6)
gives \(R_{\tau_B}(m)\ge r^{\tau_B}\). The suffix from the entrance
point to 1 has weight at least \(a^{75}\), because its length is at most
75 and each of its factors is at least \(a\). Since \(G(m)\ge1\), a
single term of (7) already gives

\[
H(1)\ge a^{75}r^{\tau_B(m)}m^{-s}.
\]

In particular,

\[
\tau_1(m)\le75+
\frac{s\log m+\log H(1)-75\log a}{\log(201/200)}
\qquad(m\in\mathcal B_1).
\tag{8}
\]

This is a uniform logarithmic bound throughout the actual basin. Finiteness
of \(H(1)\) alone does not, by this argument, include starts outside that
basin. Conditional on Collatz, it gives the bound for every start. A proof of
the desired strict-coefficient supplier would therefore establish a
quantitative conclusion beyond qualitative convergence; no claim is made that
qualitative Collatz has been proved unable to imply it.

There is a sharper exact relation. For these strict coefficients,

\[
M_s<\infty
\quad\Longleftrightarrow\quad
\bigl(\mathcal B_1=\mathbb N_{>0}\ \text{ and }\ H(1)<\infty\bigr).
\tag{9}
\]

For a start outside \(\mathcal B_1\), its orbit avoids \(B\) forever, so
the inner series in (4) diverges by (6). For a start in the basin, abbreviate
\(\tau=\tau_B(m)\), \(y=x_\tau\). The part before entrance obeys

\[
\sum_{\ell<\tau}R_\ell(m)
\le \frac{R_\tau(m)}{r-1}.
\]

For \(y\in B\), let \(C(y)=\sum_{j\ge0}R_j(y)\). Each is finite
because its orbit eventually repeats the cycle with factor \(\gamma<1\).
Thus, for a finite constant \(C_B\),

\[
R_\tau(m)\le\sum_{\ell\ge0}R_\ell(m)
\le C_B R_\tau(m).
\]

Moreover, if \(\beta(y)\) is the finite suffix weight from \(y\) to 1,

\[
G(m)m^{-s}R_\tau(m)
=\frac{G(m)W_{\tau_1(m)}(m)}{y^s\beta(y)}.
\]

The denominators range over a finite positive set. Summing and using (7)
proves (9). In particular, physical summability of the full strict pole
potential is not a weaker substitute for the missing all-orbits argument.


## Equivalence with the normalized pointwise bound

Finite M_s bounds each nonnegative summand n^{-s}H(n). Conversely,
suppose H(n)<=C n^s for every n. Put w(n)=H(n)/n^s. The inverse equation
gives w(Tx)>=lambda(x)w(x) along each actual positive integer edge.
An orbit avoiding B={1,...,99} would make its positive w-values grow
by at least r at every step, contradicting w<=C. Thus every orbit
enters B and reaches 1. The bound also gives H(1)<infinity, so (9)
implies M_s<infinity. This proves all three equivalent conditions.

This uses every individual positive integer, not almost-everywhere
finiteness on a 3-adic space. For the sign control 3x-1, the positive
cycle (5,7,10) has repeated transfer weight a(bc)^2>1 and makes the
reflected Green series diverge at its atoms. None of the equivalent
finiteness conditions is asserted by this classification.

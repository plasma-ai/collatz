---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/renewal_operator
desc: |
  An exact length-generating affine operator retains the total closing
  count and every repetition at the actual conductor. Its balanced
  composition has explicit conditioning and error factors. The proved
  two-step contraction is too weak, and a constant gain is impossible.
tags: []
sources: []
created: 2026-10-21T02:37:57Z
updated: 2026-10-21T02:37:57Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/renewal_operator

***

This is Plasma AI's author-recorded replacement for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/conditioned_syracuse_test|fixed-sum
mixing supplier]]. It constructs an exact signed interface at the original
conductor and proves an elementary norm estimate there. That estimate
does not meet the total-count consumer. No unproved source theorem is an
input to this construction.

## Anchoring at an odd step keeps the total count

Let `A>=2`, `1<=K<A`, `D=2^A-3^K>1`, and let `H` count all
closing binary words in this cell. Let `H1` count those whose first bit
is one, and `N1=binom(A-1,K-1)`. Rotation preserves closure. Summing
the first bit over the rotation-invariant set of closing words gives

\[
                 A H1=K H,\qquad
                 Q=\frac{DH}{\binom AK}=\frac{D H1}{N1}.        \tag{1}
\]

Indeed each of the `A` coordinate sums is `H1`, while their sum over
each word is `K`. No orbit size is assumed. In particular repetitions
and smaller rotation orbits remain in this identity.

The words counted by `H1` correspond bijectively to positive tuples
`e_1+...+e_K=A`, via blocks `10^(e_i-1)`. Their offset is
`F_K(e)=S/2^A`, so closure is exactly `F_K(e)=0 mod D`.
This is the actual `+1` offset and actual residue zero, without an
independent translation of either factor.

## The length variable remains in the operator

Put `p=K/A`, `q=1-p`. On functions on `Z/DZ` define

\[
 Bf(x)=f(2^{-1}x),\qquad Cf(x)=f(3x+1),
 \qquad
 P_p(z)=\sum_{e\ge1}p q^{e-1}z^e C B^e
       =p z C B(I-qz B)^{-1}.                         \tag{2}
\]

These are pullback operators on functions. Thus `C B^e f(x)` is
`f((3x+1)/2^e)`. The order in (2) matters: reversing `B` and `C`
changes the affine offset. The series is absolutely convergent for
`|z|<=1`, and analytic on a disk of radius greater than one. It
retains every exponent. For a coefficient of degree `A`, terms with
`e>A` cannot contribute, so no tail estimate or truncation is required.

With `delta_0` the indicator of residue zero,

\[
 [z^A](P_p(z)^K\delta_0)(0)
       =p^Kq^{A-K}H1,\qquad
 \pi_{A,K}=N1p^Kq^{A-K}\ge\frac p{A+1}.              \tag{3}
\]

The first equality follows by composing the literal affine maps in
chronological order. The second bound is the binomial-mode argument
in the fixed-sum test. It is uniform in the required strip, where
`4/7<p<log_3 2<2/3`. Division by `pi_(A,K)` costs at most
`7(A+1)/4` there, not an exponential factor.

The exact signed quantity is particularly clear after removing the
constant function. Set `f0=delta_0-1/D` and
`r_p(z)=pz/(1-qz)`. Since `P_p(z)1=r_p(z)1` and
`[z^A]r_p(z)^K=pi_(A,K)`, equations (1)-(3) give

\[
 Q=1+\frac D{\pi_{A,K}}\mathcal E_{A,K},\qquad
 \mathcal E_{A,K}=[z^A](P_p(z)^K f0)(0).              \tag{4}
\]

Equivalently, this coefficient is the signed integral of
`e^(-i A theta) (P_p(e^(i theta))^K f0)(0)` over normalized
Lebesgue measure on `[0,2 pi]`. It is real. The original starting
residue, the affine offset, the chronological exponents and their sum
all survive. Replacing the integrand by its magnitude is a substantive
loss, not a change of notation.

The original central functional remains connected: for its central
weight `p_c=Nu Nv/binom(A,K)`, the
[[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|rotation
cover L889]] gives `p_c Qc<=Q` and
`p_c>=1/(a+1)`. Hence an upper bound for (4) gives the corresponding
central bound with at most the polynomial factor `a+1`. Alternatively
the total-count consumer can use (4) directly. There is no assertion
that the law conditioned on this coefficient is a new product law.

## Balanced composition and every loss

Split `K=k+ell`, with both positive. Before conditioning the total
length, (2) gives `P^K=P^k P^ell`. After conditioning it, the first
tuple has total length `b` with exact probabilities

\[
 \omega_b=
 \frac{\binom{b-1}{k-1}\binom{A-b-1}{\ell-1}}
      {\binom{A-1}{K-1}},\qquad k\le b\le A-\ell.     \tag{5}
\]

The two positive-composition sets are independent conditional on `b`.
They have shortcut lengths `b,A-b`, weights `k,ell`, and their
integer carries merge as `3^ell S(u)+2^b S(v)`. Thus the lengths,
the two dilations and the global `D` remain explicit. The cases
`b=k` and `A-b=ell` include singleton all-one blocks and are present
in (5); its weights sum to one. No logarithmic-depth argument deletes
either child's losses.

For example, suppose a balanced approximation constructs an operator
`Ptilde_v` for `P^(s_v)` at each vertex, with uniform error on the
unit circle `E_v=||Ptilde_v-P^(s_v)||`. If a merge has its own
additional operator error at most `epsilon_v`, the contractions in
(2) give

\[
 E_v\le E_{v_L}+E_{v_R}+E_{v_L}E_{v_R}+\epsilon_v.
                                                               \tag{6}
\]

Exact leaves and induction imply

\[
 E_{\rm root}\le\prod_{v\ \mathrm{internal}}(1+\epsilon_v)-1.
                                                               \tag{7}
\]

This product charges all internal vertices, not merely the depth.
Its error in `Q` is at most `D E_root/pi_(A,K)`, because
`||f0||2<=1`, evaluation at a point has norm one for the counting
norm, and Cauchy's coefficient formula costs no further factor.
If norm estimates at later factors are smaller than one, the usual
telescoping bound retains those later products instead of dropping
them. Neither a generic error nor a singleton has a mesh-width divisor.
The exact operator itself has no errors (6)-(7).

## A proved estimate and its actual size

Let `L=ceil(log_2 D)` and

\[
                   \kappa_D=\sqrt{1-1/(512L^2)}.
\]

The elementary
[[theory/g0_cycles/L894_length_twisted_renewal_contraction/_index|two-step
estimate L894]] proves, uniformly for `|z|=1`,

\[
 \|P_p(z)^K|_{H0}\|_{2\to2}
                  \le\kappa_D^{\lfloor K/2\rfloor}.   \tag{8}
\]

It uses the literal affine commutator to detect translation by
`2^(-1)` and a finite dyadic Poincare estimate. Thus it applies at
the actual conductor and retains the length phase. Its hypotheses
are all satisfied in the cycle strip; it does not invoke a theorem
for `3^K` at a different modulus.

Taking absolute values only now in (4) yields the valid upper bound

\[
 Q\le1+\frac D{\pi_{A,K}}\kappa_D^{\lfloor K/2\rfloor}
   \le1+\tfrac74D(A+1)\kappa_D^{\lfloor K/2\rfloor}.  \tag{9}
\]

This is far too weak. In the deep region `L=A`, while `K<A`, so
the factor in (9) tends to one as `A` grows. It does not approach
the scale `D^(-1)` needed in the signed error of (4). The exact
conditioning cost has been controlled, but no useful closing estimate
has followed.

Moreover, a fixed two-step norm gain cannot repair this argument.
L894 constructs a mean-zero unit packet on the distinct frequencies
`2^i3^j<D`, with tent coefficients, and proves for
`T=floor((log_6 D)/2)` that

\[
              \|P_p(1)^2|_{H0}\|_{2\to2}^2
                            \ge1-2500/T^2.           \tag{10}
\]

Thus the best uniform two-step squared-norm defect has logarithmic
order, up to absolute constants. Replacing it by a constant positive
defect is false even at fixed `p=5/8` along the actual family
`(A,K)=(8r,5r)`. This packet is a worst-input test. It does not
assert that the vector `f0`, its specific length coefficient, or
its value at zero has that bad behavior.

## At the required coefficient the operator is a translation average

There is a stronger test of the proposed norm repair. Define the exact
conditioned operator

\[
 M_{A,K}=\pi_{A,K}^{-1}[z^A]P_p(z)^K.
                                                               \tag{11}
\]

Each tuple in this coefficient acts on functions by the affine map
`x -> 3^K 2^(-A)x+F_K(e) mod D`. At the actual conductor,
`3^K 2^(-A)=1 mod D`. Consequently

\[
 M_{A,K}f(x)=\sum_t\mu_{A,K}(t)f(x+t),\qquad
 Q=\operatorname{Tr}M_{A,K}
   =1+\operatorname{Tr}(M_{A,K}|_{H0}),                \tag{12}
\]

where `mu_(A,K)` is the actual fixed-sum offset law modulo `D`.
All its `N1` tuples are counted with multiplicity. A nonzero
translation has no fixed point, while translation by zero has `D`,
which proves the trace equality. Equivalently, the Fourier basis
diagonalizes (11), and the nonconstant trace is the signed sum

\[
 \sum_{h=1}^{D-1}\frac1{N1}
       \sum_{e_1+\cdots+e_K=A} e_D(hF_K(e)).           \tag{13}
\]

This identity uses the conductor relation, not just coprimality to six.
It is unavailable at a generic modulus with a different linear part.
The trace includes the phases and actual address zero; replacing it
by a sum of magnitudes changes the required quantity.

Sparsity proves that even an optimal norm bound, inserted into the
particular absolute-value step used in (9), cannot suffice. The support
of `mu_(A,K)` has size at most `N1`, so Cauchy-Schwarz gives

\[
 \|M_{A,K}f0\|_2^2
   =\sum_t\mu_{A,K}(t)^2-1/D
   \ge1/N1-1/D.                                      \tag{14}
\]

No injectivity modulo `D` is used; collisions increase this lower bound.
The entropy estimate in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|total-count
consumer]] gives `N1<=binom(A,K)<2^(99A/100)` in the strip.
For `A>=200` and `D>=2^(A-1)`, it follows that `D>2N1`, and

\[
 D\|M_{A,K}f0\|_2
       >2^{101A/200-3/2}.                             \tag{15}
\]

Thus the upper estimate `Q<=1+D||M_(A,K)f0||2`, even with its
norm evaluated exactly, is exponentially larger than the consumer's
allowance. In particular any operator-norm majorant of this expression
has the same defect. A bound for the full power on the unit circle
followed by norm integration has it too: coefficient extraction and
the triangle inequality give

\[
 \int_0^{2\pi}\|P_p(e^{i\theta})^Kf0\|_2\,
                      \frac{d\theta}{2\pi}
       \ge\pi_{A,K}\|M_{A,K}f0\|_2.                 \tag{16}
\]

This is a precise failure of that norm-to-point supplier. It is not a
lower bound on `Q`, on the actual matrix element at zero, or on the
signed trace (13). A sparse law can avoid zero entirely while (14)
is large. It also does not rule out a coarse norm used together with
additional address-dependent signed information.

## Post-mortem and the remaining signed obligation

The fixed-sum source failed because it replaced a sparse length slice
by fine-scale marginal mixing. Keeping the length phase repairs the
object and gives the resolvent (2), an actual construction on which
an operator argument can be attempted. The next attempt was a uniform
two-step contraction strong enough to be iterated over the balanced
blocks. Equations (8)-(10) settle that attempt: there is a contraction,
but its rate is too small, and a constant rate is ruled out by an
explicit family of inputs.

The surviving signed question is a bound on the coefficient in (4)
before discarding its point evaluation, or on the trace in (12).
Neither a better two-step rate nor an arbitrarily sharp full-power
norm followed by (9) repairs the loss, by (14)-(16). To supply a total bound
`Q<=C(A+K)^d 2^(eta A)`, an actual-phase argument could prove

\[
 \mathcal E_{A,K}\le\frac{\pi_{A,K}}D
                  \bigl(C(A+K)^d2^{\eta A}-1\bigr),
                 \qquad\eta<1/100,                  \tag{17}
\]

with the specified ranges and constants. Equation (17) is the exact
unproved target interface, not a new result or a claim that its hardest
part is easier. The construction makes the geometric resolvent and its
affine commutator available; neither supplies (17).

No useful signed link has been proved by this operator bound. The
supported choices are to reject the fixed-sum fine-scale import and
the uniform constant two-step norm repair, and the norm-to-point step
even for the exact conditioned long operator. Equations (2)-(7) and
(11)-(13) remain available for an estimate that uses the particular
coefficient and target. A direct signed matrix-element or trace estimate
is not refuted. A new attempt must control their cancellation, not simply
improve a norm before applying the same absolute-value step. The full
cycle conclusion remains open.

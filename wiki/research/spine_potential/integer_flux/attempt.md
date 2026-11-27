---
name: research/spine_potential/integer_flux/attempt
desc: |
  The full-C flux consumer, failed pole repairs, and exact remaining actual-integer mass gap.
tags: []
sources: []
created: 2026-10-26T06:20:00Z
updated: 2026-10-26T06:57:38Z
---

# research/spine_potential/integer_flux/attempt

***

This is an author-side research argument, not an independent verification or
a solution claim. The target is convergence of every positive integer under
the shortcut map T. All sums below are nonnegative, so their rearrangements
are valid in the extended nonnegative reals before finiteness is proved.

## 1. The exact consumer

Let F be a finite forward-closed set of positive integers, every element of
which reaches 1, and X its complement. Define

\[
(P_F w)(n)=\sum_{m\in X:T(m)=n}w(m),\qquad n\in X.
\]

A positive summable w on X with w(n)>P_Fw(n) for every n in X proves the
conjecture. Indeed, the set B of starts not reaching F, if nonempty, is
forward-invariant and contains every positive preimage of each of its
elements. Thus, by summability and rearrangement,

\[
\sum_{n\in B}P_Fw(n)=\sum_{m\in B}w(m),
\]

contrary to the strict inequality at each element of B. This is an atomic
integer argument: every member of B has positive mass. A statement holding
only almost everywhere for an ambient measure does not suffice.

Existence of an unrestricted such w is equivalent to the conjecture. In the
converse direction, write tau(n) for the finite first hitting time of F,
choose mu(n)=2^{-n}/(1+tau(n)), and put

\[
w=\sum_{j\ge0}P_F^j\mu.
\]

Its total mass is at most sum_n 2^{-n}; w-P_Fw=mu>0. This converse uses the
unknown hitting times and supplies no explicit weight. Fixing mu in advance
and demanding a finite mean hitting time can be stronger than convergence.
In particular, the summable discounted resolvent for lambda>1 is not the
critical lambda=1 supplier. L585 already records the discounted construction.

## 2. A finite repair really fails

For s>0, a positive periodic h cannot make w(n)=n^{-s}h(n mod M) satisfy
Pw<=w eventually. At n=2M3^ell-1, the positive odd preimage
m=(2n-1)/3=4M3^{ell-1}-1 has the same h-value, and
w(m)/w(n) tends to (3/2)^s>1. These witnesses are positive integers.

To try to pay for that concentration, take c=8/3,
w_base(n)=c^{v3(n+1)}/n^2, and close the even branch:
w_even(n)=sum_{k>=0}w_base(2^k n). This is summable and satisfies
w_even(n)-w_even(2n)=w_base(n). It still fails. For odd r>=3, put

\[
m=(3^r-1)/2,\qquad n=(3m+1)/2=(3^{r+1}-1)/4.
\]

Then v3(n+1)=1 and v3(2m+1)=r, so

\[
\frac{w_{base}(2m)}{w_{base}(n)}
=c^{r-1}\left(\frac{n}{2m}\right)^2\longrightarrow\infty.
\]

Since Pw_even(n) includes w_even(m)>=w_base(2m), its required inequality
fails. At r=3 the exact offending ratio is 6400/1521. The failure is the
unpaid next pole, not a failure of positive-integer integrality. L901 has
already identified this type of finite-pole obstruction for the accelerated
inverse operator; the present calculation is a test of this particular
full-shortcut consumer, not a claimed new general barrier.

## 3. Close all the poles

Let

\[
a=9/25,\quad b=63/100,\quad c=59/20,\quad q=a+b=99/100,
\quad s=3/2,
\]

and F0(rho)=rho/2, F1(rho)=(3rho+1)/2. For a finite word omega, including
the empty word, let rho_omega be its forward image of -1 and let
A_omega=a^{#0}b^{#1}. Define

\[
K(n)=c^{v_3(n+1)},\qquad
H(n)=\sum_\omega A_\omega c^{v_3(n-\rho_\omega)}.
\tag{1}
\]

Every pole is a 3-adic unit. A word of only ones has pole -1. Once a zero
occurs, the pole has an odd numerator and a power-of-two denominator greater
than one, with the denominator doubling at every further letter. Thus no
positive integer is itself a pole. This does not prove convergence of (1).

The kernel has 3-adic Haar integral 2/(3-c)=40. Consequently H has integral
4000 and is finite almost everywhere. A specified positive integer can lie
in the exceptional set. Finiteness at the required atoms cannot be inferred
from that integral.

Since F1(rho) is 2 modulo 3, stripping the last letter gives exactly

\[
H(n)=K(n)+aH(2n)+
\begin{cases}
bcH((2n-1)/3),&n\equiv2\pmod3,\\
b/(1-q),&n\not\equiv2\pmod3.
\end{cases}
\tag{2}
\]

In particular H(3m)=100 exactly, and H(n)=64+aH(2n) when n=1 modulo 3.

### Full consumer for a bound on this explicit H

Suppose H(n)<=C n^s for all positive n. Set w(n)=H(n)/n^s. For an even
positive x, (2) gives

\[
w(Tx)\ge a2^s w(x).
\]

For an odd positive x it gives

\[
w(Tx)\ge bc\left(\frac{2x}{3x+1}\right)^s w(x).
\]

Both factors are bounded below by a fixed theta>1 when x>=100: for the
even branch a^2*8>1, and for the odd branch
(bc)^2>(301/200)^3. The stronger explicit choice theta=201/200 also passes
these squared rational comparisons. Every start at most 99 reaches 1
(the exact finite check has maximum shortcut hitting time 75). An orbit
which never enters that finite set would make its positive w-values grow
geometrically while w<=C. Hence every orbit reaches 1. The assumed bound on
H is a sufficient full-C supplier. Summability of w implies this bound and
also suffices. No necessity from C or strict weakening is proved.

This supplier also imposes a logarithmic first-hitting bound. If
tau_99(n) is the first entrance time into [1,99], then

\[
\theta^{\tau_{99}(n)} n^{-s}\le C,
\qquad
\tau_{99}(n)\le\frac{s\log n+\log C}{\log\theta}.
\tag{3}
\]

Even H(1)<infinity alone bounds the w-values of the finite verified set,
because their forward paths end at 1 and each edge has a positive transfer
factor. It therefore forces an O(log n) bound for every start which does
reach that set. The explicit H-bound cannot be advertised as a small
qualitative ingredient toward C.

## 4. One infinite family is controlled

For words with exactly one zero, after removing leading ones the poles are
rho_k=-1+3^k/2^{k+1}. Write t=v3(n+1), u=(n+1)/3^t and
d=v3(2^{t+1}u-1). Then

\[
v_3(n-\rho_k)=
\begin{cases}k,&k<t,\\t+d,&k=t,\\t,&k>t.\end{cases}
\]

Only one index can resonate. For
S(n)=a sum_{k>=0} b^k c^{v3(n-rho_k)} and alpha=log_3(c)<1, the complete
argument in [the one-zero calculation](one_zero.md) gives

\[
\frac{S(n)}{nK(n)}\le\frac{aK_*}{n}+a4^\alpha n^{-(1-\alpha)},
\quad K_*=\frac{182171}{63529},
\qquad
\sum_{n\ge1}n^{-3/2}S(n)<\infty.
\tag{4}
\]

The physical summability uses residue-class lower bounds, not just the
pointwise estimate. Leading ones contribute the finite factor 1/(1-b),
and the no-zero part is K/(1-b). Thus all words with at most one zero
are controlled. The constants are not uniform in an unbounded number of
zeros. Equation (4) supplies no bound on the remaining words.

The full last-zero resummation, with t=v3(n+1), is

\[
H(n)=\frac{c^t}{1-b}
+a\sum_{k=0}^{t}(bc)^k
H\left(\frac{2^{k+1}(n+1)}{3^k}-2\right)
+\frac{a c^t b^{t+1}}{(1-b)(1-q)}.
\tag{5}
\]

All arguments in the finite sum are positive integers. For k<t they are
1 modulo 3, so (2) can be used again. For k>t the transformed argument is
outside the 3-adic integers and its valuation is fixed; summing those
terms gives the last term in (5). Formula (5) retains arithmetic that a
generic positive-operator norm discards. However a pure n^p majorant
cannot contract its individual branches: k=0 requires a2^p<1, whereas
k=t requires bc(2/3)^p<1. The first forces p<s and the second p>s,
because a2^s>1 and bc(2/3)^s>1 with s=3/2.
This defeats that norm estimate, not (1) or the desired arithmetic bound.


## 5. Full mass and critical coefficients

[[theory/spine_potential/L1540_strict_pole_green_classification/_index|L1540]]
identifies H with the exact integer Green sum and proves the equivalence
of finite physical mass, bounded n^{-s}H(n), and C together with
H(1)<infinity. Finiteness at one already gives a logarithmic stopping
bound on the actual basin. No converse from qualitative C to that extra
finiteness is established.

### Exact obstructions to two direct uniform estimates

Here the integer inverse operator and its source are

\[
(Lf)(n)=a f(2n)+bc\mathbf1_{n\equiv2\ (3)}f((2n-1)/3),
\qquad G(n)=K(n)+63\mathbf1_{n\not\equiv2\ (3)},
\]

with the odd-branch term evaluated only when its indicator is one.

The natural pointwise norm with envelope \(V(n)=n c^{v_3(n+1)}\) does not
support iteration of the one-zero estimate. The zero term alone is
\(a h(2n)\). At \(n_j=(3^j-1)/2\),

\[
\frac{aV(2n_j)}{V(n_j)}=2a c^j\longrightarrow\infty.
\tag{6}
\]

The same obstruction holds for \(V(n)=n^p c^{v_3(n+1)}\), for any fixed
real \(p\), with factor \(a2^p c^j\). Therefore the zero-insertion
operator is unbounded in these envelope norms. This refutes that norm-based
iteration, not the desired bound for the specific potential.

Nor is there a uniform operator contraction in the physical norm
\(\|h\|_s=\sum n^{-s}|h(n)|\). Put all input mass at \(m=2^k\).
Its next \(k\) steps are even, so

\[
\|L^k\|_s\ge(a2^s)^k>1.
\tag{7}
\]

At the critical coefficients \(a_0=2^{-s}\),
\(b_0=(3/2)^s/c\), the column factors are at most 1, but the same
all-even inputs show \(\|L_0^k\|_s=1\) for every \(k\). Criticality
removes the fixed exponential surcharge; it does not create a contraction or
give a source-specific summability bound.

These observations leave a definite repair direction and its limitation.
Replacing the strict coefficients by the critical ones avoids asking for (3)
through a fixed surplus. As the critical Green calculation shows, pointwise
finiteness can then hold without resolving Collatz. The two remaining needed
properties—physical summability and the pointwise estimate paying the real
affine defect—do not follow from the one-zero bound, the envelope norm, or a
Neumann contraction. No estimate closing either of those full-potential gaps
is established here.

### Critical coefficients: a repair that loses the needed conclusion

Take instead a0=2^{-s}, b0=(3/2)^s/c, s=3/2, c=59/20. Both are smaller
than a,b above, and a0+b0<1. Let H0,G0,L0 be the corresponding objects.
The coefficient of an actual path m -> T^j(m)=n in L0^j is

\[
P_j(m)^s=\left(\frac{3^{A_j(m)}}{2^j}\right)^s
\le (n/m)^s,
\tag{8}
\]

by the positive affine intercept. The finite constant
C0=sum_{m>=1}m^{-s}G0(m) exists: the class m=-1 modulo 3^r starts at
3^r-1, so its weighted sum is O(3^{-sr}), and c<3^s.

If n is not periodic, any one m can visit n at most once. Therefore
H0(n)<=C0 n^s. If n lies on a positive cycle of period ell, its homogeneous
multiplier r=3^O/2^ell is strictly below 1, since the affine intercept
is positive. Repeated visits give the convergent geometric factor
1/(1-r^s), so H0(n)<=C0 n^s/(1-r^s). Pointwise finiteness of H0 is
therefore unconditional, including in the presence of a countercycle or
a divergent orbit.

This is the same structural phenomenon as L902's positive inverse Green
potential. Pointwise finiteness was never the missing convergence theorem.
At critical coefficients, the exact drift is

\[
n^s(w_0(n)-Pw_0(n))=
G_0(n)-1_{n=2\ (3)}
\left[\left(\frac{3n}{2n-1}\right)^s-
\left(\frac32\right)^s\right]H_0((2n-1)/3).
\tag{9}
\]

The bracket is positive and of order 1/n. The generic bound (8) permits
the subtraction to have size n^{s-1}, while G0 can be bounded at arbitrarily
large n. It does not pay that defect. The one-zero estimate (4), by
coefficient domination, does pay its own share asymptotically. The entire
Green sum does not have a proved corresponding bound. In addition,
pointwise finiteness is not summability of w0. Both missing steps must
remain visible if this critical repair is used. The required positive drift
is outside an explicitly checked finite good set F, with its forward closure
included. Demanding strict positive drift on the existing 1,2 cycle would
already be false. An unspecified finite exceptional set is insufficient
until its members are proved to reach 1.

## 6. Controls and first tests

The exact integer-flux consumer fails on any known nontrivial finite cycle
by summing its inequalities. The 3x-1 cycle (5,7,10) and the 5x+1 cycle
(13,33,83,208,104,52,26) supply concrete controls. The finite assertion
that every start through 100 reaches 1 is false for those maps.

For the pole mechanism itself, replacing +1 by -1 preserves the average
3-adic parameter inequalities after reflection. It does not preserve the
needed bound at positive integer atoms. With the strict coefficients,
the (5,7,10) control has transfer product a(bc)^2>1, so its repeated
Green contribution diverges. An average argument which ignores this
atom would be invalid.

There is also an explicit multiplier distinction. For a qx+1 analogue,
the simultaneous requirements a>2^{-s}, bc>(q/2)^s, c<q and a+b<1
would imply 1+q^{s-1}<2^s. For q>=4 and s>1 that is impossible:
the function log(1+q^{s-1})-s log 2 vanishes at s=1 and has nonnegative,
then increasing, derivative there. The 3x+1 choice admits a small strict
margin; 5x+1 does not. This distinguishes a necessary average parameter
test, not the unresolved integer bound.


The [evidence entry point](evidence/_index.md) retains the finite exact
tests. Its separate capped-valuation computation is only a floating
diagnostic with no bound on the valuation-cap tail.

## 7. Post-mortem and remaining link

The proposed proof was: close the arithmetic poles, prove a bounded or
summable integer weight, apply the full-C consumer. Closing the poles is
exact and the first infinite stratum is controlled. The hardest bound
remains unproved. The all-word identification in L1540 shows why a Haar norm or
induction on finite strata does not discharge it: it is a supercritical
weighted inverse-orbit occupation bound and would impose (3).

The critical repair proves pointwise finiteness but leaves precisely the
positive real-intercept defect (9) and the total integer mass uncontrolled.
This is an exact failure point, not a proof that either bound is false.
The negative conclusion is narrower: neither almost-everywhere finiteness,
the one-zero theorem, nor the available critical Green bound supplies the
full-C step. No claim of new pillar progress or a strictly weaker K follows.

A credible further test is an arithmetic, multi-zero estimate for (5) with
its ordinary positive integer arguments retained, or a critical estimate
which pays (9) and controls total mass without silently adding a logarithmic
stopping bound. The first generic norm test has failed and the exact finite
residue test has run. Another unrestricted norm estimate or a larger finite
residue census would not resolve the identified gap.


The [nested-resonance calculation](nested_resonance.md) exposes a pair,
but [[theory/spine_potential/L1541_resonance_pair_noncontraction/_index|L1541]]
refutes its uniform contraction even for the actual source. The
[affine correction](affine_correction.md) pays the real defect exactly,
but returns to the ordinary occupation sum, whose physical mass is still
uncontrolled. Its nongated rational source is not constant. These are
precise failed repairs, not a theorem excluding every nonuniform estimate.

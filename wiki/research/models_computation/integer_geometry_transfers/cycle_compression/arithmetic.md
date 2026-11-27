---
name: research/models_computation/integer_geometry_transfers/cycle_compression/arithmetic
title: "The complete-cycle arithmetic interface"
desc: "Full conductors, exact joint corrections, affine localization, excision congruences, and the positive integer product bound."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# The complete-cycle arithmetic interface

***

For a binary word \(w\) of length \(n\) and \(k\ge1\) ones at positions
\(p_1<\cdots<p_k\), put

\[
 B(w)=\sum_{j=1}^k3^{k-j}2^{p_j},\qquad
 F_w(x)=\frac{3^kx+B(w)}{2^n},\qquad D(w)=2^n-3^k.
\]

Its unique periodic point is \(x(w)=B(w)/D(w)\). The denominator is
odd and prime to 3; the affine congruence modulo \(2^n\) verifies every
prescribed parity. All phases have the same reduced denominator:
division by 2 and multiplication by 3 followed by adding 1 preserve
the valuation at any denominator prime. The least period is the
length of the primitive root of the word. A displayed repetition
must not be counted as a new period.

For a complete positive integer cycle, the product of its branch
equations gives

\[
 \frac{2^n}{3^k}=\prod_{\text{odd states }y}
       \left(1+\frac1{3y}\right)\le(4/3)^k.
\]

Thus \(3^k<2^n\le4^k\). Equality \(n=2k\) forces the terminal orbit.
A nonterminal cycle has every odd state at least 3, giving the stronger
\(2^n\le(10/3)^k\). These are literal integer bounds. A rational orbit
with odd states below 1 need not satisfy them; clearing its denominator
changes the map's unit.

## Solving boundary corrections does not choose an integer target

Let source boundaries be \(y_i\), and let chosen replacement blocks
have periodic boundary values \(z_i\). The simultaneous equations have
the unique correction \(c_i=z_i-y_i\): the replacement word has a
unique fixed point, since its slope is not 1. For an integer source,
all these corrections are integers exactly when the target is integral.
There are no unused correction parameters after the word is chosen.

For several deletions, let retained segment \(U_i\) take source state
\(a_i\) to \(b_i\). Put \(\epsilon_i=b_i-a_{i+1}\), cyclically, and
\(\alpha_i=3^{k_i}/2^{r_i}\). If the correction at \(a_i\) is \(c_i\),

\[
 c_{i+1}=\alpha_i c_i+\epsilon_i.
\]

With \(R=\sum r_i,\ K=\sum k_i,\ D'=2^R-3^K\), closure gives

\[
 c_1=\frac E{D'},\qquad
 E=2^R\sum_i\left(\prod_{\ell>i}\alpha_\ell\right)\epsilon_i
   =B(U_1\cdots U_s)-D'a_1.
\]

The last equality follows by substituting the original segment equations
and telescoping. It exposes the full numerator condition rather than
supplying it.

Simultaneous cancellation at a prime absent from the source conductor is
possible. On the native \(5x+1\) cycle through 13, word \(1110000\),
delete positions 0 and 4. Retain \(110\) and \(00\), starting at 33 and
52 and ending at 104 and 13. Then

\[
 \epsilon_1=52,\quad\epsilon_2=-20,\quad
 \alpha_1=25/8,\quad\alpha_2=1/4,\quad
 E=32(13-20)=-224,\quad D'=7.
\]

The corrections are \(-32,-48\), giving target boundaries 1 and 4
on the native terminal period-five cycle. The original conductor is 3,
coprime to 7. Either single deletion instead gives a noninteger point,
\(7/39\) or \(-39/61\). This rules out the assertion that target
conductor divisibility by the source conductor is necessary.
With the same bits and coefficient 3, the source is \(19/101\) and
target \(5/23\), so the original integer lattice is absent.

For one retained segment \(Y:b\to a\), length \(r\), conductor \(D_Y\),
subtracting its fixed-point and source equations gives

\[
 z-b=\frac{2^r(a-b)}{D_Y}.
\]

On an integer source, integrality is exactly \(D_Y\mid a-b\).
If \(a\ne b\) and \(\ell=v_2(a-b)\), it requires
\(|a-b|\ge2^\ell|D_Y|\). Close states with matching low binary
digits therefore do not automatically supply divisibility.

## Scope of prime-local arithmetic

Let \(R_N\) denote rationals with denominators coprime to \(N\). For
reduced \(x=s/q,z=s'/q'\) with \(q'\mid N\), there exist
\(\alpha,\beta\in R_N\) such that \(z=\alpha x+\beta\) exactly when
\(q'\mid q\). Necessity is
\(v_p(z)\ge\min(v_p(x),0)\) for every \(p\mid q'\).
For sufficiency write \(q=q_Nq_0\), with \(q_N\) supported on primes
of \(N\), and solve
\(\alpha s\equiv q_0s'(q_N/q')\pmod {q_N}\) with integer \(\alpha\).
Then \(z-\alpha x\in R_N\). Finite affine combinations of source
phases have the same criterion because those phases share \(q\).

This exponent statement does not extend to polynomials:
\((1/5)^2=1/25\). Polynomials with \(p\)-integral coefficients do,
however, preserve \(p\)-integrality of integer inputs.

If a rule on a **specified rational domain** preserves integrality
at each prime, and a source and target have coprime full conductors,
the target is integral. Otherwise a target-denominator prime is a
prime where the source is integral and the output is not. This
observation neither prohibits a discontinuous rule defined only on
integer cycles nor proves it has a rational-domain extension.
[[theory/models_computation/L5875_shared_cycle_conductor_bound/_index|The shared-conductor bound]]
limits one transfer mechanism; it does not make that mechanism necessary.

## What one excision modulus can certify

Write \(w=PXS\), with \(X\) of length \(a\) and one count \(b\).
If \(M\mid D(w)\) and \(M\mid2^a-3^b\), all denominators below are
units modulo \(M\), and

\[
 \frac{B(w)}{2^n}\equiv
 \frac{B(PS)}{2^{n-a}}+
 \frac{3^{|S|_1}}{2^{|S|}}\frac{B(X)}{2^a}\pmod M.
\]

Indeed \(F_X(t)\equiv t+B(X)/2^a\pmod M\); substitute inside the
composition. This also proves \(M\mid D(PS)\).
For an integer source it implies \(M\mid B(PS)\) iff \(M\mid B(X)\).
At one cut put
\(G=\gcd(D(w),2^a-3^b)\) and \(H=\gcd(G,B(X))\).
There exists an excision modulus dividing the removed numerator but
not the retained numerator exactly when \(H\nmid B(PS)\).
The maximal \(G\) alone misses partial-cancellation witnesses.

For \(w=0000111111\), \(D=295=5\cdot59\), \(B=10640\), and
\(x=2128/59\). All proper count pairs have shared factor only 1 or
5; 5 is already cancelled, leaving no residue information at 59.
All \(H\)-tests fail. A higher-minimum example is
\(0011011010110111\), with \(D=6487=13\cdot499\),
\(B=603956\), and minimum \(150989/6487>23\), again with every
\(H\)-test failing. These are rational counterexamples to coverage,
not integer countercycles.

The [[theory/models_computation/L5874_rotation_concatenation_compression/_index|unit-weight rotation theorem]]
is a genuine restricted use of these congruences. Its proof also records
why a balanced two-half sum misses the complementary conductor factor.

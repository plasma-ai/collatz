---
name: research/models_computation/automatic_order_compatibility/statistical_limits/carry_mixing
title: "Carry-window mixing at its supported scope"
desc: "Pair swaps give binary window mixing and a ternary interior counterpart, without a general finite-state or single-orbit consequence."
created: 2026-10-27T08:54:53Z
updated: 2026-10-27T08:54:53Z
---

# Carry-window mixing at its supported scope

***

These are author-recorded distribution arguments. They concern
Bernoulli parity words and their exact integer cylinders, not the
parities along a fixed positive integer for unbounded time. The
[[research/models_computation/automatic_order_compatibility/statistical_limits/automaton_transfer|scalar growth transfer]]
needed for an unrestricted automaton obstruction is missing.

## Exact carry coordinates

Let \(s_j\) be independent Bernoulli variables with parameter
\(\alpha\in(0,1)\), \(a_i=\sum_{j<i}s_j\), and
\(n_j=\sum_{\ell\le j}s_\ell\). The residue \(R\) determined by
these parity bits satisfies, in the 2-adic integers,

\[
 S_{<i}=\sum_{\substack{j<i\\s_j=1}}2^j3^{-n_j},\qquad
 -S_{<i}=R_i+2^iZ_i,\qquad R_i=R\bmod2^i.
\]

If \(C_i=T_0^i(R_i)\), then \(C_i=-3^{a_i}Z_i\).
For the next \(m\) bits let \(X\) be the unique residue with parity
word \(s_i,\ldots,s_{i+m-1}\). The input bit window is

\[
 (R\mathbin{\mathrm{div}}2^i)\bmod2^m
   =3^{-a_i}X+Z_i\pmod{2^m}.
\]

Here \(X\) is independent of \((Z_i,a_i)\). The identities follow
by splitting the affine numerator at step \(i\); inverse odd
coefficients exist modulo every power of two.

## Binary Fourier bound

Pair positions \((2b,2b+1)\). Let \(P\) record whether each pair
is 00, 11 or mixed, and any unpaired last bit. Conditional on \(P\),
mixed-pair orders are independent fair choices. A mixed pair's
contribution to \(S\) is either \(2^{2b}3^{-N_b}\) or twice this,
where \(N_b=1+\) the number of ones in earlier pairs is independent
of that order. Therefore, for any \(P\)-measurable \(\phi\) with
\(|\phi|\le1\),

\[
 \left|\mathbb E\left[\phi
  \exp(2\pi i h S_{<i}/2^{i+m})\mid P\right]\right|
 \le\prod_{\text{mixed }b}
 \left|\cos\left(\pi h3^{-N_b}/2^{i+m-2b}\right)\right|.
\]

All inverse powers in a character are read modulo its denominator.
Write \(h=2^vh'\) with \(h'\) odd. The depths
\(\ell_b=i+m-v-2b\) run through one parity class.
Choose \(\Lambda=\lfloor(\log_2 i)/4\rfloor\), and retain
candidate depths between a fixed lower bound at least six and
\(\Lambda\), separated by four. There are at least
\((\log_2 i)/16-O_{m,H}(1)\) candidates for \(1\le|h|\le H\).

Split earlier pairs into a deep region and these near pairs.
The deep count \(N_{\rm base}\), independent of the near pattern,
has modulo \(q=2^{\Lambda-2}\) total-variation distance at most

\[
 Cq\exp(-c_\alpha i/q^2)
\]

from uniform. To prove this, the modulus squared of the Bernoulli
characteristic function at \(r/q\) is
\(1-4\alpha(1-\alpha)\sin^2(\pi r/q)\).
Every nontrivial character is bounded by \(1-c_\alpha/q^2\).
Multiplying over the deep bits and summing the finitely many
characters gives the displayed bound.

Powers of three modulo \(2^\Lambda\) are precisely the units
congruent to one or three modulo eight. Their order is
\(2^{\Lambda-2}\): this follows from
\(v_2(3^{2j}-1)=3+v_2(j)\), obtained by successive factorization.
Under the uniform deep count, \(U=3^{-N_{\rm base}}\) is uniform
on this group; bits at positions three and higher are independent
fair bits. In the near region
\(3^{-N_b}=Uu_b\), with \(u_b\) a fixed odd unit after conditioning
on its pattern.

At depth \(\ell\), condition on bits below \(\ell-3\).
Multiplication by \(u_b\) permutes the eight possibilities for
the top three bits of \(Uu_b\bmod2^\ell\).
The mean of the interval upper bounds for \(|\cos(\pi x)|\) is

\[
 \kappa_2=\frac{1+\cos(\pi/8)+\cos(\pi/4)+\cos(3\pi/8)}4<1.
\]

All smaller candidate factors depend only on the conditioned lower
bits. Descending conditional expectation therefore bounds the product
by \(\kappa_2^{\,\#\text{mixed candidates}}\).
Each candidate is mixed independently with probability
\(2\alpha(1-\alpha)\). With
\(\beta=1-2\alpha(1-\alpha)(1-\kappa_2)<1\), this proves

\[
 \left|\mathbb E[\phi\exp(2\pi i h S_{<i}/2^{i+m})]\right|
 \le C_{\alpha,m,H}i^{-c_2},\qquad
 c_2=-\frac{\log_2\beta}{16}>0.
\]

The deep-mixing error decays faster since \(q^2=O(\sqrt i)\).
The stronger exponent \(-(\log_2\beta)/8\) does not follow
with a constant prefactor from the cutoff
\((\log_2i)/2-\log_2\log i\): that calculation retains a positive
power of \(\log i\). No stronger rate is asserted.

## Single and separated windows

Take \(\phi=1_{\{a_i\equiv g\pmod{2^m}\}}\).
The same elementary binomial modular bound keeps the conditioning
probability bounded away from zero. The Fourier estimate implies
conditional uniformity of
\((-S_{<i}\bmod2^{i+m})/2^{i+m}\) on the circle.
Approximate interval indicators from above and below by continuous
periodic functions and then finite trigonometric polynomials.
Uniform measure assigns zero mass to the endpoints, so the
\(m\)-bit window \(Z_i\bmod2^m\) is asymptotically uniform on
each count class. Since the order of three modulo \(2^m\) divides
\(2^m\), the exact carry identity then proves input-window
uniformity.

For finitely many windows at positions \(i_1<\cdots<i_r\) with
\(i_1\to\infty\) and every gap tending to infinity, use joint
characters and the largest position with nonzero character.
Swaps above all earlier windows preserve their residues and all
later odd counts. Restrict the cutoff to

\[
 \Lambda\le
 \min\left(\frac{\log_2 i_j}{4},
           \frac{i_j-i_{j-1}-m}{2}\right)
\]

after removing fixed end constants. This still tends to infinity;
deep mixing still has \(q^2=O(\sqrt{i_j})\). The same contraction
kills every nontrivial joint character. Interval approximation
gives asymptotic independence of the windows.
The rate depends on the separation; there is no uniform power
of \(i_j\) claimed for arbitrarily slowly diverging gaps.

Splitting pairs of positions into a bounded end/near-diagonal set
and its complement gives \(L^2\) convergence of empirical fixed-block
frequencies to uniform frequencies. It does not give the iid state
distribution of an arbitrary automaton. For fixed accuracy one
can bound an initial biased zone; the assertion that every bias
is supported in a fixed finite set of low bits is not justified.

## Ternary interior windows and the boundary trap

For a length-\(k\) parity word with \(a\) odd symbols, let
\(c_r=T_0^k(r)\). Reading the word backwards and writing
\(\tau_d\) for the distance to the odd step with \(d\) later
odd steps gives

\[
 c_r\bmod3^a=\sum_{d=0}^{a-1}3^d2^{-\tau_d}\pmod{3^a}.
\]

In an infinite backwards Bernoulli sequence the successive gaps
are independent geometric variables on the positive integers.
For fixed window width \(w\), deterministic \(p\to\infty\), and

\[
 p+w\le(\alpha-\delta)k,\qquad\delta>0,
\]

the first \(p+w\) occurrences fit into the finite word with
probability tending to one, by the variance bound on their
geometric-gap sum. Thus no conditioning on a random count is
needed to prove this interior statement.

Pair consecutive gaps after the first one. Given their sum,
the split is uniform. A sum of three has probability
\(2\alpha^2(1-\alpha)>0\); its two orders affect just one term,
giving a cosine contraction. Deep gap-pair sums are independent
of the near pairs and have an aperiodic distribution, including
consecutive values two and three with positive probabilities.
Their characteristic functions have a bound
\(1-c_\alpha/q^2\) away from the trivial character.
For \(q=2\cdot3^{\Lambda-1}\), the accumulated deep exponent is
therefore close to uniform modulo \(q\).

Powers of two enumerate all units modulo \(3^\Lambda\).
Uniform units have independent high trits. At one candidate
depth, averaging the top two trits bounds its cosine by

\[
 \kappa_3=
 \frac{2+2\cos(\pi/9)+2\cos(2\pi/9)
             +2\cos(3\pi/9)+\cos(4\pi/9)}9<1.
\]

Use candidate depths four apart, as only one parity of gap indices
is available, and \(\Lambda=\lfloor(\log_3p)/4\rfloor\).
The nested contraction proves decay of each fixed nontrivial
Fourier coefficient. Interval approximation gives uniform
interior trit windows; separated windows use the minimum-gap
cutoff above. The finite-word fitting error must also be included;
this argument asserts convergence in the stated interior range,
not a rate uniform over unspecified boundary conditioning.

The unrestricted boundary version is false. Set \(p=k-w\) and
condition only on \(a\ge p+w=k\). Every parity is odd, so
\(r=2^k-1\), \(c_r=3^k-1\), and the top \(w\) trits are all two.
A theorem for positions selected using a typical realized count
\(a\), retaining that dependence, remains open.

## Controls and integrality

Changing \(3x+1\) to \(3x-1\) changes the signs of the phase sums,
not the binary mixing mechanism. For \(5x+1\), powers of five
modulo \(2^\Lambda\) fill the units one modulo four, again with
free high bits; the native dual uses powers of two modulo powers
of five. A growing unit group is essential: merely being a unit
would not suffice for multiplier one. These observations do not
exclude any literal control cycle.

Every finite parity word has an exact ordinary-integer cylinder,
and its affine formula is pointwise there. Distribution statements
over those cylinders do not provide an infinite trajectory of one
integer. A separate pointwise inequality could be tested against
these ensembles, but the needed scalar-profile and state-compatibility
inputs must first be proved.

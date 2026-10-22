---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/integer_phase_potentials
title: Exact integer paths obstruct finite-window logarithmic potentials
desc: |
  A potential on actual unit-forcing integer steps would exclude cycles
  if its summed drift forced average exponent at least two. Arbitrarily
  large exact paths rule out logarithmic potentials with sublogarithmic
  corrections, even with finite-window coefficients and neighboring
  2-adic and 3-adic valuations. This does not rule out cycle-specific estimates.
tags: []
sources: []
created: 2026-10-21T02:02:40Z
updated: 2026-10-21T02:02:40Z
---

# Exact integer paths obstruct finite-window logarithmic potentials

**Target and deciding test.** The attempted theorem is an exclusion of
every original integral word in the remaining domain of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
sketch]]. The proposed supplier is an inequality on actual positive
integer steps whose sum forces \(A\ge2K\). Its deciding test is an
incompatible pair of exact integer path families above every cutoff,
not the feasibility of a finite residue census. The test below kills
the stated potential class. It does not kill the original exclusion
link. All results here are author-recorded work by Plasma AI.

## The cycle consumer uses the unit forcing before any projection

For a positive odd integer \(n\), put
\[
 e(n)=v_2(3n+1),\qquad U(n)=(3n+1)/2^{e(n)}.
\]
A nontrivial minimal integer cycle has distinct odd states greater
than one, prime to 3. Its exact product identity gives
\[
        2^A=\prod_{i<K}(3+1/n_i)<4^K,\qquad A<2K.         \tag{1}
\]
If a real-valued function \(V\) satisfied
\[
                 V(U(n))-V(n)\le e(n)-2                 \tag{2}
\]
on all of its states, summation would give \(0\le A-2K\),
contradicting (1). Thus a uniform inequality (2) on all odd
integers \(n>1\) prime to 3 whose images exceed one would supply
a complete exclusion. These are the only rows a nontrivial cycle uses.
An inequality only above a cutoff owes a separate exclusion below
that cutoff. On the original word domain this would imply
\(\Delta\nmid\rho\), with every conductor component retained.

This attempt starts with reduced denominator one. The paths below
satisfy \(2^{e(n)}U(n)=3n+1\) as integers. No rational forcing
parameter replaces 1. Endpoint closure is required by the consumer;
the proposed supplier is deliberately stronger, applying to every
such individual row. Its failure does not refute an inequality
proved only on members of a genuine cycle.

## First attempt: a logarithm with a bounded or sublogarithmic correction

Allow the more general target
\[
                  V(U(n))-V(n)\le e(n)-\theta           \tag{3}
\]
on rows whose source and target exceed an arbitrary finite cutoff. Take
\(V(n)=a\log n+R(n)\), where logarithms are natural and
\(R(n)=o(\log n)\) as \(n\to\infty\). Any bounded function
of residues or of a finite future itinerary is permitted in \(R\).

For a fixed positive multiple \(s\) of 12 and any \(r\ge1\),
the following are actual integer paths, with \(0\le j\le r\):
\[
 X_j=s3^j2^{r-j}-1,\qquad e(X_j)=1\quad(j<r),
 \qquad
 Y_j=s3^j4^{r-j}+1,\qquad e(Y_j)=2\quad(j<r).             \tag{4}
\]
All states are odd, positive and prime to 3. Their minima tend to
infinity with \(r\), so every fixed cutoff is eventually exceeded.
Summing (3) along each path, dividing by \(r\), and taking the
limit gives
\[
 a\log(3/2)\le1-\theta,\qquad
 a\log(3/4)\le2-\theta.                                 \tag{5}
\]
Both endpoint corrections divided by \(r\) tend to zero.
Eliminating \(a\) from (5) yields
\[
                            \theta\le\log_2 3.          \tag{6}
\]
In particular \(\theta=2\) is impossible. This is an unbounded
obstruction to this supplier, even when the correction is not
periodic and the cutoff is arbitrarily large.

## Replacement: neighboring dyadic valuations and finite future windows

The failed first attempt suggests retaining arithmetic information
which grows along the long runs, instead of a bounded residue label.
Use both \(v_2(n+1)\) and \(v_2(n-1)\), and allow their coefficients,
and the logarithmic coefficient, to depend on a fixed future window.

Fix \(\ell\ge1\). Let \(\sigma(n)\) be the first \(\ell\)
exponents of the actual odd itinerary, with any exponent at least 3
replaced by a third symbol. Consider the finite family of coefficients
\(a_\sigma,b_\sigma,c_\sigma\) in
\[
 V(n)=a_{\sigma(n)}\log n
      +b_{\sigma(n)}v_2(n+1)
      +c_{\sigma(n)}v_2(n-1)+R(n),\qquad R(n)=o(\log n).
                                                               \tag{7}
\]
The statement concerns \(n>1\), so both valuations are finite.
Assume again that (3) holds on all sufficiently large positive odd
integers prime to 3. Then (6) still follows.

**Equal logarithmic coefficients on binary windows.** Every finite
string of positive exponents occurs on an arithmetic progression of
arbitrarily large positive odd integer inputs. To see this for a
string \(w\) of length \(m\) and sum \(S\), the congruence
\[
       3^m n+\rho(w)\equiv2^S\pmod{2^{S+1}}             \tag{8}
\]
has one residue class. Backward substitution in the exact odd
branches shows that this class realizes the whole string, with an
odd final state. Excluding the single zero class modulo 3 preserves
an infinite progression. All subsequent states are automatically
prime to 3.

Within that progression choose one input and then a finer dyadic
progression which fixes the four valuations of \(n\pm1\) and
\(U(n)\pm1\). They are finite at a sufficiently large chosen input.
For any prescribed binary-window transition \(\sigma\to\tau\),
the leading term of the difference in (7) is therefore
\((a_\tau-a_\sigma)\log n+o(\log n)\). Equation (3) forces
\(a_\tau\le a_\sigma\). The graph of binary windows is strongly
connected: successively append the letters of any target window.
Hence all their coefficients are a common \(a\). This argument
prices the window rather than assuming that an itinerary label
stays fixed under the branch map.

Write \(b_1=b_{(1,\ldots,1)}\) and
\(c_2=c_{(2,\ldots,2)}\). Two single-step families now give
\[
                              b_1\le0,\qquad c_2\le0.   \tag{9}
\]
For \(s\equiv5\pmod6\), let
\[
       y=2^s-1,\qquad n=(4y-1)/3,\qquad U(n)=y,
       \qquad e(n)=2.
\]
Both integers are prime to 3. Their neighboring valuation pairs
\((v_2(n+1),v_2(n-1))\) are \((1,3)\) and \((s,1)\).
For large \(s\), the future windows are \((2,1,\ldots,1)\)
and \((1,\ldots,1)\). Their logarithmic coefficients are equal,
and their size ratio tends to \(3/4\). Thus (3), divided by
\(s\), forces \(b_1\le0\).

For \(s\equiv3\pmod6\), put
\[
 t=(2^s+1)/3,\qquad n=4t-1,\qquad U(n)=2^{s+1}+1,
 \qquad e(n)=1.
\]
The inputs and outputs are again prime to 3. The valuation pairs
are \((2,1)\) and \((1,s+1)\), and for large \(s\) their
windows are \((1,2,\ldots,2)\) and \((2,\ldots,2)\).
The size ratio tends to \(3/2\), giving \(c_2\le0\).
All these rows exceed any prescribed cutoff as \(s\) increases.
Sublogarithmic corrections divided by \(s\) vanish.

Finally take \(s=3\cdot2^{2\ell+2}\) in (4). Both endpoints
of the first path have future window \((1,\ldots,1)\); its
neighboring valuation changes are \((-r,0)\). Both endpoints
of the second have window \((2,\ldots,2)\); its changes are
\((0,-2r)\). Summation of (3) and division by \(r\) now give
\[
 aL_1-b_1\le1-\theta,\qquad
 aL_2-2c_2\le2-\theta,
 \quad L_1=\log(3/2)>0,\quad L_2=\log(3/4)<0.
\]
Multiply these by \(-L_2\) and \(L_1\), respectively, and add:
\[
 0\le b_1L_2-2c_2L_1\le\log3-\theta\log2.              \tag{10}
\]
This proves (6) for the entire class (7). The threshold is sharp:
\(V(n)=-\log_2 n\) satisfies
\[
 V(U(n))-V(n)=e(n)-\log_2(3+1/n)<e(n)-\log_2 3.
\]
Its summed inequality is the familiar lower bound on \(A/K\),
not a cycle exclusion.

## A further repair: retain both neighboring 3-adic valuations

The dyadic obstruction leaves a natural next possibility. Along the
first path in (4), \(v_3(n+1)\) increases by one per step; along
the second, \(v_3(n-1)\) does. Allow the larger class
\[
 \begin{split}
 V(n)={}&a_{\sigma(n)}\log n
       +b_{\sigma(n)}v_2(n+1)+c_{\sigma(n)}v_2(n-1)\\
       &+d_{\sigma(n)}v_3(n+1)+f_{\sigma(n)}v_3(n-1)
       +R(n),\qquad R(n)=o(\log n).                       \tag{11}
 \end{split}
\]
The same threshold obstruction holds. Here are the extra costs,
including their signs; they cannot be silently absorbed into \(R\).

First, the progression argument for equal logarithmic coefficients
can fix all eight neighboring valuations at primes 2 and 3. A finer
progression modulo a product of powers of 2 and 3 does this. Thus
\(a_\sigma=a\) still holds on all binary windows.

Next restrict the dyadic jump families to \(s\equiv5\pmod{18}\)
for the plus jump and \(s\equiv3\pmod{18}\) for the minus jump.
In the first family the neighboring 3-adic valuation pairs are
\((1,0)\) at the source and \((0,1)\) at the target. In the
second they are \((1,0)\) and \((2,0)\). These are constant:
reduce powers of 2 modulo 27, where \(2^{18}\equiv1\).
Thus no new term grows with \(s\), and (9) still holds.

It remains to price the two coefficients which could improve the
long-run drift. Write \(d_1=d_{(1,\ldots,1)}\) and
\(f_2=f_{(2,\ldots,2)}\). Exact integer branches force
\[
                              d_1\ge0,\qquad f_2\ge0.    \tag{12}
\]
Fix any binary-window transition and a sufficiently fine dyadic
residue class realizing it and fixing all four dyadic neighbor
valuations. Independently prescribe \(v_3(n+1)=s\), with
\(s\to\infty\), by the Chinese remainder theorem. The input
and image are positive integers prime to 3. Representatives can
be chosen with \(\log n\) bounded above and below by positive
constant multiples of \(s\). For first exponent 1, the exact
neighboring 3-adic pairs are
\[
                  (s,0)\longmapsto(s+1,0).
\]
Equation (3), divided by \(s\), forces
\(d_\tau\le d_\sigma\) for such a window transition. For
first exponent 2 the pairs instead are
\[
                  (s,0)\longmapsto(0,1),
\]
forcing \(d_\sigma\ge0\) on every window starting with 2.
Starting at the all-1 window and appending a 2, the intervening
transitions all start with 1 until that 2 reaches the first position.
Their inequalities give \(d_1\ge0\).

Similarly prescribe \(v_3(n-1)=s\). A first exponent 2 gives
\((0,s)\mapsto(0,s+1)\), hence \(f_\tau\le f_\sigma\);
a first exponent 1 gives \((0,s)\mapsto(1,0)\), hence
\(f_\sigma\ge0\). Appending a 1 to the all-2 window gives
\(f_2\ge0\). The other neighboring valuations remain fixed
in each argument, and \(R(n)/s\) tends to zero. These are exact
unit-forcing calculations, with no averaging over arbitrary digits.

The changes in the 3-adic pairs along the two long paths are
\((r,0)\) and \((0,r)\), respectively. Their limiting
inequalities for (11) are therefore
\[
 aL_1-b_1+d_1\le1-\theta,\qquad
 aL_2-2c_2+f_2\le2-\theta.
\]
Eliminate \(a\) as before:
\[
 0\le(-L_2)(-b_1+d_1)+L_1(-2c_2+f_2)
       \le\log3-\theta\log2.                            \tag{13}
\]
Consequently \(\theta\le\log_2 3\), even in (11).
The 3-adic repair also fails as a universal supplier for (2).

## Post-mortem, remaining link and evidence

The first attempt tried to improve logarithmic drift by retaining
bounded discrete phase information. The two exact path families
prevent any improvement past \(\log_2 3\). The replacement used
unbounded neighboring valuations because they decrease steadily
on those paths. Exact integer branches can also create each of
those valuations in one step. Uniform drift then forces the
coefficients of the useful long-run terms to have the wrong sign.
Finite future windows do not repair this: their logarithmic
coefficients must agree on the connected binary-window graph. The
third attempt retained the neighboring 3-adic valuations. Their
transport and reset identities force nonnegative coefficients on
the long-run terms, so they also cannot improve the threshold.

This settles a supplier failure on actual unit-forcing rows, above
every cutoff. It is separate from the loss of integer endpoint
matching in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/integer_flow_balance/_index|prime-product
and ordinary-size relaxation]]. None of the displayed paths is
claimed to close or to belong to the remaining integral domain.
The result does not obstruct a potential whose correction has
different unbounded arithmetic structure, a cycle-dependent
inequality, or a joint constraint on several matched branches.

Reopening this potential class by a larger modulus, a longer fixed
window, or a larger minimum cutoff cannot change (13). A genuinely
different supplier must use information outside (11), or prove an
estimate only after actual closure is retained. No such supplier
or omitted original prime power follows from this failed attempt.
The full original-integrality link remains open.

The [exact evidence](evidence/_index.md) checks every row of the
retained finite paths, both dyadic valuation jumps, their future
windows, the progression construction (8), and every stated triadic
transport and reset. The unbounded conclusions come from the displayed
families and limiting inequalities, not
from a search over potential coefficients or a finite census.

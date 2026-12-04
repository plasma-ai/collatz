---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/large_gcd_controls
title: Primitive words can saturate the large cyclotomic part
desc: |
  A primitive positive-corridor family has logarithmic original gcd
  asymptotic to its logarithmic conductor. It refutes a primitivity-only
  upgrade of the local selector and gives an exact greatest-prime
  saturation control at a fixed cell.
tags: []
sources: []
created: 2026-10-20T19:33:33Z
updated: 2026-12-04T03:27:45Z
---

# Primitive words can saturate the large cyclotomic part

**Standing.** Author-recorded construction and proof by Plasma AI.
These are rational-word controls. They are not members of the
hypothetical integral complement in the whole-conductor sketch.

## The family and its exact common divisor

Use the four blocks
\[
 B_{00}=(1,2,2),\quad B_{10}=(2,1,2),\quad
 B_{01}=(1,3,1),\quad B_{11}=(2,2,1).
\]
Their numerators are \(23+6x+8y\).
For coprime \(u,v\ge2\), let \(d=uv\), and at block position
\(b\) use
\[
 B_{\mathbf1_{u\mid b},\,\mathbf1_{v\mid b}}.
\]
The word has \((K,A)=(3d,5d)\), so \(K<A<2K\) and
\(\Delta=32^d-27^d>0\). Its coefficients are the sum of
two periodic sequences. The
[exact annihilation identity](periodic_residual.md) proves
\[
 H=\frac{(32^d-27^d)5}
          {(32^u-27^u)(32^v-27^v)}
 \ \mid\ \gcd(\Delta,\rho(w)).                            \tag{1}
\]

The word is primitive. A word period must have length divisible by
3, since the average exponent is \(5/3\). A period of \(3r\)
letters would therefore be a period of its block-numerator sequence.
The four distinct numerators recover both binary indicators.
Those indicators have exact periods \(u\) and \(v\), so
\(u\mid r\) and \(v\mid r\), forcing \(d\mid r\).

Take \(u=n,v=n+1\). With \(r=27/32<1\),
\[
 \log H=(d-u-v+1)\log32+O(1),\qquad
 \log\Delta=d\log32+O(1).
\]
The constants in these two estimates are absolute for this fixed
base. Formula (1) and \(g\le\Delta\) imply
\[
                         \frac{\log g}{\log\Delta}\to1.   \tag{2}
\]
Thus a bound \(\log g=o(A)\) on **all primitive positive words
in the strict corridor** is false. A bound restricted to original
integral survivors is not refuted by this family.

## Greatest-prime and same-cell control

For \((u,v)=(3,5)\), the exact data are
\[
 \begin{split}
 (K,A)&=(45,75),\\
 \Delta&=34824619156406328010925\\
 &=5^2\cdot2617\cdot768221\cdot692877517441,\\
 H&=692877517441,\\
 \rho(w)&=179543406257275502374541,\qquad g=H.
 \end{split}
\]
The last factor is prime; the evidence checks primality by exact
trial division and checks the displayed factorization.
It is the greatest prime factor, and the primitive word saturates it.
Its residue \(q=32/27\) has exact order 15 modulo that prime.

Changing the first channel bit at block 1 gives residual \(+6\)
at that block and changes the numerator to
\[
 \rho(w_1)=180321496846655145817805,\qquad g(w_1)=5.
\]
Changing the second channel bit at block 2 as well gives
\[
 \rho(w_2)=181551072099008162617037,\qquad g(w_2)=1.
\]
All three words are primitive and have the same original conductor.
The first change makes \(v_H(\rho(w_1))=0\); before it,
\(v_H(\rho(w))=1\). A cell-only greatest-prime-factor statement
cannot distinguish them.

| Prime \(p\) | \(v_p(\Delta)\) | \(v_p(\rho(w))\) | \(v_p(\rho(w_1))\) | \(v_p(\rho(w_2))\) |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 2 | 0 | 1 | 0 |
| 2617 | 1 | 0 | 0 | 0 |
| 768221 | 1 | 0 | 0 | 0 |
| 692877517441 | 1 | 1 | 0 | 0 |

At the full prime powers in this table, the orders of \(q\) are
respectively \(5,3,5,15\). The exact evidence also checks the
orders of 2, 3, and the carrier coordinate \(t=4/3\).
The cofactor \(Q=\Delta/H=50260858925\) is not discarded:
the one-change word has \(G=\gcd(H,\rho)=1\) but whole gcd 5.
Replacing \(g\) by \(G\) would already be false here.

## Post-mortem and scope

The failed upgrade was: primitivity of the word should prevent the
block polynomial from vanishing on a large cyclotomic factor.
It is false because additive superposition of two shorter periodic
coefficient sequences need not be a periodic word. Both sequences
vanish on the mixed-order component, and their sum retains that
vanishing while recovering the full product period.

The
[one- and two-residual argument](two_channel_family.md) makes that
repair quantitatively by controlling the residual after periodic
decomposition. For zero residual, the
[complementary selector](complement_selector.md) isolates a
nonconstant channel in another conductor component. The
[terminal-block transfer](terminal_block_transfer.md) supplies a
different whole-gcd mechanism at coprime completed cells.
None of these mechanisms places arbitrary integral words in its
structural class. Increasing a prime threshold or using minimal word
period alone does not establish such a structural restriction.

This is not a universal obstruction to prime-power selection. The
zero-residual family is excluded by a complementary prime, and also
by the coefficient-width argument on the two-channel page.
What (1)--(2) defeat is the stated primitivity-only
large-component argument and the relaxed all-word sublinear bound.

[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|A page of rational controls for the linear floor of the even steps uses a superposition of the same kind, with any number of progressions and cells of even density near 1 - log_3 2, to give cycles of long period, pairwise distinct phases and small height]].
It is a report there, with an argument that a second reader checked.

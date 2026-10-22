---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/local_jets
title: Local Taylor certificates and their limitation
desc: |
  An exact beta-dependent Taylor criterion selects an omitted prime
  power in the actual conductor quotient. Controls include omitted
  torsion factors, lifting, coalescing roots, and an attained twin.
  The criterion alone does not force a certificate.
tags: []
sources: []
created: 2026-10-20T19:33:33Z
updated: 2026-10-20T19:33:33Z
---

# Local Taylor certificates and their limitation

**Standing.** Author-recorded derivation by Plasma AI. This is a
sufficient local criterion, not an all-word omission theorem.

For any positive word \(w\), put \(d=\gcd(K,A)\), \(k=K/d\),
\(a=A/d\), and \(q=2^a/3^k\). Define
\[
 C_b=\sum_{j<k}3^{k-1-j}2^{E_{bk+j}-ba},\qquad
 F_w(Z)=\sum_{b<d}C_bZ^b.
\]
These coefficients are dyadic rationals, and grouping the original
numerator gives the exact identity
\[
                     \rho(w)=3^{K-k}F_w(q).                \tag{1}
\]
Equal-cell blocks give the integral coefficients used by the
[periodic residual selector](periodic_residual.md). Equation (1)
also allows arbitrary words whose block sums are unequal.

For \(p\mid\Delta\), necessarily \(p\ge5\), put
\[
 e=v_p(\Delta),\quad h=\operatorname{ord}_p(q),\quad
 c=v_p(2^{ah}-3^{kh}).
\]
Then \(h\mid d,\ h\mid p-1\), and the binomial lifting identity gives
\[
 e=c+v_p(d),\qquad
 \operatorname{ord}_{p^e}(q)=h p^{v_p(d)}.                 \tag{2}
\]
There is a unique \(h\)-th root of unity \(\zeta\in\mathbb Z_p\)
congruent to \(q\) modulo \(p\). Its digit-by-digit lift is unique
because \(h\zeta^{h-1}\) is a unit.
Factoring \(q^h-\zeta^h\) shows \(v_p(q-\zeta)=c\).

With Hasse derivatives, set
\[
 t_j=v_p(F_w^{[j]}(\zeta))+jc,\qquad 0\le j<d.
\]
If the minimum \(s\) of these weights is unique, the exact Taylor
expansion proves \(v_p(\rho)=s\). If also \(s<e\), select
\[
 p^{s+1}\mid\Delta,\qquad p^{s+1}\nmid\rho,\qquad
 g\le|\Delta|/p^{e-s}.                                   \tag{3}
\]
Zero has valuation infinity. Computations modulo \(p^{e+1}\)
certify weights below \(e\); a zero at that precision gives a
lower bound, never an upper bound. Tied minimum terms may cancel,
so the unique-minimum rule makes no assertion in that case.

The prime and congruence ideals are those of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|whole-conductor
quotient]], not an arbitrarily chosen torsion component.
For several selected primes their deficits multiply in (3).
Every unselected prime retains its full exponent in \(|\Delta|\).

## Same-cell, lifting, and sign controls

At \((K,A)=(6,10)\), \(\Delta=295=5\cdot59\) and \(q=32/27\).

| Word | \(F_w(Z)\) | \(\rho\) | \(g\) |
| --- | --- | ---: | ---: |
| \((1,1,1,2,1,4)\) | \(19+(29/4)Z\) | 745 | 5 |
| \((1,1,2,1,1,4)\) | \(19+(19/2)Z\) | 817 | 1 |
| \((1,2,2,1,2,2)\) | \(23+23Z\) | 1357 | 59 |

At 59, the first word has \(F(-1)=47/4\), a unit, and
selects 59. The second selects both primes. The third, a repeated
word control, saturates 59 and selects 5. It is therefore false to
discard the \(z=-1\) component. The orders of \(2,3,t,z\)
at 59 are \(58,29,29,2\), where \(t=4/3\) and \(z=q\).

At \((4,8)\), the word \((1,1,1,5)\) has
\(\Delta=175=5^2\cdot7,\ \rho=65,\ g=5\).
Here \(q=4/3\), \(h=4,c=2\), and the lifted root is
\(\zeta=68\bmod125\). The Taylor weights are \(1,2,4,6\),
so the selected power is 25, not 5. The order of \(q\bmod25\)
is 4, and those of 2 and 3 are both 20.
This is a boundary control at \(A=2K\).

For coalescing torsion at \((15,25)\), two primitive words are
\[
 \begin{split}
 w_0&=(2,2,1,1,2,2,1,2,2,1,2,2,1,2,2),\\
 w_1&=(1,2,3,1,1,2,1,2,2,1,2,2,1,2,2).
 \end{split}
\]
They have \(\Delta=19205525\), with \(v_5(\Delta)=2\).
Their coefficient lists are respectively
\[
 (37,23,23,23,23),\qquad(23,38,23,23,23),
\]
and their numerators are \(95785589\) and \(97793255\).
The 5-adic numerator valuations are 0 and 1. The Taylor weights
are respectively \(0,2,3,4,4\) and \(1,2,3,4,4\), selecting
5 and 25. Here \(5\mid d\), and \(q=16\bmod25\) has order 5.

The attained twin word \((1,1,1,2,1,1,4)\) has
\[
 (K,A)=(7,11),\quad \Delta=-139,\quad
 \rho=2363=17\cdot139.
\]
It describes the positive \(3x-1\) odd cycle through
\(17,25,37,55,41,61,91\). The local rule selects nothing.
Its \(3x+1\) fixed point is \(-17\).

## Post-mortem

The criterion distinguishes numerators and gives an exact prime-power
consumer. It does not force a unique minimum.
At \(d=1\), \(F_w=\rho(w)\) is constant, so the apparent
coefficient reduction is just the original divisibility test.
The conductor's two-log valuation budget cannot supply the missing
numerator estimate.

The [periodic residual construction](periodic_residual.md) adds a
literal annihilator and a controlled residual on a large conductor
divisor. The [terminal-block transfer](terminal_block_transfer.md)
instead constructs a smaller integer divisible by the original gcd,
including specified coprime completed cells. These are additional
structural inputs; their success is not a consequence of (2) alone.

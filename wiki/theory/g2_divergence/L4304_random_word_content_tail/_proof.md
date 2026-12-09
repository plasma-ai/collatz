---
name: theory/g2_divergence/L4304_random_word_content_tail/_proof
title: Proof of L4304
desc: |
  Complete author argument for L4304, with its scope and controls.
tags: []
sources: []
created: 2026-10-26T14:51:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L4304

***

**Verification.** Author-recorded; no independent review is claimed.


For a length-$k$ word $v$, direct affine induction gives
$0\le E_v<3^k$. One bound making the induction explicit is that every
word deposit is at most $3^k-1$: an odd branch multiplies the deposit
by three, while a zero branch adds $2^k$ at the next step, still below
$3^{k+1}$. Fix an odd count $j$. The residue

\[
z\equiv-3^{-j}E_v\pmod {2^k}
\]

is the unique shifted source class realizing $v$. The inverse branch
induction proves the bijection between words and parity cylinders.
(This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
Thus $v\mapsto E_v\bmod 2^k$ is injective among words with count $j$;
in particular their integer deposits are distinct.

Fix any prefix $p$ and any odd integer $q>3^k$. Concatenation gives

\[
E_{pv}=3^jE_p+2^{|p|}E_v.
\]

For each $j$, the congruence $q\mid E_{pv}$ prescribes one residue of
$E_v$ modulo $q$. Its deposit interval has length less than $q$, so
there is at most one eligible suffix of that count. A prescribed suffix
has probability at most $\theta^k$, even after the prefix is fixed.
Summing over its $k+1$ possible counts proves

\[
\Pr(q\mid E_{pv}\mid p)\le(k+1)\theta^k. \tag{1}
\]

No primality or equidistribution hypothesis on $q$ enters this argument.

## The divisor union

For a word of length $n$ containing a one, its content is odd, prime to
three, and divides one of the $n$ nonzero integers
$|3^o-2^n|<3^n$, $1\le o\le n$. For every $\delta>0$,

\[
\tau(N)\le C_\delta N^\delta.
\]

Indeed, for primes $p\ge2^{1/\delta}$,
$e+1\le2^e\le p^{\delta e}$; for each of the finitely many smaller
primes the supremum of $(e+1)/p^{\delta e}$ is finite. Multiply these
bounds. Thus the total list of possible divisors has at most
$nC_\delta3^{\delta n}$ members.

Take $0<\epsilon<\log3$, set $a=-\log\theta>0$, and choose

\[
k=\left\lceil\frac{\epsilon n}{\log3}\right\rceil-1,
\qquad \delta=\frac{a\epsilon}{2(\log3)^2}.
\]

For sufficiently large $n$, $0\le k<n$ and
$3^k<e^{\epsilon n}$. If $g_W\ge e^{\epsilon n}$, its value is
one of the deterministic candidate divisors $q\ge e^{\epsilon n}$.
Each is eligible for (1) on the last $k$ bits. Union over this list
and average over the earlier prefix to obtain

\[
\Pr(O_W\ge1,\log g_W\ge\epsilon n)
\le nC_\delta3^{\delta n}(k+1)\theta^k
\le C_\epsilon n^2
 \exp\left(-\frac{a\epsilon}{2\log3}n\right). \tag{2}
\]

Constants absorb the finitely many smaller $n$. For $\epsilon\ge\log3$
the event is empty. Independence is only used for the probability of a
prescribed suffix, so the estimate is uniform over nonidentically
distributed bits satisfying the stated bound.

## Every window on one tape

Fix $0<\epsilon<\log3$. A window ending at $s$ with length
less than $\epsilon s/(2\log3)$ has $\log g<\epsilon s/2$
deterministically. For every longer window, the event
$\log g\ge\epsilon s$ implies $\log g\ge\epsilon |w|$.
Equation (2), unioned over the at most $s$ left endpoints, has a
summable bound polynomial in $s$ times $e^{-c_\epsilon s}$.
Borel--Cantelli and a countable sequence $\epsilon\downarrow0$ prove
the uniform $o(s)$ conclusion. Overlapping windows need not be independent.

## Controls and scope

For multiplier $p=5$, or signed zero deposit $\sigma=-1$ with $p=3$,
the deposit lies in a signed interval of length less than $p^k$.
Fixed-count injectivity holds because $p$ is odd. Replacing $3$ by
$p$ in the proof gives the same conclusions. An ordinary $5x+1$
orbit additionally requires the shifted lattice $z=3x+1\equiv1\pmod3$;
no random formal tape is asserted to realize it.

This is an almost-sure result, not a deterministic estimate after formal
factor removal for arbitrary selectors or any specified integer orbit.
The finite evidence enumerates all suffixes through length twelve for
the three control maps and tests thirty-two conditional congruences.
Those finite checks support the local formulas; (2) is a written proof.

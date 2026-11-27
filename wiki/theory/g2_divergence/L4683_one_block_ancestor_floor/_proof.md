---
name: theory/g2_divergence/L4683_one_block_ancestor_floor/_proof
title: Complete one-block predecessor price test proof
desc: Ternary discrete-log lifting tests every even exponent for a cheaper ancestor with one consecutive odd block.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# Complete one-block predecessor price test proof

***

Let $v\ge1$ and $k_0=v_3(v+1)$. For $1\le k\le k_0$ put

$$
u_k=2^k(v+1)/3^k-1.
$$

This is a positive integer, and its first $k$ steps are odd and end
at $v$. Conversely the affine formula for consecutive odd steps
forces this form for any such ancestor. Division by three preserves
the binary valuation, so

$$
d(u_k)=d(v)+k,\qquad J(u_k)=J(v)\frac{2^k}{3^{9k}}.
$$

Thus the cheapest is $k=k_0$. This proves the test for $e=0$.
For $e\ge1$, take $v=2^ex$, which reaches $x$ by exactly the
specified even steps. Now $v$ is even, $d(u_k)=k$, and a cheaper
ancestor obeys

$$
2^k\le u_k+1\le J(u_k)<B\le2^L,
$$

so $k<L$. Moreover

$$
2^ex+1=(3/2)^k(u_k+1)<3^L.
$$

Since this is an integer, $2^ex\le3^L-2$, proving the stated bound
on $e$; a bound below one leaves no positive exponent.

If $3\mid x$ the required ternary congruence is impossible.
Otherwise $2$ generates the units modulo $3^k$. For completeness,
its order at $k=1$ is two. If $2^{2\cdot3^{k-1}}=1+a3^k$
with $3\nmid a$, cubing gives valuation exactly $k+1$ at the next
level. Induction gives order $2\cdot3^{k-1}$, the full unit count.
Hence the congruence has one class modulo that order. Its least
positive representative $e_k$ lifts by testing three classes;
$e_{k+1}\ge e_k$ because the next solution set is a subset of the
previous one. This includes a zero class, whose least positive
representative is the period itself.

For fixed $k$ and $e\ge1$ the formula

$$
J(u_k)=2^k\left(\frac{2^ex+1}{3^k}\right)^9
$$

strictly increases with $e$. Therefore, if any solution exponent
at that $k$ pays, the least positive one pays. The stated tests are
necessary and sufficient. One can stop at $k=L-1$, or earlier when
the least positive representative exceeds the bound. An implementation
continuing the latter rule also terminates: a bounded nondecreasing
sequence of representatives would stabilize at $e$, forcing the
positive integer $2^ex+1$ to be divisible by every power of three.

## Why a bounded number of odd blocks does not settle acquisition

In shifted coordinates $z=x+1$, a run of $k$ odd steps multiplies
$z$ by $(3/2)^k$. Ordinary integrality gives $k\le\log_2z$.
The literal inequality $3^5<2^8$ therefore implies

$$
z_{\rm end}^{\,5}\le z_{\rm start}^{\,8}.
$$

Positive even steps decrease $z$. Through at most $r$ odd runs,
$z_{\rm end}^{5^r}\le z_{\rm start}^{8^r}$. A paid original has
$z_{\rm start}<B$, so it cannot reach an arbitrarily large target
with fixed $r$. On a divergent input, a bounded-block ancestor floor
will consequently become automatic at late clocks. The meaningful
remaining source acquisition allows unbounded inverse-word complexity.

This is literal ternary arithmetic and ordinary integrality, not an
inverse-tree theorem for signed or quinary dynamics. Even the exact
one-block floor is only a necessary part of the global original
minimum. The finite tests in the linked research page are not tests
of every inverse word.

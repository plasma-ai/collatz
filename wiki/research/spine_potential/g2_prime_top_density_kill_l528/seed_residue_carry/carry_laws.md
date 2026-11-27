---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/carry_laws
title: Exact residue bits and actual-source normalization
desc: The compatible-source recurrence, complete positive and negative controls, and the polynomial real bound supplied by one divergent integer orbit.
tags: []
sources: []
created: 2026-10-27T08:58:52Z
updated: 2026-10-27T11:58:05Z
---

# Exact residue bits and actual-source normalization

***

These are author-recorded algebraic deductions for the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|seed-residue approach]].
They consume no unexamined conjugacy theorem.

## Bits, endpoint carries and stabilization

Use the branch `(a x+b)/2` on odd x and x/2 on even x, with a and b
odd. For a prescribed binary tape v_L set

$$
A_L=a^{o_L},\quad B_0=0,\quad
B_{L+1}=a^{v_L}B_L+bv_L2^L,\quad
r_L=-A_L^{-1}B_L\pmod{2^L},\quad0\le r_L<2^L.
$$

Let `C_L=(A_L r_L+B_L)/2^L`. The two lifts of r_L have endpoint
carries C_L and C_L+A_L, of opposite parity. Thus, exactly,

$$
\epsilon_L=(C_L+v_L)\bmod2,\qquad
r_{L+1}=r_L+\epsilon_L2^L,
$$

$$C_{L+1}=
\frac{a^{v_L}(C_L+\epsilon_L A_L)+bv_L}{2}.
$$

This proves existence and uniqueness of the compatible two-adic source.
The residues stabilize if and only if that source is one ordinary
nonnegative integer n. In that case, once 2^L>n, r_L=n and C_L is the
Lth actual orbit state. A finite plateau is likewise a genuine finite
integer trajectory, but does not establish an infinite realization.

For an ordinary negative source n, once 2^L>|n| one instead has
`r_L=2^L+n` and `C_L=x_L+a^(o_L)`. In particular the negative sources
paired with positive signed cycles do not stabilize as nonnegative
residues. The same recurrence holds for (a,b)=(3,1),(3,-1),(5,1).

If a following block w has length ell and least local residue rho, the
original-source block is

$$
\beta=a^{-o_k}(\rho-C_k)\pmod{2^\ell},\qquad
r_{k+\ell}=r_k+2^k\beta.
$$

This is the exact carry across a long plateau; a count of newly set bits
on changing finite lifts does not replace it.

## The normalized quantity and its limit distinction

For the main map put `P_L=3^(o_L)/2^L`, `S_L=B_L/3^(o_L)` and

$$\Theta_L=\log_2\frac{r_L+S_L}{1+S_L}.$$

After stabilization at a positive n, S_L is nondecreasing and
`0<=Theta_L<=log_2 n`; Theta_L is nonincreasing. In contrast the
unnormalized `log_2(n+S_L)` need not be bounded. For source 1, at L=2m,

$$P_{2m}=(3/4)^m,\qquad S_{2m}=(4/3)^m-1,$$

so the unnormalized logarithm equals `m log_2(4/3)` and Theta is zero.

On a tape with infinitely many odd bits, unbounded r_L is equivalent
to `limsup_L Theta_L=+infinity`, not to a limit along all L or along
shallow anchors. Indeed

$$\frac{S_L}{2^L}=\sum_{t<L}\frac{v_t2^{t-L}}{3^{o_{t+1}}}
\longrightarrow0.$$

Split the sum into a finite old part and a tail with arbitrarily large
odd count. At each new bit, `r_(L+1)>=2^L`, giving the claimed
unbounded subsequence. Bounded residues stabilize and give the converse
once they are positive.

There are compatible tapes with unbounded residues and cofinally tiny
Theta. Every finite word has a positive completion reaching 1: if its
coefficients are A=3^O and B, choose arbitrarily large E satisfying
`2^(L+E)=B modulo A`, and start at `(2^(L+E)-B)/A`. When O>0, B
is a ternary unit and two generates the units modulo 3^O; the latter
follows inductively from `v_3(2^(2*3^k)-1)=k+1`. The O=0 case is
immediate. Continue the 10 cycle until Theta<1/j, flip a later bit to
force a new source bit, and repeat. The compatible limit has the stated
behavior. At each selected completion the actual endpoint of its positive finite
realizer N is 1, so `P_L(1+S_L)<=P_L(N+S_L)=1`. Thus the resulting
tape fails formal DIV*, namely divergence of P_L(1+S_L), and does not
settle the divergence-conditioned gap. Pure multiplier divergence is a
separate condition.

## What a divergent ordinary source does supply

For one positive integer source the exact identity is

$$\frac{n+S_L}{n}
=\prod_{\substack{t<L\\x_t\text{ odd}}}
\left(1+\frac{1}{3x_t}\right). \tag{1}$$

It follows by comparing `x_L/P_L=n+S_L` across each branch. In a
divergent orbit all states are distinct, and after the first odd step
none is divisible by three. Ranking those later odd states among
`1,5,7,11,...` gives a reciprocal sum at most
`1+(1/3)H_(k-1)` for k such states. The possibly exceptional first odd
state contributes at most one more. Since `log(1+u)<=u`, (1) gives the
absolute constant C=3 such that

$$n+S_L\le Cn\max(1,o_L)^{1/9}. \tag{2}$$

Consequently
`log_2 x_L=o_L log_2(3)-L+O_n(log(L+1))` and
`liminf o_L/L>=log_3(2)` on a divergent orbit. Neither a strict
density gap nor convergence of S_L follows. Summability of the odd
reciprocals would supply real convergence, but is unproved here and is
not used by the carry forms. The complete explicit bound and its geometric-window density consequence
are filed in
[[theory/g2_divergence/L4702_distinct_orbit_good_windows/_index|L4702]].
Distinct-state packing has a five-map analogue, so it is an integrality
input rather than the missing ternary separator.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/variable_forms|actual-carry series]]
uses (1)--(2) without presuming real convergence. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|finite controls]]
retain sources 1, 3, 27, (4^8-1)/3 and 2^30 through their complete
positive histories, as well as signed and quinary trajectories. Quinary
histories remain finite data. For odd-run comparisons, the natural
coordinates are x+1, x-1 and 3x+1 respectively; they are not
interchangeable.

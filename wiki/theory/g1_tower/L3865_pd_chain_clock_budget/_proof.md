---
name: theory/g1_tower/L3865_pd_chain_clock_budget/_proof
desc: The complete stretch toll, pd geometry and a telescoping depth sum give the cheap-price forcing inequality.
tags: []
sources: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:10:00Z
---

# theory/g1_tower/L3865_pd_chain_clock_budget/_proof

## Complete original stretch

Use y=x+1. At the start of a maximal odd run, y=2^d u with u odd.
After its d odd shortcut letters, y=3^d u is odd. The stretch to the next
selected anchor has G letters, o odd and e=G-o even. Its first and last
letters are even. For a letter in position t starting at zero, an odd
letter multiplies the carry by three; an even letter adds 2^t. Therefore

    2^(G+d')v=3^(d+o)u+A,
    A=sum_(even t)2^t 3^(number of odd letters after t).

The first summand is odd and every later summand is even, so A is positive
odd. Number the even letters j=0,...,e-1 and write a_j for the number of
odd letters before the j-th one. The corresponding term is
3^o 2^j(2/3)^a_j. Hence

    0<A<=3^o(2^e-1)<3^o 2^(G-o).                              (1)

No shallow letter has been discarded. The banks u and v belong to the
same positive integer orbit.

## Local luck

L1453's geometric fragment gives 3d'>2G on consecutive sufficiently late
pd anchors. With k=G+d', D=d+o and alpha=log2(3), (1) gives

    lambda=k-log2 A>d'-(alpha-1)G.

The ratio [d'-(alpha-1)G]/(d'+G) is decreasing in G/d'. Its value at
G/d'=3/2 is delta=1-3alpha/5. Thus lambda>delta k>0, and A<2^k.
The latter identifies A as the least positive residue of -3^D u modulo
2^k; the quotient is the same odd v. A useful exact finite check is
A^5<3^(3k), which is equivalent to lambda>delta k.

## Exact phase budget

For n consecutive selected rows,

    sum D_i=sum(d_i+o_i)
           =sum(G_i+d_(i+1))+d_0-d_n-sum(G_i-o_i)
           =sum k_i+d_0-d_n-E_n.                            (2)

Subtracting the complete price (delta-c)k_i+epsilon*alpha*D_i from the
local luck and using (2) proves

    sum w_i>(c-epsilon*alpha)sum k_i-epsilon*alpha*d_0
              +epsilon*alpha*d_n+epsilon*alpha*E_n.          (3)

If 0<c<delta and 0<epsilon<c/alpha, the first coefficient is positive.
On one H1 tail, d_i tends to infinity, k_i>=d_(i+1) and E_n>=0. Choose
the initial anchor once after any required clock cutoff. The partial sum
in (3) then tends to infinity from that fixed original bank.

If a finite nonnegative function W on recognized states (u,d) satisfied
W(u_i,d_i)>=w_i+W(u_(i+1),d_(i+1)) for these same parameters, its
telescope would bound every partial sum by W(u_0,d_0), a contradiction.
The existence of W is an additional, unproved hypothesis. Concatenation
alone gives the Bellman inequality for an infinite-valued supremum and
does not prove this hypothesis.

## Controls and scope

The phase telescope (2) is combinatorial and holds in the negative-toll and
multiplier-five charts with their own exact signed carries. Positive toll
and multiplier three are used in (1) and the positive coefficient delta.
For multiplier five, 1-3log2(5)/5 is negative. Negative toll changes the
least-residue operation and supplies no positive-luck assertion by this
proof. The control cycle with zero chart bank is outside the positive-bank
formulation. No rank, support or accumulated-reset theorem is asserted.

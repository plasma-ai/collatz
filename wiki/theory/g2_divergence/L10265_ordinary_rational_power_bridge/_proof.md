---
name: theory/g2_divergence/L10265_ordinary_rational_power_bridge/_proof
title: Proof of L10265
desc: |
  Complete author argument, original-source accounting and scope limits.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L10265

***

**Standing.** Author-recorded proof, without independent review or Lean
verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/evidence/_index|The finite checks]] support the
stated identities and examples, not an infinite exclusion.


The shortcut is x/2 for even x and (3x+1)/2 for odd x. A fixed parity
block of length L and weight k has affine map (3^k x+c)/2^L. Its
ordinary starting residue is uniquely determined modulo 2^L. We use the
following labels, so e denotes a block label rather than its first parity bit.

| Blocks e=0 / e=1 | p | q | c_0 | c_1 | Delta | h=p-q |
| --- | --- | --- | --- | --- | --- | --- |
| 110 / 101 | 9 | 8 | 5 | 7 | 2 | 1 |
| 1110110 / 1101110 | 243 | 128 | 251 | 287 | 36 | 115 |
| 11110111000 / 11110110100 | 2187 | 2048 | 2363 | 2491 | 128 | 139 |

These constants follow by composing the literal shortcut steps. No external
power-distribution theorem is used.

## From an ordinary source to a power orbit

Write qX_(i+1)=pX_i+c_(e_i), W_i=hX_i+c_0 and V_i=W_i/Delta.
Then

    qV_(i+1)=pV_i+h e_i.

When V_i and V_(i+1) are integral, reduction modulo q gives V_i=-e_i
modulo q, since h=p-q and gcd(p,q)=1. Thus s_i=(V_i+e_i)/q is an
integer and

    q s_(i+1)-p s_i=e_(i+1)-e_i.                       (1)

The required integrality is actual ordinary information. For 110/101, X_i
is odd and V_i=(X_i+5)/2 is integral at every macro. For the second
language the two starting residues 39,91 modulo128 are both 3 modulo4,
so 4 divides W_i. The next W is divisible by 9 from the recurrence for W;
hence 36 divides W from macro 1 onward. For the third language the residues
2031,1647 modulo2048 are both 111 modulo128, and
139*111+2363=0 modulo128. Thus V_i is integral at every macro there.
A finite check of s_i requires the next macro's integrality; a final
unextended parity cylinder is not silently used for it.

Put theta=p/q, r=q/p. Summing (1) shows the limit
xi=lim s_i r^i exists, and for phi_i=xi theta^i-s_i,

    phi_i=(1/p)[-e_i+(1-r) sum_(j>=1) r^(j-1)e_(i+j)].  (2)

For a positive ordinary source the expanding affine macro maps give a
positive exponential leading coefficient, so xi>0. Equation (2) puts
phi_i in [0,1/p] when e_i=0 and [-1/p,0] when e_i=1.

The ordinary reconstruction formula is

    X_i=[Delta(qs_i-e_i)-c_0]/h.                       (3)

For the second and third languages its integrality is respectively
s_i=17+62e_i modulo115 and s_i=15e_i modulo139. Direct modular
substitution proves these constants. From (1), s_i-q^(-1)e_i modulo h
is invariant, so one initial coset condition suffices. There is no coset
restriction when h=1.

## Converse, including zero and endpoint cases

Suppose xi>0 and ||xi theta^i||<=1/p for every i>=0. Since 1/p<1/2,
the nearest integer s_i is unique. Define phi_i=xi theta^i-s_i and

    k_i=q s_(i+1)-p s_i=p phi_i-q phi_(i+1).

It is an integer of absolute value less than 2, hence belongs to {-1,0,1}.
If phi_i=0 then |k_i|<=q/p<1; thus k_i=0 and phi_(i+1)=0.
Iteration forces q^j to divide s_i for every j, giving s_i=0 and xi=0,
a contradiction. If phi_i=1/p, the same bounds force k_i=1 and
phi_(i+1)=0; the negative endpoint is symmetric. All errors are therefore
nonzero and strictly inside their sign intervals.

A positive phi_i permits only k_i=0 or 1. The first preserves its sign
and the second changes it to negative, as follows from
q phi_(i+1)=p phi_i-k_i. The negative case is symmetric. Thus setting
e_i=1 exactly when phi_i<0 gives k_i=e_(i+1)-e_i and proves (1).
Impose the appropriate initial coset and use (3); its integrality
propagates. The resulting X_i obey the required macro maps.

The affine congruence for each block has a unique starting residue modulo q.
Conversely that residue enforces the literal parity block: successive parity
conditions determine one bit of the starting residue at each step, with an
odd coefficient at every stage. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Hence all intermediate shortcut states are
ordinary integers of the designated block, not merely rational macro states.
Formula (3) gives X_i tending to positive infinity. A nonpositive integer
stays nonpositive under either shortcut branch, so all earlier X_i were
positive as well. This proves the ordinary-source converse.

For the second language the forward map begins after one macro; its tail
is still an infinite concatenation. Conversely any power orbit in its
stated coset constructs such a concatenation starting immediately. Thus
existence, and consequently exclusion, correspond exactly.

For the first language h=1 removes the additional coset. Negative xi reduces
to positive xi by norm symmetry, giving precisely the equivalence with M98.
The excluded xi=0 case contains the signed ordinary cycle phases X=-5,-7;
X=-17 is a zero-shadow cycle in the third language. No signed cycle is
excluded by the claim.

## Relation to L528

Every positive macro expands by p/q>1 with a positive additive term. The
finitely many intermediate phases then tend to infinity too. The maximum
run of odd bits, including block junctions, is respectively 3,3,4. For an
ordinary shortcut orbit the number of consecutive odd steps beginning at x
is v2(x+1), since each such step removes one factor of 2 from x+1.
Thus the shifted depths d_t=v2(x_t+1) are bounded.

For any t, a maximizer T>=t of 3d_s-2s exists because the depths are
bounded. At that T, 3d_(T+j)<=3d_T+2j for every j>=0, exactly the
present-dominated condition. Such cuts occur arbitrarily far out. Therefore
an infinite positive source in any language would violate
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's exclusion of divergent sources with cofinal bounded-depth present-dominated cuts]].

This is a one-way implication from L528 to the language exclusions. It does
not establish a converse, strict weakness, a named-conjecture identity, or an
exclusion for any ratio. The formal error arcs have width 2/p, a fact that
must be retained when comparing with any external short-arc theorem.

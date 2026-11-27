---
name: theory/g1_tower/L3848_matched_subtotal_prices/_proof
desc: Proof and exact scope of L3848.
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:30:00Z
---

# theory/g1_tower/L3848_matched_subtotal_prices/_proof

***

This is the author proof of [[theory/g1_tower/L3848_matched_subtotal_prices/_index|L3848]].
Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|finite checks]] support the explicit instances;
they do not certify the cofinal bound. The notation and target inequality
(G) are stated in the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|complete consumer sketch]].

All logarithms are base two. For a nonzero integer n, out(n) removes
all factors of 2 and 3 from |n|. Include the negative endpoint in every
integer zero relation, divide all coordinates by their full gcd, and put
H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
All local three-coordinate relations used by an upper premise are nonzero.
The statements below are algebraic; no asymptotic estimate is inferred
from a finite check.

A positive primitive strict row means

    z=2^N u=t_0+...+t_m,
    t_0=3^p0 C_0, t_i=2^bi 3^pi C_i,
    0=b_1<...<b_m<N, p_0>...>p_m=0,

where C_i and u are positive and prime to six. Put
P_i=sum_(r<i)t_r=2^bi 3^p_(i-1) u_i for i<=m,
P_(m+1)=z, b_(m+1)=N, p_m=0 and u_(m+1)=u.
These prefix valuations follow by subtracting the remaining tolls from
the endpoint and using the unique least dyadic and ternary valuations.

Notation for a binary tree T whose leaves are the m+1 terms of the displayed strict row:

- each node x has sum s_x and o_x=out(s_x);
- for a non-root node x with sibling y,
  **unm(x)=log(o_x/gcd(o_x,o_y))** is its *unmatched outside height*;
- the *source path* is the chain of nodes containing t_0;
- J_T, S_T and G_T are as in L3842.

### Theorem MD (matched-divisor identity; exact, any signs)

For every binary tree on nonzero integer leaves with all subtotals nonzero,

    J_T = U_T - L_match,
    U_T = sum_(proper internal v) unm(v),
    L_match = sum_(leaves i) log gcd(out(t_i), o_sib(i)) <= L = sum_i log out(t_i).

*Proof.* By definition, J_T=V_T-L, where
V_T=sum_internal log(o_a o_b/out(g)^2). This is algebraic, because
out(gcd(a,b))=gcd(out a,out b). For each prime p not 2 or 3,
|x-y|=(x-y)^++(y-x)^+. Every non-root node is a child exactly once, so
V_T=sum_(non-root x) unm(x). Separating leaves from internal nodes gives the
claim. ∎

*Meaning.* A small J_T requires the total unmatched proper-subtotal
height U_T to be small after the leaf allowance L_match is added.
It does not require each subtotal's outside part to divide its sibling.

### Lemma AP (ancestral payment; exact, any signs)

Let x be a non-root node with ancestors x=x_0,...,x_r=root. Then

    log( o_x / gcd(o_x, o_root) ) <= sum_(i<r) unm(x_i).

*Proof.* For each prime p not 2 or 3,
v_p(s_(x_(i+1)))>=min(v_p(s_(x_i)),v_p(s_(sib x_i))). Hence
v_p(s_(x_i))-v_p(s_(x_(i+1)))<=(v_p(s_(x_i))-v_p(s_(sib x_i)))^+. Telescope
from i=0 to r-1. ∎

*Consequence.* Every outside-prime valuation lost between an intermediate
subtotal and the endpoint is paid along that subtotal's ancestral path.
This statement does not prohibit an improvement of a different complete
consumer.
Along the source path y_0=t_0, y_1, ..., y_r=root, the payments are at least
the total descent sum_i log(o_(y_i)/gcd(o_(y_i),o_(y_(i+1)))).

### Proposition PS (structure of positive strict trees; exact)

Let T be any binary tree on the leaves of the displayed strict row, with nonconsecutive subsets
allowed.

- **(a)** Every internal node w that does not contain t_0 has no valuation
  carry: v_2(s_w)=min, v_3(s_w)=min. Its complete primitive functional is
  Phi_w=-log(out(a'_w)out(b'_w))<=0.
- **(b)** Let v be a proper internal node containing t_0, let J=J(v) be its
  least omitted toll index, and let p_min(v) be its least phase. Then
  v_2(s_v)=b_J and o_v>=u_J*3^(p_(J-1)-p_min(v)), with equality if and
  only if s_v=P_J.
- **(c)** Every internal w not containing t_0, with least and greatest
  indices i_1<i_s, satisfies
  o_w>=max(2^(b_(i_s)-b_(i_1))C_(i_s), 3^(p_(i_1)-p_(i_s))C_(i_1)).

*Proof.*

- (a) The children are disjoint toll subsets. Their least dyadic exponents
  differ, because the b_i are distinct among tolls, and their least phases
  differ. So s'_w is prime to six and is the largest coordinate. The value
  of Phi follows.
- (b) The valuation is L3842's. Next, s_v>=P_J, since v contains t_0..t_(J-1)
  and every term is positive. Also P_J=2^(b_J)3^(p_(J-1))u_J and
  s_v=2^(b_J)3^(p_min)o_v.
- (c) s_w is at least each of its terms, and s_w=2^(b_(i_1))3^(p_(i_s))o_w. ∎

So the luck of a positive tree, its nonnegative node functionals, sits only
on the source path. Off the path, the held premise is not even needed. The
consumer (TU) of L3842 sharpens to

    Phi_full <= sum_(internal path v)(eps log H_v + C(eps)) + J_T,        (TU')

which replaces S_T by the summed path heights alone.

### Theorem F (whole-tree price floor)

For every binary tree T on a primitive positive strict row of the displayed form,

    J_T >= Path_T + Off_T - Gamma_T - L_match >= Path_T + Off_T - Gamma_T - L,

where alpha=log2(3) and:

- Path_T=sum_(proper path v)[log u_(J(v))+alpha(p_(J(v)-1)-p_min(v))];
- Off_T=sum_(proper internal w not containing t_0)
  max(b_(i_s)-b_(i_1)+log C_(i_s), alpha(p_(i_1)-p_(i_s))+log C_(i_1));
- Gamma_T=sum_(proper internal v) log gcd(o_v,o_sib(v)) is the
  **internal matched divisor mass**.

*Proof.* Apply MD, write unm(v)=log o_v-log gcd(o_v,o_sib v), and use
PS(b),(c). ∎

## Scope of the floor

The expressions J and the matched-divisor identity remain algebraic for
signed trees, but identifying J with a norm transport loss additionally
requires the signed maximum-height correction of L3842. In positive
trees, discarding negative node values gives a valid but weaker upper
consumer. L3849 evaluates those values exactly. Therefore the displayed
floor does not imply that every useful consumer must pay the repeated
off-path span cost. Nor does it prohibit a non-prefix source path or a
fully paid signed improvement. The explicit witnesses in L3849 and
L3851 distinguish these conclusions.

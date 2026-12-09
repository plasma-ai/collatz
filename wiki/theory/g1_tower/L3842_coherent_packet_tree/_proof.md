---
name: theory/g1_tower/L3842_coherent_packet_tree/_proof
desc: Proof, finite scope and open application of L3842.
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g1_tower/L3842_coherent_packet_tree/_proof

***

All logarithms are base two. For q=3 (or q=5 where explicitly
stated), out_q(n) removes every factor of 2 and q from |n|. For nonzero
integer inputs x_i of nonzero sum z, include -z, divide by the full gcd g,
and set H=max |x_i/g| including the endpoint, W=product out_q(x_i/g)
including the endpoint, R=H/W and Phi=log R. Nondegenerate means that
the full zero relation has no nonempty proper zero subsum.

The conditional upper-bound consequences use the fixed-dimensional
arithmetic premise consumed by [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]],
at that premise's existing standing: for every fixed nondegenerate
coordinate dimension and epsilon>0, Phi<=epsilon log H+C_dimension(epsilon).
Constants are fixed before the asymptotic limit. This page does not prove
a dimension-uniform version or independently audit that premise.

## Caterpillar: positive identity and signed correction

For a primitive positive strict row put P_k=t_0+...+t_(k-1),
P_(m+1)=z, b_(m+1)=N, and u_k=out(P_k). The unique least phase gives
v3(P_k)=p_(k-1). Subtracting the omitted tolls from z gives v2(P_k)=b_k.
In particular u_1=C_0. Node k is exactly

    3^ek u_k+C_k=2^Delta_k u_(k+1),
    e_k=p_(k-1)-p_k>0, Delta_k=b_(k+1)-b_k>0.

With g_k=gcd(u_k,C_k), its full primitive functional is

    Phi_k=Delta_k-log u_k-log C_k+2 log g_k.

Since Phi_full=N-sum_(i=0..m)log C_i, summing proves

    Phi_full=sum Phi_k+J_prefix,
    J_prefix=sum_(k=2..m)log u_k-2 sum log g_k.            (P)

This proves the positive prefix accounting identity. Dropping the gcd refund is a
valid but sometimes costly upper relaxation.

The fixed-dimension consumer needs only J_prefix<=o(N) and
sum log H_k=O(N), not that *all* intermediate outside heights sum to o(N).
The final log u_(m+1) need only be O(N), already implied by log H=O(N).
An easy sufficient condition is sum_(k=2..m)log u_k=o(N), since

    sum log H_k <= N+sum_(k=2..m+1)log u_k.

For mixed signed strict rows, retaining the endpoint's later dyadic
valuation, define

    eta_full=max(|z|,|t_0|,...,|t_m|)/|z|,
    eta_k=max(|P_k|,|t_k|,|P_(k+1)|)/|P_(k+1)|.

Multiplying the complete primitive ratios gives the repaired identity

    Phi_full=sum Phi_k+J_prefix
              +log eta_full-sum log eta_k.               (PS)

Here the refund uses the outside part of the actual node gcd.

**Counterexample to deleting that correction:** 32=27-3+8 is a strict
signed row with phases (3,1,0), toll clocks (0,3), and endpoint clock 5.
Its node ratios are 9 and 4, the full ratio 32, and J_prefix=0. The omitted
correction is log(8/9).

For the actual negative-toll cycle starting at x=5, two periods in y=x-1
give 64=81-9-8 after full normalization. The global and accumulated node
height corrections agree, so (P) happens to hold. But each individual
node height is 9, whereas the positive formula 2^Delta u_next is 8.
The negative-toll upper consumer therefore needs the actual summed heights or
(PS); it cannot be used verbatim. No negative-cycle exclusion follows.

## A coherent tree changes the intermediate price

**Tree theorem, proved:** let a primitive positive strict row be the leaves
of any binary sum tree, allowing nonconsecutive original subsets. At internal
node v write the child sums a_v,b_v, their sum s_v, and g_v=gcd(a_v,b_v).
Use each entire primitive triple (a_v,b_v,-s_v), and define

    J_T=sum_(proper internal v)log out(s_v)
        -2 sum_(internal v)log out(g_v),
    S_T=sum_v log H_v,  G_T=sum_v log out(g_v).

Exactly

    Phi_full=sum_v Phi_v+J_T,                            (T1)
    S_T=log H_full+J_T+G_T.                              (T2)

Every node retains its original leaf support, disjoint from its sibling;
every leaf occurs once at the root. There is no new bank or new source.

For three, each subset has a unique least phase, so
v3(s_v)=min(v3(a_v),v3(b_v)). For two, a subset without the source has the
valuation of its least-indexed toll. A proper source-containing subset has
valuation b_J, where J is its first omitted toll, by subtracting the
complement from z. Along the source-to-root path these valuations never
decrease; their excesses over child minima telescope from zero to N.
Other nodes have no dyadic excess. Thus

    product_v[g_v/out(g_v)]
      =product_(proper internal v)[s_v/out(s_v)].         (T3)

Multiplying the complete node ratios and using (T3) proves (T1).
Multiplying their primitive heights s_v/g_v proves (T2).

An alternative form exposes what must match. Put L=sum_i log C_i, including
the source, and

    V_T=sum_v log[out(a_v)out(b_v)/out(g_v)^2].

Then

    J_T=V_T-L.                                         (T4)

For every prime outside {2,3}, a summand is the absolute difference of the
two child valuations, times log of the prime. A small J_T therefore asks
for matching outside valuations of coherent packets after paying the
original coefficient allowance. It does not require every subtotal to be
small. No factorization is needed to check (T4).

The cost can be negative: for 40=27+3+10, group 27+3=30 first. The node
ratios are 2 and 4, the full ratio 8/5, and J_T=-log 5. Discarding the
node gcds can obscure the relevant quantity.

For a signed strict tree, add log eta_full-sum_v log eta_v to (T1), with
eta_v=max(|a_v|,|b_v|,|s_v|)/|s_v|. For reassigned rows that are not strict,
multiply complete ratios directly: (T3) must not be assumed.

**Conditional consumer, proved from the held three-coordinate premise:**

    Phi_full <= epsilon S_T+m C(epsilon)+J_T.             (TU)

Trees with S_T=O(N) and J_T<=o(N) on the same cofinal H1 prefixes would
contradict the positive margin. The corresponding weighted bound for each
fixed epsilon would also suffice, with limits taken in order. Existence of
such trees is **open**, not an independently confirmed K statement.

### Exact first test

Dynamic programming minimized 2^J_T by exact rational comparison over all
contiguous interval trees. All-subset split enumeration covered smaller
cases. Every selected tree is replayed and (T1), (T2), (T4) checked exactly.
The logarithms below are for presentation.

| Row | N | m | prefix J | minimum interval J | selected S |
| --- | ---: | ---: | ---: | ---: | ---: |
| deep | 9771 | 19 | 236269.64 | 42986.31 | 72796.74 |
| completed deep | 10290 | 20 | 252238.72 | 46255.56 | 77693.22 |
| CRT | 417 | 2 | 616.66 | 362.88 | 1472.00 |
| completed CRT | 1312 | 3 | 1308.79 | 1055.00 | 2367.00 |

All-subset trees on the first six deep stretches give J=4863.39 versus
55918.93 for the prefix tree, at N=3079. Three small actual positive
prefixes have minima 17.30, 28.36 and 17.40 bits. The geometric families
have minimum J=0. The five-cycle control passes the q=5 identities.

**Failure point:** these finite improvements supply no uniform J_T=o(N)
construction. They refute identifying *every* coherent cost with the
natural cascade's sum of state heights. The simultaneous bound in (TU)
remains missing, and optimizing J alone must not discard S_T.

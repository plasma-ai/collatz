---
name: theory/models_computation/tao_power_rate/L1172_permutation_tree_coherence/_proof
title: Exact tree partition and permutation-preserved early coherence
desc: Affine concatenation gives the tree partition, and a fractional moment plus exchangeability preserves coherence under every value-independent permutation average.
tags: []
sources: []
created: '2026-10-24T21:00:00Z'
updated: '2026-10-24T21:00:00Z'
---

# Exact tree partition and permutation-preserved early coherence

***

The independent letters have P(a=l)=2^(-l), l>=1. At ambient modulus
q=3^n define A_j=sum_(i<=j)a_i and
Y_k=sum_(j=1)^k 3^(j-1)2^(-A_j) mod q. Every permutation average
below uses a law independent of the values of the letters. Its law
may depend on the length and frequency. All statements are
author-recorded.

## Exact tree recursion and positive partition

For a block U let h_U be its total height and lambda_U=3^|U|2^(-h_U).
At a fixed ambient modulus q, the offset identity is

    Y(UV)=Y(U)+lambda_U Y(V).

For the average Z over swaps of the two children at every node,

    Z_(U,V)(eta)
      = [Z_U(eta) Z_V(eta lambda_U) + Z_V(eta) Z_U(eta lambda_V)]/2.  (5.1)

All internal permutations preserve the child heights, so the multipliers
in (5.1) are constant through those internal averages. This proves the recursion with the actual inherited frequencies. Independence and exchangeability imply

    Phi_n(xi,tau)=E[exp(i tau A_n) Z_n(xi;a)].

Let A,B denote the two actual products on the right of (5.1), and set

    kappa=|A+B|^2/[2(|A|^2+|B|^2)]

when the denominator is positive, and kappa=1 otherwise. Then

    |Z|^2=(kappa/2)(|A|^2+|B|^2).

Iterating this equality proves, for every fixed word,

    |Z_n(xi;a)|^2 = E_fair_orderings product_v kappa_v.         (5.2)

Each ordering choice selects the two child frequency arguments in (5.1).
The fair choices are independent; the charges are not. Every leaf has
modulus one. With L=sum_v -log kappa_v, allowing L=+infinity,

    V_n(xi):=E_a |Z_n|^2 = E exp(-L).

Since 0<=|Z_n|<=1, if U_n=E|Z_n| then U_n^2<=V_n<=U_n.
Existence of a positive exponential rate for U_n is consequently
equivalent to one for V_n, and to the following lower-tail statement
for some delta,c>0:

    P(L<=delta n)<=C exp(-cn), uniformly in primitive xi.      (TL)

Both directions are elementary: use Markov's inequality for e^(-L)
with delta smaller than its decay exponent in one direction, and split
E e^(-L) at delta n in the other. A dyadic full-length bound gives (H)
at arbitrary lengths by a final dyadic block of length between n/2 and
n and conditioning on the prefix.

**Standing:** these identities and implications are **proved**.
(TL) is **open, unknown**. It is a sufficient input for (H). There is
no proved implication from (H) back to a tree bound, nor a proved
equivalence between (TL) and (IB). The identities do not establish an equivalence between the tree
criterion and an arithmetic depth budget.

## Early coherence survives every permutation average

**Proved.** Fix 0<alpha<sigma/2 and 2alpha<s<sigma. Put
k=floor(alpha n), r=floor(sn), xi=2^r. Let nu be any probability
distribution on permutations of these k letters that is independent
of the values of the letters. This includes full permutation averaging,
the binary tree, and the pair subgroup. At ambient modulus 3^n set

    Z(a)=E_(pi~nu) e(-xi Y_k(pi a)/3^n).

Then for C,c>0,

    E_a |Z(a)-1| <= C exp(-cn),
    E_a |Z(a)|^2 >= 1-C exp(-cn).                   (5.3)

Proof. The calculation underlying L1169 gives the stronger pre-Jensen
estimate

    E |e(-xi Y_k/3^n)-1|
       <= C (2^r/3^n)^(1/2) + 2P(A_k>r).           (5.4)

On A_k<=r, all inverses of two cancel, and the ordinary nonnegative
sum H_k=sum 3^(j-1)2^(-A_j) has a uniformly bounded half moment because
E(3/2^a)^(1/2)<1. The first term in (5.4) decays since s<sigma; the
second has an exponential Chernoff bound since s>2alpha. Apply Jensen
inside the permutation average and exchangeability of the original
letters to bound E|Z-1| by the same expression. Finally
1-|Z|^2<=2|1-Z|, proving (5.3).

For the tree partition at this early split, (5.2) gives still more:
for every fixed delta>0,

    P(L>=delta) <= C exp(-cn)/(1-exp(-delta)).       (5.5)

This is a statement about the actual original word law and the actual
fair node orderings. It does not replace them by unrestricted inputs.
It rules out an observation that tries to charge a positive multiple
of k on every such coherent head. It does not cover the remaining
positive fraction of the full n-letter word.

Membership of every individual phase in a black triangle does not by
itself prove that a long sum of phases differs by only O(epsilon):
accumulation has to be controlled.
Equation (5.4) supplies that control for the actual coherent family.
No such claim is made for every reordered path in every triangle.

## Tree shape and scope

The recursion is valid for any fixed binary tree whose leaves are the
coordinates. Children of unequal sizes still give an average of
deterministic permutations. No group-projection property is needed.
All frequency arguments are inherited from the actual child heights.

The coherent family uses the
[[theory/models_computation/tao_power_rate/L1169_coherent_early_heads/_index|finite half moment and ordinary phase lift of L1169]].
The proof above derives the estimate before Jensen, rather than trying
to infer it from a total-variation bound after conditioning on height.

Negating xi conjugates all tree values and leaves the partition unchanged.
The early-head half-moment contraction is specific to base three and
does not hold for base five. The algebraic partition alone holds at
either base and supplies no rate. No single positive-integer orbit is
constrained.

---
name: theory/g0_cycles/L8591_single_gap_decoding/_proof
desc: "Exact single-gap response, joint block decoding and valid fiber invariance."
tags: []
sources: []
created: "2026-10-28T07:09:56Z"
updated: 2026-10-28T07:11:11Z
---

# theory/g0_cycles/L8591_single_gap_decoding/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the literal mixed source and original-family conventions]].
Here D=2^E-3^K, n_i=D*x_i, h_i=floor(log2 x_i), alpha=log2(3), and
N(z)=|z|*|z|_2*|z|_3. A nonzero form is strict when N(T)<1.
Every primitive divisor is the actual integer gcd. Heights and coefficient
recipes are proposed before exposing free block permutations; realization
remains part of the event. These are rational-source statements, with no
assertion that a source is an integer cycle.

## Exact response

Fix an integer coefficient vector c, all block types, all boundary blocks,
and the word outside a cyclic gap G=l->f with no active label in its
interior. Write g and F_G for its length and exponent sum. Its complementary
arc W=f->l has exponent sum F_W. For each active label m, write nu_m and
Phi_m for its step and exponent offsets from f along W. The integer affine
constants are defined by 2^F_W*x_l=3^(K-g)*x_f+beta_W,
2^Phi_m*x_m=3^nu_m*x_f+beta_m, and
2^F_G*x_f=3^g*x_l+gamma_G. Then

    D*T = A_G*gamma_G + B_G,
    A_G = sum_m c_m*3^nu_m*2^(F_W-Phi_m),
    B_G = sum_m c_m*(3^(nu_m+g)*beta_W+D*beta_m)/2^Phi_m.

Here beta_W and beta_m are the integer constants in the arc maps, and
gamma_G is the integer constant of G. Both A_G and B_G are integers and
are independent of G's free permutations. The two arc equations give
n_f=3^g*beta_W+2^F_W*gamma_G, which proves the displayed formulas. B_G's
integrality also follows by subtracting A_G*gamma_G from D*T for any one
completion. A_G=0 means that this whole gap changes no value of T.


## Block residues and their joint decoder

The four block constants of 1113, 1131, 1311, 3111 are

    65, 89, 125, 179.

For a free block at exponent offset S and step distance d from its start
to f, changing its permutation changes gamma by

    2^S * 3^(d-4) * (beta_new-beta_old).

The six nonzero beta differences have binary valuations in {1,2,3} and
ternary valuations in {1,2,3}. Consequently:

* four distinct residues occur modulo 2^(S+4), and all choices agree
  modulo 2^(S+1);
* four distinct residues occur modulo 3^d, and all choices agree modulo
  3^(d-3).

The prefix binary decoder and suffix ternary decoder prove, for a fixed
target, the joint bound

    P(gamma=tau mod 2^u*3^v | types, outside)
      <= 4^(-|B2(u) union B3(v)|),

where B2={blocks: S+4<=u} and B3={blocks: d<=v}. Blocks in the overlap
are counted once. Decode the binary prefix first and then the not-yet-decoded
ternary suffix; changes further from the relevant end have larger valuation.
No independence between the two prime events is asserted.


## Sufficient invariance conditions

Let sigma_p=v_p(A), with A nonzero. Every permutation change has binary
valuation at least sigma2+S_min+1 and ternary valuation at least
sigma3+d_min-3. A realized valuation strictly below the corresponding
bound is therefore unchanged on the entire fiber. The stronger proposed
cutoffs are refuted by [[theory/g0_cycles/L8592_gap_invariance_cutoffs/_index|L8592]].
Here S_min is the exponent offset of the first free block from l, and
d_min is the distance from the last free block's start to f. If there are
no free blocks, the whole fiber is a singleton and invariance is immediate.

## Tail implication with fixed recipes

If v_p(B)<sigma_p, the valuation of DT is v_p(B) on the entire fiber.
Otherwise the event v_p(DT)>=sigma_p+r imposes one residue of gamma modulo
p^r. This gives the affine tail implication, including its joint form when both primes are open.

For its strictness application, use a proposed fixed coefficient recipe and a fixed lower bound
Lambda on log2|T| on its realization event. Do not condition on realized
heights, normalizers, or on the observed value of |T|. If

    sigma2 + alpha*sigma3 <= (1-epsilon)*Lambda,

strictness implies at least one of

    v2(DT) >= sigma2 + epsilon*Lambda/2,
    v3(DT) >= sigma3 + epsilon*Lambda/(2*alpha),

up to harmless integer rounding. Apply the two one-prime bounds and ADD
them. If a prime is decided below its threshold, its event is empty. If
one valuation is fixed by the invariance rule above, it can instead be
subtracted before paying with the other prime. This proves the needed
conditional statement without a split grid or a product of prime tails.
## Height recipes and type averaging

### Height and coefficient recipes

With types and the outside of G fixed, each free block contributes its
positive beta in {65,89,125,179} to gamma with a positive fixed multiplier.
All other contributions are nonnegative. Thus

    gamma_max/gamma_min <= 179/65 < 4.

For every label outside the free blocks, n_m=a_m*gamma+b_m with a_m>0 and
b_m>=0, as the proof of the exact response identity shows for a single state. Its maximum/minimum
ratio is at most 179/65 too. Its integer height therefore has at most three
values. For at most four presentation/anchor labels, at most 3^4 height
recipes and six ordering permutations suffice; p,q are already from a fixed
finite set. Actual combined primitive division is then fixed by the recipe.
Realization remains part of the event. No division is replaced by a generic
localized-ring coefficient vector.

Inactive presentation labels used only to present an ordinary primitive pair
have no effect on its coefficients. A legal inactive anchor is included
among the four labels. These observations retain that part of the original
family. This statement does NOT count actual normalizer branches of a
two-form norm difference; that extra B-G issue remains open.


### Averaging at fixed physical windows

For a specified interval containing m complete four-step blocks, let U be
its number of type-0 blocks. Conditional on types, the residue bound is
4^-U. Since types are independent fair bits,

    E[4^-U]=(5/8)^m.

The conditional bound is uniform in the outside words and the target, so
they can be integrated out before averaging types. Choose the physical
window before exposing types, or exhibit a deterministic physical subwindow
inside a proposed valuation window. Selecting an arbitrary favorable window
after exposure does not justify this formula.

A simultaneous room bound is also elementary: Markov's inequality applied
to 3^-U gives

    P(U<=m/4) <= (2/3^(3/4))^m.

Union over at most (M+1)^2 windows if desired. That uniform-room event only
becomes useful for m comparable to log K. For all-height summation, use the
averaged bound on each fixed recipe instead of imposing this global cutoff
on low heights. This avoids losing the summability starting at b0->infinity.

## Evidence and scope

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the literal source law and deterministic height geometry]].

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/_index|The literal exact replay]] preserves the declared
finite domains and counterexamples. The probability estimates are the author
arguments above, not consequences of a finite pass. The q=3,c=1 source and
its ternary decoder do not exclude the native 3x-1 or 5x+1 control cycles.

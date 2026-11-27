---
name: theory/models_computation/L5203_safe_terminal_placements/_proof
desc: "Monotone branch comparison controls every inserted phase, and centered affine composition gives exact integer closure."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:19Z
---

# theory/models_computation/L5203_safe_terminal_placements/_proof

Use the notation of [[theory/models_computation/L5203_safe_terminal_placements/_index|L5203's statement]].
Write e_i for the original letters, a_i=1+2e_i, p for the length,
k for the number of ones, and M for the source maximum. A nonzero
positive cycle has an odd step. Its full map is F(z)=(Az+B)/Q,
where A=3^k, Q=2^p and B>0. Since F(n_0)=n_0>0,
D=Q-A=B/n_0>0. Each original branch is strictly increasing.

After R terminal pairs the full map has positive constant term and
slope 3^R A/(4^R Q)<1. It therefore has a unique positive fixed
point. Every phase is positive because every branch has nonnegative
constant term and positive slope.

## Complete height

Both H(x)<x and J(x)<x hold for every source label x>2. Start the
edited word at the corresponding source label. Before the first
insertion its trajectory agrees with the source. An inserted pair
makes comparison strict; subsequent original branches preserve it.
At a later seam, an inserted input y<x gives H(y)<H(x)<x and
J(y)<J(x)<x. The edited full map therefore sends the initial source
label strictly below itself. For an affine map of slope less than one,
this puts its fixed point strictly below that source label.

Apply this argument at every original cyclic cut. Every retained
phase and every input to an inserted pair is below its source seam
label x. The internal phase of J is y/2<x/2<M.

For H the internal phase is (3y+1)/2. If the next original letter
is 1, this is below (3x+1)/2, the next source label, hence at most M.
If instead the previous original letter is 0, write its source input
as u=2x. Then

    (3y+1)/2 < 3u/4+1/2 < u <= M,

where the second inequality uses u>2. This remains valid if several
H and J blocks occur at the seam: each pair input stays below x.
These are exactly the permitted H seams. Thus every edited phase is
strictly below M, without assuming the edited phases exceed 2.

## Literal parities and nonterminality

For any edited word, each rotated fixed point has denominator
dividing the odd integer D_R=4^R Q-3^R A. In the ring of rationals
with odd denominator, its equations

    2z_(t+1)=(1+2e_t)z_t+e_t

give z_t=e_t modulo 2. If one phase is integral, the equations with
these literal parities inductively make every phase an integer.
Every such positive integer has a finite zero-tailed binary expansion.
The odd-row injection is still +1; no normalization of an offset is
part of this deduction.

If the source is a nonterminal positive integer cycle, it contains
neither 1 nor 2, so all its labels are at least 3. Multiplying its
successive ratios gives

    2^p/3^k = product_(odd i) (1+1/(3n_i)) < (4/3)^k.

Consequently E=2k-p>0. Each inserted terminal pair increases (p,k)
by (2,1), preserving E. Any presentation of the literal terminal
cycle has E=0. An integral edited candidate is therefore nonterminal,
even if its displayed word is a power of a shorter word.

## Exact pure-J arithmetic

In coordinates x=z-2, an original branch has form

    x -> (a_i x+5e_i-2)/2,

and J has form x -> 3x/4. Insert r_i pairs immediately before
letter i, and put rho_i=sum_(j<=i)r_j and R=sum_i r_i.
The constant introduced at letter i has R-rho_i later pairs, i
earlier original letters, and k_>i later odd original letters.
Composition at the state immediately before the seam-0 insertions gives

    N_2(r)=sum_i (5e_i-2)2^i 3^(k_>i)3^(R-rho_i)4^rho_i,
    z_0-2=N_2(r)/(4^R Q-3^R A).

This proves the exact divisibility assertion. With no insertion the
same sum is B-2D=D(n_0-2), so the source's integer closure is retained
as a correlation among the coefficients, not treated as random data.

At a single seam of original label X, r pairs give pre-pair and
post-pair labels

    2+4^r D(X-2)/D_r,     2+3^r D(X-2)/D_r.

For an integer source, gcd(D_r,6)=1 makes integrality equivalent to
D_r dividing D(X-2). When r=1, gcd(D,D_1)=1, since D_1=3D+Q
and gcd(D,Q)=1. The condition then reduces to D_1 dividing X-2.

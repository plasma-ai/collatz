---
name: theory/models_computation/L11862_changing_filter_strict_extension/_proof
desc: "Changing nonnegative two-term filters exclude formal tapes that almost surely evade every fixed integer-filter repetition test; proof."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:15:00Z
---

# theory/models_computation/L11862_changing_filter_strict_extension/_proof

***

**Standing.** Author-recorded.

Put r=9/8, alpha=log2(r), kappa=3/alpha. The ordinary repetition
bill of a filtered word of length h at u<v is 3h-alpha*v.

A formal construction shows that changing nonnegative filters reach beyond the union
of every fixed-filter repetition test. This is a coverage separation,
not an all-integer exclusion theorem.

Let L_k=2^k for k>=1. Choose independent fair bits X_(k,j), j<L_k, and
make B_k of the dimers (X_(k,j),1-X_(k,j)). Form

    e=B_1 complement(B_1) B_2 complement(B_2) ... .

All dimers are 01 or 10, so every realization avoids both 000 and 111.
The k-th pair starts at N_k=4L_k-8. At that start choose

    h_k=1+x^(2L_k), m_k=2L_k-1,
    c_k=x^(N_k)h_k.

The output of c_k from start zero is 1 for m_k+1 positions. Paying
the start at the original source gives

    F_k+1=8^(2L_k)/[r^(4L_k-8)(1+r^(2L_k))]
          >=(r^8/2)(64/r^6)^(L_k) -> infinity.

Thus every realization has unbounded changing positive-filter floors.

**Almost surely every fixed nonzero integer filter nevertheless has
bounded ordinary repetition bill.** Fix c of degree d. Each independent
bit X occurs four times in e, with the signs of the two complementary
dimers. Away from block boundaries put

    C_even(z)=sum_j c_(2j)z^j, C_odd(z)=sum_j c_(2j+1)z^j,
    P=C_even-C_odd, Q=-C_even+z C_odd.

P and Q are the variable parts of the filtered outputs on the two
parities. They cannot both vanish unless c=0.

Compare filtered words of length h at u<v<=kappa*h. For this fixed c,
the used portion has length O(h) and O(log h) block boundaries. Remove
equations whose filter crosses a boundary. The remaining equations split
into O(log h) intervals with fixed source and target half-block labels.
If their random variables belong to different blocks, at least one parity
has nonzero variable part. If they belong to the same block, an even
displacement gives P(1-sigma*z^j), Q(1-sigma*z^j). The factor is nonzero:
the zero case would compare the same position in the same half. With an
odd displacement the variable parts are

    P-sigma*z^j Q, Q-sigma*z^(j+1)P.

If both vanished, P=z^(2j+1)P, hence P=Q=0, impossible. This also holds
for Laurent polynomials, so a negative relative index introduced by the
complementary half is harmless. Here sigma is the relative sign of the
halves. On each clean interval at least one parity is therefore nontrivial.

For sufficiently large h at least h/4 equations have nonzero variable
part. Each row uses at most W=2(d+1) variables; each variable occurs in
at most M=8(d+1) rows. If there are V used variables and rank rho, then
V>=h/(4M), while a basis of rho rows covers every used column, giving
V<=rho W. Thus

    rho>=h/[64(d+1)^2].

A rank-rho affine system on fair independent bits has probability at
most 2^(-rho), because fixing free bits leaves at most one assignment of
pivot bits. There are O(h^2) start pairs u<v<=kappa*h. The sum of their
probability bounds over h converges. The summable-event argument implies
only finitely many such early repetitions, so sup(3h-alpha*v) is finite.
Intersect over the countable family of all nonzero integer filters.

This proves the strict extension: a formal code can escape every fixed
filter's unbounded-bill test while being excluded by changing two-term
positive filters. Its probability law is the specified planted law, not
the fair or Parry law on the whole symbolic space.

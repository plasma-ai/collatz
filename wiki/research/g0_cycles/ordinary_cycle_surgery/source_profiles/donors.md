---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/donors
desc: "Complete donor joins, a guarded singleton and a broader source-one-preserving composition repair leave full ordinary source selection open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/donors

***

This construction uses the separate primitive-block-rank assembly. Let e be any nonconstant positive binary word. Put

    a_i=1 if (e_i,e_(i+1))=(2,1), and zero otherwise,
    r=sum a_i, b=#{i:e_i=2}.

Replace every reflected zero row by one. On each source-two position
choose d_i in {0,1}; set d_i=0 on source-one positions and require
sum d_i=r. Define

    f_i=1                         if e_i=1,
    f_i=2+a_i-d_i                 if e_i=2.            (D)

This is always legal. Its length is K and its sum is A+r-sum d_i=A.
The canonical choice d=a returns the source. Any other choice selects
at least one source 22 position. Such a selection changes a source-two
row into a one; all source 21 rows remain at least two. Hence exactly

    b(f)=b(e)-ell,
    ell=#{i:(e_i,e_(i+1))=(2,2), d_i=1}.

Moreover ell=0 if and only if d=a. Every nonidentity member has a
strict presented block saving, without an extra real inequality.

The complete admission condition is G|rho_f. At an ordinary source
G=Delta; this gives all ordinary target phases and exact native rows.
For a globally least (A-K,b) ordinary source, any nonidentity admitted
choice contradicts leastness, including target primitive reduction.
This is a conditional construction, not a proof that there is one.

### Exact finite decision without a donor cutoff

Split at L odd rows. For each half enumerate its choices, keeping donor
count, numerator modulo G, and its number of selected 22 positions.
For a given left donor count d_L its exponent sum A_L is determined.
The full numerator is

    rho_f=3^(K-L)rho_left+2^A_L rho_right.

Match d_L+d_R=r and the complementary residue modulo the full G.
The inverse of 3 exists modulo G. Bucket multiplicities count every
choice once; retaining a mask recovers the full target. Thus the
construction examines all binom(b,r) choices through two exponential
half lists, with no fixed bound on the exchanged donor count.

A separate direct enumeration checks the join and complete loss
histograms on all 170 positive binary words of lengths2 through8,
covering 1324 candidate target words. Large witnesses are recomputed
from whole words and checked at every phase. These are author checks.

| Source | Complete donor choices | Half rows | Admitted words | Nonidentity words | Maximum block loss |
|---|---:|---:|---:|---:|---:|
| S1 | 2203961430 | 65536+262144 | 314849035 | 314849034 | 16 |
| S2 | 1855967520 | 32768+524288 | 766 | 765 | 12 |
| V7 | 2203961430 | 65536+262144 | 314854037 | 314854036 | 16 |

These are words at a fixed source cut, not distinct primitive cycles.
The full G values are7,2435041,7. These are full-G counts on rational
sources; the displayed S2 targets retain their nonunit denominator.
No full-Delta ordinary source appears in this table.

The S2 loss histogram is exactly

    ell:   0  4  5  6   7   8   9  10 11 12
    count: 1  1 22 54 134 198 188 108 54  6.

There is no one-, two-, or three-donor exchange repair in this family.
The first repair needs four exchanges, hence eight changed positions.
One such target, written from the source minimum cut, is

    1,1,2,2,1,2,3,1,1,1,2,1,2,2,1,1,2,3,1,1,1,2,1,1,
    2,2,1,1,2,2,1,1,2,2,1,2,2,1,1,2,3,1,1,2,2,1,1,2,
    1,1,2,2,2,1,2,2,2,3.

Its numerator is41330930937319935359357044961, full gcd2435041,
and its minimum is

    9146114114889283155353/99230961571191723127
      <15234940056089100658945/99230961571191723127.

The presented block count drops34 to30. A maximum-loss target drops34
to22. The displayed minimum comparison is an additional checked fact;
the donor consumer needs only block loss. It does not assume that a
target start at the original source cut decreases.

The conditional legal-word and primitive-rank statement is
[[theory/g0_cycles/L2941_binary_donor_block_consumer/_index|L2941]].
None of these counts concerns an ordinary countercycle. A generic
all-residue argument cannot supply the second solution: the donor family
has at most 2^b members, whereas the held ordinary large-source estimate
gives Delta>2^K. This does not exclude its specified zero residue.

## Guarded singleton and failed source symmetries

The [[theory/g0_cycles/L2944_guarded_binary_donor_supplier/_refutation|complete
guarded counterexample]] is primitive, with K17,A27, G71, forcing71515
and normalized minimum greater than 88. Only its canonical donor is
admitted among 252 choices. The doubled presentation has the same
property among 184756 choices. Neither is an ordinary unit source.

On S2, none of the 34 distinct dihedral images of the canonical donor
is a nonidentity admitted choice, despite 765 strict choices in the
full family. Recutting source and target together only recuts the
identity. On the guarded source b=2r, yet the complementary donor has
numerator270286531, residue39 modulo71. Its full-family first numerator
moment is12 modulo71, so generic total-sum cancellation also fails.

For Boolean donors the exact multiaffine interpolation is

    rho(d)=sum_i W_i product_(j<i, e_j=2) (2-d_j)/(2-a_j).

Along d=a+t(1-2a), which preserves donor cardinality when b=2r,
the guarded source has coefficients modulo71

    (0,44,29,57,69,15,33,11,42,23).

Its canonical root0 is simple. The only other root is13, giving donor
coordinates13 and59 instead of Boolean coordinates. Thus a generic
root-multiplicity argument does not produce a second legal target.
The missing condition c=1 could still change an ordinary-only theorem.

## Exact source carries and boundary charge

For a possible same-forcing integer target put Y_i=X_i+2q_i.
Substitution into the actual source rows gives

    source1:              q_next=3q/2,             q even;
    source2 unchanged:    q_next=3q/4,             q=0 mod4;
    source22 changedto1:  q_next=(3q+X_next)/2,    q odd;
    source21 changedto3:  q_next=(3q-2X_next)/8,   3q=2X_next mod8.

The available domains at a source-two row are disjoint. Positivity,
the exact donor count and q_K=q_0 make this a partial integer return
problem. The canonical return is q=0. Rounding undefined transitions
changes the native row, and the guarded singleton shows that arbitrary
odd forcing need not admit a second return in this restricted family.

For a general same-count profile with H_0=H_K=0, let
V_i=3^(K-i)2^B_i for 1<=i<=K. Direct substitution of
c=2^e_i X_(i+1)-3X_i in the numerator difference and telescoping gives

    c(rho_f-rho_e)
      =sum_(i=1)^K V_i X_i(2^H_(i-1)-2^H_i), X_K=X_0.

This localizes the charge at edited boundaries; it does not make the
whole charge vanish modulo G. No possibly nonunit c is canceled in a
congruence. In the ordinary case c=1, the identity uses all actual
source phases but remains a consumer rather than a selector.

## Broader positive compositions

Keep f_i=1 whenever e_i=1, and assign arbitrary positive letters with
sum2b to the b source-two positions. L2941 shows that every nonidentity
member saves ell blocks, where ell counts its new ones, and total gain
and loss both equal ell. Support is at most2ell and need not equal it.
There are binom(2b-1,b-1) choices.

For the guarded source, restricting to target letters1,2,3 gives8953
choices and109 admitted words. The complete positive-composition face
gives92378 choices and1240 admitted words, each count including identity.
The complete loss histogram is

    ell:   0  2   3   4   5   6  7
    count: 1 18 116 340 441 266 58.

The complete K17,A27 binary source population has
binom(17,10)/17=1144 rotation classes; every normalized minimum exceeds33.
Their source gcd distribution is

    G1:914, G5:208, G71:20, G355:2.

Every one of the230 sources with G>1 has a retained nonidentity
admitted word on the broader face. The search uses48986 target
visits in total, stopping at the first witness per source. ForG1
all candidates are admitted. This covers the one finite source cell;
it is not a complete target census for every source or a uniform
ordinary-source statement. No full large S2 composition census is used.

## Ordinary support and the remaining supplier

[[theory/g0_cycles/L2942_distributed_ordinary_edit_rigidity/_index|Integer
shared-arc spacing]] forces at least seven changed rows in any same-count
ordinary target from a hypothetical nontrivial binary source, and its
necessary support grows with K. The original plus/minus-one donor
subfamily therefore needs at least four exchanges and eight changes;
the broader face retains the seven-row conclusion. These statements
inherit the explicitly cited author minimum bounds.

**[GAP U]** A complete ordinary binary source must force a nonidentity
full-Delta composition match, or a strict target outside this face.
The finite repair, source color sums, carry identity and boundary flux
do not prove that implication. Nonbinary source coverage is separate.
A source-specific full-Delta relation or unbounded source-state carry
would be a concrete new acting tool. The
[[theory/g0_cycles/L2943_one_preserving_local_affine_rigidity/_index|finite-window
full-language affine rule]] cannot supply it within its stated scope.

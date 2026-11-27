---
name: research/g0_cycles/source_context_carries/profile_selection/coupled_tables/variable_clocks
desc: "Complete height normalization and full-modulus optimization with a twisted closing seam."
tags: []
sources: []
created: 2026-10-30T14:20:00Z
updated: 2026-10-30T14:20:00Z
---

# research/g0_cycles/source_context_carries/profile_selection/coupled_tables/variable_clocks

Let g>=3 and c>0 be odd, let the source clock e have L>=1 positive integer letters and total E, and let the target total F>=L satisfy 2^F>g^L. An integral positive odd source is required only for the carry interpretation; the target-count optimizer itself uses just e,g,c,F.

L10819 must stay visible in the repeated-profile argument. At c5, the
primitive17,27 cycle through187 has m/c>33 but no smaller target of the same
average, at ANY period. Deterministic paths from all93 odd seeds below
187 close within42 distinct states, never exceed15385, and have terminal
cycle minima1,5,19,23,187,347. The only lower minima have densities3,2,5/3,5/3.
A smaller periodic minimum would be one of those93 seeds, so this is an
all-period conclusion, not a period cutoff.

The repair enlarges the height language. Repeat a source to length L with
exponent total E, and allow target total F=E+B. Write P=2^E, Q=g^L and
D_B=2^F-Q>0. Allow the twisted height seam

    H_L=H_0+B,
    f_i=e_i+H_(i+1)-H_i>=1.

Let all H_i for i=0..L be nonnegative and normalized to have minimum zero.
Set

    R(H)=sum_(i=0)^(L-1) g^(L-1-i)2^(e_0+...+e_(i-1))2^H_i.

Then the exact target root is

    Y_0=c R(H)/(D_B 2^H_0).

Every positive odd integer target at the stated counts has this representation.
The complete normalized bounds are

    max(0,-B)<=H_0<=E-L,
    0<=H_i<=max(E-L,F-L),
    H_L=H_0+B, min_(0<=i<=L) H_i=0.

Proof: integrate f-e. For i<j, H_j-H_i is at most the total positive excess
sum(f-1)=F-L, while H_i-H_j is at most E-L. Subtract the minimum over the
whole path, including the endpoint. Comparing H_0 with a minimum to its
right gives H_0<=E-L; endpoint nonnegativity gives H_0>=-B.

The exact admission modulus is

    G_B=D_B/gcd(c,D_B),   G_B | R(H).

Legal exponents imply R(H)=2^H_0 rho(f), so the additional two-power in the
root denominator cancels. Odd full-modulus admission gives an integer root;
cyclic propagation has only dyadic and odd denominators simultaneously, hence
all target states are integers and odd. Positivity follows from D_B>0 and
positive affine word numerators. Strict descent is exactly

    c R(H) < D_B 2^H_0 X_0.

A complete min-plus transfer keeps minimum R at (last height, zero seen,
residue modulo G_B), separately for each H_0 in the displayed interval. The
endpoint counts as a possible zero and enforces the final seam. Dominance
is valid because equal states have identical legal continuations. Therefore
this is a finite complete fixed-(L,F) decision theorem, including B<0.

The corresponding source carry obeys

    u_i=2^H_i Y_i-X_i,
    2^e_i u_(i+1)-g u_i=c(2^H_i-1),
    u_L=2^B(u_0+X_0)-X_0,
    u_0=c R(H)/D_B-X_0.

Negative carries are permitted here. Fixed-count positive inversion cannot
be applied to an affine twisted boundary. This is a material difference from
L13141, not a cosmetic extra clock coordinate.

Source-only finite first tests find the c5 targets19 and23 from the93-seed
classification. Aligning with the187 source requires L51,E81,F85,B4. The
normalized19 profile has H_0=0,H_L=4,u_0=-168,u_L=117 and43 negative carries.
The23 profile has39 negative carries. Both pay the whole
D_B=36531932264592575824286885. A nonnegative-carry restriction would wrongly
reject these genuine repairs.

Independent direct enumeration of all440 positive compositions in33 small
count cells agrees with the transfer, including7 negative-clock cells. The
negative-clock literal control is source (119,119),c1547,e=(4,4), target
(65,871),f=(1,6), B=-1,H=(3,0,2). The optimizer depends only on a source
clock; an integral source is needed only by its source-carry interpretation.

For ordinary g3,c1 retain F<2L to exclude the base. In the187 example the
scaled base5 has F34 at L17, exactly the excluded density-two boundary. For
B>=0, gcd(D_0,D_B)=gcd(D_0,2^B-1); paying the old determinant alone gives
no automatic new admission. Native187 shows why the added clock matters;
it does not prove ordinary nonemptiness.

**[GAP24-W]** From one globally least-minimum ordinary source, choose n and F
with 2^F>3^(nK), F<2nK, and a full-G_B admitted height path beating the
strict root threshold. This also is target-equivalent by the whole-target
consumer and vacuity. Its tools are variable-clock min-plus transfer and
source-conditioned finite return certificates. It is compatible with the
unit-reset graph L10820, not an automatic source-existence statement.

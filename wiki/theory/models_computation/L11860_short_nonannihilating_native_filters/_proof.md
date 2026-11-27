---
name: theory/models_computation/L11860_short_nonannihilating_native_filters/_proof
desc: "Every sufficiently long finite binary word has a short integer filter with controlled height, nonzero native evaluation and a growing paid bound; proof."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:15:00Z
---

# theory/models_computation/L11860_short_nonannihilating_native_filters/_proof

***

**Standing.** Author-recorded.

Put r=9/8. Let m>=3, fix any binary word e_0,...,e_(3m), and put
n=2m+1, H=2n=4m+2. Form the m by n matrix

    Q_(i,j)=e_(i+j+1)-e_(i+j), 0<=i<m, 0<=j<n.

The (H+1)^n vectors in {0,...,H}^n have at most (2nH+1)^m Q-images, and

    (H+1)^2=(2n+1)^2 > 4n^2+1=2nH+1.

Two vectors have the same image. Their difference is a nonzero integer
filter c of degree <=2m and coefficient height <=H, with Qc=0. Thus its
outputs at starts 0 and 1 repeat for m positions. This is a finite
collision construction; the argument does not promise efficient search.

The possible factor 8x-9 can be removed without raising the height or
moving the endpoint. If c=(8x-9)b, the primitive integer factor divides
c in Z[x]. Its coefficients obey

    b_(-1)=0, b_j=(8b_(j-1)-c_j)/9,

so |b_j|<=H. If d=deg(c), let

    t_i=sum_(j<d)b_j(e_(i+j+1)-e_(i+j)), 0<=i<=m.

Then 8t_(i+1)=9t_i, hence 8^m divides t_0. But |t_0|<=dH<8^m for
m>=2. All t_i vanish. The divided filter has one less degree and a
repetition one position longer, at the same complete endpoint. Continue
until c(r)!=0; a nonzero polynomial cannot be divided indefinitely.

Each division preserves d'+m'<=3m, so every required digit remains
inside the given word. Each individual tail z_j has coefficient norm
one; the triangle inequality therefore bounds U_c by sum_j |c_j|.
For the resulting degree d'<=2m and length m'>=m,

    U_c <= (2m+1)H,
    |c(r)|/8 <= H(r^(2m+1)-1).

Consequently [[theory/models_computation/L11858_paid_native_filter_certificate/_index|L11858]]'s paid floor is at least

    B_m=[8^m-2(2m+1)H]/[H(r^(2m+1)-1)]-1 -> infinity,

with exponential base 8/r^2=512/81 up to polynomial factors. The numerator
is positive for m>=3. Thus coefficient and evaluation costs can be paid
on every such formal word.

The nonzero **integer entrance difference** has not been supplied. On a
hypothetical fixed source g<B_m the filter must have g=g_*. That is the
exact remaining branch, not a monotonicity threshold that can be ignored
while c changes.

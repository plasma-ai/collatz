---
name: theory/g0_cycles/L8572_one_drop_local_prime_tails/_proof
desc: "Single-prime tails for fixed local forms with the complete closing drop retained."
tags: []
sources: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8572_one_drop_local_prime_tails/_proof

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|source law, original members and recipe conventions]] apply throughout. Evidence filenames below are relative to [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|the shared evidence owner]]. All arithmetic and probability arguments have author standing only.

The following replacement is narrower than transferring all of L8561, but is
proved directly. It also handles the finitely many local coefficient families
created by cancellation, without pretending they are original triangles.

Fix at most six integer coefficients gamma_i, |gamma_i|<=2^b, b>=1, on an
arc [f,z] of L=z-f<=16b+128 rows avoiding the closing drop. An optional integer
constant c0 with |c0|<=2^b is allowed. Set T=c0+sum gamma_i x_i, d=K-1-z.
Let alpha_(K-1)=-1/3 and alpha_i=(2^e_i alpha_(i+1)-1)/3, and set
beta=c0+sum gamma_i alpha_i. This includes shifted states x_i+1.

**Proved, author, elementary.** For all sufficiently large UOD periods, an
absolute C and

    1024(b+16) <= r <= k

give

    Pr(recipe realized, T!=0, beta!=0, v2(DT)>=r)
         <= C 2^(-r/512),                             (LT2)
    Pr(recipe realized, T!=0, v3(DT)>=r)
         <= C 2^(-r/512).                             (LT3)

No product of these tails is asserted.

First, |alpha_i|<64. At full block boundaries the absolute values obey
v_start=(64v_end+C_block)/81 with C_block in {65,89,125,179}. The invariant
boundary bound 179/17<11 and the finitely many partial-block multipliers
bound interior values below 64; the terminal exponent-one rows start below
one. Hence for beta!=0,

    v2(beta) <= b+9+alpha(K-f)
              < 2d+33b+267.                          (LT4)

Here 3^(K-f)beta is a nonzero integer. Also, exactly,

    T-beta=(2^k x0/3) sum_i gamma_i/P_(i,K-1),
    v2(T-beta)>=k+A_(z,K-1).                          (LT5)

If d<r/16, LT4 is less than r, while LT5 is at least r. Thus the event in
LT2 is empty near the closing boundary. This is the place where the
nonaligned hypothesis beta!=0 is used.

Otherwise d>=r/16. On the fixed support arc the ordinary integer leading
coefficient is

    R2=sum_i gamma_i 2^(A_z-A_i)3^(i-f).

Since S=A_z-A_f<=3L, every nonzero R2 has both v2(R2),v3(R2)
less than b+3+5L<=81b+643<r/8. A zero R2 gives a formal constant T. It is
an integer because it belongs to both Z[1/6] and D^(-1)Z, and
|T|<2^(b+L+3), so a nonzero such constant cannot have either valuation r.

In the nonconstant case, fix the whole support arc. The binary event either
is impossible by the constant term or fixes x_z modulo 2^(r-v2(R2)). Take
m=floor(r/1024)-8 complete blocks immediately in its fresh future, skipping
the endpoint partial block. They fit before the drop since d>=r/16.
At most a fixed number of endpoint digits are lost, and 6m+20<r-v2(R2).
Each of the 4^m block strings gives a different backward residue modulo
2^(6m), so the conditional mass is at most 4^(-m). This proves LT2 after
averaging over the fixed support and the other blocks. The actual height
recipe remains an event, not part of the conditioning.

For LT3 use the forward identity
2^S T=R2 x_f+C3. A high valuation forces a fixed residue of x_f modulo
3^(r-v3(R2)). The complementary circular arc has enough rows: k<K/8+O(1),
r<=k, and L<=16b+128. Take m=floor(r/1024)-8 complete blocks in the fresh
past, crossing the closing row if necessary. The closing map has the form
(3x+1)/2^k; at three its denominator is a unit and it consumes only one
ternary digit, irrespective of k. The at most three terminal ones and endpoint
partial blocks cost only a bounded number of further digits. Each block is
injective on its four choices modulo 3^4, and iterating decodes all m choices
modulo 3^(4m). Thus the same mass bound 4^(-m) proves LT3. This argument
charges one prime at a time.

The two direct cylinder tests rebuild 64 full literal K=15601 words each.
Three fresh future blocks give 64 different x400 residues modulo 2^18.
The final three climb blocks, followed by the closing exponent 1327, give
64 different x0 residues modulo 3^13. Both maximum atoms are exactly 1/64.
These tests exercise the mechanism and the wrap through the drop; they do not
test the asymptotic range r>=1024(b+16), which is empty at this small period.

### Local bounded forms of small norm

A useful consequence has no original-member assertion. Fix a finite family of
integer vectors with bounded coefficients and bounded support arc length, and
a finite norm threshold A. For each nonconstant realized form, a fixed nonzero
leading coefficient gives |T|>=c2^H at sufficiently large minimum height H.
Thus N(T)<A requires one prime valuation >=c' H. If beta=0, the exact virtual
identity gives

    N(T)=x0 strip23(M)>=x0,

for a nonzero integer M, so this case cannot meet the fixed A once x0 grows.
Otherwise apply LT2 or LT3, choosing r to be a sufficiently small fixed
multiple of H. The elementary bounds max h_i<=C_0 K and k>=c_0 K ensure
r<=k. The result is C_A 2^(-c_A H). A formal constant is retained separately;
its small norm is not declared rare. There are O(1) locations per fixed height
band on UOD, so these local bad events are summable over H, with no extra
factor K. This is available for a residual local module even when it is not
an original bounded member.

This does not establish a width-independent UOD branch tail, nor the full
strict-original-member rarity theorem. Allowing c0 changes only the affine
constant: (6*64+1)2^b<2^(b+9), and the formal-constant magnitude remains
below 2^(b+L+3). Thus none of the displayed tail constants changes.

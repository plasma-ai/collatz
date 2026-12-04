---
name: research/moving_height_block_potential/source_carry_phase/reference
desc: |
  The exact residue-reference pairing, a paid frequency bank and the still-open signed native complement.
tags: []
sources: []
created: 2026-10-29T03:40:00Z
updated: 2026-10-29T03:40:00Z
---

# research/moving_height_block_potential/source_carry_phase/reference

***

## Keep the original source in the residue transfer

Use the definitions of
[[theory/models_computation/moving_height_blocks/L11478_residue_reference_bound/_index|L11478]],
with sigma=1 unless a control is specified. For x=2^h+s, the first h
shortcut steps give z=3^k+r, with r=T^h(s), 0<=r<3^k, and full carry
2^h r=3^k s+C. The next tail determines the actual first block; the
future is then the actual trajectory of its integer endpoint. Original
survival is always compared to x, not to a newly selected representative.

Write t,A for the first block and u,D for the second. Define

    Q_native(h)=sum_(x in E_1(h)) sqrt(3^(t+u)/2^(A+D)).

This positive upper sum includes sources that do not survive twice.
The L11478 reference uses the threshold x_ref=2^h z/3^k instead of x,
and assigns its uniform z average the fixed-count multiplicity
N_k=binom(h-1,k-1). Let Q_proxy=sum_k sum_r mu_(h,k)(r)F_(h,k)(3^k+r).
For the plus sign x_ref>=x, hence the first-survival strip
S_h=Q_native-Q_proxy is nonnegative. With matching Fourier conventions,

    Q_native=R+S_h+sum_k (1/3^k)
                         sum_(a!=0) mu_hat(a) conjugate(F_hat(a)).

Equivalently, Q_proxy is the sum of all Fourier pairings, including their
principal terms R_k. Multiplicities are essential.

L11478 proves R<(9/2)W_0 a^h, a=3267/3500<(29/30)^2. The exact sufficient
remaining input is

    Q_native-R <= W_0[5 rho^(2h)-(9/2)a^h], h>=71.   [GAP Z2]

It would imply TWO-Z, Q_native<=5W_0 rho^(2h). On E_2 the carry bound of
[[theory/models_computation/moving_height_blocks/L9778_high_odd_count_tail/_index|L9778]]
gives W_2<=(1+2^-44)Q_native, and 5(1+2^-44)<49/9. Thus TWO-Z proves
the full absolute W_2<=W_0 c_h^2 without the core/tail split. It does not
prove relative iteration or D16.

Optionally,
[[theory/models_computation/moving_height_blocks/L9753_first_power_crossing_pays/_index|L9753's first-boundary power-crossing result]]
removes S_h for h>=64 at that card's stated external logarithm premise.
Indeed first survival then forces 3^t>2^A. The reference comparison is
y/x_ref >=3^t/2^A, with an additional positive tail term when the tail is
odd, so y>x_ref. Conversely y>=x_ref implies y>=x. This uses L9753 at
its existing standing; the published logarithm theorem is not freshly
audited here. The main construction defines S_h without that premise.

## Exact counterexamples to stronger pairings

At h=20,k=13, N=50388 and P=1594323, complete native and reference
enumerations with 64-bit rational radical enclosures give

    Q_k-R_k>10.1305936409,
    Q_k/R_k>1.0008612876.

The survival strip is empty in this fibre by integer comparison. Its
50388 words occupy 44802 residues, with maximum multiplicity 5.
This refutes Q_k<=R_k, but not Z2's positive allowance or a statement
restricted to h>=71.

The residue measures have the exact source-extension recursion

    E_k(r)=[r+(r mod 2)3^k]/2,
    O_k(r)=[3(r+(1-r mod 2)3^k)+sigma]/2,
    mu_(h+1,k)=(E_k)_*mu_(h,k)+(O_(k-1))_*mu_(h,k-1).

Each source has two lifts for its next bit and hence one even and one odd
next iterate. This is a full-state recursion, not a scalar closure. At
h=6,k=5, the realized residues 107,152,182 from originals 91,103,111 give
respectively

    F_(7,5)(3^5+E_5(r))^2 / F_(6,5)(3^5+r)^2 = 0,3,0.

Thus the even branch has no phase-independent scalar multiplier.
No useful growing-state norm bound has been proved for the full recursion.

The complete spectral tests also fail to support disjointness of the
large spectra or nonpositivity of their pairing. At h=16,k=13 the
diagnostic large-spectrum contribution, using |mu_hat|>N^0.6, is about
0.09116 R_k; its absolute contribution is about 12.995 R_k. At h=20,k=13
that signed part is about 0.00867 R_k. These are floating diagnostics,
not certified signs of transcendental expressions. Matching 16 source
windows and residues modulo 27 still leaves a diagnostic primitive binary
Fourier magnitude about 0.21897 at binary depth 20. It proves no general
impossibility of a more structured correction.

## A paid bank and its open complement

The primitive resonances in
[[theory/models_computation/moving_height_blocks/L11480_carry_prefix_characters/_index|L11480]]
need not be forced into a small supremum. For h>=12000, L11478 pays any
bank of at most h frequencies per fibre by less than half W_0 rho^(2h),
in total absolute contribution. Use its explicit bank with
c=min(k,3), D=floor(h/216)-2,

    J_(h,k)={j3^(k-c)+l2^(h-d) mod 3^k:
             0<=j<3^c, 0<=d<=D, -4<=l<=4}.

It suffices on that range to prove

    S_h+Re sum_k sum_(a notin J_(h,k))
       mu_hat(a)conjugate(F_hat(a))/3^k
      <=(9/2)W_0 rho^(2h).                         [GAP complement]

For 71<=h<12000 the original Z2 input is still needed. This is a finite
but enormous native range, with no enumeration or proof supplied here.

The first finite test used d<=6, |l|<=4 and c=3, giving 891 frequencies.
At h=20,k=13 the bank's signed contribution including zero is approximately
0.993673 R_k; the complement is approximately 0.00718828 R_k but has
absolute sum approximately 7.69379 R_k. At h=14,k=13 the complementary
absolute sum is approximately 451.983 R_k. A termwise absolute remainder
does not provide a useful estimate in those tests. These small-height
diagnostics neither prove nor refute the required large-height complement.

The reference bound also holds for 3x-1. Its cycles demonstrate why the
native remainder and eventual relative continuation cannot be omitted.

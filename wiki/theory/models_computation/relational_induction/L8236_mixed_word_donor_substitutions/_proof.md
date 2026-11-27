---
name: theory/models_computation/relational_induction/L8236_mixed_word_donor_substitutions/_proof
desc: "Proof of L8236, with exact native guards and its stated scope."
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# theory/models_computation/relational_induction/L8236_mixed_word_donor_substitutions/_proof

***

For the first family, n=1458a+273 is odd and
T(n)=2187a+410. Starting at h=1024a+191, six native odd steps give
11664a+2186. The remaining EOEE steps give, successively,

    5832a+1093, 8748a+1640, 4374a+820, 2187a+410.

Every displayed parity is native. Also 0<h<n. Equivalently
h=(512n-537)/729, whose full positive odd source guard is
n=273 mod1458.

For the second family, M=1915 mod6561 implies M=7 mod9.
Hence n is an odd integer divisible by 3; M=0 mod2048 implies
n=3 mod8. The word OOE sends it to 3M-17, and V=OOOOEOOOEEE
then gives

    y=3^8(M/2048)-17.

The V guard is native because 3M is divisible by 2048.
Starting from y, apply the inverse string

    EEEOOOEOOOEEOOEEOOOEOOOOO,

where inverse E means doubling and inverse O means (2x-1)/3.
Affine composition gives h=(16384M-99073)/6561. The ternary
congruence M=1915 mod6561 is exactly the integrality guard for h.

All intermediate inverses are integral as well. For an inverse word,
if its final numerator is divisible by the full power of 3, the
numerator at each earlier stage is divisible by its earlier power:
later transformations multiply it by powers of 2 and add multiples
of that earlier power. Since 2 is invertible modulo 3, divisibility
descends to every stage. An integral odd inverse has odd output,
and a doubling has even output, which verifies every forward parity.

M>=2048 makes h positive. Positivity at the final head also excludes
a nonpositive intermediate inverse state, since neither inverse
operation can return from a nonpositive value to a positive one.
Reversing the string gives the stated length-25 word. Its endpoint
agrees with the length-14 word from n.

Pricing the full value gives

    h<n  iff 3336M>11148,

which holds throughout the domain. The leading ratio h/n tends to
2048/2187, but this limiting coefficient is not used in place of
the exact constant calculation.

If M=2^(11r)w with r>=1 and positive odd w, appending r-1 V
circuits to both paths extends the same merger to the later exit
3^(7r+1)w-17. This supplies a uniform clause on its ternary guard,
not a complete partition of all guarded w.

---
name: research/spine_potential/late_source_green/band_renewal/spectral_comparison
desc: "Exact Fourier and arithmetic-progression identities retain the actual phases; the complete signed defect remains unbounded here."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# research/spine_potential/late_source_green/band_renewal/spectral_comparison

***

The [[research/spine_potential/late_source_green/band_renewal/_index|band-renewal sketch]]
needs the actual complete future comparison, not a complete-residue
mean after the first K bits. Put a=(1+z)/2 and
f_n(x)=z^o_n(x)/a^n on Z/(2^n). Its mean is one. Its negative-sign
Fourier coefficients satisfy the exact recurrence in [[theory/spine_potential/L11962_fourier_absolute_norm_obstructions/_index|L11962]]:

```text
phi_n(k)=(1-p)phi_(n-1)(k)
 +p exp(2 pi i k3^(-1)/2^n)phi_(n-1)(k3^(-1)),
p=z/(1+z).
```

The modular inverse and the reduced frequency refer to the stated
level; replacing them by an independent phase would change the law.
A uniform fixed-block contraction on arbitrary primitive coefficient
vectors is false: k=3^b makes every phase in a fixed b-step block
approach one as n increases. This does not decide decay of the actual
coefficients. Diagnostic scans give, at q=1/4, amplitudes about
0.00893869 at n=32,k=3^14, 0.00287354 at n=128,k=3^68,
and 0.00122158 at n=512,k=3^285. They are complex floating
computations, not rigorous bounds or a decay theorem.

## Arithmetic-progression filter

Write K=L+m and E=2^K+a0+2^L b with 0<=a0<2^L and 0<=b<2^m.
Put o=o_L(a0), x=T^L(a0), U=x+3^o 2^m. The affine prefix map gives
T^L(E)=U+3^o b. Therefore, exactly,

```text
u_(K+s)(K)/kappa^(K+s)
 = E_(a0,tilted) [2^(-m)sum_(b<2^m)f_(m+s)(U+3^o b)],
Pr(a0)=z^o/(1+z)^L.
```

With D_(m,s)(h)=2^(-m)sum_(b<2^m)exp(2 pi i hb/2^(m+s)),
the excess over one equals

```text
E_(a0,tilted) sum_(k!=0)phi_(m+s)(k)
 exp(2 pi i kU/2^(m+s)) D_(m,s)(3^o k).                  (AP)
```

This retains the same positive sources. Taking absolute values only
after keeping the filter gives a binomial average over O~Bin(L,p)
of sum_(k!=0)|phi_(m+s)(k)||D_(m,s)(3^O k)|. No uniformity of O
modulo an order or independence of frequencies is assumed. Finite
floating tests, including the low-image right-side correction in
[[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]], give sufficient FF coefficients about 0.87403,0.76366,
0.68870 for (K,m,s)=(16,12,8),(20,12,8),(24,12,8).
The m=8 tests at s=8 fail that diagnostic bound.

This is useful only as a finite-window test here. [[theory/spine_potential/L11962_fourier_absolute_norm_obstructions/_index|L11962]] proves
that complete absolute-frequency control of any fixed atomic law
must overpay a translate at -1. It cannot bound all future ages of
the fixed positive law uniformly. The negative translate is a norm
witness, not a positive divergent original.

## Full signed difference

For the exact two laws mu_K,nu_K write H_(K,s),V_(K,s) for their
positive-sign Fourier transforms at modulus 2^s. [[theory/spine_potential/L11963_signed_band_defect_and_coalescence/_index|L11963]] gives

```text
FF(K,A) iff
Re sum_(k=1..2^s-1)phi_s(k)(H_(K,s)(k)-A V_(K,s)(k))<=A-1
for every s>=1.                                          (SD)
```

Each destination J<s contributes its entire interval transform;
J>=s contributes the uniform residue law. Every actual future on
the right is present. The two transforms are formed from fixed
integer laws, not separately chosen at each modulus.

The finite diagnostic tests K=9,12,16 and s=4,8,12,16,20 compare
the Fourier pairing with direct un-killed source sums. The largest
observed coefficient kappa^K times the actual FF ratio is 0.828772.
At K=9,s=20 the signed nonzero-mode sum is about 0.050781 with
allowance 0.143031, while its absolute sum is 15.7355. At K=16,s=20
the corresponding values are -0.011652, 0.376586 and 1.50850.
These numbers identify cancellation to explain, not a uniform proof.

The open input is a bound on this real signed sum uniformly in K>8
and every s, with A=(9/10)kappa^(-K), or another contracting family.
Transporting the paired phases before taking a norm is a surviving
mechanism. Its first test is unrefuted, but the statement of the
defect alone does not move the global estimate.

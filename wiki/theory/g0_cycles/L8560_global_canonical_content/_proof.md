---
name: theory/g0_cycles/L8560_global_canonical_content/_proof
desc: "Global formal-constant and binary leading-content bounds for original canonical forms."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# theory/g0_cycles/L8560_global_canonical_content/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/conventions|the literal PS law, canonical recipes, actual normalization and retained-constant conventions]]. Every probabilistic statement includes recipe realization in its event; no conditioning on actual heights or branches preserves the product law.

**Elementary author argument.** For at most three active integer coefficients bounded
by B, put b=max(1,ceil(log2 B)). On a once-unrolled literal 3x+1 arc with
exponents at least one, zero homogeneous coefficient implies support exponent
sum S<=(1+alpha)b+1 and

    |T| <= 2^(3b+3).                                      (C0)

On a closed source with denominator prime to six, T is an integer. Thus a
nonzero such T has s+alpha*t<=3b+3, with no bottom-band assumption.

For f<j<l, write v=A_l-A_j, m=l-j, and

    R2=gamma_f*2^S+3^(j-f)*H0,
    H0=gamma_j*2^v+gamma_l*3^m.

If v>b, the last term has the unique minimum binary valuation, so R2!=0.
Otherwise v,m<=b. When R2=0, H0!=0 and 2^S divides H0. Therefore
2^S<=|H0|<=2B3^b. The forward offset after L rows is at most (3/2)^L-1,
and L<=S. Hence |T|<=3B(3/2)^S, with binary logarithm at most
alpha^2*b+2alpha-1<3b+3. For two labels, 2^S divides the last coefficient,
so S<=b. A singleton cannot have zero leading coefficient. Finally
T belongs to both Z[1/6] and D^(-1)Z, hence to Z.

This controls exceptional mixed-region carriers without a bottom-band hypothesis. The next lemma strengthens it for canonical forms.

### B2: canonical binary content

**Proved using L2328's stated elementary alternatives.** For one original
canonical form of active height width w, on any once-unrolled support arc,
either R2=0, the form is a shifted-state exception, or

    v2(R2) <= w+73.                                      (B2)

A canonical R2=0 form necessarily has w<=13, or is an equal-height fallback.
Consequently every nonzero canonical formal constant has |T|<=2^42.

For three distinct heights the weights are 2^w,2^v,1 with 0<v<w. Up to
overall sign the coefficients in increasing-height order are

    ((2^v-1)/g, -(2^w-1)/g, (2^w-2^v)/g),
    g=2^gcd(v,w)-1.

Only the highest-state coefficient is even, with binary valuation v. If the
last temporal coefficient is odd, k2=0. Otherwise write S=A_l-A_j and
m=l-j for the final pair. If S!=v, k2=min(S,v)<=w. If S=v, the last state
is highest and positive phase correction is less than two, so

    2^(v-1)<x_l/x_j<=2(3/2)^m<=2(3/2)^v.

(4/3)^5>4 implies v<=4. If j were lowest, the same inequality with height
difference w would imply w<=4. Thus for w>=5, f is lowest and j is middle.

For H0 above, H0=0 is the proper constant-pair exception of L2328.
Otherwise |H0|<97*2^w, so v2(H0)<=w+6. If S_total=A_l-A_f differs from
v2(H0), the unique minimum gives k2<=w+6. Equality can occur only for
w<=13: when w>=5,

    2^(w-1)<x_l/x_f<=2(3/2)^S_total
                         <=2(3/2)^(w+6)<2^(1+3(w+6)/5),

which implies w<14. For w<=13, L2328's ordinary 6w+8 bound is at most
w+73. Fallbacks have b=1 and bound 14; primitive pairs have k2=0.

The same argument shows R2=0 forces that equality case and w<=13. A zero
H0 leaves a nonzero first term and cannot make R2 zero. Apply C0 with b<=13
to obtain 2^42. This also covers a fallback with b=1.

The use of 3<4 is explicit in the v<=4 argument; q=5 does not give it.
The shifted exception remains essential and uses the actual PS x+1 bounds.

## Verification and limits

This is an author-recorded argument. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|exact finite checks]] validate their declared finite domains only. No finite pass proves the probability limits, the external premises, or L526.

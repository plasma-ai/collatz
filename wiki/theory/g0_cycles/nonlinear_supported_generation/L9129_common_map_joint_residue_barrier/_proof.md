---
name: theory/g0_cycles/nonlinear_supported_generation/L9129_common_map_joint_residue_barrier/_proof
desc: "Exact target enumeration, eventual affine guards and local denominator equations delimit the fixed-map model."
tags: []
sources: []
created: 2026-10-29T06:54:05Z
updated: 2026-10-29T06:54:05Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9129_common_map_joint_residue_barrier/_proof

***

Use C_w,D_w as in the elementary word formulas. For same-clock replacements u',v' and H(x)=lambda x+mu, the two carry equations are

    C_u'=lambda C_u+mu D_u,
    C_v'=lambda C_v+mu D_v.

For U,V the determinant X=C_U D_V-C_V D_U is nonzero, so these equations determine H uniquely:

    lambda=(C_u' D_V-C_v' D_U)/X,
    mu=(C_u'-lambda C_U)/D_U.

There are binomial(11,7)=330 positive exponent words of the U clock and binomial(9,5)=126 of the V clock. Exhausting their 41580 pairs therefore exhausts this fixed common-map model, without bounding coefficient numerators or denominators.

## Exact finite reduction

For x>=17 the source maximum of U and W is its endpoint, and that of V is its initial point. Compare the finitely many affine prefixes to these choices to check this directly. The target includes its initial H(x). On V this implies lambda<=1 for eventual strict descent; increasing requires lambda>0. No unit-slope map survives the remaining checks.

For each target phase compare its affine map Q_j H to the stated source maximum P. Write P-Q_j H=s*x+b. Eventual strict positivity is equivalent to s>0, or to s=0 and b>0. Negative s fails. When s>0, x>-b/s is a sufficient exact threshold. This classification is independent of any arbitrarily chosen large source floor.

After the U,V checks, compute the forced W carry C'=lambda C_W+mu D_W. It must be an integer and decode to a positive word of length10 and sum14. Decoding is unique: at length n>1, subtract3^(n-1) from C', take its exact positive two-adic valuation as the next exponent, divide by that power of2, and continue. The remaining one-letter carry must be1 and the remaining exponent positive. This is an exact test of literal carry membership. Apply the same eventual guard test to W.

The exhaustive integer/rational program in evidence/main.py reconstructs 707 maps and the denominator-part counts

| Part of q away from2,3 | Count |
|---:|---:|
| 25 | 86 |
| 175 | 483 |
| 7 | 18 |
| 5 | 32 |
| 35 | 88 |

The code retains neither a numerical tolerance nor a cached search premise. Each accepted pair supplies the two exact target words, the forced third word, H, and strict thresholds. This finite enumeration is part of the author-recorded proof.

## Local unpaid residue

Write H locally at a prime p dividing q as (a*x+b)/p^v, with p-integral coefficients and at least one a unit or b unit. A paid input is possible only when a is a unit. Its unique paid residue r satisfies a*r+b=0 modulo p^v. The literal carry identity also gives a*C_V+b*D_V=0, so

    D_V*r=C_V modulo p^v.

Here D_V=295 and C_V=2855. If7 divides q, this forces r=6 modulo 7. If25 divides q, division by5 and reduction modulo 5 force r=4 modulo 5. Either condition fails at the joint residue in the statement. For denominator part 5, the exhaustive list has precisely paid residues 0,1,3,4; none pays2. These cases exhaust the denominator table, proving the claim for every integer boundary with x=2 modulo 5 and x different from 6 modulo 7.

This argument does not say that such an ordinary cyclic source exists. A normalized native cycle whose class is prime to 35 gives a high diagnostic input52 modulo 175, and the evidence checks that it pays none of the 707 maps. Its native class is greater than 1. Nor does an eventual bound classify constructions tailored to a finite source interval, changing boundary maps, another parse, or peaks compared with nonlocal source phases.

## Verification scope

Author-recorded finite classification, not an independently reviewed barrier to all nonlinear constructions. Read the two equations, the positive-composition enumeration and the decoder, then run the retained evidence. The missing source-conditioned selector remains an open mathematical link.

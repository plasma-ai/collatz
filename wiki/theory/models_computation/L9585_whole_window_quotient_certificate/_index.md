---
name: theory/models_computation/L9585_whole_window_quotient_certificate
title: "L9585: exact quotient certificate for a replaced window"
desc: "Replacing a source factor has one full-modulus residual, exact phase caps, and a unique valuation decoder for each prescribed numerator."
tags: []
sources: []
id: L9585
statement: "For odd s>0, let a native positive integer cycle of x/2 or (3x+s)/2 have word UR of length p and k odd letters. Let U have length L and kappa odd letters and send u to v; let R have length h=p-L and j=k-kappa odd letters and send v to u. Write A_R=3^j and Q_R=2^h. Replace U by a binary word V of length ell and b odd letters, with unit affine numerator B_V, and assume D'=2^(ell+h)-3^(b+j)>0. Put r=3^b u+s B_V-2^ell v. The fixed cycle for VR starts at y=u+A_R r/D' and enters R at z=v+Q_R r/D'. All its phases are ordinary integers exactly when D' divides r. For t=r/D' integral and an integer cap M>=2, positivity and strict cap M hold exactly when every V prefix satisfies 1<=(A_i(u+A_R t)+s B_i)/2^i<=M-1 and every R prefix satisfies 1<=n_i+2^(h-i)3^(j_i)t<=M-1, using source phases n_i and prefix odd counts j_i. For prescribed ell,b,C, there is at most one word V with B_V=C; the valuation recursion in the proof decides existence. At positive integer endpoints y,z with integral C=(2^ell z-3^b y)/s, the decoder accepts exactly when the native ell-step orbit from y ends at z with b odd steps."
status: proved
tier: 0
depends_on: [L5210]
created: 2026-10-28T03:18:55Z
updated: 2026-10-28T03:18:55Z
---

# L9585: exact quotient certificate for a replaced window

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9585_whole_window_quotient_certificate/_proof|_proof]]: Affine composition yields the whole changed divisor; a first-odd-letter recursion decides word realization without an independence assumption.

***

**Standing.** Author-recorded algebra and conditional construction.
The [proof](_proof.md) retains the entire new denominator and all phase
inequalities. Native parity uses the literal-word criterion in
[[theory/models_computation/L5210_seam_lattice_height_region/_index|L5210]].
No existence of a nonzero, cap-valid quotient is claimed for an arbitrary
unit source.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/window_repairs|offset-13 witness]]
realizes t=-1 and a smaller cycle, displayed with length 32 instead of
24. Its least period is 8. Odd scaling preserves this certificate;
division by 13 gives rational labels and does not transfer it to offset 1.

## Verification

Read the proof, then run:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/evidence/main.py

The evidence composes the complete words independently of the residual
calculation, checks every label, exhausts the stated quotient intervals,
and tests decoder semantics. It also preserves an integral rewrite whose
maximum increases, so integrality cannot stand in for the phase caps.

## Roadmap

- [x] Full residual, integer quotient and necessary and sufficient caps.
- [x] Unique numerator decoder and its literal-orbit semantics.
- [ ] Prove source-dependent existence of a height-valid nonterminal output.

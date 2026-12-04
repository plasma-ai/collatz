---
name: theory/models_computation/L9586_positive_height_transport
title: "L9586: positive height transport pays decoding and every phase cap"
desc: "A commuting positive transport of a complete native cycle automatically decodes and strictly contracts its complete maximum when its coefficient vector remains dyadic and its phase quotient is integral."
id: L9586
statement: "Let m>=3 and s be odd integers, and let a primitive positive integer cycle of T(n)=n/2 for even n and (mn+s)/2 for odd n have length p and k odd phases. Put g=gcd(p,k), p0=p/g, k0=k/g, choose u p0+v k0=1, and use the algebra A=Q[x,x^(-1),y,y^(-1)]/(x^k0-2y^(-u),y^g-1). Rotate the word to a minimum odd height, write its odd positions t_j, and reduce H=sum_j x^(k0 t_j-p0 j)y^(u t_j+v j) in the basis e_j=x^hbar_j y^rbar_j, where hbar_j=(-p0 j) mod k0 and rbar_j=(j+u hbar_j)/k0 mod g. Its coefficients C_j are powers of two. For the corresponding odd integer phases n_j put U_j=C_j n_j. Multiplication K by x^p0 y^(-v) satisfies (K-mI)U=sC and KC>=2C. Let P be a finite nonnegative rational combination of Laurent monomial multiplications, with positive coefficients on at least two distinct phase permutations. If every coefficient of C'=PC is a dyadic power, then C' decodes, up to a common monomial normalization, to a word of type (p,k). Its fixed odd phases are (PU)_j/C'_j, positive and strictly below max_j n_j; every complete phase is below the source maximum. This cycle is native integral if and only if any one of those odd-phase ratios is an integer. In particular, for P=F/q with nonnegative integral monomial combination F whose matrix is integral, positive odd q, and integral C', nativity is equivalent to q dividing one, hence every, component of FU. For a nonterminal unit 3x+1 source any such native output is nonterminal."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# L9586: positive height transport pays decoding and every phase cap

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9586_positive_height_transport/_proof|_proof]]: The height algebra turns word ordering into KC>=2C and native labels into (K-mI)U=sC; positive commuting operators preserve the first inequality and average the labels.

***

**Standing.** Author-recorded conditional theorem. The
[proof](_proof.md) uses one complete native source and retains the full
divisor 2^p-m^k. It asserts no universally available transport.

The construction removes separate word-order and height obligations from
the positive class. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/_index|height transport sketch]]
still needs a unit-source implication supplying power closure and native
phase divisibility. Its signed alternatives must pay their phase caps
explicitly. No claim of a solution of L526 or of independent review is made.

## Verification

Read the proof and run, from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/evidence/main.py

The exact checks cover the full-modulus dictionary, native phase identity,
positive decoding, all phases of the retained transports, and controls.
They supplement the general argument; finite examples do not supply P.

## Roadmap

- [x] Full divisor, complete decoder, positive averages, and complete cap.
- [x] Exact native phase criterion and unit nonterminality.
- [ ] Supply an admissible transport from a hypothetical unit source, as
  stated in the linked research sketch.

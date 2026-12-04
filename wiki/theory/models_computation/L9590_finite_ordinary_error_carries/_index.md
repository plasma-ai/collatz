---
name: theory/models_computation/L9590_finite_ordinary_error_carries
title: "L9590: finite ordinary-error carry selection"
desc: "A strict carry collar reduces every dyadic scale and winding to finitely many ordinary seeds, with exact native reconstruction and complete height descent."
id: L9590
statement: "Let m>=3 and s> -m be odd integers, and let n_j be the k odd phases of a positive native shortcut mx+s cycle, with actual gaps ell_j, sum ell_j=p, and n_0=N=max n_j. Fix an integer 0<=R<N/2. Every closed state orbit n_j-c_j=2^e_j y_j with dyadic c_j, integer e_j, positive odd integers y_j<N and |c_j|<=R is found from the integer seeds c_0 in [-R,R] by literal odd iteration and e_(j+1)=e_j+v2(m y_j+s)-ell_j. Reject a cap or collar exit; a repeated pair (j,y) with equal exponent closes a certificate, and with unequal exponent can never close one. Each seed requires at most k(N-1)/2 distinct accepted pairs. A closed orbit of a source laps reconstructs an ordinary native cycle of displayed type (ap,ak), full affine divisibility, and strictly smaller complete maximum. For a nonterminal unit 3x+1 source the output is nonterminal. This is a complete finite test within the chosen collar, not an existence theorem."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:40:00Z
updated: 2026-10-28T09:50:53Z
---

# L9590: finite ordinary-error carry selection

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9590_finite_ordinary_error_carries/_proof|_proof]]: The ordinary maximum makes anchor carries integral; finite physical pairs detect all possible returns and reconstruct integral certificates.

***

**Standing.** Author-recorded. The theorem covers all scales and all
windings inside a specified collar. Nonemptiness for a hypothetical
nonterminal unit source remains open.

The [proof](_proof.md) uses the ordinary source maximum to obtain the
finite seed list, then reconstructs every intermediate native phase.
It does not assume invertibility of a height vector or divide by the
offset. The source-dependent choice

    R=min(min_j n_j-1,(N-1)/2)

is an integer and keeps n_j-c_j strictly positive.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/_index|carry construction]]
retains its open unit-source supplier. Its
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/calibration|calibration]]
includes a source-only success at offset 10289 and an exact local unit
counterexample to automatic preservation of the cap.

## Verification

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/evidence/main.py

The evidence reconstructs full words, all labels, integer carry rows,
the entire edited affine divisor, and the stated finite control domains.
The infinite completeness statement rests on the written proof.

## Roadmap

- [x] Finite anchor seeds at every dyadic scale and winding.
- [x] Literal decoder, full divisor, complete cap and unit nonterminality.
- [ ] Prove that the complete unit source forces a successful seed, or
  replace the collar while retaining these obligations.

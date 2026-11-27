---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/nonlinear_lifts
desc: "A literal degree-25 lift escapes an affine minimum, while ordinary forcing and frozen support remain open."
tags: []
sources: []
created: "2026-10-29T13:26:56Z"
updated: 2026-10-29T13:44:39Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/nonlinear_lifts

***

Write T_a(x)=(3x+1)/2^a for a positive integer letter. For a word w
of length N and sum A, write T_w(x)=(3^N x+C_w)/2^A,
D_w=2^A-3^N and q_w=C_w/D_w. A positive cyclic word has D_w>0.
Its reduced denominator is coprime to 6. Put R=Z[1/6].

**Accepted nonlinear escapefrom an affine minimum.** Let

    U=(1,2,1,1,1,1,1,1,1,3,3,1,1,2,3,1,2,1,6).

Its clock is (19,33), denominator 125, and minimum 47/125. The exact
`power_census.py 125 47` certificate resolves every odd native start through
47: this is the only cycle of ratio 33/19 with minimum at most 47. Therefore
it is a minimum in the whole denominator-dividing-125 class.

The native3125 orbit through 1163 has primitive clock (95,165), exact
denominator 3125 at every phase, and minimum

    r=1163/3125=47/125-12/3125.

Its exact word W is retained in `evidence/assets/witnesses.json`. For V=W^5,

    F(x)=2584*5^70*(x-47/125)^25+1163/3125
    F T_U=T_V F.

All expanded coefficients are integers. Target clock (475,825) is 25 times
the source clock. The script checks the full centered identity, all native
valuations, all denominators, and primitive periods 19 and 95. This is a
literal conductor lift, unlike the rejected formal quintic. The five
length-19 parts of W have sums 26,29,38,36,36, so L9117's equal-clock
transposition obstruction does not apply.

This example does not force an ordinary target: its source minimum is below
1, outside the ordinary nontrivial range. The target numerator 1163 is a
prime absent from every source-state numerator even after adjoining 2,3,5,
so frozen support fails. F is reconstructed from a known literal target;
the coefficient theorem alone does not produce that target.

**Harder first tests.** Complete lower-start certificates at denominators
3125 and 15625 show that 187/5 remains the least same-ratio point. Hence
a free polynomial dip from native5 at ratio 27/17 requires degree divisible
by 5^6=15625. Every start resolves; a period cutoff rejects none. At the
above-3 minimum 899/125 of ratio 59/37, the bounds 899*d/125 at d=78125
and 390625 likewise yield no smaller same-ratio point, with no unresolved
starts. These are finite denominator barriers, not all-degree theorems.

Remaining input: the native125 nonlinear repair is accepted, but small-degree
repairs fail on the stronger native5 control. A source-derived literal
prime-power word lift remains missing. Increasing degree or fitting F after
finding its target cannot substitute for ordinary source forcing.

## Run-count interface

The complete native class checks give these cyclic one-run counts at minima:

| d | rho | minimum Y | period | one-runs |
|---:|---:|---:|---:|---:|
| 5 | 27/17 | 187 | 17 | 4 |
| 13 | 8/5 | 131 | 15 | 4 |
| 47 | 7/4 | 25 | 16 | 5 |
| 73 | 15/8 | 19 | 32 | 7 |
| 119 | 25/14 | 1 | 42 | 10 |
| 191 | 8/5 | 961 | 25 | 5 |

A denominator-blind free cover of every word with more than nine one-runs
therefore fails on native119. Larger thresholds or ordinary-specific
hypotheses are not refuted. No uniform bound on runs of class minima is
proved. A transcendence or published m-cycle premise remains an import
requiring its exact source and rederivation; none is used. Both interfaces
of the proposed hybrid remain **open**.

[[theory/g0_cycles/nonlinear_supported_generation/L12424_sharp_polynomial_conductor/_proof|L12424 proves the sharp coefficient construction used here]]. Required source and target words are retained in `evidence/assets/witnesses.json`; the evidence recomputes all stated certificates.

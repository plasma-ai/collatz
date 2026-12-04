---
name: theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count/consumer
desc: "An explicit count constant gives a period cutoff below the retained finite exclusion; its count premise remains unproved."
tags: []
sources: []
created: 2026-10-29T10:52:00Z
updated: 2026-10-29T10:52:00Z
---

# theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count/consumer

***

The following is a sufficient input, not an established theorem. Use the
fixed-depth correlated join of
[[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]]:

    For every remaining coprime good band cell r>q_35227,
    |J(r,A)| <= 2^4096 * B^(1/16),   B=3h_hi+1.

M and n are fixed to the first native powers strictly above B. They are
not existential unbounded depths. This avoids the basin-lemma issue
in [[theory/models_computation/ordered_phase_cover/L11021_good_cell_basin/_index|L11021]] and permits a concrete cutoff calculation. The constant
is intentionally generous; it is specified so the finite overlap can
be checked. The five native empty joins are retained in [[research/models_computation/ordered_phase_cover/residue_windows|the finite window tests]]. No proof of its uniform bound is obtained.

**Conditional reduction -- proved, author.** A hypothetical source has
r<=|J|. Since U<=C_*/2, its h>=h_lo implies h_hi<=2h, whence
B<=6h+1<=7h. Under [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 only at its claims-checked, proof-not-verified source qualification]],
h<360*r^(143/10), so B<2520*r^(143/10). The proposed estimate gives

    r^(17/160) < 2^4096 * 2520^(1/16) < 2^4097,
    r < 2^38560.

The last exponent is exact: 4097*160=38560*17. The denominator
q_35227 has 18048 decimal digits by [[theory/models_computation/ordered_phase_cover/L11015_finite_band_exclusion/_index|L11015]], hence is at least 10^18047,
which is greater than 2^59000 and therefore greater than 2^38560.
Consequently this specified input, together with qualified L328 and
L11015, WOULD exclude the entire band. The uncontrolled-constant gap
of an unspecified-constant asymptotic composition is absent from this conditional statement. The three elementary inequalities are also checked by `util/end_small_checks.py`.

This would still be a band milestone, not L526. No independent reviewer has classified
this quantitative input as a strictly weaker K statement. No K standing,
unconditional Rhin premise, or completed band proof is claimed.

The height comparison consumes
[[theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds/_index|L11014's h<r/delta bound]].
The open count premise, the qualified analytic premise and the finite
exclusion are distinct inputs. A bound C*B^theta with unspecified C
and theta<1/14.3 gives only eventual exclusion until its finite overlap
is supplied. No prescribed-height bound is inferred for arbitrary cycles.

---
name: theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/dependency_sandwich
desc: "Exact dependency-set inequalities have no per-block defect, but do not imply equal floored and unfloored rates."
tags: []
sources: []
created: 2026-10-27T11:50:49Z
updated: 2026-10-27T11:50:49Z
---

# theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/dependency_sandwich

***

Use G_uv=G_v o G_u and H_uv=H_v o H_u. Each sparse row has a
nonempty set of shifted counter arguments. H has no floors or constants;
G adds outer zero floors and may have additional finite constants in max
rows only. For nonempty output sets T let D_v(T) be the union of their
syntactic input dependencies, propagated backwards through v. Put

    f_T(w)=min_(i in T) H_w(0)_i,
    g_T(w)=max_(i in T) G_w(0)_i.

Then

    f_T(uv)>=f_T(v)+f_(D_v(T))(u),
    g_T(uv)<=g_T(v)+g_(D_v(T))(u).

For the lower bound, each H_v output is monotone and topical on its
dependency coordinates, so its incoming minimum bounds the common
translation from H_v(0). Taking the larger union of dependencies only
weakens this lower bound. For the upper bound G_v is monotone and
upper-subhomogeneous under nonnegative common translations. The incoming
G_u(0) is nonnegative, and its maximum dependency coordinate supplies that
translation. Constants in max rows preserve this property.

For w=u_1...u_r set T_r={0}, T_(s-1)=D_(u_s)(T_s). The exact iterated bound is

    min p(1)+sum_s f_(T_s)(u_s) <= p_0(w)
          <= max p(1)+sum_s g_(T_s)(u_s).

Indeed H_w(p(1))<=G_w(p(1)), while G_w(p(1))<=G_w(0)+max p(1).
There is no error proportional to the number of blocks.

These inequalities do not imply a common rate. Even the scalar maps
H_0(x)=H_1(x)=x-1 have zero unfloored spread but f(w)=-|w| and g(w)=0.
Floors clip a common rate at zero; the relevant supersolution must be
proved. Nor does failure of a uniform sublinear estimate alone imply a
positive-density family of linear separations.

The finite-state transfer in the [main proof](_proof.md) resolves joint
state/block frequencies for a fixed automaton. A sparse-counter application
must still construct the correct cocycles, prove sublinear expected width,
and justify the actual phase selection and floor treatment.

---
name: theory/models_computation/pair_trace/L10694_instantaneous_credited_cut_payment/_refutation
desc: "Even after exact carry credit, instantaneous payment fails for the full law at the fixed cut 47 and depth 26."
tags: []
sources: []
created: 2026-10-28T17:24:00Z
updated: 2026-10-28T17:24:00Z
---

# theory/models_computation/pair_trace/L10694_instantaneous_credited_cut_payment/_refutation

***

## Complete companion tail

Fix the same first-copy sources 2,5,...,47 at every horizon. Enumerate
only the 32768 canonical companions j<=L=98303 at depths 22,26,28,55.
Their positive pair terms are computed with integer arithmetic and
160-bit fourth-root enclosures. The negative terminal term still uses
the COMPLETE companion mass kappa^n, not the truncated mass.

For every omitted canonical j, theta_n(j)>=j and w_n(j)<=a^n.
Thus, with W_n=sum_(m<=47)w_n(m), the omitted positive pair terms obey

    tail <= (9/2)W_n a^n sum_(j>L,j=2 mod3)j^(-2)
         <= (3/2)W_n a^n/L.

The last step follows by integrating t^(-2) along the progression
L+3,L+6,...; the infinite progression bounds the actual finite tail.
The explicit partial sum, with the full terminal subtraction, is a
lower bound, and adding this tail gives an upper bound for the complete
actual law. It is not a truncated-law substitution.

The retained exact calculation encloses

    0.0876006909835661 <= E_26^[47] <= 0.0890934646547991,
    0.0947394617743545 <= E_28^[47] <= 0.0966785935444073.

From L10692, Rhat_26=E_28-E_26-I_26+L_26. Use L_26>=0 and
the rigorous bound I_26<=b_26 with the same sixteen source weights.
The computed lower bound is

    Rhat_26^[47] >= 28228219251493/5000000000000000 > 1/200.

This is an actual fixed-cut counterexample with all companions included
by the tail estimate. Both original source anchors 41 and 47 of 27 and
31 belong to this cut. The same computation gives complete-law bounds

    E_22^[47] in [0.1261396125687882,0.1272277467515915],
    E_55^[47] in [0.0203264218915518,0.0335583104979870].

## Failure of future-boundary-only monotonicity

The whole first-copy cut is born by n=26. L10693 and the exact weights give

    F_26(47)<=(16/11)b_26<=2569230959/5000000000000000<10^(-6),
    E_28^[47]-E_26^[47]-(16/11)b_26
       >=56454832733637/10000000000000000>1/200.

For every correction satisfying 0<=P_26<=(16/11)b_26 and P_28>=0,
therefore E_28+P_28>E_26+P_26. The exact future correction F is included.
This scopes the failure to spending the remaining boundary budget.
A larger original-source potential or credit from earlier negative
signed current is not ruled out.

## Evidence and the surviving repair

The credit_tail module recomputes these rational bounds from the stated
inputs. No saved diagnostics are read as evidence. The analytic tail
argument is essential to interpreting its output. Its proof and numerical
refutation are author-recorded; no independent review is asserted.

The proposed repair retains past current, P_(r,K)=C_(M,r)-Bhat_(r,K).
Its nonnegativity is the missing estimate, not a consequence of writing
this formula. At M=47, the bound 4730649 in L10692 makes that construction
nonnegative at every horizon. Arbitrary fixed M remains open.

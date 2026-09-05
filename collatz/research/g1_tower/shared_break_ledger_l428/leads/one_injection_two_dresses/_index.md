---
name: research/g1_tower/shared_break_ledger_l428/leads/one_injection_two_dresses
desc: |
  Two exact window-bank identities, verified on 3,004,416 windows
  each: odd bank P = (x_k/x_e)·2^(k−e)/3^O, even bank
  Q = ((x_k+1)/(x_e+1))·2^(k−e)/3^O, and W-tameness holds iff the
  even bank clears Q_k ≥ (x_k+1)/(2^W (x_0+1)) — tameness IS a bank
  floor. The common-injection obligation is DISCHARGED as a normal
  form (INJ(W,Ψ,C), both dresses literal projections, one-bit
  transfer exact on 59,624 windows) and REFUTED as a supplier: H2
  tameness is the even dress verbatim, H1 supplies no bank floor.
tags: []
sources: []
status: open
created: 2026-07-29T22:15:27Z
updated: 2026-09-05T00:54:50Z
---

# research/g1_tower/shared_break_ledger_l428/leads/one_injection_two_dresses

[[research/g1_tower/shared_break_ledger_l428/leads/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/leads/one_injection_two_dresses/evidence/_index|evidence/]]: Fraction-exact verification of both bank identities on 3,004,416
windows each and the bank-floor equivalence on 657,920 cases
(643,242 antecedent-true); word and endpoint mutation controls both
fire on one-step witnesses.

***

**Status: open.**

**The two dresses.** On any shortcut-orbit window `[e, k)` with `O` odd
steps, the two bank columns

```
P_[e,k) = (x_k / x_e) · 2^(k−e) / 3^O          (odd bank)
Q_[e,k) = ((x_k+1)/(x_e+1)) · 2^(k−e) / 3^O    (even bank)
```

are exact identities — the bank column is determined by the endpoints and
the word, nothing else — and `W`-tameness holds at time `k` iff the even
bank clears the floor `Q_k ≥ (x_k+1)/(2^W (x_0+1))`: tameness IS a bank
floor. The two banks differ exactly by the `+1` shift (`x` versus
`x+1`) — the seam where the additive sign datum of
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]] enters, read in
orbit-affine form.

**What this buys.** The H2-side dress (excursion law, even bank) is
auto-supplied wherever a tameness hypothesis stands, because the floor is
the hypothesis; the H1-side dress (upper law, odd bank) has no such
supplier — the face asymmetry the break-ledger's injection accounting
prices.

**The named obligation.** The organizing assertion — that the open H1
upper law and the open H2 excursion law are consequences of ONE
quantified injection, minted once at the demand-rate-law door — is not
yet a stated theorem anywhere on disk. This entry deliberately holds only
the two verified dresses; the common statement is the door owner's mint,
and any consumer citing "one injection" before that mint lands is citing
an obligation, not a result.

**What would sharpen it.** The quantified common statement itself, with
both dresses derived from it; or a counterexample separating the dresses
(which would kill the consolidation and is cheap to look for once the
statement exists).

## The obligation, settled: DISCHARGED as a normal form, REFUTED as a supplier

**The one injection, as a statement schema.** For a shortcut-orbit
window `I = [e, k)` write `P_I` and `Q_I` for the two banks above and
`J(I) := min(log2 P_I, log2 Q_I)`. The exact common statement is:

> **INJ(W, Ψ, C).** For every window `I` in the family `W`:
> `J(I) ≥ Ψ(I) − C`.

The family `W`, the rate currency `Ψ`, and every eventual quantifier must
be stated before this becomes a theorem. This is the single injection;
its two dresses are **literal projections**:
INJ ⟹ `log2 P_I ≥ Ψ(I) − C` and `log2 Q_I ≥ Ψ(I) − C`. Conversely,
either dress at constant `C` implies INJ at constant `C + 1`, because the
two banks differ by less than one bit:

    log2 Q_I − log2 P_I = log2(1 + 1/x_k) − log2(1 + 1/x_e),
    |log2 P_I − log2 Q_I| < 1.                                (CI)

So at any unbounded rate scale, odd-bank and even-bank quantitative laws
are equivalent up to one additive bit. The dress derivations are complete
and exact; (CI) is exactly where the `+1` enters (the `x` versus `x + 1`
shift). Verified on 59,624 exact windows — both product identities and
the factor bound — with the endpoint-swap mutation control firing on all
59,624.

**H2 specialization: tameness IS the even dress, verbatim.** For a prefix
`I = [0, k)`, `W`-tameness is exactly `3^{O(k)} ≤ 2^{k+W}`, equivalently
`log2 Q_I ≥ log2((x_k+1)/(x_0+1)) − W`. Taking
`Ψ_H2(I) = log2((x_k+1)/(x_0+1)) − W` supplies the even dress directly
from the hypothesis and, by the one-bit comparison, the odd dress at
constant 1.

**H1 specialization: no supplier exists.** The desired rate would use
L577's clearance currency — `Ψ_H1(I) = F(Q(I))` with `F(V) → ∞`,
quantified eventually over every late pd anchor — and INJ with that
choice would supply both dresses. But **no hypothesis presently supplies
INJ on that family**: H2 tameness *is already* a `Q_I`-bank floor, so its
premise instantiates the schema; H1 TENDING constrains clearance, not
either bank, and replacing the missing implication clearance → `J` by the
schema would merely rename the demand-rate-law door. **H1 supplies no
bank floor** — the hoped-for common supplier is an unstated assumption,
now exhibited as such. The prepaid-agreement fence sharpens the
prohibition: no word-uniform `O(1)` constant is available (the measured
prepayment constant grows 40 → 58 between four- and eight-hop windows —
the
[[research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/_index|prepaid_agreement_ledger]]
lead), so a lawful H1 candidate must put the growth into `Ψ`/`C`, charge
paid digits, or consume the infinite tail; the saturated flat family
additionally prevents a clearance-only local choice of `Ψ`.

**Outcome, stated exactly.** The "one injection" exists as a rigorous
*normal form*, not as the missing quantitative theorem: the algebraic
consolidation is genuine, and the hoped-for common supplier is refuted as
an unstated assumption. The lead stays OPEN on the two verified dresses;
the named obligation above converts from "unstated" to "stated and
supplier-refuted". Door cross-reference: the tail-consuming instrument
verdict on
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
carries this outcome as its part (c), with the common-bank algebra
recorded on that door's dead list (not a common supplier — walling brick
(CI) above).

## Owner's grade (the owning front)

**Recorded assessment: adopted as an obligation record, with claim creation
deferred.** The common-injection obligation is real and stands as recorded
above. The
remaining scope question is the demand-rate-law door's bar, now
entropy-side integrality
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]),
so the common-injection statement still needs to be restated against that
bar. Its independent-verification obligation remains open; a claim may be
recorded or reused provisionally with these gaps explicit. Review is
commissioned only when pivotal uncertainty threatens substantial wasted
downstream effort on a meaningful proof route, and tier promotion still
requires the corresponding independent warrant.

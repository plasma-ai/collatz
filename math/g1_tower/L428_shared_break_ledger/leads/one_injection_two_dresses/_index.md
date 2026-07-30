---
name: g1_tower/L428_shared_break_ledger/leads/one_injection_two_dresses
desc: |
  Two exact window-bank identities, verified on 3,004,416 windows
  each: odd bank P = (x_k/x_e)·2^(k−e)/3^O, even bank
  Q = ((x_k+1)/(x_e+1))·2^(k−e)/3^O, and W-tameness holds iff the
  even bank clears Q_k ≥ (x_k+1)/(2^W (x_0+1)) — tameness IS a bank
  floor. The claimed common injection behind the H1 upper law and H2
  excursion law remains an unstated proof obligation; this entry
  holds the two verified dresses and names the missing theorem.
tags: []
sources: []
status: open
created: 2026-07-29T22:15:27Z
updated: 2026-07-29T22:15:27Z
---

# g1_tower/L428_shared_break_ledger/leads/one_injection_two_dresses

[[g1_tower/L428_shared_break_ledger/leads/_index|..]]

[[g1_tower/L428_shared_break_ledger/leads/one_injection_two_dresses/evidence/_index|evidence/]]: Fraction-exact verification of both bank identities on 3,004,416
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
[[wall/sign_datum/L146_additive_sign_datum/_index|L146]] enters, read in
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

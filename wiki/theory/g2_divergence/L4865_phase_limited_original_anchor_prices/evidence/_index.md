---
name: theory/g2_divergence/L4865_phase_limited_original_anchor_prices/evidence
title: "Original anchor prices on fixed expanding-phase histories — evidence"
desc: "Re-runnable exact finite checks, with their mathematical scope and limitations."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:16:24Z
---

# Original anchor prices on fixed expanding-phase histories — evidence

[[theory/g2_divergence/L4865_phase_limited_original_anchor_prices/_index|..]]

[[theory/g2_divergence/L4865_phase_limited_original_anchor_prices/evidence/main.py|main.py]]: ...

***

Run the command on the card from the repository root. Python integers,
fractions and `tools.Checker` are the only dependencies. Quick mode runs the
same exact domain. Expected runtime is under two minutes.

The driver checks 20018 plus-two departures (b=3,...,12 and Y=1,...,2000,
plus b=3,7,20, q=10,50,100 and both valuation parities), then complete
paired histories of all 20000 odd originals from 3 through 40001. It checks
52847 occurrences of the three special center families. The structured
complete-prefix suite has 900 cases, up to 3027-bit originals, and includes
38 fixed original histories, among them 27 and 23547. Its original prefixes
vary r in {5,10}, q in {29,50,100}, return count in {0,1,2,4,8}, common
run in {0,1,5}, half-valuation in {0,1,5,20,80}, and both exits.

A separate exploratory suite uses 1440 complete prefixes with 1,2,4,8,16
return words and q_j=29+j or 29 plus binary digit-sum parity, r=5,10,
final C count 0,29,64, common run 0,2,6, valuation 1,8,64,256, and
both departure families. These reach 2751-bit originals and sixteen return
phases. Its no-price-failure result tests an open extension; it does not
certify uniformity in unbounded phase count. The driver replays the ternary
27 and quinary 5 controls and the counterexample a=42,M=412 to M_a<=a.

All guards, fixed seeds and arithmetic are local and exact. Whole original
prefixes are realized before any later window is examined. No finite census
is an occurrence theorem, an ineffective threshold computation, or proof of
universal later payment. The infinite price statements rely on the written
conditional proof, not on these tests.

---
name: g2_divergence/L566_carry_four_gap_reduction/leads/complexity_transfer_ledger/evidence
desc: |
  The shape kill executed in exact arithmetic: one NP-emptiness
  typing erected over four Pi-1 sentences from three unrelated
  subject matters at both truth values, and the same section
  verifier erected at floors straddling each toy coset minimum, so
  emptiness flips while the typing does not. Carries an independent
  re-derivation of the section identity, the predecessor lemma
  behind the run-closer census, and the parity bijection separating
  the two censuses. Exit 0 confirms the docket.
tags: []
sources: []
created: 2026-07-30T03:48:00Z
updated: 2026-07-30T03:48:00Z
---

# g2_divergence/L566_carry_four_gap_reduction/leads/complexity_transfer_ledger/evidence

[[g2_divergence/L566_carry_four_gap_reduction/leads/complexity_transfer_ledger/_index|..]]

[[g2_divergence/L566_carry_four_gap_reduction/leads/complexity_transfer_ledger/evidence/main.py|main.py]]:
the deterministic exact-integer driver. It rebuilds the conductors
\(D=|2^A-3^K|\) and the sign/index anchors at \((A,K)=(5,3),(8,5),(19,12)\);
checks the walked section against \(\langle b2^{-t}\rangle_D\) at every offset;
re-derives the borrow predecessor \(\mathrm{pred}(y)=2y\) if \(2y<D\) else
\(2y-D\), hence the run-closer characterisation; verifies the parity bijection
\(e\mapsto e/2\) from even states onto states below \(D/2\); and then fires the
two covariance kills — the floor kill (same verifier at \(F=m(C)\) and
\(F=m(C)+1\); the second returns an explicit witness offset re-checked without a
walk) and the shape kill (the same emptiness typing over a false control, a true
control, and the section fragment at both truth values).

***

Run `python3 main.py`. Standard library only, exact integers, deterministic;
the docket prints every check and the re-derived census table. Exit 0 confirms
every positive identity and both kills.

It proves no windowed lower bound, no hardness, and no absence certificate. The
kills are covariance demonstrations: they show what the complexity typing
cannot see, not that any bound holds.

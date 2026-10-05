---
name: research/g1_tower/shared_break_ledger_l428/leads/uniform_flat_run_law/evidence/construction_note
title: Arbitrarily long flat pd-anchor runs (tier-0 experiment note)
desc: |
  The general flat-run construction: scheduling g_i = -d_i (mod 3)
  with d_{i+1} = (5d_i + 2g_i)/3 yields arbitrarily long constant-U
  anchor runs; the parity-cylinder affine law plus 2 generating
  (Z/3^q Z)^x completes every finite word by a power-of-two tail to
  a positive orbit reaching 1, the scheduled anchors global pd by
  score comparison.
tags: []
sources: []
created: 2026-07-29T15:45:30Z
updated: 2026-07-29T15:45:30Z
---

# Arbitrarily long flat pd-anchor runs (tier-0 experiment note)

***

This note adversarially tests only [03-M5]'s first minted target.  It is not a
claim filing.

Let an anchor block have depth \(d_i\), even gap \(g_i\), and anchor clock
\(\rho_i\).  Consecutive-anchor scores
\(U_i=3d_i-2\rho_i\) are equal exactly when

\[
3d_{i+1}=5d_i+2g_i,
\qquad \rho_{i+1}-\rho_i=d_i+g_i.
\]

Starting at \(d_0=1\), choose \(g_i\in\{1,2,3\}\) to be the least positive
integer congruent to \(-d_i\pmod 3\), and put
\(d_{i+1}=(5d_i+2g_i)/3\).  This gives a positive integral depth forever and
keeps every \(U_i=3\).  For any prescribed \(L\), the finite parity word

\[
1^{d_0}0^{g_0}1^{d_1}0^{g_1}\cdots
1^{d_{L-1}}0^{g_{L-1}}1^{d_L}
\]

therefore prescribes \(L\) consecutive flat anchor decrements.

It remains to ensure that these finite-prefix records are genuine global pd
anchors of a positive orbit, rather than records only at a truncation horizon.
The standard parity-cylinder induction is enough and is repeated here.  If the
word has length \(n\) and \(q\) odd letters, there is a residue
\(r\bmod 2^n\) such that every \(x=r+k2^n\) realizes it, and

\[
T^n(r+k2^n)=A+3^qk,\qquad A=T^n(r).
\]

The word ends in an odd letter, so \(A\not\equiv0\pmod3\).  The element \(2\)
generates \((\mathbb Z/3^q\mathbb Z)^\times\): its order is
\(2\cdot3^{q-1}\), by the base case modulo \(3\) and
\[
v_3(2^{2\cdot3^j}-1)
=v_3(4^{3^j}-1)=v_3(4-1)+v_3(3^j)=j+1
\]
(LTE).  Hence choose \(t\), enlarged by a multiple of the order if needed,
with \(2^t\equiv A\pmod {3^q}\) and \(2^t>A\).  Then
\(k=(2^t-A)/3^q\) is a nonnegative integer and the corresponding positive
seed realizes the word, reaches \(2^t\), and then halves to \(1\).

Inside the prescribed word, every non-anchor odd time has score \(3-5s<3\)
after \(s>0\) run steps, and every even time has score \(-2j<3\).  After the
word, the power-of-two tail has depth zero until it reaches \(1\), whose
anchor score is \(3-2(n+t)<3\); later \(1\)-cycle anchor scores decrease
strictly.  Thus the prescribed equal-score anchors are consecutive **global**
pd anchors.  Consequently flat pd-anchor runs have no universal finite length
bound on positive (indeed convergent) Collatz orbits.

For \(L=3\), `probe.py` gives the compact explicit witness
\(n=908577341\), whose first four pd anchors are
\((\rho,d,U)=(0,1,3),(3,3,3),(9,7,3),(18,13,3)\), and whose orbit reaches
\(1\) after 258 shortcut steps.

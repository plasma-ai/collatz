---
name: theory/models_computation/source_elimination/L10051_original_priced_word_mergers
desc: Two exact exponent-progression originals meet their rank-2^(A+3) donor at endpoint clocks 902 and 13955.
tags: []
sources: []
id: L10051
statement: "Set N=181549864782+188286357654*j, A=2N/3+2, K=(2^(N+6)+17)/3^23, n=2^30*K-5 and R=n+1 for j>=0. Let j_r and j_e be the two explicit integers in the proof. If j equals j_r modulo 2^898, then T^(N+938)(n)=T^(A+905)(2^(A+3)-1); if j equals j_e modulo 2^13951, then T^(N+13991)(n)=T^(A+13958)(2^(A+3)-1). In both cases rho(n)=R and rho(2^(A+3)-1)=2^(A+3)<R. The endpoint words from 3^A-10 and 3^(A+3)-1 have respective lengths 902 and 13955, odd counts (506,503) and (7026,7023), and first formal absorption through gates (-1,-1,0) and (1,1,1) in the integral decoder. The two congruences are sharp guards for their respective source words."
status: proved
tier: 0
depends_on: [L10050]
created: 2026-10-28T17:30:31Z
updated: 2026-10-28T17:30:31Z
---

# theory/models_computation/source_elimination/L10051_original_priced_word_mergers

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10051_original_priced_word_mergers/_proof|_proof]]: Complete fixed-original inputs, native endpoint reduction, exact word identities and sharp binary guards.

***

The [proof](_proof.md) supplies the two literal integers, native endpoint
reduction, original prices, clock translation and guard argument.
Both full endpoint words are retained in
`wiki/research/models_computation/native_quotient/evidence/assets/calibrations.json`.
The result is author-recorded with executable exact witnesses.

**Dependency role.**
[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_index|L10050 supplies the exact decoder and original-rank payment consumer]].

Run `uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part payments`.
It recomputes every letter from the retained integers and composes the
two words separately. No cached success output is read.

## Roadmap

These payment guards are proved at author scope. The
[[research/models_computation/native_quotient/_index|remaining source coverage problem]]
is open; neither guard is a classification of all paying originals.

---
name: theory/g0_cycles/L11680_binary_phase_difference_valuations/_proof
desc: "For binary exponent cycles, common future and past words give exact 2-adic and 3-adic phase-difference valuations."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11680_binary_phase_difference_valuations/_proof

***

Matching following letters a transport a difference by 3/2^a. At the
first mismatch the two exponents are 1 and 2, and subtracting the two
source equations gives

\[
3(X_r-X_s)=2X_{r+1}-4X_{s+1}
\]

or its negative with the phases exchanged. Both next phases are odd, so
the right side has exact 2-valuation 1. Transporting back across the
common future proves v2(X_i-X_j)=R_f+1.

Matching preceding letters contribute one factor 3 per step, since their
denominators are powers of 2. At the first incoming mismatch, the source
equations give the two current phases modulo 3 as 2^(-1)d and 2^(-2)d.
They differ because d is prime to 3. The difference there has 3-valuation
zero, proving v3(X_i-X_j)=p. Primitivity makes the matching runs finite.

For arbitrary positive exponents, the forward endpoint valuation is the
smaller of the two unequal exponents. The backward endpoint can remain
divisible by 3 when unequal incoming exponents have the same parity, so
the binary formula for p does not generalize without an additional term.

---
name: theory/g0_cycles/L11649_two_clock_lag_interpolation
desc: "Two clock levels and exact source phase residues give a literal integer interpolation with strict extrema descent."
tags: []
sources: []
id: L11649
statement: |
  Let m>=3 and d be odd integers, with m positive. Let X_j be a positive odd integer cycle satisfying m X_j+d=2^e_j X_(j+1), with original primitive period K>=2 and e_j>=1. Extend e periodically and set S_0=0, S_(j+1)-S_j=e_j. Fix 0<t<K such that B_j=S_j-S_(j-t) takes exactly two values b,b+g, where g>=2, and put I_j=(B_j-b)/g. For 1<=r<g set L=2^g-1, a=2^r-1, c=2^g-2^r, N=L/(2^gcd(g,r)-1), and f_j=e_(j-t)+r(I_(j+1)-I_j). Define Y_j=(a X_j+c X_(j-t))/L when I_j=0, and Y_j=(2^(g-r)a X_j+(2^(g-r)-1)X_(j-t))/L when I_j=1. Then f_j>=1, sum f=sum e, and mY_j+d=2^f_j Y_(j+1) on the whole closed target. All Y_j are integers if and only if N divides X_j-X_(j-t) for every j; in that case they are positive odd integers with the declared exact valuations. Moreover min X<min Y and max Y<max X, and the actual primitive target period divides K. Thus if min X>1 the admitted target avoids 1 and has smaller original lexicographic rank (primitive odd period, maximum). Retaining e,t,r gives the explicit inverse in the proof.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:57:18Z
---

# theory/g0_cycles/L11649_two_clock_lag_interpolation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11649_two_clock_lag_interpolation/_proof|_proof]]: Exact argument and scope of L11649.

***

**Statement.** Let m>=3 and d be odd integers, with m positive. Let X_j be a positive odd integer cycle satisfying m X_j+d=2^e_j X_(j+1), with original primitive period K>=2 and e_j>=1. Extend e periodically and set S_0=0, S_(j+1)-S_j=e_j. Fix 0<t<K such that B_j=S_j-S_(j-t) takes exactly two values b,b+g, where g>=2, and put I_j=(B_j-b)/g. For 1<=r<g set L=2^g-1, a=2^r-1, c=2^g-2^r, N=L/(2^gcd(g,r)-1), and f_j=e_(j-t)+r(I_(j+1)-I_j). Define Y_j=(a X_j+c X_(j-t))/L when I_j=0, and Y_j=(2^(g-r)a X_j+(2^(g-r)-1)X_(j-t))/L when I_j=1. Then f_j>=1, sum f=sum e, and mY_j+d=2^f_j Y_(j+1) on the whole closed target. All Y_j are integers if and only if N divides X_j-X_(j-t) for every j; in that case they are positive odd integers with the declared exact valuations. Moreover min X<min Y and max Y<max X, and the actual primitive target period divides K. Thus if min X>1 the admitted target avoids 1 and has smaller original lexicographic rank (primitive odd period, maximum). Retaining e,t,r gives the explicit inverse in the proof.

**Standing.** Author-recorded proof, tier 0.
The [[theory/g0_cycles/L11649_two_clock_lag_interpolation/_proof|complete argument]] carries the stated scope.
No independent verification or Lean warrant is claimed.

**Scope.** The clock and phase-residue hypotheses are inputs. This is not a supplier for every ordinary source; its general multiplier form does not exclude the control cycles.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/_index|evidence contract]] separates exact certificate
replay from bounded discovery. It reads no scratch file or cached success.

## Roadmap

The statement is proved at author standing.
The [[research/g0_cycles/nonaffine_words/residue_lag_transport/_index|ordinary-source sketch]] records the remaining target
selection and original-rank obligations; it supplies no uniform coverage.

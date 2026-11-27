---
name: theory/models_computation/L8002_terminal_block_completion
title: "L8002: terminal-block completion and integer recovery"
desc: "Smaller whole-height rational cycles from terminal-block completion, with a finite exact integer-recovery condition."
tags: []
sources: []
id: L8002
statement: "Let a positive native 3x+1 rational cycle have odd labels x_0,...,x_(n-1)>1, odd denominators, n>=2 and word a_1,...,a_n. Put E=sum a_i, D=2^E-3^n, Q=2^(E-a_n), S=Dx_0, v=v2(x_0+1), and assume v<E-a_n. Set W=(a_1,...,a_(n-2),a_(n-1)+a_n,v), F=2^(E+v), N=S+2^E-Q, D_r=4^r F-3^(n+r), and Delta=N-D_0. For every integer r>=0, W followed by r exponents equal to 2 is a positive rational native cycle with anchor theta_r=1+3^r Delta/D_r and strictly smaller whole maximum, including every unhalved 3x+1 production, than the source. Delta is nonzero and D_r>0 increases strictly. This cycle is integral exactly when D_r divides Delta, so every possible integral completion is in the finite range D_r<=abs(Delta), and any integral completion is nonterminal. For an ordinary integer source and a positive parameter s with Ds+1 divisible by 2^E, its actual branch endpoint Y follows r exponent-two steps exactly when 3^n s is congruent to 1+2^(a_n)(2^v-x_0-1) modulo 2^(a_n+v+2r+1). Its endpoint is 1+(3/4)^r(Y-1); its full excursion maximum is H_W(s) for r=0 and max(H_W(s),3Y+1) otherwise. Existence of an integral completion or native landing on its fixed point is not asserted."
status: proved
tier: 0
depends_on: [L8000]
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:56:05Z
---

# L8002: terminal-block completion and integer recovery

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8002_terminal_block_completion/_proof|_proof]]: Affine interpolation at one, a full cycle-height bound and the exact native prefix domain.

***

**Dependency role.** [[theory/models_computation/L8000_native_binary_neighbor_branch/_index|L8000 supplies the actual prefix, integer domain and full excursion charge]].
The closed rational word has a separate integrality condition; its fixed point
is not identified with the translated integer's eventual fate.

**Standing.** Author-recorded tier 0. The complete
[[theory/models_computation/L8002_terminal_block_completion/_proof|proof and native-prefix calculation]]
are unreviewed and unformalized.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/native_seam_return/evidence/main.py

The driver proves nonintegrality for every r on each of 37 specified
coefficient-three inputs by checking the finite bound, and compares the
construction with the signed and production-five controls. The input family
is finite; no universal integer-recovery result is inferred.

## Roadmap

The stated conditional construction has no remaining author-proof obligation.
[[research/models_computation/native_seam_return/_index|The whole-cycle argument]]
still needs an integer decoder with full height control, or a native return
and terminal-transfer theorem. Repeating the terminal block indefinitely
cannot by itself supply the missing divisibility.

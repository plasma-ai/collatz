---
name: theory/g0_cycles/L2549_balanced_word_minimax/_proof
desc: "A minimum cyclic discrepancy cut compares every numerator term to the upper mechanical word."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2549_balanced_word_minimax/_proof

***

For a word w let S_j be its first j exponent sum, S_0=0. Composing the
affine branches gives the fixed phase

    x_0 = N(w)/D,
    N(w) = sum_{j=0}^{K-1} m^(K-1-j) 2^S_j.

All its cyclic rotations give positive phases. Each numerator is odd, and
the rotation identity 2^w_j N_(j+1)=m N_j+D proves every actual valuation
and closure. Thus these are literal rational cycles.

Extend H_j=K*S_j-A*j periodically and cut at a minimum H_r over one period.
For every j=0,...,K the rotated prefix satisfies

    K*S_j(rot_r(w))-A*j = H_(r+j)-H_r >= 0.

Hence S_j(rot_r(w))>=ceil(j*A/K). Positive summands give

    max_phase(w) >= x_0(rot_r(w)) >= N(b)/D.

For the displayed upper mechanical word b, every length-j block sum in any
rotation is at most ceil(j*A/K), by ceil(u+v)-ceil(u)<=ceil(v). Every phase
of b is therefore at most N(b)/D, with equality at the displayed cut.
This proves the minimum value. Equality forces every compared prefix sum to
agree, so every minimizing word is a rotation of b.

When gcd(K,A)>1 the word can repeat a shorter one. This proof never uses
that repetition as a rank decrease. Positive unit forcing and D>0 are
hypotheses; the argument is not a sign-independent cycle exclusion.

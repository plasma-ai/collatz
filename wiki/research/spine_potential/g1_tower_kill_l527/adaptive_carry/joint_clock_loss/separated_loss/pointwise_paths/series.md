---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/series
desc: The positive real and negative 2-adic carry limits do not by themselves exclude a pointwise-floor path.
tags: []
sources: []
created: 2026-10-27T21:19:21Z
updated: 2026-10-27T21:19:21Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/series

***

For a generalized path put E_j=sum_(i<j)D_i, B_j=sum_(i<j)K_i and

    u_j=2^B_j m_j/3^E_j
       =M+sum_(i<j) C_i 2^B_i/3^E_(i+1).

The positive series has 2-adic sum -M because the residual u_j has
binary valuation B_j. Its real convergence is an additional question.
Let q_i=C_i/(2^K_i m_(i+1)). The floor gives

    0<q_i<=2^(-rho*K_i),
    u_(i+1)/u_i=1/(1-q_i).

Hence log(u_j/M)=O(sum_(i<j)2^(-rho*K_i))=o(j).
K_i tending to infinity does NOT make this upper series summable.
For instance a permitted numerical clock rate K_i~3 log2(i) makes
the displayed majorant comparable to i^(-.147). This is a counterexample
to that proposed summability inference, not a generalized integer
counterexample to L3797. An actual decay statement for the m_i might
improve it, but it is unproved here.

Even after adding summability, a positive real value and a negative
2-adic integer value are not contradictory. The following exact control
keeps one ordinary source AND the same growth envelope while deliberately
omitting the small-toll floor. Take M=1, K_i=D_i=i+2. Choose the odd
residue r=2^K_i-3^K_i m_i modulo 2^(K_i+1). If 3 divides r, add
2^(K_i+1). Finally set C_i=r+3*2^(K_i+1). Then

    6*2^K_i<C_i<10*2^K_i,
    2^K_i m_(i+1)=3^K_i m_i+C_i,

and every bank and coefficient is positive and prime to six. The exact
odd bank condition is built into the modulus. With B_j=E_j,

    0<u_(j+1)-u_j<10(2/3)^B_(j+1),
    1<u_j<21.

The last bound follows even by summing over ALL integers B>=2.
Thus the real positive carry series converges, its 2-adic value is -1,
and log m_j<=(a-1)B_j+log 21. All K_i tend to infinity. It fails
the floor on EVERY edge, exactly as it should. Therefore a useful
argument must use that floor arithmetically, beyond invoking the two
completions, integrality and the real growth envelope.

Multiplication by 3^(-E_j) also mixes binary digits. The small C_i bound
by itself is not a proof of disjoint zero/one blocks in the binary
expansion of the source. No such digit-block implication was obtained.
The series route remains open at this arithmetic step; a global-relation
theorem requiring a recurrence is not applied to an arbitrary H1 word.

The pointwise floor remains an arithmetic obligation; agreement of real and 2-adic descriptions is not an equality of their limits.

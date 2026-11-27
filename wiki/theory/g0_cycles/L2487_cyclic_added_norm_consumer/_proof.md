---
name: theory/g0_cycles/L2487_cyclic_added_norm_consumer/_proof
desc: >-
  Argument for L2487, with its hypotheses and limitations explicit.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2487_cyclic_added_norm_consumer/_proof

***

Multiply P_(j+1) by 2^e_j. Its terms agree with XP_j except
that the leading term X^K is removed and the constant term 2^E is
added. This proves the first identity. The second is direct expansion.

F1 is Eisenstein at three: its nonleading coefficients are divisible by
three and its constant term is not divisible by nine. It is irreducible
over Q. Each P_j is monic of degree K-1, so it is nonzero and cannot
share a factor with F1. Thus every R_j is a nonzero integer. Modulo
three, F1=X^(K+1) and P_j(0) is a power of two, so no R_j is divisible
by three. Taking odd parts therefore gives C_cyc positive and coprime
to six.

Let N_j=P_j(3). Evaluation of the transport identity gives
2^e_j N_(j+1)=3N_j+D. Since D is coprime to six, gcd(D,N_j)=g is
independent of j. Modulo g, both F1 and P_j have the root three:
F1(3)=-3D and P_j(3)=N_j. The integral resultant identity evaluated
at three shows g divides R_j, including every prime power. Since g is
odd, it divides the odd part of each R_j and hence C_cyc.

For a closed source with literal forcing one, iteration of its actual
rows gives D*y_j=N_j. If all y_j are integers then |D| divides every
N_j and g=|D|, giving the consumer. Rational closure still defines all
these polynomials but does not supply that final divisibility premise.
An unclosed transient or a packet of unrelated integral edges supplies
neither this source identity nor the hypothetical integer cycle.

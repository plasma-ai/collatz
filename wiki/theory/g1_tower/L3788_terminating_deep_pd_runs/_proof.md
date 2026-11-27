---
name: theory/g1_tower/L3788_terminating_deep_pd_runs/_proof
desc: Terminating positive integers realize arbitrarily long constant-depth pd-anchor segments with all intervening pd depths uniformly deep.
tags: []
sources: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T17:48:59Z
---

# theory/g1_tower/L3788_terminating_deep_pd_runs/_proof

***

Put a=3^theta, b=2^(theta+1), and

```text
E_k=sum_(i=0..k-1)a^(k-1-i)b^i,
R=a E_k b^(-k)-1 modulo a^(k+1).
```

The residue R is a unit and equals -1 modulo 3. The integer 2 generates
the units modulo every power of 3: induction by binomial expansion gives
v3(4^(3^r)-1)=r+1, so its order modulo 3^n is 2*3^(n-1), the number
of units. Choose G with 2^G=R modulo a^(k+1), and add a sufficiently
large multiple of this order that G>=3 and

```text
M=[b^k(2^G+1)-a E_k]/a^(k+1)>0.                    (1)
```

This is an ordinary odd integer. Its exact recurrence
b m_(i+1)=a m_i+1 gives b^k m_k=a^k M+E_k and
a m_k=2^G+1. To see all intermediate integrality directly, the displayed
formula and divisibility imply a^k M+E_k=0 modulo b^k. Reducing this
congruence modulo b^j, use E_k=a^(k-j)E_j modulo b^j and invert the
odd power a^(k-j). Thus a^j M+E_j=0 modulo b^j for each j.
The endpoint m_k is odd, and reducing the same identities modulo b^(j+1)
or running b m_(i+1)=a m_i+1 backwards gives all earlier banks odd.
Positivity follows from the forward recurrence and M>0.

Starting at x=2^theta M-1, theta odd letters lead to aM-1, an even
integer. One even letter gives 2^theta m_1-1. Repeating proves the
prescribed word. The final theta odd letters end at a m_k-1=2^G;
G halvings reach one. Every shallow letter has been specified.

For pd status use the score 3d_t-2t, where d_t=v2(x_t+1); a time is
pd exactly when its score is at least all later scores. At c_i the score
is 3theta-2c_i, strictly decreasing with i. Within a run, the score
decreases by five per letter. The next anchor exceeds the exit score by
3theta-2>0. All later anchors are lower than that next anchor, and the
final halving tail has scores at most -2(c_k+theta). The later cycle
has maximal score 3-2(c_k+theta+G), smaller because G>=3.

Therefore c_0,...,c_k are globally pd, while the first k exits are not.
In an earlier run, comparison with the next anchor is exactly
3theta-2c_i-5j>=3theta-2(c_i+theta+1), or 5j<=2theta+2.
The minimum depth there is theta-floor((2theta+2)/5)=ceil((3theta-2)/5).
Choosing theta with 3theta-2>=5s gives arbitrary finite length at any
fixed threshold s. The final run eventually supplies shallow pd times.

The exact finite evidence constructs M by modular lifting, checks all
joining banks and parity letters, and certifies the long terminal tail by
the equality to 2^G. This author-recorded proof is not a passage from
finite realizers to one infinite positive-integer orbit.

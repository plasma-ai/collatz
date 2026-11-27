---
name: theory/g2_divergence/L4892_zero_defect_growth_ladder/boundaries
title: "Slow windows retain their original boundaries"
desc: "Average growth is not a near-unit multiplier, and exact two-window subtraction keeps unequal prefixes and endpoint carries."
tags: []
sources: []
created: 2026-10-28T11:40:00Z
updated: 2026-10-28T11:40:00Z
---

# Slow windows retain their original boundaries

***

Use the [growth-ladder conventions](_index.md), including E=c/q and W.
An average bound |W(r+L)-W(r)|<=epsilon*L does not bound the
total logarithmic multiplier by epsilon. For fixed r, G_(r+L)/G_r
tends to infinity whenever G tends to infinity, even on the slow branch.

The4096-block L4887 feedback replay gives the following exact adjacent
windows from pair clock61. Their final additional input letter is zero,
so both windows have the same odd count S. The average bounds were
certified by2^(99L)<=3^(100S)<=2^(101L), without floating point.

| Lengths | S | log2 multiplier of the first window, descriptive |
| --- | --- | --- |
| 8192,8193 | 5173 | 7.0110162305 |
| 16386,16387 | 10349 | 16.7769199632 |
| 32769,32770 | 20696 | 33.3839149250 |

The second multiplier is half the first. Two same-start, same-weight
adjacent windows cannot both have absolute log multiplier less than
(log2)/2. With an extra one the corresponding separation is log(3/2).
This refutes only the proposed inference to near-unit multipliers, not
L4280's screened-gap argument, which did not need that inference.

There is a weak adjacent occurrence statement on the slow branch. Choose
slow times u_i and let j_i be the final zero position before u_i. Such
zeros exist eventually, since an eventual all-one tail has positive
exponential rate. With beta=log(3/2), on the eventual negative-W tail,

    W(u_i)=W(j_i+1)-beta*(u_i-j_i-1).

If W(u_i)>=-epsilon_i*u_i with epsilon_i->0, then
u_i-j_i-1<=epsilon_i*u_i/beta. Consequently j_i/u_i->1 and both
W(j_i)/j_i and W(j_i+1)/(j_i+1) tend to zero. These are adjacent
average-slow prefixes. They are not freely variable screened gaps with
a common suffix. The [last-exit selector](_proof.md) gives the stronger
bounded total multiplier while retaining an unresolved height problem.

## Complete original-prefix subtraction

For a word w define Cplus(w) by

    2^|w|(Z_end+1)=3^|w|_1(Z_start+1)+Cplus(w).

For an actual paired window i=[r_i,u_i), set L_i=u_i-r_i,
S_i=the X odd count in that window, and

    B_i=Cplus(f[r_i:u_i])-3^(a_(u_i))*Cplus(e[r_i:u_i]),
    H_r=Cplus(f[0:r])-3^(a_r)*Cplus(e[0:r]).

The initial half-source relation is X_0+1=3(Y_0+1). Its complete
prefix cancellation gives H_r=2^r E_r. Composition, including unequal
endpoint lag, gives

    2^L_i E_(u_i)=3^S_i E_(r_i)+B_i,
    2^u_i E_(u_i)=3^S_i H_(r_i)+2^r_i B_i.

Subtracting the two normalized equations therefore gives exactly

    (2^L_2/3^S_2)E_(u_2)-(2^L_1/3^S_1)E_(u_1)
      =H_(r_2)/2^r_2-H_(r_1)/2^r_1
       +B_2/3^S_2-B_1/3^S_1.                        (1)

There is no equality of H_r for unequal original prefixes. In the formal
feedback control, starts61,361 with lengths8192,8193 give entry
difference3071/9 and a nonzero right side whose reduced numerator and
denominator have8208 and8207 bits. Those heights neither establish nor
refute a bound proportional to |2^L-3^S|. The same complete-prefix
identity is replayed through recurrence on ordinary n=27,23547,17023,
at70,113,138 paired clocks respectively, retaining each fixed h.

For a same-start extension by an X zero,

    S_(L+1)=S_L,
    Cplus(f[:L+1])-Cplus(f[:L])=2^L,
    2^(L+1)(X_(r+L+1)+1)-2^L(X_(r+L)+1)=2^L.

The coefficient difference is a ternary unit, and so is the actual
even-step kick on the right. Longer original prefixes alone supply no
increasing ternary divisibility. Deleting the endpoint terms is invalid.

No locality impossibility theorem follows from(1). A source-conditioned
estimate on the actual endpoints could still bound the complete signed
residual. It must be supplied separately: a lower bound for a logarithmic
form in2 and3 is not an upper bound for this numerator. Even a merely
subexponential carry bound does not directly give H2 through L4878,
because its logarithmic carry term can remain unbounded.

The first tests are retained in the [evidence](evidence/_index.md).
They preserve finite scope; they assert neither cofinal cancellation
nor ordinary-source stabilization.

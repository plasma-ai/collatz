---
name: theory/g0_cycles/L2691_modular_transport_conductor/_proof
desc: "Prime-power conductor separation and an invariant for the actual modular/literal operations."
tags: []
sources: []
created: 2026-10-27T17:47:49Z
updated: 2026-10-27T17:47:49Z
---

# theory/g0_cycles/L2691_modular_transport_conductor/_proof

***

## Denominators of one closed source

Put rho(e)=sum_j 3^(2t-1-j)*2^(e_0+...+e_(j-1)). Every cyclic
phase is its cyclic numerator divided by DM. Each numerator is odd and
nonzero modulo three; D and M are also coprime to six. The recurrence
2^e_i*x_(i+1)=3x_i+1 preserves the reduced denominator, since both two
and three are units at every prime in it. Thus all phases have one
denominator f dividing DM, and the actual X_i=f*x_i are positive odd
integers coprime to f.

Since gcd(D,M)=1, write f=f_D*f_M with f_D=gcd(f,D) and
f_M=gcd(f,M). Normalize the paired coordinates as in the statement,
and put P_i^f=f*P_i, Q_i^f=f*Q_i. Both are integers coprime to f.
The normalized first-coordinate recurrence and half seam give, at every
cut i,

```text
2^a Q_i^f - 3^t P_i^f = f*N_i(ell),
```

where the integer N_i(ell) uses the rotated weights at that cut.

For a full prime power p^k dividing f_D, the equality 2^a=3^t modulo
p^k gives Q_i^f=P_i^f modulo p^k. Hence U_i^f is divisible by p^k
and S_i^f is nonzero modulo p. For a full prime power dividing f_M,
the equality 2^a=-3^t gives Q_i^f=-P_i^f. Now S_i^f is divisible by
that prime power and U_i^f is nonzero modulo the prime. These assertions
also hold at higher conductor multiplicities: the whole prime power in f
is included in exactly one of f_D,f_M. Therefore

```text
gcd(f,S_i^f)=f_M,  gcd(f,U_i^f)=f_D,
den(S_i)=f_D,     den(U_i)=f_M.
```

This identifies full unit U with f_M=1, full unit S with f_D=1,
and an ordinary unit source with both. The argument used the reduced
denominator and coprime numerators of one closed source throughout.

## The operation preserves the wrong class when f_M>1

Write d=f_M. At every phase d divides S_i^f and f, while each source
endpoint is a unit modulo d. For any state with gcd(R,d)=1,

```text
(2R mod S_i^f) = 2R (mod d).
```

Thus binary editing preserves units modulo every prime dividing d.
If the literal edge has an integer output V, its equation reduces to

```text
2^alpha_i V = 3R (mod d).
```

Both coefficients are units modulo d, so gcd(V,d)=1. The same equation
in reverse proves the inverse-edge assertion. Modular sign and
multiplication by three also preserve this class. A zero modular output
is excluded from the state space; in fact it cannot occur when d>1
and the incoming state is a unit modulo d.

For a legal periodic half word q, telescoping the actual recurrence gives
D*R_0=f*N(q). Set G=D/f_D. As gcd(G,f_M)=1, integer R_0 requires
G|N(q), and then R_0=f_M*(N(q)/G). Every target is zero modulo d,
whereas every generated state is a unit modulo d. This proves the
obstruction. It is uniform over all cuts, intermediate binary edits,
legal inverse steps and arbitrarily long finite sequences of the named
operations.

When d=1 both residue conditions are vacuous. No step above proves
existence of a target or coverage of the legal cell. The forcing-191
empty control, which has d=1 but nonordinary unit S, prevents that
extra conclusion even under global leastness at its actual forcing.

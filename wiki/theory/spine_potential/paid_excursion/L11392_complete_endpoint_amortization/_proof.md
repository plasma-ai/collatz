---
name: theory/spine_potential/paid_excursion/L11392_complete_endpoint_amortization/_proof
desc: "Positive inverse sources, exact endpoint telescoping, and the loss in a generic absolute tail bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/spine_potential/paid_excursion/L11392_complete_endpoint_amortization/_proof

***

## Positive inverse transport

An original v counted by C_(s+1)(X) maps to w=(pv+r+e)/q,
which has the next s admissions. The inverse v=(qw-r-e)/p
is integral exactly when w=B_e modulo p. The two residues are
distinct. Since 0<=r<=q-2 and w>=1, the numerator qw-r-e is
positive; any integral inverse is therefore a positive integer.
Conversely every such inverse with v<=X is admitted. No positive
source is lost or counted twice.

For e=0 its endpoint is X'=floor((pX+r)/q). For e=1 it is
the same endpoint unless pX+r=q-1 modulo q, when it is X'+1.
The latter point contributes exactly the stated delta. This gives

    C_(s+1)(X)=#{1<=w<=X': w mod q^s in A_s,
                              w mod p in {B_0,B_1}}+delta,

which is the first identity. All counts include every complete
ordinary period. Counting only least residue representatives would
give a different and generally false identity.

## Telescoping and the fixed-source consequence

Apply the identity successively with s=L-1-j and endpoint X_j.
Since C_0(X_L)=X_L, this gives the stated formula with

    B_L=sum_(j=0..L-1)(2/p)^j delta_j.

Each delta_j is in {0,1}, so 0<=B_L<=p/(p-2). Also
X_(j+1)<=rho X_j+r/q. Iterating and multiplying by (2/p)^L gives

    (2/p)^L X_L
      <= (2/q)^L X_0+(r/(p-q))[(2/q)^L-(2/p)^L]
      <= 1+(r/(p-q))(2/q)^L.

The original-source bound in
[[theory/spine_potential/paid_excursion/L11391_signed_admission_consumer/_proof|L11391's proof]]
gives, for B=v_0+(r+1)/(p-q),

    C_L(X_0)>=1+floor((L log(q/2)-log B)/log(p/q))

when X_0>=B. Subtract the two bounded costs and divide by L.
For q=2 the asserted lower slope is zero and also follows directly
from C_L>=0 and the bounded costs. Thus the statement includes
the full-binary positive controls without excluding them.

When r=0 and q=2^a, the early endpoints simplify exactly to

    X_j=p^j 2^((a-1)L-aj)

as long as the displayed exponent is nonnegative. This follows
inductively while the division by q is exact. For r=106 the actual
floors and offset must remain. Neither observation bounds D_s.

## What the elementary discrepancy bound costs

D_s has period p q^s. For each admitted residue modulo q^s,
a full period visits every residue modulo p once; its contribution
is 2-(2/p)p=0. In a partial period there are k visits with
0<=k<=p, of which at most two lie in {B_0,B_1}. Their difference
from 2k/p lies in [-2,2]. Summing over 2^s admitted residues gives

    |D_s(X)|<=2^(s+1).

Hence the tail of E_L starting at j=J obeys

    |sum_(j=J..L-1)(2/p)^j D_(L-1-j)(X_(j+1))|
      <= [p/(p-1)] 2^L p^(-J).

Paying an O(1) tail with this bound needs
J>=L log 2/log p+O(1), hence resolution p^J of order 2^L.
This particular truncation returns to exponential finite work;
it is not a lower bound on the true signed tail. A stronger
estimate exploiting these exact endpoints is still possible but
unproved. The telescoping identity itself only recomputes C_L.

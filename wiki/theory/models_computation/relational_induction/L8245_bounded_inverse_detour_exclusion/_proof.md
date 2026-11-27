---
name: theory/models_computation/relational_induction/L8245_bounded_inverse_detour_exclusion/_proof
desc: "Exact prices exclude the pure odd inverse chain and every single even detour of length at most 4096 on the separation family."
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# theory/models_computation/relational_induction/L8245_bounded_inverse_detour_exclusion/_proof

***

Work on [[theory/models_computation/relational_induction/L8244_unbounded_bank_separation/_index|L8244's actual positive separation family]]:
r=13,q=5,s>=84, Y=5+4^s U, U positive odd and U=1 modulo 3,
v3(Y)=34, n=kappa*Y+beta with kappa<1 and beta<-6. The source
endpoint is X_s=9^s U-1. Inverse E means x maps to 2x; inverse O
means x maps to (2x-1)/3 when this is an odd positive integer.

## Pure odd inverses

After b successive inverse O operations, 0<=b<=2s, the head is

    x_b=2^b*3^(2s-b)*U-1.

These decrease with b. At b=2s the head is Y-6, and the next inverse
O is nonintegral because U is not divisible by 3. Since kappa<1 and
beta<-6, Y-6>n. The entire pure odd chain is therefore unpaid at the
original price.

## One even detour

Allow b inverse O operations, e inverse E operations with 1<=e<=4096,
and then a inverse O operations, a>=0. This includes arbitrary placements
of the single even block and arbitrary allowable final odd length. If
a=0 the even operations only increase x_b. If b=2s, then x_b is
divisible by 3, and after any number of doublings the next odd inverse
is still impossible. Thus suppose a>=1 and k=2s-b>=1.

If e is odd, 2^e x_b=1 modulo 3, so the first inverse O is blocked.
If e is even, define

    N=2^(e-k)*3^k*(Y-5)-(2^e-1).

The coefficient is a rational expression if e<k, but N is an ordinary
integer on this family. The a odd inverses require 3^a dividing N,
and give the head

    h=(2/3)^a N-1
      =R*((Y-5)-eta)-1,
    R=2^e*(2/3)^(a-k),
    eta=(2/3)^k*(1-2^(-e))<2/3.                   (1)

The valuations of the two terms in N are k and 1+v3(e). Unless
k=1+v3(e), their difference has the smaller valuation, so a<=k and
R>=2^e. In the only possible cancellation case, k<=e and

    N=2^(e-k)*3^k Y-De,
    De=2^(e-k)*(2^k+5*3^k)-1.

The first term has valuation 34+k. The finite exact check over all
2048 even e in [2,4096] proves

    v3(De)<34+k, max(v3(De)-k)=7.

Hence a<=v3(De). Also De<3^(e+k+1), so a<=e+k and
R>=(4/3)^e>=16/9. The simple size inequality follows, for example,
from De<2^e*(1+5*(3/2)^k), k<=e; the retained evidence checks it
at each required cancellation case as well.

In both cases R>=16/9. Since Y>=7, (1) gives

    h-(Y-6)=(R-1)(Y-5)-R*eta
              >2(R-1)-(2/3)R>=10/27>0.

Every available head therefore exceeds Y-6>n. This exhausts the
declared single-block class, including all b and all a; only the even
block length e is bounded by 4096.

The conclusion is not an all-ancestor exclusion. In particular it does
not apply to longer even detours or to more interleaved runs. The finite
valuation table is reconstructed by the retained checker, and the
unbounded s,U,a,b scope is supplied by the argument above. Verification
is author-recorded.

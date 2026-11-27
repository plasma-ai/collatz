---
name: theory/g0_cycles/L2115_literal_cut_core_obstruction/_proof
desc: "Literal boundary equations retain D in the core; monotone logarithm bounds defeat both criteria throughout core-preserving reductions."
tags: []
sources: []
created: 2026-10-26T14:55:50Z
updated: 2026-10-26T14:55:50Z
---

# theory/g0_cycles/L2115_literal_cut_core_obstruction/_proof

***

At the two cut boundaries the actual ordinary values satisfy

$$qY_j=pY_0+c,\qquad rY_0=sY_j+b.$$

Since qr=2^u and ps=3^v, solving gives

$$Y_0=(sc+qb)/D,\qquad Y_j=(pb+rc)/D,$$

and subtraction yields

$$\kappa=c(r-s)-b(q-p)=D(Y_j-Y_0). \tag{1}$$

The difference in (1) is a nonzero integer by the stated kappa condition.
Since gcd(D,6)=1, removing every factor of two and three from kappa
leaves a positive integer J divisible by D. In particular J>=D.
No quantitative separation of distinct source values beyond their
ordinary integrality is used.

For unreduced block maps, the four forward concatenation moves multiply
kappa by q,p,s,r respectively. These are powers of two or three.
Each inverse move therefore preserves its positive 2/3-free core and
strictly reduces the total physical count. Every resulting pair has
the same J and combined count v0<=v.

The qualified L328 estimate gives

$$D>3^v/(720v^{14}). \tag{2}$$

As in L2114, first obtain u log 2-v log 3>1/(720v^14) and then use
exp(x)-1>x. The function 3^z/z^14 increases on integer z>=60:
(1+1/z)^14<3 follows from the exact comparison 61^14<3·60^14.
If v0>=60, (2) therefore implies

$$J>\frac{3^{v_0}}{720v_0^{14}},\qquad
720^2J^2v_0^{30}>3^{2v_0}v_0^2>3^{2v_0}. \tag{3}$$

This contradicts the first tested criterion, at every such reduction.

For the second retain v0>=60, put z=v0+min(v(U),v(V)) and suppose
z<=v. Monotonicity instead gives J>3^z/(720z^14). Consequently

$$[720^2J^2z^{30}]^{30}>3^{60z}z^{60}
>2^{95z}\ge2^{47z+48v_0}. \tag{4}$$

Here 3^60>2^95 and v0<=z. Thus the second numerical criterion fails
before any extra assumption about a shorter pair's nonintegrality is
considered.

All statements remain valid for a word consisting of several complete
traversals of the closed orbit. Its displayed conductor is the corresponding
difference of powers; (1) uses that conductor. Cuts with kappa=0 remain
outside both criteria, and no artificial primitive-period decrease is asserted.

Power extraction is different. If U and V have unreduced coefficients
(p,c,q) and (s,b,r), then

$$\kappa(U^k,V^\ell)=\kappa(U,V)
 \frac{p^k-q^k}{p-q}\frac{s^\ell-r^\ell}{s-r}.$$

The two positive geometric factors are coprime to six. Removing them
changes the core and can remove conductor factors; this proof does not
bound that removal or supply an admissible extraction for an arbitrary
source. The distinction is essential to the successful recursive-pair
consumer.

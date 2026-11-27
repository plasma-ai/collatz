---
name: theory/models_computation/L9579_periodic_endpoint_ancestry_barrier/_proof
desc: "A negative rational comparison cycle bounds every whole-cylinder native ancestry floor on its constant input cylinders."
tags: []
sources: []
created: 2026-10-28T22:56:33Z
updated: 2026-10-28T22:56:33Z
---

# theory/models_computation/L9579_periodic_endpoint_ancestry_barrier/_proof

***

Put D=p-q, r=p/q and lambda=r^(1/h)>1. A literal rational shortcut
word uses the parity in the odd-denominator lattice: at y=-m/D,
even and odd mean the parity of m. On the positive lattice coordinates
its map is

    S_D(m)=m/2 (m even), (3m-D)/2 (m odd).

First retain the entire original input cylinder. Its modulus is q^t.
If v has length n, H odd inputs and affine offset B, then

    F(g)=(2^n Y_t(g)-B)/3^H,
    u=A 3^(ht-H) 2^(n-bt).

Comparing F at two sources differing by q^t shows H<=ht, since A is
prime to 3. Conversely H<=ht and integrality at one cylinder
representative imply integrality at every representative. For an
integer initial value and integer endpoint the affine word identity
forces all intermediate parities: reduce its numerator modulo 2 to
obtain the first parity, divide by 2, and repeat. These observations
permit arbitrary n; no word-length cutoff is assumed.

Let g_0 be an integer representative of e^t. The constant input fixes
g*, so D(g*-g_0) is divisible by q^t. Since u q^t is integral,

    F(g*)=F(g_0)+u(g*-g_0) belongs to (1/D) Z.

The same congruence argument applies to each intermediate native
value. Its endpoint is negative, and nonnegative rational values
cannot reach a negative value under either forward affine branch.
Thus F(g*)=-m/D for a positive integer m whose S_D path ends at m0.

For a positive odd vertex x on that path put f(x)=3x/(3x-D)>1.
The denominator is positive because the next vertex is positive.
Telescoping the path and one whole prescribed cycle gives

    3^H/2^n=(m0/m) product f(x),
    product over one cycle of f(x)=r=lambda^h.

Before its first entry into the prescribed cycle the path has no
repeated vertex: a repetition would be a different cycle and could
not subsequently reach the prescribed one. Only finitely many odd
positive integers x with 3x>D have f(x)>lambda. Let C0 be the product
of f(x) over those exceptional integers outside the cycle. A transient
product is at most C0 lambda to the number of its odd steps. Complete
cycle laps have the exact required multiplier. A partial lap costs
at most r, since all cycle factors exceed 1. Hence Ccycle=r C0 is a
valid finite constant with

    product f(x) <= Ccycle lambda^H.

This uses no convergence theorem for S_D. Combining H<=ht with the
slope formula proves

    u=A r^t/(3^H/2^n) >= A m/(m0 Ccycle).

Since c=-m/D+u(d+e)/D, it also proves

    (1-c)/u <= (m0 Ccycle/A)(1+1/D)-(d+e)/D.

These bounds are independent of both t and native history length.
For any fixed periodic input word the same argument applies to its
block map and odd lattice denominator. The constant may depend on
that word; uniformity over all periods is not asserted.

## The sharp 9/8 case

Here D=1, g*=0, Y*=-5 and the positive S_1 cycle is 5,7,10.
Every ancestor m of 5 is at least 5: 1,2,3,4 instead enter the cycle
at 1. A transient odd vertex is at least 9, and

    f(x)<=27/26<sqrt(9/8).

A partial cycle ending at 5 has either no odd step or just the odd
vertex 7, with f(7)=21/20<sqrt(9/8). Thus Ccycle=1 works for paths
ending at 5. From H<=2t it follows that

    u>=2m/5>=2,
    (1-c)/u=(1+m)/u<=5(1+m)/(2m)<=3.

The known native comparison 2g-5, followed by t copies of 110,
attains slope 2 and floor 3. This proves both exact optima.

## Scope and controls

The other checked lattices are the cycle
422,211,259,331,439,601,844 at D=115 (either endpoint 422 or 439),
and 4726,2363,3475,5143,7645,11398,5699,8479,12649,18904,9452 at
D=139. They supply the constant-input barrier at the 243/128 and
2187/2048 comparison endpoints. The 3x-1 cycle 5,7,10 is explicitly
retained, not excluded. No negative rational is substituted for an
ordinary positive infinite source. Full native compilers need not
merge at this comparison endpoint, so this theorem does not refute
L9576 or its initial-state palette variant.

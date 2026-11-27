---
name: theory/models_computation/non_well_founded_loop_exclusion/L5371_detector_scalar_clock_obstruction/_proof
desc: "Boundary rotation and long even tails force the two scalar deficit coefficients to vanish."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5371_detector_scalar_clock_obstruction/_proof

All hypotheses and matrices are those on the claim card. Write the
coordinates as (x0,Y,Z), and let q=max(f,t)<1. On every binary word
w, Z(w)<=a_Z q^|w|.

## 1. The middle accumulator has a constant boundary limit

The increments of Y are c Z or h Z. They are uniformly summable,
so along infinite binary extensions Y converges uniformly to a
continuous function phi on sequence space.

Consider a real mantissa with a non-dyadic binary expansion. Along
its finite prefixes the position of the last one tends to infinity.
At that one the first coordinate is reset to d times the preceding
middle coordinate plus e times the preceding clock. The later zero
digits contribute at most a constant times q to the power of that
last-one position. Consequently x0 tends to d*phi and

    H tends to (d+u)*phi

at every such mantissa. This is not a uniform limit at the dyadic
mantissas; no such assertion is needed. The same reasoning holds for
arbitrary integer approximations of a fixed non-dyadic mantissa,
since every fixed initial binary segment eventually agrees.

Apply weak odd descent along odd integers approaching any mantissa
whose image under multiplication by 3/2, after binary normalization,
is also non-dyadic. It gives a weak decrease of (d+u)*phi under the
irrational rotation by log2(3/2) on logarithmic mantissas. The function
is bounded and continuous away from the coding exceptions. Integration,
irrational-rotation ergodicity, and continuity on sequence space make
phi constant everywhere. Since d+u>0, denote its value by L.

The all-zero and all-one extensions give

    G=c/(1-f)=h/(1-t),
    Y(n)+G Z(n)=L for every n>=1.

The second identity also follows directly from the recurrences once
the first equality is known.

## 2. An exact expression after the last one

Every integer which is not a power of two is uniquely
n=2^ell*(2p+1), with p>=1 and ell>=0. The last one applies T to
X(p), followed by ell zero digits. Define

    K=e-dG+b*t/(1-f), D=v-uG-b/(1-f), C=(d+u)L.

Summing the geometric tail of zero digits gives exactly

    H(n)=C+K Z(p)+D Z(n),
    Z(n)=f^ell*t*Z(p).

For powers of two the corresponding formula is

    H(2^k)=C0+D*a_Z*f^k,
    C0=a_0+b*a_Z/(1-f)+uL.

Doubling any nonpower preserves p and multiplies Z(n) by f. Its weak
comparison therefore forces D<=0. The step 3->5 has odd-part prefixes
p=1 and p=2, with Z(2)=f Z(1). Its weak comparison forces

    K+D*t >= 0.

## 3. Long even tails force K<=0

For k>=1 set

    n_k=(10*4^k-1)/3.

These are positive odd integers and their odd shortcut images are
5*4^k. The inputs have growing binary length, so Z((n_k-1)/2)
tends to zero and the odd-input formula gives H(n_k)->C.
The images have fixed odd part 5, whose preceding prefix is p=2.
Thus

    H(5*4^k) -> C+K Z(2).

The actual integer comparisons and Z(2)>0 give K<=0. Together with
D<=0, t>0, and K+D*t>=0, this forces K=D=0.

The formulas now give H=C on all nonpowers of two and H=C0 on every
power of two, as claimed. Every doubling preserves this partition,
and both 3 and 5 are in its nonpower part. Neither parity can have a
strict comparison at every input.

For reference, a genuine weak example has f=t=q in (0,1), d=2,
b=c=e=h=u=v=0, and a=(1,1,1). Its H is 1 on powers of two and 2
otherwise. Appending an odd digit resets the detector; the unused
clock remains positive and tends to zero. The theorem permits this
weak behavior and excludes its proposed scalar-clock strictness repair.

---
name: theory/models_computation/L9575_absolute_fourier_mass_obstruction/_proof
desc: "The absolute Fourier mass of binary native source cylinders grows at least geometrically and cannot prove pointwise disappearance."
tags: []
sources: []
created: 2026-10-28T20:18:16Z
updated: 2026-10-28T20:18:16Z
---

# theory/models_computation/L9575_absolute_fourier_mass_obstruction/_proof

***

Let S_n be the 2^n distinct source residues modulo M=q^n. Up to
translation/sign they are subset sums with

    b_t=q^t p^(-t-1) mod M, 0<=t<n.

For the unnormalized Fourier sum H_n(k),

    |H_n(k)|=product_(t<n) 2|cos(pi k b_t/M)|.

Put A_n=M^(-1)sum_(k mod M)|H_n(k)| and

    L_q=(2/q)cot(pi/(2q)), U_q=(2/q)csc(pi/(2q)).

For q even, the mean of 2|cos(pi(x+j/q))| over j=0,...,q-1 lies
in [L_q,U_q]. Summing the geometric trigonometric progression gives
the minimum when a grid point is a zero and the maximum at the intervening
midpoint. Split k=b+j q^(n-1). All factors except t=0 are constant
on the fibre; that factor runs through the q-point grid because p is a
unit. The other factors, after multiplying b by p^(-1), are the n-1
product. Therefore

    L_q A_(n-1)<=A_n<=U_q A_(n-1),
    L_q^n<=A_n<=U_q^n.                            (6.1)

Here L_q=1.2731756282... and U_q=1.2732715032.... At one prescribed
integer, the inverse-Fourier triangle bound is A_n>1 and grows
exponentially. It cannot prove a zero indicator by a bound below one.
This kills the particular absolute-mass certificate, not all Fourier use.

Full numerical FFT diagnostics at n=1,2,3 give
A_n=1.2731756282...,1.6210575036...,2.0639945178..., within (6.1).
Through n=12 the executable evidence prices (6.1), samples the first 4096 frequencies,
and constructs a primitive resonance. Choose b=1 mod q and lift one
base-q digit at a time so that

    ||b p^j/q^(j+1)||<=1/(2q), j>=1.

At the odd frequency k=b p^n mod q^n,

    |H_n(k)|/2^n>=cos(pi/q) cos(pi/(2q))^(n-1).

At n=12 its observed relative magnitude is 0.9994033.... Removing only
low-conductor characters therefore does not repair a strong pointwise
decay claim. The analytic bounds do not rely on numerical observations.

## Retaining phases

Group the inverse Fourier sum by k=b+j q^(n-1) before taking absolute
values. The j sum vanishes unless g has a native first guard. At a guard
the digit is unique; the remaining sum is the indicator at its native
image. Exactly,

    1_(S_n)(g)=1_(g mod q in {18,87}) 1_(S_(n-1))(Tg).         (6.2)

This is the deterministic stopped recurrence at the same integer, not an
independent probability gain. Iterating the cancellation tests successive
actual digits with no uniform first-failure bound. Unsigned estimation
fails by (6.1); the signed repair still needs arithmetic beyond (6.2).
Neither argument disproves an unknown signed estimate using real size.

All statements above concern the finite native residue sets, whose distinct
elements follow from the first differing digit modulo a power of q.
The lower bound is analytic; floating-point diagnostics are not used as
a premise. This is an obstruction to the specified absolute-value
estimate, not an impossibility theorem about Fourier arguments that use
the real size of one integer. It neither excludes nor produces any
control-map orbit.

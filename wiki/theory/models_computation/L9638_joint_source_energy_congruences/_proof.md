---
name: theory/models_computation/L9638_joint_source_energy_congruences/_proof
desc: "Exact argument, coefficient costs, scope and controls."
tags: []
sources: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9638_joint_source_energy_congruences/_proof

***

For an exponent block U, put

    k_U = length(U),  a_U = sum(U),  T_U = 2^a_U,  Q_U = 3^k_U,
    B_U = sum_j 3^(k_U-1-j) 2^(e_0+...+e_(j-1)),
    D_U = T_U-Q_U,     f_U(x) = (Q_U x+B_U)/T_U.

The entire word always retains its original conductor D and its original
rotation numerators rho_i. Auxiliary block denominators below never replace D.
For successive cut weights h,h' (positive odd integers), define

    H = T_U h-Q_U h' > 0,
    p = B_U h h'/H,       alpha = (T_U h+Q_U h')/H,
    z = h x,             d = h' f_U(x)-h x.

Complete closure gives the exact identity

    sum_s [alpha_s d_s^2-2(p_s-t)d_s] = 0.                 (E)

For completeness, put mu_s=Q_s h_(s+1)/(T_s h_s). The recurrence
gives z_s=p_s-d_s/(1-mu_s). Thus
z_s+z_(s+1)=2p_s-alpha_s d_s. Multiplying by d_s and summing
telescopes the squares z_(s+1)^2-z_s^2; also sum_s d_s=0.
This proves (E), including its arbitrary real center t.

For any allowed integer congruence class C_s modulo L_s, let n_s^+ be its
least positive member and n_s^- its greatest negative member. The strict
window is

    p_s-alpha_s n_s^+/2 < t < p_s-alpha_s n_s^-/2.          (W)

If every actual integer d_s is in its specified class, (W) makes every
nonzero summand in (E) positive. If all d_s vanish, all scaled cut values
and all p_s are equal, and every class contains zero. Thus (W), together
with some nonzero class or unequal p_s, excludes an ordinary integer source.
This argument proves the relative-class consumer and the strengthened version below.

For a nonempty finite word W, its exact odd source cylinder is
gamma(W)=B_W D_W^(-1) modulo 2^(a_W+1). Its rational fixed point
has odd 2-adic rotations and exactly the prescribed exponents. A second
source value has the same finite exponent word precisely when its
difference from that fixed point is divisible by 2^(a_W+1): propagate
the difference through the affine recurrence, using the odd final values.
This proves the cylinder formula without an ordinary-cycle premise.

The relative class is

    c_s = h_(s+1) gamma(W_s)-h_s gamma(U_s W_s)
          mod 2^(a(W_s)+1),

where W_s is the next r blocks and gamma is the exact odd exponent cylinder.
Its lookahead-one edge locality is correct. The same-type two-letter theorem
is also correct. Neither fact alone forces a nonzero residual.



## Absolute classes and saturation

The boundary identity can be rearranged as

    H x = h' B_U-T_U d.                                  (A)

H is positive and odd. If x is an ordinary integer, then

    d = h' B_U T_U^(-1) (mod H).                         (O)

Combine (O) with d even. This is one class modulo 2H. If a lookahead r >= 1
is used, combine (O) with the relative class c_s modulo 2^(a(W_s)+1) instead.
The two moduli are coprime, so there is one joint class modulo
H*2^(a(W_s)+1). This is not an independent residue assignment: both classes
come from (A) and the same prescribed forward blocks.

**Joint-congruence consumer, proved.** Substitute these classes in (W) and
use their nonzero classes in the nonzero condition. The proof from (E) is
unchanged. Absolute integrality is used in (A), rather than just the parity
and congruences of relative boundary differences. Rational common-fraction
cycles need not satisfy (O), even when all their d_s are integers.

At r=0, the even class in (O) is also the exact integer-endpoint condition:
given even d satisfying (O), (A) makes x an odd integer. The equation
h'x' = hx+d and T_U x'=Q_U x+B_U then makes x' an odd integer. Equivalently
x belongs to the exact exponent cylinder of U. With additional lookahead,
the joint class makes this integer candidate realize the entire prefix
U W_s. Thus a bad d can be converted into one actual integer source point
whose future is followed, instead of estimating a local gcd.

The congruence was checked on 20,029 actual finite ordinary edges with
different odd weights. On the collision pair
U=(1,1,2,1,1,3,3), V=(4,1,2,1,1,1,2), unit-weight r=0 windows
already have the common interval (-3553,2730); r=1 gives
(-15974939,6983143).

The distinction also appears at exact relative zero. For w=(1,2,2), take
weights (1073,667,851) at the three rotations. Every weighted value equals
24679/5. Every relative difference is zero, so the relative-class criterion fails at every
lookahead. The odd contraction denominators are (145,115,185), and the
absolute even classes modulo twice these denominators are (116,184,222).
The joint r=0 certificate succeeds at t=24679/5. On an ordinary integral
source this repair cannot create a false strict residual: (A) would put zero
in every class, preserving the actual integral zero fibre.

## The exact limit of unrestricted joint lookahead

**Author-proved saturation at fixed weights.** Fix any positive word, a parsing
into nonempty blocks, and positive odd weights making all blocks contract.
The joint criterion succeeds at some finite lookahead iff the source is
nonintegral. In the nonintegral case, it succeeds at t=0 with an explicit bound.

For a block define C_s=ceil(h_(s+1) B_s/H_s). At t=0 a nonzero integer d
that fails strict positivity lies in 0<d<=2p_s/alpha_s. Its corresponding
integer x from (A) satisfies |x|<=C_s. Include d=0 as well when checking
the nonzero condition. Let rho_s be the ORIGINAL numerator at that cut and
D the original whole-word conductor. Choose the lookahead so that

    2^(a(U_s W_s)+1) > rho_s+D C_s                     (L)

at every cut. The total exponent in a lookahead of m ceil(b/A) blocks is
at least b, where m is the number of blocks, A the full exponent sum and
b=max_s bit_length(rho_s+D C_s); this is one explicit uniform choice.

If such an integer d has the joint class, the candidate x realizes the
prefix U_s W_s. The actual rational cut value does too. Thus
2^(a(U_s W_s)+1) divides rho_s-Dx. By (L), this integer must be zero.
On a nonintegral source that is impossible. No nonzero bad d, nor the
integer candidate d=0, remains; every window contains zero strictly and
every joint class is nonzero. Conversely an integral source has no
certificate by soundness. QED.

This is a finite conditional constructor, not the missing noncollision theorem.
At the last step rho_s-Dx=0 is precisely the genuine integer source, and it
cannot be rejected by the size argument. The explicit bound was checked on
16 complete long-word samples. Terminal repetitions retain their zero fibre.

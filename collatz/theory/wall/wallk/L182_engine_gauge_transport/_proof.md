---
name: theory/wall/wallk/L182_engine_gauge_transport/_proof
desc: |
  Proof of L182: (i) by congruence algebra -- units, E-equivariance,
  live transport, determined-class negation, lift-trio images with
  the index action t -> 2 - t; (ii) by the substitution u -> u o nu,
  which carries the sign-eps constraint system onto the sign-(-eps)
  system inequality by inequality.
tags: []
sources: []
created: 2026-07-23T21:40:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/wallk/L182_engine_gauge_transport/_proof

[[theory/wall/wallk/L182_engine_gauge_transport/_index|..]]

***

Notation as on the claim page: U_k the units mod 3^k,
L_eps(a) = {c + t 3^(k-1) : t = 0, 1, 2} the lift trio of an
eps-live a with determined class c = (2a - eps)/3 mod 3^(k-1), and
F_eps(u)(a) = u(2a) + [a eps-live] min over L_eps(a) of u.

**(i) The gauge on tables.** nu(a) = -a mod 3^k is an involution of
U_k: 3 divides a iff 3 divides -a, and nu(nu(a)) = a.

*E-equivariance.* nu(2a) = -2a = 2(-a) = 2 nu(a) mod 3^k.

*Live transport.* a == 2 eps (mod 3) iff -a == -2 eps == 2(-eps)
(mod 3), so the congruence half of eps-liveness transports to
(-eps)-liveness at nu(a). For the unit clause: the determined class
of nu(a) in the (-eps)-system is c' = (2(-a) - (-eps))/3 =
-(2a - eps)/3 == -c (mod 3^(k-1)), and 3 divides c' iff 3 divides
c -- so the unit clause transports too, and a is eps-live iff nu(a)
is (-eps)-live, with c' == -c.

*Lift trios.* The image of L_eps(a) under nu is
{-c - t 3^(k-1) : t = 0, 1, 2}. Since -3^(k-1) == 2 * 3^(k-1)
(mod 3^k), the element -c - t 3^(k-1) reduces to
-c + (0, 2, 1) 3^(k-1) for t = (0, 1, 2) respectively: as a SET the
image is {-c + s 3^(k-1) : s = 0, 1, 2}, exactly the lift trio of
c' == -c at nu(a) in the (-eps)-system. So nu maps trios onto
trios. For the index action, rewrite in canonical indexing: let
c'' in [0, 3^(k-1)) represent the reduced class, with lifts
c'' + t 3^(k-1). If x = c'' + t 3^(k-1) then
nu(x) = (3^k - c'') - t 3^(k-1) = (3^(k-1) - c'') + (2 - t) 3^(k-1),
and 3^(k-1) - c'' is precisely the canonical representative of -c''
(it lies in [0, 3^(k-1)) since 0 < c'' < 3^(k-1)). So nu carries the
t-lift of c'' to the (2 - t)-lift of the negated class: t -> 2 - t,
with t = 1 the unique fixed index. QED (i)

**(ii) Feasibility transport.** Let u > 0 satisfy the E_k(eps)
inequalities at rate rho, and set u' := u o nu. Fix a unit a. By
(i), a is (-eps)-live iff nu(a) is eps-live; and when live,

min over L_{-eps}(a) of u' = min over nu(L_{-eps}(a)) of u = min
over L_eps(nu(a)) of u,

where the first equality substitutes the definition of u' and the
second is (i) applied at nu(a) (using that nu is an involution: the
trio of a in the (-eps)-system maps onto the trio of nu(a) in the
eps-system). With u'(2a) = u(nu(2a)) = u(2 nu(a)) by
E-equivariance, the E_k(-eps) inequality for u' at a,

u'(2a) + [a (-eps)-live] min over L_{-eps}(a) of u' >= rho u'(a),

is literally the E_k(eps) inequality for u at nu(a):

u(2 nu(a)) + [nu(a) eps-live] min over L_eps(nu(a)) of u >= rho
u(nu(a)).

Since nu is a bijection of U_k, all the (-eps)-inequalities for u'
hold iff all the eps-inequalities for u hold: u' is feasible for
E_k(-eps) at rate rho. The converse is the same argument with the
signs swapped (nu is an involution), so the feasible-rate sets of
the two signed systems coincide, and their optima -- as suprema of
the same set; attainment is not needed -- are equal:
rho*(k, +1) = rho*(k, -1) for every k >= 2. Taking log2 makes
gamma_k sign-free. QED (ii)

**Remark (what the substitution does NOT give).** The transport is
an isomorphism of the two signed one-step constraint systems; it
says nothing about a format whose feasibility rule reads label
values on top of the table structure -- such a rule need not commute
with nu, and engines of that kind realize genuine certified sign
gaps (the M* record on
[[theory/wall/wallk/L145_engine_sign_blindness/_index|L145]]). Delimiting
exactly which rules transport is the content of
[[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]].

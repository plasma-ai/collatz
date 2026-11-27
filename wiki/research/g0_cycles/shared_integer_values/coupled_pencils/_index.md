---
name: research/g0_cycles/shared_integer_values/coupled_pencils
desc: >-
  Coupled resultant coefficients and exact least carries give a full divisor bound on a two-mark family; the general strict supplier remains open.
tags: []
sources: []
created: 2026-10-27T21:40:00Z
updated: 2026-10-28T00:02:33Z
---

# research/g0_cycles/shared_integer_values/coupled_pencils

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/coupled_pencils/adjacent_firing|adjacent_firing]]: One actual firing and two consecutive anchor degrees recover exactly the true divisor; the remaining strictness is literal-unit arithmetic.

[[research/g0_cycles/shared_integer_values/coupled_pencils/carries|carries]]: Two exact least closed carries for the (17,27) binary lanes, proved without a reset or mark-separation assumption.

[[research/g0_cycles/shared_integer_values/coupled_pencils/content_split|content_split]]: Exact cyclotomic splitting of coefficient contents, with capped valuations and the distinction between an identity and a strict-divisor estimate.

[[research/g0_cycles/shared_integer_values/coupled_pencils/critical_cells|critical_cells]]: Exact cell calibration, a high-valued literal source with planted false roots, its actual carries, and bounded prime-offset tests.

[[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence/]]: Fresh exact carry, prime-power, finite-field and coefficient-content checks, with separate compact witnesses and finite searches.

[[research/g0_cycles/shared_integer_values/coupled_pencils/limitations|limitations]]: A primitive minimum-66 literal source defeats general three- and four-state exact content while its intersected certificate remains one.

[[research/g0_cycles/shared_integer_values/coupled_pencils/linear_coordinates|linear_coordinates]]: Integral cut cofactors, dyadic return residues, Fourier and Green identities, with exact finite integer-spacing tests and their limits.

[[research/g0_cycles/shared_integer_values/coupled_pencils/pencils|pencils]]: Full-power coefficient-content consumer, its exact five valuation, and a same-root 71 counterexample to two-state equality.

[[research/g0_cycles/shared_integer_values/coupled_pencils/shadows|shadows]]: Actual residual polynomials carry unbounded five powers and a 941 counterexample to fixed correction and period support.

[[research/g0_cycles/shared_integer_values/coupled_pencils/three_state_bound|three_state_bound]]: A fixed elimination proves gcd(D,Pcal_3)=g<D for every odd two-mark lane period prime to three, with all valuations retained.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]:
every positive shortcut-Collatz periodic point is one or two. The construction
keeps one shared value at each vertex, every literal unit row and exact closure.
Its new certificate couples actual stable observations at the same residue root.
It gives a uniform full-divisor theorem on the explicit two-mark lane family,
while unrestricted exact-content equality fails. The general strict supplier
[[theory/g0_cycles/L2526_strict_coupled_pencil_supplier/_index|L2526]] is open.

## Source and certificate definitions

For a positive primitive cyclic label word e of length K and sum E, put

```text
S_i=sum_(j<i)e_j, Q=2^E, D=Q-3^K>0,
N_i=sum_(j=0)^(K-1) 2^(sum_(r<j)e_(i+r)) 3^(K-1-j),
y_i=N_i/D, g=gcd(D,N_0).
```

Indices are cyclic. The source obeys every row
`2^e_i*y_(i+1)=3*y_i+1`, including closure. Ordinary integrality is
exactly `g=D`; all phase numerators have the same gcd with D. The domain
for the open supplier has every y_i at least three. Its row product puts
E/K between log2(3) and log2(10/3), hence between one and two.
Rotate at a minimum of `K*S_i-E*i` and set

```text
T_i=ceil(E*i/K), epsilon_i=T_(i+1)-T_i in {1,2},
f_i=2^(S_i-T_i), x_i=f_i*y_i,
(Mx)_i=2^epsilon_i*x_(i+1)-3*x_i=f_i.
```

Let sigma be the legal stabilization of
[[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]],
and `h_0=sigma(f)`, `h_(j+1)=sigma(2h_j)`. Each state belongs to this
same source modulo an integral odometer. For any row vector a define

```text
P_a(X)=sum_i a_i*2^T_i X^(K-1-i),
F_0=X^K-Q, F_+=X^(K+1)-3Q, F_-=3X^(K-1)-Q,
B(a)=core Res(F_0,P_a), A_+(a)=core Res(F_+,P_a),
A_-(a)=core Res(F_-,P_a),
C_pm0=gcd(A_+(f),A_-(f),B(h_0),A_+(h_0),A_-(h_0)),
C_2=gcd(A_+(f),B(h_0),A_+(h_0),B(h_1),A_+(h_1)),
Pcal_r=core content_(T_1,...,T_(r-1))
       Res_X(F_+,P_h0+T_1*P_h1+...+T_(r-1)*P_h(r-1)),
Jhat_r=gcd(C_2,Pcal_r).
```

The indeterminates T_j in the last two lines are unrelated to the balanced
prefix integers. Content is the gcd of **coefficients**, not a gcd of sampled
values. Core removes only factors two and three, with core(0)=0.

## Whole argument, with exact standings

1. **Proved consumer.** A hypothetical nontrivial positive integer cycle
   supplies a source in the stated domain with g=D. The balanced reduction
   preserves its actual values and ordinary integrality.
2. **Proved consumer.**
   [[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]] makes
   C_pm0 and C_2 positive multiples of the full g.
   [[theory/g0_cycles/L2522_coupled_pencil_consumer/_index|L2522]] does the
   same for every Pcal_r and Jhat_r. Coupling imposes simultaneous residue
   roots while retaining all true prime powers.
3. **Open [GAP 1].** Prove `gcd(D,Jhat_3)<D` on the full domain. This would
   contradict step 1. The stronger `Jhat_3<D`, the original
   [[theory/g0_cycles/L2508_primitive_opposite_anchor_supplier/_index|C_pm0 supplier]]
   and [[theory/g0_cycles/L2509_two_state_unit_supplier/_index|C_2 supplier]]
   also remain open. No strictly weaker keystone standing is claimed.
   The [[research/g0_cycles/shared_integer_values/coupled_pencils/content_split|coefficient-content decomposition]]
   identifies its exact true and cyclotomic contributions, without
   supplying or prohibiting a strict estimate from the actual carries.
4. **Proved family test.** The [[research/g0_cycles/shared_integer_values/coupled_pencils/carries|least-carry construction]]
   supplies both actual successor states uniformly for fixed base (17,27)
   and coprime binary lanes. In the two-mark subfamily,
   [[theory/g0_cycles/L2524_three_state_lane_content/_index|L2524]] proves
   `gcd(D,Pcal_3)=g<D`, including full powers and both closing-mark cases.
   Thus Jhat_3 has a strict D-part there. This is not a decomposition of
   all positive sources; entry arithmetic already excludes integrality
   in that family.
5. **False strengthening.** Separate norms retain unbounded false five
   powers and a new prime 941. Two coupled states still retain a false
   prime 71. Arbitrary three or four coupled states need not have exact
   content g: the [[research/g0_cycles/shared_integer_values/coupled_pencils/limitations|17-state witness]]
   has a shared five-root through h_3. It has C_2=1 and does not refute
   GAP 1. A usable estimate must allow these failures.
6. **Open [GAP 2], alternative.** An integral full-support odometer could
   give a literal positive recurrent source with smaller maximum, as in
   the [[research/g0_cycles/shared_integer_values/balanced_returns/_index|literal-return sketch]].
   No uniform integer-specific return supplier is known here. The corrected
   numerator identity is retained in the
   [[research/g0_cycles/shared_integer_values/coupled_pencils/linear_coordinates|linear-coordinate analysis]].

The next construction keeps the matching-dependent carry corrections and
uses their common-root constraints together with the neutral observations
already in C_2. The family elimination is an exact successful test of that
mechanism. Its finite exceptional-prime list depends on the explicit carry
formula; an arbitrary source has no such established list or estimate.
Extending this construction to bound the surviving full divisor is GAP 1,
not a consequence of a closure-ideal identity or a count of small examples.

There is also a complete alternative to the alias-removal subproblem:
[[theory/g0_cycles/L2529_adjacent_firing_exact_content/_index|L2529]]
uses one legal firing and two consecutive anchor degrees to recover
exactly g, including every prime power. Its
[[research/g0_cycles/shared_integer_values/coupled_pencils/adjacent_firing|leading-coefficient formulas]]
show that strictness still needs an additional literal-unit constraint
on the true closing divisor. This identity neither proves nor refutes
the fixed-stabilized-state supplier above. The
[[research/g0_cycles/shared_integer_values/coupled_pencils/critical_cells|critical-cell source and bounded completion tests]]
give exact first tests beyond the fixed lane family, with their limits stated.

## Controls and evidence

Physical forcing c stays c in every row, source and stabilization. The
signed 3x-1 cycles through five and seventeen, 5x+1 cycles through thirteen
and seventeen, both offset-five cycles, offset 59 and offset 47 retain their
full physical denominators. For signed controls with negative dissipation,
only the algebraic consumer is applied, with the actual integral source
as odometer; no positive legal-stabilization theorem is asserted there.
The 27 transient has no closing row and supplies no cyclic anchor.

All statements here have author standing only. The
[[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence contract]]
distinguishes full polynomial coefficients, compact modular lower bounds,
finite algebraic certificates and exploratory finite domains. Neither the
controls nor the finite tests are a proof of the open strict supplier.

The
[[research/g0_cycles/shared_integer_values/closed_subsolutions/_index|closed-prefix construction]]
tests a separate integer relaxation on the same lane and critical
sources. Its losses obey exact weighted and overlap identities, but
they are not stabilized forcing vectors. Applying the fixed carry
elimination to them requires an additional relation that is not proved
here. A conditional literal-return implication and its finite failed
suppliers are retained with that construction.

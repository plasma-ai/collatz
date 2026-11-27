---
name: research/spine_potential/late_source_green/window_mergers
desc: "Complete size-window and merger renewals retain original prices; diagonal and norm-defect source-band futures remain unpaid."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:30:36Z
---

# research/spine_potential/late_source_green/window_mergers

[[research/spine_potential/late_source_green/_index|..]]

[[research/spine_potential/late_source_green/window_mergers/controls|controls]]: Native minus and five failures, integrality, and conditional exclusion of three expanding aligned block families.

[[research/spine_potential/late_source_green/window_mergers/diagnostics|diagnostics]]: Finite exact witnesses and floating complete-future comparisons with explicit source sets, horizons and cycle payments.

[[research/spine_potential/late_source_green/window_mergers/evidence/_index|evidence/]]: Re-runnable exact identities, native and block witnesses, and finite floating complete-future diagnostics.

[[research/spine_potential/late_source_green/window_mergers/failures|failures]]: Scoped failures of absolute character bounds, local merger payments, and Lorentz bootstrap; complete source-band futures remain open.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
It remains open. All structural statements, conditional consumers and
refutations below are author-recorded at tier 0. The proposed sufficient
estimates are open and have not been shown necessary for L529.

## Fixed original sources and exact windows

Use the shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x,
lambda_t(x)=3^o_t(x)/2^t, s=1/4, and
v(x)=2^v3(x+1)/(x+1)^(5/4). Define

```text
B_H=[2^H,2^(H+1)) intersect positive integers,
ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
r(x)=lambda_ell(x)(x)^s, Ga(y)=sum_(R(x)=y)r(x)a(x).
x_j=R^j(m), tau_0=0, tau_(j+1)=tau_j+ell(x_j).
```

Every contribution in G^j v has its original price
v(m)lambda_tau_j(m)^s. Its entire actual future is retained, including
every cycle and the last incomplete window of a finite ordinary prefix.
Let P(x)=sum_(0<=t<ell(x))lambda_t(x)^s. Then the full ordinary norm is
M=sum_(j,x)(G^j v)(x)P(x). Its late part is the sufficient L7773 target.

This iterated G differs at source 1 from the birth transport Gamma_0,
which uses floor(log_2 m), including zero. It also differs from the
guarded section transfer U and the original-source J in
[[theory/spine_potential/L8965_section_source_intertwining/_index|the section/source identity]].
The [[theory/spine_potential/L8963_transported_seed_moment/_index|complete birth measure nu=Gamma_0 v]]
has a finite beta=59/200 moment. That result pays the first birth and
is an available input, not a new independent verification of its proof.

## The complete merger sketch

1. [[theory/spine_potential/L8971_integer_source_target_horizon/_index|Exact integer quotient matching]]
   gives floor(T^t(m)/3^o)=floor(m/2^t). Within B_K a common
   K-step endpoint forces the same odd count and predecessor diameter
   at most (2^(K-o)-1)(1-(2/3)^o). The top two odd-count classes
   are injective. This is proved; it does not renew the source law.
2. [[theory/spine_potential/L8974_fractional_window_norm/_index|The fractional band norm]]
   N_p(a)=sum_H 2^(H/q)||a 1_(B_H)||_p, q=p/(p-1), pays every
   complete window for p>4/3. Thus sum_g N_p(G^g v)<infinity
   implies M<infinity. At p=7/5, both v and nu have finite N_p.
3. Normalize b_g(x)=(G^g v)(x)/x^s and
   d(x)=r(x)(x/R(x))^s<=1. Define
   P_p e(y)=sum_(R(x)=y)d(x)^p e(x) and Q_p b=(P_p(b^p))^(1/p).
   The exact recursion is b_(g+1)=Q_p b_g+delta_g, with
   delta_g>=0. Its energy version is b_(g+1)^p=P_p(b_g^p)+D_g.
   [[theory/spine_potential/L8975_source_merger_capital_budgets/_index|Original-capital and entropy telescopes]]
   give finite unweighted sums of D_g and delta_g over all times
   and endpoints. The labels partition the same original source set;
   their capital is never reinjected after a merger.
4. Put F_p(e)=N_p(x^s e^(1/p)) and J_p(e)=sum_n F_p(P_p^n e).
   [[theory/spine_potential/L8976_complete_merger_renewal/_index|The complete norm-defect renewal]]
   proves

   ```text
   sum_g N_p(G^g v)
     <= J_p((v/x^s)^p)+sum_h J_p(delta_h^p)
     <= J_p((v/x^s)^p)+sum_h J_p(D_h).
   ```

   These are extended nonnegative sums. Each term includes its full
   future under P_p; later scalar mergers are accounted for by the
   exact recursion before subadditivity is used. No restart at v(y)
   or scalar Green interpretation of P_p is asserted.
5. Apply the same construction separately to the complete original
   band v_K=v 1_(B_K), and call its sharper right side Cstar_K.
   **[GAP 1: DIAGONAL FUTURE]** Bound J_p((v_K/x^s)^p) summably
   in K. **[GAP 2: NEW-MERGER FUTURES]** Bound
   sum_h J_p(delta_(K,h)^p) summably in K, retaining the whole
   spatial law at each merger generation. The proposed
   [[theory/spine_potential/L8977_merger_source_band_summability/_index|uniform Cstar_K estimate]]
   Cstar_K<=C*2^(-delta*K), delta>0, is open for both terms.
6. If those sums are finite, linearity of G and the norm triangle
   inequality sum the original bands. Step 2 then pays M. The
   [[theory/spine_potential/L8952_finite_norm_excursion_consumer/_index|direct finite-norm consumer]]
   gives EXC(36/5) and L529, without using the qualified L6000/L6001
   route. This final implication is proved conditionally.

The [[research/spine_potential/late_source_green/window_mergers/diagnostics|complete-future first tests]]
on B_12, B_16 and B_20 do not refute this supplier. The norm-defect
majorant is about 1.053 times the measured complete norm in those
three tests. These floating values are neither interval certificates
nor a proof of decay. The exact source labels, integer dynamics and
analytic {1,2} tails are retained in the executable evidence.

The next arithmetic task is to combine the coarsening merger forest,
its original entropy allowance and the collision diameter with a
payment of each component's full future. The finite beta moment of
nu can remove a crude source-height exponent loss, but transporting
it again does not supply a linked future moment automatically.
Both gaps above must be paid. The unweighted merger budget alone
does not pay even the diagonal term.

## Alternative finite-calendar supplier

For every L, let A_L include all original sources' starts tau_j<=L.
Let B_L retain the first next endpoint beyond L for each source.
[[theory/spine_potential/L8973_calendar_window_green_consumer/_index|The calendar identity and consumer]]
give GA_L=A_L-v+B_L with all three measures finite. Every fixed
endpoint and finite core have an independent complete payment,
including any positive cycle; no classification of cycles is needed.

**[GAP 3: ACTUAL CALENDAR DRIFT]** The
[[theory/spine_potential/L8982_calendar_band_drift/_index|uniform signed band estimate]]
sum_(B_H)A_L r<=rho A_L(B_H), rho<1, for all L and all sufficiently
large H would imply Gtot=sum_j||G^j v||_1<infinity. A distinct-integer
consumer then gives EXC(8 log_2 3) and L529. This supplier does not
by itself establish M<infinity. A uniform absolute Walsh bound would
add the complete ordinary-time window payment.

The [[theory/spine_potential/L8972_size_window_walsh_identity/_index|exact finite Walsh recursion]]
keeps the mixed high-index coefficients of the actual source law.
The [[theory/spine_potential/L8978_critical_weak_moment/_index|critical Lorentz estimate]]
gives polynomial weak-fourth-moment decay, so uniform Lorentz
concentration of those same A_L would suffice for signed drift.
**[GAP 4: ACTUAL CONCENTRATION]** No such all-source, all-calendar
bound is proved. The source-blind cone bootstrap is explicitly
refuted; the actual-v statement is not refuted.

The [[research/spine_potential/late_source_green/window_mergers/failures|failure analysis]]
separates these open suppliers from false local replacements. The
[[research/spine_potential/late_source_green/window_mergers/controls|native and block controls]]
state exactly what the sufficient estimates would exclude and where
positive integer arithmetic enters. L529 remains open.

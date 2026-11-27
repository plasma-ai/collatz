---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_burst_debt
title: "Companion burst debt and the fixed-original preparation gap"
desc: "Nonlocking companion runs force carry and potential debt, but formal H1 can pay that debt; a sourcewise coupled preparation bound remains open."
tags: []
sources: []
created: 2026-10-28T06:41:53Z
updated: 2026-10-28T06:41:53Z
---

# Companion burst debt and the fixed-original preparation gap

***

This is an author-recorded continuation of the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|carry-locking argument]]
for L528. It supplies a necessary condition on nonlocking long companion
runs, not the original-source occurrence or budget needed to close the
argument. The elementary bound below needs no external theorem; its
sharpened form retains L4864's rational Subspace Theorem premise.

## Whole-source interface

Fix an actual odd ordinary n>=3 and h=(n-1)/2, with

    X_t=T^(t+1)n, Y_t=T^t h,
    a_t=s_n(t+1)-s_h(t), p_t=3^max(a_t,0), q_t=3^max(-a_t,0),
    c_t=q_t(X_t+1)-p_t(Y_t+1), E_t=c_t/q_t.

Put d_Z(t)=v2(Z_t+1) for either track and
D_Z(t)=sup_(u>=0)[3d_Z(t+u)-2u]. For the completion and potential
estimates assume both tracks diverge. Suppose |a_t|<=K on a tail.
Let f_t and e_t be the actual parities
of X_t and Y_t, respectively, and G_(t+1)/G_t=3^f_t/2. Put

    J_t=q_t(1-f_t)-p_t(1-e_t),
    F_X(t)=sum_(j>=t)G_t/G_j,

and define F_Y using the companion multipliers. The
[[theory/g2_divergence/L4880_completed_signed_quiet_returns/_index|completion and renewal interface]]
supplies the separate defect limit Delta=lim E_t/G_t on ordinary
divergent tails. Directly from the exact carry recurrence,

    E_(t+1)/G_(t+1)-E_t/G_t=J_t/(q_t G_t).

Under the additional hypothesis Delta=0, telescoping the summable tail
gives

    E_t=-sum_(j>=t)(G_t/G_j)J_j/q_j,
    |c_t|<=3^(2K)F_X(t)<=3^(4K)F_Y(t).           (1)

The last comparison uses the ratio 3^(a_j-a_t) of the relative
multipliers. It does not choose Delta=0 or a bounded-potential time.

## Elementary nonlocking burst bound

Suppose Y has ell consecutive odd steps starting at tau, and c is
nonzero at every clock of this segment. Since p,q are odd,

    v2(c_t)>=min(d_X(t),d_Y(t)),

with equality when the two depths differ. A common odd segment of
length r starts with 2^r dividing its nonzero integer carry.

During the Y-run, every input-even step lowers a by one. There are
at most 2K interruptions and at most 2K+1 common odd segments.
The exact transition gives

    |c_(t+1)|+3^K<=(3/2)(|c_t|+3^K).

Set alpha=log_2(3/2), beta=log_2(3)=1+alpha and
L=log_2(|c_tau|+3^K). If S_i is the total common odd length through
segment i, then its starting height and divisibility give

    S_i<=beta S_(i-1)+L+2alpha K.

Consequently, with A_K=(beta^(2K+1)-1)/alpha,

    ell<=2K+A_K[L+2alpha K],
    |c_tau|>=2^((ell-2K)/A_K-2alpha K)-3^K.      (2)

The conclusion uses only integral nonzero carry and the local lag
band. It is not a theorem that a chosen word occurs on an ordinary
original.

The potential identity over the entire odd run is

    F_Y(tau)=3[1-(2/3)^ell]+(2/3)^ell F_Y(tau+ell).

Together with (1)-(2), this gives

    F_Y(tau+ell)>=(3/2)^ell [
      3^(-4K)2^((ell-2K)/A_K-2alpha K)-3^(-3K)-3].   (3)

For an ordinary divergent Y let Z_t=Y_t+1 and R_t=Z_t/P_Y(t).
Positive even kicks make R_t increase to a finite positive Lambda.
Writing rho=Lambda/R_0, for s>=v we have

    P_Y(v)/P_Y(s)=(Z_v/Z_s)(R_s/R_v)<=rho Z_v/Z_s.

Since Z_(tau+ell)=(3/2)^ell Z_tau, (3) implies

    sum_(s>=tau+ell)Z_tau/Z_s
      >=rho^(-1)[3^(-4K)2^((ell-2K)/A_K-2alpha K)
                  -3^(-3K)-3].                  (4)

Equation (4) is a weighted-mass requirement. It is not a proved
dichotomy between a specified deep fall and a specified long stall;
the mass may occupy many value scales.

## The sharper bound still needs an ordinary supplier

The local estimate in
[[theory/g2_divergence/L4878_quiet_cut_carry_transport/_index|quiet-cut carry transport]]
already proves, at its stated phase premise, that every nonlocking
companion run satisfies, for each epsilon>0,

    ell<=(1+epsilon)log_2(|V_tau|+1)+A_(K,epsilon),
    V=3^K c/q.                                  (5)

There are at most 2K interruptions within that one run, so this
does not require finitely many phases over the full history. The
constant is not effective here. For the local integer-carry class,
one is the infimum of possible logarithmic coefficients under this
premise: (5) supplies every coefficient above one, while r common
odd steps from (a,c)=(0,2^r) end at (0,3^r). A coefficient below
one cannot cover them with a fixed additive constant. The exact
coefficient one with an additive constant is not proved.

On an entire nonzero-carry tail take epsilon=1/10 and use the
forward growth bound with G_K=(3^(2K)+3^K)/2. Since 3^33<2^53,
the delay term in the full future depth supremum is nonpositive:

    D_Y(t)<=C_K+(33/10)log_2(|V_t|+2G_K+1).

Under Delta=0, (1) therefore gives

    D_Y(t)<=C'_K+(33/10)log_2(F_Y(t)+1).          (6)

Thus H1, meaning D_Y(t)->infinity, forces F_Y(t)->infinity on
this putative branch. Improving the elementary coefficient does not
supply bounded-potential recurrence. Such recurrence would contradict
the branch through the
[[theory/g2_divergence/L4884_returning_carry_h2_transport/_index|conditional returning-carry consumer]],
but is an additional ordinary-source theorem, not a consequence of
the displayed inequalities.

## What decoupling loses

Consider the proposed assertion NoUndo(A): no ordinary divergent H1
source has F(tau)>=2^(ell/A) at every sufficiently long run start.
The debt (2) gives a prefactor at A_K, or a pure exponential bound
for any A>A_K eventually. The prefactor cannot simply be dropped at
exactly A_K.

[[theory/g2_divergence/L4888_formal_h1_potential_growth/_index|The explicit formal H1 word]]
has growing multipliers, summable reciprocal multipliers, and
F(tau)/2^(ell/A)->infinity for every A>1/2. It also admits
positive distinct divergent real affine shadows. Thus formal H1 and
finite completion do not prohibit the required debt. NoUndo for
ordinary sources remains open.

NoUndo on all ordinary H1 sources is not shown to follow from L528,
which rules out divergent H2 sources and leaves the H1 branch. It
would follow vacuously from L527, which is not an available premise.
Restricting NoUndo to companions of least L528 counterexamples keeps
the original coupling. Neither version has been proved equivalent
to bounded-potential recurrence. Each is a proposed sufficient input
to its own scoped conditional contradiction, not an established easier
replacement for the coupled preparation question.

## First tests and the fixed-original repair

The finite controls are rerunnable in
[[theory/g2_divergence/L4888_formal_h1_potential_growth/evidence/_index|the burst-control evidence]].
Six complete ordinary pairs satisfy the valuation and elementary
burst inequalities. The source n=17023 has at t=27 a nonlocking
Y-run of length 13, carry -16, and local lag bound K=2. Its value
of ell/log_2(|c|+3^K) exceeds 2.79, so additive constants in
(5) cannot be discarded on small inputs. Both complete futures
converge; this is not an H1 example.

Feeding the formal H1 word as output choices into the exact half-source
recurrence from (1,0) gives lags -7,-57,-117,-527,-1072 at
clocks 128,512,1024,4096,8192. This fails to furnish the band
[-5,-3] of the
[[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/_index|formal carry controller]];
it does not prove any infinite lag escape. Conversely that controller
has companion runs bounded by sixteen, so it supplies no H1.
The fully coupled H1/H2, bounded-lag, zero-defect construction question
is undecided.

An actual block 1^ell 0^b, entering at Z=2^ell u, satisfies

    Z_next=1+(3^ell u-1)/2^b.                    (7)

Its integrality requires 3^ell u=1 mod 2^b. A next run of at
least ell' requires

    3^ell u=1-2^b mod 2^(b+ell').                (8)

The next bit determines whether the run ends at exactly ell'.
Choosing a new odd unit u independently at every block loses the
fixed original. The formal word's least ordinary realizations of
lengths 128,256,512 have respectively 127,256,512 bits. Every
prescribed parity is checked, but these growing originals give no
single infinite ordinary source or finite cofinal source bank.

The remaining repair is a cumulative preparation bound depending on
the one actual n and its divergent H1 companion, retaining all units,
lags, multipliers and zero lifts. A finite inward budget would
contradict
[[theory/g2_divergence/L4885_escaping_carry_inward_mass/_index|the necessary infinite inward mass]];
a cofinal bounded carry would feed L4884. Neither is obtained here.
Applying the fixed-phase theorem to unboundedly many preparations
would discard its fixed-list hypothesis. Completion equality, signed
return prices, unbounded recurrent lag, both lag escapes and periodic
companions remain separate open obligations.

## Native controls

For 3x-1, the shortcut cycle 5,7,10 has multiplier 9/8 per
circuit. The native coordinate x-1 has odd map 3Z/2 and negative
even kick -1/2; the positive-kick completion argument does not
transfer. Its j-fold odd inverse is (2/3)^j(y-1)+1, positive
for y>=1, whereas the 3x+1 formula is (2/3)^j(y+1)-1.

For 5x+1 the homogeneous coordinate is x+1/3, or the integer
coordinate Z=3x+1, with maps 5Z/2 and (Z+1)/2. Generic debt
algebra has an analogue there, but the strict discount in (6) fails
with 5/2. No cycle exclusion or quinary convergence follows.

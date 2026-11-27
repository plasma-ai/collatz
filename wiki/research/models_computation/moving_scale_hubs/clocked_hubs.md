---
name: research/models_computation/moving_scale_hubs/clocked_hubs
title: "Clocked predecessor populations"
desc: "Fast boxed predecessors lead to a synchronous population consumer, with exact weighted first-dip obstructions and an open uniform upper estimate."
created: 2026-10-27T20:41:45Z
updated: 2026-10-27T22:21:40Z
---

# Clocked predecessor populations

Target: every positive integer Collatz orbit is bounded. All mathematics here is author-recorded and unreviewed.
The [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_clock|exact clocked floor]] supplies at least 2^-47(X/b)^(21/32) distinct predecessors of a fertile odd b for X>=64b, in time (9/4)log_2(X/b)+77 and inside X.
The [[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_clocked|first-crossing consumer]] reduces boundedness to the open cofinal bound Q(A)=o(A^(21/16)/(log A)^2). No strict weakness or converse is claimed.

For sources1<=n<2A define f_s(z)=#{n:T^s n=z}, eta_s=f_s^2 and
zeta_s(z)=2 f_s(2z)f_s((2z-c)/q), with the second term zero unless its argument is an odd positive integer.
Then eta_(s+1)=T_*eta_s+zeta_s. With V_h(z)=sum_(j=0)^h 1[A<=T^j z<2A],
S_t=sum_(s<=t,z in annulus)f_s(z)^2 satisfies the exact identity

    S_t=sum_(n<2A)V_t(n)+sum_(r<t,z)zeta_r(z)V_(t-r-1)(z).

The short-time hub bound obeys E_t(a)^2<=(t+1)S_t. The complete post-merger future is part of the operator; unmasked cycle-basin energy cannot bound annular energy with a subfloor exponent. The following repairs concern this precise operator.

## 10. the minor incoming branch supplier and its test

Keep f_s, zeta_s and the exact remaining-clock occupation of the transport identity above, with
N=2A-1 and t=K log_2 A (rounded down when necessary). Let B_t(A) be the
largest MINIMUM of the two incoming masses at a genuine merger whose common
future visits [A,2A) within the remaining clock. A future-inactive merger
contributes zero; this eligibility is not erased.

At such a merger 2uv<=2B_t(u+v)=2B_t f_(s+1)(z). The exact transport identity
therefore gives

    S_t(A) <= N(t+1)(1+B_t(A)*t).                     (14)

Indeed the sum of f_(s+1)(z)V_(t-s-1)(z) over s,z is at most
N*t(t+1)/2: at global clock k each original source is counted exactly k
times if its endpoint is in the annulus. Thus B_t=O(A^beta), beta<5/16,
would supply F with a suitable exponent belowtheta, after paying all log
factors. For example beta=1/4 permits rho=41/64. This is a proved sufficient
implication, NOT a supplied bound on B_t and not a strict-weakness claim.

`evidence/util/clocked_emissions.py` independently reconstructs the exact emission and
occupation identity and (14). Selected K=8 results are:

| Map | A | S_t | Active B_t | A representative merger (clock,root,arms) |
|---|---:|---:|---:|---|
| 3x+1 | 1024 | 69040 | 12 | (12,47,12 and12) |
| 3x+1 | 4096 | 235374 | 42 | (19,47,42 and44) |
| 3x+1 | 8192 | 143980 | 6 | (12,3827,6 and8) |
| 3x+1 | 32768 | 837839 | 13 | (23,6014,27 and13) |
| 3x-1 | 32768 | 801291 | 23 | full witness in JSON |
| 5x+1 | 8192 | 233680 | 8 | full witness in JSON |

The constant-one bound B_t<=A^(1/4) is false, e.g.42>8 at4096. An eventual
bound with unspecified constant is not refuted. The low merger47 genuinely
reaches4616 after41 further steps in that example, so boundedness of its
eventual orbit does not license deleting its finite return. At plus32768 the
617524 weighted emission splits into75146 below A^(3/4), 476304 between
A^(3/4) andA, and66074 at or aboveA. An immediate annular estimate misses
most of what must be paid. GAP MINOR/F remains open at the active minimum
of two ACTUAL incoming populations, not at an independent-product estimate.

## 11. high-path spacing, exact dip ages, and a weighted repair

This section adapts L5436's existing integer-spacing mechanism to ordinary
fixed clocks; it is not a new independent source of decorrelation. For either
ternary sign, and also for q=5,c=1, let g_s(a) count original n<=N whose entire
prefix through clock s stays at leastY. For fixed odd count k, the exact affine
identity has the multiplicative form

    a=(q^k/2^s)n product_(odd times j)(1+c/(q T^j n)).

The product lies between1 and(1+1/(qY))^s for plus, and between
(1-1/(qY))^s and1 for minus. For each k the compatible n in[1,N] therefore
lie in an interval of length at most Ns/(qY). This follows respectively from
1-(1+x)^(-s)<=sx and1-(1-x)^s<=sx, including an interval truncated atN.
There are s+1 possible k, hence

    g_s(a) <= (s+1)(1+Ns/(qY)).                       (15)

This is actual integer spacing, with no parity-horizon or density premise.
Write f_s=g_s+h_s. With Y=floor(A^(3/4)), t=KlogA and
G=max_(s<=t,a)g_s(a), the energy with at least one undipped prefix satisfies

    sum_(s,a in annulus)(g_s^2+2g_s h_s)
        <=2G N(t+1)=O_K(A^(5/4)log^3 A).              (16)

This part is already below the floor exponent21/16. BOTH-dipped pairs remain.
Let p_(r,u) be the number of original sources with first dip belowY at clockr
and integeru. Include r=0,u=n for n<Y. Each source enters once. For r>=1,
the entry comes from even2u, so Y/2<=u<Y and
p_(r,u)=g_(r-1)(2u). The exact formula is

    h_s(a)=sum_(r<=s,u<Y) p_(r,u) 1[T^(s-r)u=a].      (17)

The remaining clock and the original multiplicity are both indispensable.
The attempted replacement by unit packets at their EXACT ages still fails.
Let z_s(a) be (17) with every nonzero p replaced by1 and Pmax the largest
packet with an annular future in the inspected horizon. At plus A1024,
Y181,s54, the complete annular statistics are

    sum h_s^2=3087 > Pmax sum z_s^2=6*482=2892.

At hub1822 alone, h=35 and z=11. The eleven exact (age,root,mass) labels
are retained in the recomputed evidence output. A second example at A4096,s69
has10000>11*784. This is an ordinary-clock version of the L5437 obstruction;
keeping ages repairs scheduling, but cannot turn quadratic weights linear.

The correct weighted Cauchy repair is as follows. If M is the maximum of z_s(a)
over the indicated clocks and annulus, and V_i is the exact annular occupation
of the packet starting at its own age, then

    sum_(s,a)h_s(a)^2 <= M sum_i p_i^2 V_i
                      <= M Pmax N(t+1).              (18)

Every diagonal packet square and cross-packet cost is paid. Equation(15) gives
Pmax=O_K(A^(1/4)log^2 A) at logarithmic horizons, so a selected-packet bound
M=O(A^gamma), gamma<1/16, would close this particular short-time supplier.
That bound is UNKNOWN. Its roots and ages are selected by the OUTER source
domain and have outer annulusA; they are not the canonical population atY.

The checker reconstructs (17), (15), the failed unit collapse, and (18) from
individual original sources. At plus A1024,4096,8192,32768, the measured M
are15,42,4,10; the corresponding BOTH-dipped energies through8logA are
57369,183189,26025,316617. In the last case the safe/mixed part is521222.
These are finite values only. Removing the annular condition from M cannot
work: the r=0 packets contain every root belowY, and the clocked floor at1 already gives
a simultaneous unit mass at1 of order Y^theta/logY at some logarithmic clock.
Its later cycle never reaches a large annulus. This proves an obstruction
only to the unmasked repair, not to (18) with its actual future condition.

Post-mortem: spacing closes the no-dip and mixed terms; exact ages do not
close the quadratic post-dip term. Weighted Cauchy is valid but leaves an
arithmetic overlap estimate on the selected packets. This is the SAME kind
of missing weighted return input exposed by L5438, with its clocks explicit,
not a silently renewed smaller-scale induction. GAP DIP/SYNC remains open.


## Standing and evidence

The [[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_schur|exact packet Gram analysis]]
keeps every source square in a positive diagonal Schur majorant. At A=1024
and 4096, groups of 15 and 42 identical nonempty signatures prove that the
optimal uniform row coefficient equals the crude overlap M. Actual-mass
cell weights can reduce the total cost, but no uniform upper theorem follows.
The [[research/models_computation/moving_scale_hubs/exit_returns|complete scale-return alternative]]
bypasses the clock by keeping exact finite exit atoms and their new-source
reinforcement; its all-scale quadratic return estimate is open.

The minor-branch and selected-packet overlap upper estimates are open. High-path spacing, the weighted Cauchy repair and the conditional consumers are author-derived. The constant-one linear packet collapse is refuted at its displayed finite scope. None of these supplies whole-residual absorption or an all-time hub upper bound. The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence driver]] with `--clocked-only` reconstructs the certificate, all named finite witnesses and control panels from ordinary sources. Quinary survivors remain unresolved.

The [[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_clocked|exact-age packet counterexample]] records the ordinary-clock linear-collapse failure separately from the odd-fork statement.

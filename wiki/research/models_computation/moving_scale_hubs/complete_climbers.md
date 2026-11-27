---
name: research/models_computation/moving_scale_hubs/complete_climbers
title: "Complete polynomial climbers and the late remainder"
desc: "A distinct-source consumer, a doubled parity horizon, and exact failures of level and block restart shortcuts."
created: "2026-10-27T03:37:00Z"
updated: 2026-10-27T04:00:45Z
---

# Complete polynomial climbers and the late remainder

***

The target is boundedness of every positive integer orbit of the shortcut
map \(T(n)=n/2\) on even integers and \((3n+1)/2\) on odd integers.
Write \(\theta=21/32\), and let \(N(R,H)\) count distinct starts
\(1\le n<R\) that eventually reach \([H,\infty)\). All arguments retained
here are author-recorded; no complete upper supplier or boundedness proof is held.

## Whole-target sketch

1. An unbounded ordinary orbit is injective and eventually leaves every finite
   set. Fix a fertile odd point \(w\) on it; a changing family of finite
   excursions cannot replace this one root.
2. The [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|boxed floor]]
   gives at least \(2^{-46}(X/w)^\theta\) distinct predecessors whose whole
   paths stay below \(X\), for \(X\ge64w\), with at most
   \(1+\lceil32\log_2X\rceil\) odd edges.
3. Taking \(X=R/2\), [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|the complete-climber consumer]]
   gives \(N(R,H)\ge2^{-46-\theta}(R/w)^\theta\) for every finite \(H\)
   and \(R\ge128w\). Any fixed polynomial height with a cofinal
   \(o(R^\theta)\) upper count contradicts this.
4. For \(H=R^2\), [[theory/models_computation/moving_scale_hubs/L5441_doubled_parity_horizon/_index|the doubled-horizon estimate]]
   pays all upper hits through \(2\log_2R\), with exponent
   \(\rho=\log_2(49/32)<\theta\). **[GAP 1]** Bound the entire later
   remainder. A finite-horizon theorem alone cannot do this.
5. A replacement at \(H=R^3\) uses [[theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport/_index|complete quarter-power transport]].
   Its first two blocks and all block endpoints at most
   \(B=2^{\lfloor(\log_2R)/4\rfloor}\) are paid exactly.
   [[theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction/_index|A deterministic arithmetic-cell contraction]]
   supports [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|an adaptive residual consumer]].
6. **[GAP 2]** Prove cofinal \(D_{\rm hi}(R)=o(R^{45/32})\) for that
   precise complete residual. The stronger [[theory/models_computation/moving_scale_hubs/L5445_adaptive_residual_bound/_index|eventual power bound]]
   \(D_{\rm hi}=O(R^{11/8})\) would also give \(M(n)=O(n^{63})\).
   Neither bound, a converse, nor strict weakness relative to boundedness is proved.

The [[research/models_computation/moving_scale_hubs/cell_transport|cell-transport account]]
states the repaired schedule, its finite tests and the next arithmetic input.
The original eventual-hit count \(E\), the signed first-dip estimate L5439,
the fork estimate L5430, and the all-arm alternatives remain open at their
original scopes. The distinct-climber consumer does not prove any of their
upper estimates.

## Exact first horizon and the retained complete remainder

For a parity word of length \(t\), with \(o\) odd inputs, exact coding gives

\[
T^t(r+2^tz)=b+3^oz,\quad 0\le r<2^t,\quad 0\le b<3^o.
\]

For \(R=2^k\), \(0\le n<R\), and \(t\le k\), this yields
\(T^t(n)<R3^{o_t}/2^t\). Uniform residue counting makes
\(3^{o_t}/2^t\) a nonnegative martingale, since its two multiplier choices
have mean one. Stop at its first crossing of \(H/R\) or at \(k\); finite
telescoping gives \(N_k(R,H)\le R^2/H\). Also the largest prefix value
before time \(k\) is at most \(3^k-1\), so \(H\ge3^k\) leaves no early hit.

If \(M_k(v)\) counts original sources not yet absorbed above \(H\), at image
\(v\) after \(k\) steps, and \(f_H(v)\) is the exact eventual-hit indicator,
then

\[
N(R,H)=N_k(R,H)+\sum_v M_k(v)f_H(v).
\]

Resolved internal-cycle sources may be omitted because their indicators are
zero. This is a conservation identity, with no independence claim about the
last sum. The doubled-horizon theorem strengthens the paid prefix and still
leaves this complete future obligation.

The putative pointwise image law \(m_o(v)\ll\binom ko/3^o\) is false.
The ordinary integer \(n=2^k-1\) has \(o=k\) and image \(3^k-1\), with
multiplicity one against the proposed average \(3^{-k}\). A fixed constant
or polylogarithmic factor cannot repair this pointwise law. An added unit
atom or a separate sparse-class analysis would be additional work.

A count-only compression to \(R^a\), followed by a largest multiplicity
\(R^{1-a}\), carries an \(R^\beta\) estimate to \(R^{1-a+a\beta}\), which
is worse for \(a<1,\beta<1\). This algebra concerns that envelope, not every
height-dependent or arithmetic population estimate.

## A climbing source can have a contracting block

The source 60975 below \(R=65536\) has \(T^{16}(60975)=494468\).
Its next own-length block, of length 18, is

~~~text
494468,247234,123617,185426,92713,139070,69535,104303,
156455,234683,352025,528038,264019,396029,594044,
297022,148511,222767,334151.
~~~

The endpoint is smaller, despite the source subsequently reaching
\(\lceil R^{8/5}\rceil=50859009\). The larger sources 121950 and 121951
give the same contracting block at \(R=131072\), then reach 154175684.
Thus a proposed chain in which every restarted block grows is false.

The exact repair retains the complete integer weights. If \(a_j\) is already
absorbed upper mass, \(m_j(v)\) live mass and \(f_H\) the complete mask, then
\(N(R,H)=a_j+\sum_v m_j(v)f_H(v)\) at every block. Merges add source weights,
never create new sources. On \(R=131072,H=\lceil R^{8/5}\rceil\), the first
four maximum packet sizes over all live points are 259,1902,3953,7671, whereas
the maxima on the still-climbing frontier are 2,4,4,0. Replacing actual weights
on climbers by the largest packet loses structure even in this finite example.

Complete counts to \(\lceil R^{8/5}\rceil\) at \(\log_2R=14,15,16,17\)
are respectively 2,5,20,25 for \(3x+1\), and 1,15,8,47 for \(3x-1\).
Quinary counts to \(R^2\) at \(\log_2R=10,11,12,13\) are
855,1789,3688,7555. Every label is resolved; these are finite controls, not
evidence of a divergent orbit.

## Square-root variation as another complete supplier

At \(H=R^2\), use the same first \(k\)-step and later own-length blocks,
kill cycle-terminal mass, and store each upper exit at its actual first value
\(z\). Let \(Q_j=\sum m_j(v)\sqrt v+\sum a_j(z)\sqrt z\) and
\(U=\sum_j(Q_{j+1}-Q_j)_+\). Complete absorption gives
\(RN(R,R^2)\le Q_0+U\), with \(Q_0\le R^{3/2}\). Thus cofinal
\(U=o(R^{53/32})\) suffices for boundedness; eventual
\(U=O(R^{13/8})\) gives \(N=O(R^{5/8})\) and \(M(n)=O(n^{42})\) by
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|the uniform record consumer]].

Only the first-block estimate
\(Q_1\le(1+\sqrt3)^k<R^{3/2}\) follows from free parity counting. Repeated
contraction is false. At \(R=64,H=4096\), the eight starts
27,31,41,47,54,55,62,63 first exit at 4616, so
\(Q_{\rm final}=8\sqrt{4616}>536>63\sqrt{63}>Q_0\).
This refutes constant-one control, not a sufficiently large eventual budget.
The retained complete ternary test has positive variation at \(k=5,6,7,8,9\)
and zero at \(k=4,10,\ldots,17\); quinary budgets grow strongly over the
finite comparison panel. All later-block upper suppliers remain open.

## First-dip identities and reset-level failures

For the actual population of
[[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_index|the first-dip consumer]],
write \(E=\sum_{\rm exiting}p_u z_H(u)\) and
\(C_{\rm cyc}=\sum_{\rm nonexiting}p_u c_H(u)\), with cycle minimum \(c_H\).
For \(P>0\), its exact balance and exit comparison give

\[
P+\Delta/2=E+C_{\rm cyc},\quad HL\le E\le(3/2)HL,
\quad \Gamma=HL/P\le1+\Delta_+/(2P).
\]

The upper comparison is strict when \(L>0\). Conversely,
\(\Delta_+/P\le3\Gamma+2C_{\rm cyc}/P\). The cycle term cannot silently be
replaced by the nonescaping mass, which would require every internal cycle
minimum to be 1. The crude unconditional bound \(C_{\rm cyc}/P<2H/R\)
is too large. On the \(5x+1\) control, \(u=5,H=256\) reaches cycle minimum
13 and has \(L=0,P=5,V=13,\Delta=16\). This refutes discarding cycle
terminals in that control, not a ternary cycle claim. L5438 already retains
the cycle term; its statement and proof are not refuted.

The required ternary witnesses are \((A,R,P,L,V,\Delta)\) equal to
\((128,32,154,2,704,1100)\),
\((2048,128,9532,35,161622,304180)\), and
\((8192,512,154944,1,20076,-269736)\). The two positive defects must remain
permitted by any repair.

For levels \(Y_i=R2^i\), a reset entrance re-arms after a value below
\(Y_i/8\). Repeated entrances cannot be bounded by one per original source:
at \(A=4096,R=256\), the actual first-dip root 193 has mass 3 and entrance
vector \((2,1,1,1,1,0)\). Nor are its per-level counts monotone: at
\(A=32768,R=1024\), root 895 has mass 5 and vector
\((1,1,1,2,1,0,0)\). These refute the per-source justifications, not every
aggregate or eventual level estimate.

The corrected distinct-source counts \(F_i\), counting a source once if it
ever reaches \(Y_i\) before its exact terminal, satisfy
\(N_0\ge F_0\ge\cdots\ge F_m=L\). Their ratio product telescopes, but
supplies no bound. A uniform finite coefficient 0.53 for all level ratios
fails at \(A=8192,R=512\), where the distinct-source vector is
\((289,218,192,175,1,1)\) and \(F_1/F_0=218/289>53/100\).
Any eventual coefficient or geometric-mean
assertion still needs a separate estimate. Counts are over distinct supported
lower endpoints, with the pre-dip odd clock and upper stop retained, not over
selected initial sources followed beyond their prescribed boundary.

For a fractional potential with \(0<s<1\), the exact signed identity also
keeps its additive term:

\[
V_s-P_s=((3/2)^s-1)O_s-(1-2^{-s})E_s+D_s,
\quad D_s=\sum_{n\text{ odd}}\mu(n)
\left[((3n+1)/2)^s-(3n/2)^s\right]>0
\]

when the odd occupation is nonzero. A fair-parity threshold for the homogeneous
terms does not pay \(D_s\).

All paths and tables above are rebuilt by the
[[research/models_computation/moving_scale_hubs/evidence/_index|retained transport evidence]].
The published fixed-root exponent 0.84 remains claims-checked, proof-not-verified,
with a root-dependent threshold, and is not a premise here. No annealed tree,
2-adic trajectory or repeated meeting is substituted for an original integer.

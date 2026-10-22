---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/carry_balance
desc: |
  A finite-support carry attempt at PF-H2-minus. Local affine row
  storage is bounded under the zero-charge law, and wall energies
  fail. Exact pd expiry and disjoint selection retain positions,
  but the delayed fixed-horizon payment law remains open. Its
  sufficient orbit-only renewal form keeps one initial reserve
  across full intervals, without the extra all-segment scope.
tags: []
sources: []
created: 2026-10-21T00:45:00Z
updated: 2026-10-21T00:46:17Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/carry_balance

This is an unsuccessful construction of a payment law for
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|PF-H2-minus]],
with author-recorded arithmetic and explicit remaining scope. No
positive payment inequality, H2 exclusion or failure-mode resolution
is established. The local storage restriction is
[[theory/g2_divergence/L786_local_row_storage_rigidity/_index|L786]],
tier 0. All other calculations below are author-recorded.

## Target and conditional composition

Use the owner's shortcut map, `x_t=T^t(n)`, `d_t=v_2(x_t+1)` and
`x_k+1=2^(d_k) H_k` with `H_k` odd. Put

\[
 K(H)=\min\{j\geq1:2\,32^j>27^j H^3\}.
\]

The [[research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/_index|pd
decision horizon]] proves that `k` is pd exactly when no violation
`3d_(k+j)>3d_k+2j` occurs at `1<=j<K(H_k)`. Its warrant is a
finite positive integer and the Archimedean clock, not a general
2-adic parity cylinder. Let

\[
 J_V(M)=\{k:k+K(H_k)\leq M,\ d_k\leq V,\ k\text{ is pd}\}.
\]

The proposed balance, for fixed `V`, is

\[
 \epsilon_V |J_V(M)|+E_V(M)
 \leq E_V(0)+B_V+C_V
       \sum_{\substack{0\leq t<M\\x_t\ \mathrm{odd}}}\frac1{x_t},
 \qquad \epsilon_V>0,\quad E_V(M)\geq0.                    \tag{CB}
\]

Constants are uniform over positive finite segments above a fixed
threshold `X_V`, and initial storage is finite for each fixed seed.
Under Div a fixed tail stays above that threshold. Under H2_V every
one of infinitely many qualifying sites eventually completes its
finite certificate, so `|J_V(M)|` is unbounded. Finite odd reciprocal
sum contradicts (CB). Thus a proof would exclude Div+H2_V+(F), and
in particular PF-H2-minus. The further implication to L528 uses the
owner's L683/L325(e) interface at its stated standing. NT is not used
by this stronger proposed balance.

**The gap is (CB), not this composition.** A bound only between
moving endpoints does not supply a single finite initial reserve.
An inequality restricted to a divergent orbit is a different possible
target; the finite-segment obstructions below apply to the uniform
all-integer formulation just stated.

## What fails in local row storage

The initial model was a fixed finite-radius sum of bits, addition
carries and genuine boundary markers in rows `x,T(x)`, with constant
or affine column weights. L786 defines the class, including signed
coefficients and both parities. Dropping the charge from (CB) gives
its hypothesis

\[
 E(T^M x)\leq E(x)+B+C
       \sum_{\substack{j<M\\T^j x\ \mathrm{odd}}}1/T^j x.   \tag{Z}
\]

L786 proves that every bounded-below energy in this class satisfying
(Z) is uniformly bounded. It rules out an extensive local reserve at
every fixed radius. It does **not** refute (CB): with bounded storage,
(CB) remains a direct bound on the completed pd count.

The positive local ingredient does not by itself transfer to time.
For an odd row let `b_i` be its bits, `c_0=1` its carries, and
`c_(i+1)=majority(b_i,b_(i-1),c_i)`. Then

\[
 (b_i-c_i)^2+(b_{i-1}-c_i)^2-(b_i-b_{i-1})^2
       =2(c_{i+1}\mathbin{\mathrm{xor}}c_i).                 \tag{1}
\]

This is horizontal dissipation. With `sigma_i=b_i xor b_(i-1)`,
`tau_i=c_(i+1) xor c_i`, put

\[
 V(x)=\sum_i\sigma_i,\quad R=\sum_i\tau_i,\quad
 A=\sum_i\sigma_i\sigma_{i-1},\quad
 B=\sigma_0+\sum_{i\geq1}\sigma_i\tau_{i-1}.
\]

The actual next-row identity is

\[
 V(Tx)=2V(x)+1+R-2A-2B.                                    \tag{2}
\]

The output bits of `3x+1` are `sigma_i xor c_i`. Expand their
successive xor, use `sigma_(i-1)*tau_(i-1)=0`, and retain the bottom
term `tau_(-1)=1`. Shifting off the output's trailing zero leaves
the wall count unchanged. The `2V(x)` term replenishes the inventory.

A nonlinear repair anticipates the next row's walls. Put
`W(x)=support(x xor 2x)`, `U(x)=W(x) union W(Tx)`, and

\[
 E_{\alpha,\beta}(x)=\sum_{i\in U(x)}(\alpha+\beta i).
\]

It also fails (Z). For `x=2^L-1`, `L>=4`,

\[
 U(x)=\{0,L-1,L,L+1\},\quad
 U(Tx)=\{0,L-2,L-1,L,L+1,L+2\}.
\]

The counts are 4 and 6, and the first moments `3L,5L`. The increase
is `2alpha+2beta L`, while reciprocal payment tends to zero. Every
`beta>0` fails. A negative `beta` makes the initial energy unbounded
below on the same family.

For `beta=0, alpha>0`, use `x_j=3^j 2^(L-j)-1`, `L>=j+3`.
All steps through `j` are odd and increasing, with reciprocal sum at
most `j/(2^L-1)`. If

\[
 S_j=\{-1,0\}\cup W(3^j-1)\cup(W(3^{j+1}-1)-1),
\]

then `U(x_j)={0} union (L-j+S_j)`. The sizes of `S_j` are unbounded.
Powers of 3 modulo `2^N` are precisely the residues congruent to 1
or 3 modulo 8: factoring `9^u-1` gives
`v_2(9^u-1)=3+v_2(u)`, hence order `2^(N-2)` for `N>=3`.
Choose a residue congruent to 1 modulo 8 whose subtraction by 1 has
arbitrarily many isolated one bits; it is some `3^j` modulo `2^N`.
Choose `j` first and then let `L` grow. This violates (Z) for every
fixed `B,C`, without a digit-normality assertion.

## Exact dynamic expiry and its cost

There is a sharper, online certificate using the actual finite top.
Define

\[
 \tau_t=t-\tfrac32\log_2(x_t+1),\qquad q_k=k-\tfrac32 d_k,
\]

and let `D_k` be the first `t>=k` with

\[
 (x_t+1)^3<2^{3d_k+2(t-k)+1},
 \quad\text{equivalently}\quad \tau_t>q_k-\tfrac12.          \tag{3}
\]

Every step has `x_(t+1)+1<=(3/2)(x_t+1)`, so
`tau_(t+1)-tau_t>=delta=1-(3/2)log_2(3/2)>0`; the sign is
`27<32`. Thus `D_k` exists. Once (3) holds, for all `u>=0`,

\[
 3d_{t+u}-2(t+u-k)
 <3d_k+1+(3\log_2(3/2)-2)u\leq3d_k+1.
\]

The left side is an integer, so it is at most `3d_k`. Therefore
`k` is pd iff no violation occurs before `D_k`. Also
`D_k-k<=K(H_k)`, by the same height clock and the strict factor 2
in `K`. Replacing `<` by `<=` in (3) is invalid: from `x_k=2`,
the next value is 1, giving equality in (3) and a pd violation
`3>2` at that very next time.

An unexpired candidate has `q_k>=tau_t+1/2`, so its start lies in
the last `ceil((3/2)log_2(x_t+1))+1` positions. This gives a
pending queue with exact half-integer thresholds. It does not give
free storage. The odd-step increment of `tau` is exactly `delta`,
and the even-step increment tends to `5/2`. Paying from these
increments spends elapsed time, not a reciprocal error.

A high integer test separates this dynamic rule from the fixed `K`
rule. Take `n=2^(4r)`, `M=3r`, `r>=1`. All displayed values are
even and at least `2^r`, so there is no odd reciprocal income.
For `0<=k<=floor(3r/2)-1`, all depths before `M` are zero and

\[
 (x_M+1)^3=(2^r+1)^3<2^{3r+2}\leq2^{2(M-k)}.
\]

At least `floor(3r/2)` genuine depth-zero certificates have already
completed dynamically. A dynamic-count balance needs an initial
reserve growing at least linearly with initial height; bounded
current-row storage or an initially empty pending queue cannot pay
it. L786 shows why its local row class cannot also provide that
unbounded reserve under (Z).

This is **not a counterexample to (CB)**. For `h=4r-k`,
`2*32^h<27^h(2^h+1)^3`, so `K(2^h+1)>h`. None of these
fixed-horizon certificates has completed by `M`. Substituting the
earlier dynamic expiry strengthens the finite inequality.

The same issue occurs at odd depth-two starts, not only on even
rows. For `k>=1`, take `q=5k`, let `r` be the odd residue
`5*(9^k)^(-1) mod 2^q`, and set

\[
 m=2^q+r,\quad n=8^k m-5,\quad
 z=(9^k m-5)/2^q,\quad M=8k.
\]

The first `3k` parity symbols are `(110)^k`, with block starts
`9^j 8^(k-j)m-5`, followed by `q` halvings ending at `z`.
Here `9^k<=z<2*9^k`, every displayed value is at least `9^k`,
and there are `2k` odd terms, each greater than `2^(8k)`.
Every block start `3j`, `j<k`, is globally pd of depth 2.
The prefix depths are `2,1,0`, then zero along the bank. At its end,

\[
 (z+1)^3\leq8\,729^k<2^{10k+3}
       \leq2^{6+2(M-3j)}.
\]

The future height clock, with `27/8<4`, proves every remaining pd
inequality. Thus `k` genuine odd-start certificates can complete
by the same early cut, using a shared halving bank, with odd
reciprocal mass at most `2k/2^(8k)`. A dynamic scheme must account
for this initial reserve and overlap. It is still not a refutation
of the later fixed-`K` count in (CB).

## Removing overlap without inventing payment

Charging all of `J_V` is stronger than the infinite consumer needs.
An online rule selects disjoint windows. Keep the end `b` of the
last selected window, initially the fixed tail base. Among starts
`k>=b` with `d_k<=V`, select the first fixed-`K` certificate to
complete successfully; break simultaneous ties by the least start.
Replace `b` by its completion time and repeat. Every decision uses
only the observed prefix. The selected windows are disjoint.
If selection stopped under H2_V, a later bounded-depth pd site would
eventually complete and force another selection. Thus infinitely many
selected windows still suffice for the consumer.

Their reciprocal charges can be disjoint. This does not price idle
gaps: reinitializing a height reserve at each new start spends
unbounded credit. The estimate must keep the same initial boundary
and nonnegative storage across those gaps too.

Bounded multiplicity is not necessary for a legitimate overlap
account. For successive odd points `u_j,u_(j+1)` with
`2^(a_j)u_(j+1)=3u_j+1`, exactly

\[
 \frac{2^{a_j}}{u_j}=\frac3{u_{j+1}}+\frac1{u_j u_{j+1}}
 \leq\frac4{u_{j+1}}.                                    \tag{4}
\]

Consequently loads at most `C*2^(a_j)` on `1/u_j` are paid by (F).
This is a one-step version of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|existing
even-bank currency]], not a new forcing theorem. An argument still
has to assign positive total load to each selected certificate and
prove the load bound. No such assignment is supplied here.

## Orbit-only renewal consumer

The full PF-H2-minus target does not require the all-segment scope of
(CB). For one hypothetical orbit satisfying Div, H2_V, NT and `(F)`,
let `b_1<b_2<...` be the selected completion times above. It suffices
to construct nonnegative storage `E`, with finite `E(b_1)`, and fixed
finite constants `epsilon>0,C>=0` such that eventually

\[
 \epsilon+E(b_{i+1})-E(b_i)
 \leq C\sum_{\substack{b_i\leq t<b_{i+1}\\x_t\ \mathrm{odd}}}\frac1{x_t}.
                                                               \tag{R}
\]

The constants may depend on the original `n,V`; they cannot be
rechosen at successive intervals. The interval includes idle gaps
as well as the next selected certificate. Summing from any fixed
late initial index gives an unbounded multiple of `epsilon` bounded
by one finite reserve plus the tail of `(F)`, a contradiction.
The consumer is conditional: defining storage as initial credit
minus the count does not prove its nonnegativity or supply (R).

This scope avoids an unnecessary duty on indefinitely repeated high
cycles, which (CB)'s uniform high-segment statement would also price.
It does not evade the requirement to construct an actual resource.
The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/real_completion_payment|real
completion attempt]] forces distinct rounding events in the selected
windows, but its exact telescope supplies only summable charges.
The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/rotated_prefix_join|rotated-prefix
attempt]] instead seeks a smaller original seed sharing the future;
its exact source-availability obligation also remains open.

## Post-mortem and remaining sketch

The mechanism sought to turn horizontal majority dissipation into a
reserve across time, then spend it when a bounded-depth pd window
closes. The birth term in (2) defeats the wall-count and two-row union
constructions. L786 extends the diagnosis to every extensive reserve
in the stated finite-pattern affine class. The dynamic queue gives
actual certificate timing, but its births and ordinary-time drift
have no reciprocal funding. Counting the queue as stored value only
moves the unpaid cost to creation of candidates.

Held links are the finite positive-integer horizon, sharper expiry,
disjoint selection, and the conditional contradiction from (CB).
Both the original fixed-`K` payment law and the sufficient orbit-only
form (R) are open. No link excluding a PF-H2-minus orbit has moved.

The local affine construction stops here. A larger fixed radius does
not reopen it. A history-dependent replacement must exhibit a finite
initial resource, an assignment of successful certificates to that
resource or to (F)-paid loads, and proof that reuse is impossible or
paid, including through idle gaps. A reserve defined as initial
credit minus the successful count restates the gap. No positive
construction of this assignment is presently held. An NT-sensitive
replacement must say where its full-tail hypothesis enters; finite
prefix restrictions alone do not remove the high integer controls.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/evidence/_index|evidence]]
recomputes local identities and the two kinds of certificate controls.
Finite agreement establishes none of the missing payments.

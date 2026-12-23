---
name: theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits
desc: |
  Retain every low ternary digit when adding digits to an odd
  rational grid. One independent sum of gaps predicts the joint
  law of the retained digits, the shortcut date and the odd site.
  The error is uniform after prescribing any proper initial
  segment of the low digits. At the single residue zero the
  limiting error for the integer site measures all misses of one.
tags: []
sources: []
id: L14330
statement: |
  On positive rationals of odd denominator use T(x)=x/2 on even
  inputs and (3x+1)/2 on odd inputs, taking parity at two. Write
  F_b(x) for the date and state at the odd site with exactly b
  earlier odd departures, counting from date zero. For k>=0 let
  u_k(r) be the odd lift of r mod 3^k in (0,2*3^k), F_(k,b)(r)
  = F_b(u_k(r)/3^k) and Z_k(r) the site in F_(k,k)(r). Write
  U_t for adding t to the date. For integers l>=0, 0<=h<k,
  d=k-h, 1<=b<=d and any a mod 3^h, sample N uniformly mod
  3^(k+l) subject to N=a mod 3^h. Put R=N mod 3^k. Independently
  sum l independent positive integer gaps of mass 2^(-g) to get
  H_l. The joint laws of R with F_(k+l,l+b)(N) and with
  U_(H_l) F_(k,b)(2^(-H_l) R) differ in total variation by
  O(1/sqrt(b)). On the same input F_(k+l,l+b)(N) differs from
  U_(2l) F_(k,b)(4^(-l) R) with probability O(sqrt((1+l)/b)).
  Both estimates hold after any common further number of odd
  returns. In particular they compare Z_(k+l) with the rotated
  Z_k at b=d after h more returns. The constants are absolute.
  In the class a=0, as l,k tend to infinity at arbitrary relative
  rates, given R=0 the predicted site is 1 and its error tends to the
  mass of the positive odd starts missing one under the limiting
  law of Z_l on uniform residues. This law assigns mass comparable
  to 1/z^2 to each positive odd z. [map: rational shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13810]
created: 2026-12-23T00:39:28Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits/_proof|_proof]]: Sample the signed duration corrections on shifted meshes.
Recover the retained residue by inversion. Cancel at that
residue, then compare two paths with equal counts on each
real interval of constant shift.

***

**One random duration suffices to predict an odd return jointly
with every retained ternary digit, even before the site becomes
an integer.**

## Statement

Use the shortcut $T(x)=x/2$ on even inputs and $(3x+1)/2$ on
odd inputs. Take parity modulo two on positive rationals of odd
denominator. The odd return is $Sx=(3x+1)2^{-v_2(3x+1)}$ on
odd $x$. Write $F_b(x)$ for the pair consisting of the date
and state of the odd site with $b$ earlier odd departures.
Dates start at zero and include all leading halvings. Let
$U_t(v,z)=(v+t,z)$.

For $k\ge0$ take the unique odd lift $u_k(r)$ of $r\bmod 3^k$
in $(0,2\cdot3^k)$ and set
$$
 F_{k,b}(r)=F_b(u_k(r)/3^k),\qquad
 Z_k(r)=S^k(u_k(r)/3^k).
$$
Each return removes a displayed factor of three while any
remain. In particular $Z_k(r)$ is a positive odd integer.

Take integers $\ell\ge0$, $0\le h<k$, $d=k-h$ and $1\le b\le d$.
Fix any $a\bmod3^h$. Sample $N$ uniformly modulo $3^{k+\ell}$
subject to $N\equiv a\bmod3^h$. Put $R=N\bmod3^k$. Let
$H_\ell$ be an independent sum of $\ell$ independent gaps of
probability $2^{-g}$ for $g=1,2,\ldots$, with $H_0=0$. Invert
powers of two modulo $3^k$.

Uniformly in all these choices, with total variation normalized
to have maximum one,
$$
 d_{\rm TV}\big(\mathcal L(R,F_{k+\ell,\ell+b}(N)),
       \mathcal L(R,U_{H_\ell}F_{k,b}(2^{-H_\ell}R))\big)
        \ll b^{-1/2},                                        \tag{1}
$$
$$
 \Pr\big(F_{k+\ell,\ell+b}(N)\ne U_{2\ell}F_{k,b}(4^{-\ell}R)\big)
        \ll \sqrt{(1+\ell)/b}.                               \tag{2}
$$
Both estimates allow any common further number of odd returns
with the dates updated. Taking $b=d$ and continuing $h$ more
returns gives
$$
 \begin{aligned}
 d_{\rm TV}\big(&\mathcal L(R,Z_{k+\ell}(N)),
                 \mathcal L(R,Z_k(2^{-H_\ell}R))\big)\ll d^{-1/2},\\
 \Pr\big(&Z_{k+\ell}(N)\ne Z_k(4^{-\ell}R)\big)
                    \ll \sqrt{(1+\ell)/d}.
 \end{aligned}                                                \tag{3}
$$
In particular $h=0,b=k$ gives the integer comparison on the
unrestricted grid, with denominator $\sqrt k$ in both errors.

For an unrestricted uniform residue $V_j\bmod3^j$, write $\nu$
for the total variation limit of the laws of $Z_j(V_j)$. It
has $\nu(z)\asymp z^{-2}$ at each positive odd $z$. At the single
address $R=0$, both integer predictions in (3) equal one. With
$M$ the positive odd starts never visiting one, their conditional
error satisfies
$$
 \Pr(Z_{k+\ell}(N)\ne1\mid R=0)\ \longrightarrow\ \nu(M)
                      \qquad(k,\ell\to\infty).              \tag{4}
$$
Here use $a=0$ so the class contains $R=0$. This includes
unrestricted sampling with $h=0$.
There is no restriction on the relative growth of the two indices.

## What it says

In (1) the marginal of $R$ is the same on both sides. Hence the
distance is the mean conditional distance over the $3^d$ possible
values of $R$. Each value may use a different test of the date,
site and subsequent trajectory. Equation (2) replaces the random
duration by its mean and tests equality on the original draw.
For $\ell=o(d)$ the integer prediction succeeds with probability
tending to one.

## What it does not give

For a single prescribed value of $R$ there need be no growing
number of free digits. By (4), even along $\ell=o(k)$ with
$\ell\to\infty$, proving vanishing integer error at zero would
prove that every positive integer reaches one. The estimates
averaged over the retained digits leave this question open.

## What was on file and what is new

The proof of L13810 compares successive grids by duration and
site. Here the duration also recovers the original residue.
Subtracting a point mass at a comparison pair for each residue
allows tests that depend on all the retained digits.
[[theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_index|L13859]]
and [[theory/models_computation/tao_power_rate/L13860_simultaneous_forgetting_on_a_rational_grid/_index|L13860]]
compare consecutive intervals of grid indices.
[[theory/models_computation/tao_power_rate/L14091_partially_revealed_syracuse_clock/_index|L14091]]
concerns residues under natural density.
[[theory/models_computation/tao_power_rate/L14092_integer_endpoints_at_hidden_return_counts/_index|L14092]]
and [[theory/models_computation/tao_power_rate/L14093_recovering_the_two_fixed_count_laws/_index|L14093]]
compare integer samples from an octave with hidden return counts.
The comparison here covers a prescribed ternary progression
on a rational grid and couples two different denominators.
This comparison is confined to the claim ledger and the cited
proofs on grids, residue observations and odd returns.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and argument
come from working notes on ternary digits and arrival times.
Separate Astra readers independent of the writers of those
notes and the author of this card checked the shifted grids,
the cancellation at each residue and the three possible shifts
under doubling. The card's author derived (1) to (4) from the
following estimates, taken at tier 0 without rederiving them.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_index|L13810]]
supplies the real comparison with time retained in Section 2
of its proof and the limiting odd site law in Section 3.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
supplies the contraction and absorption estimates for paths
meeting with equal odd counts.

## How to verify

Read [the proof](_proof.md). Check the mesh after fixing $h$
digits and the residue marginal after summing over durations.
For the centering step take $k=3,r=26$. The lifts of $r$ and
$2r$ are $53$ and $25$, so the shift is $(106-25)/27=3$.
The odd numerators at successive displayed denominators
$27,9,3,1$ are $53,31,17,9$ and $25,17,5,3$ respectively.
This case requires the third shift. No finite search is needed.

## Roadmap

The joint estimates and the limit at zero hold on the stated
inputs. Controlling that single address requires an estimate
on actual integer continuations.

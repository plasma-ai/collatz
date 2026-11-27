---
name: theory/g1_tower/L11805_center_chain_crossing_degeneracy/_proof
desc: "Positive shifted banks allow crossing zero subsums even when both chain residuals are nonzero."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11805_center_chain_crossing_degeneracy/_proof

***

Use the notation of the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/primitive_price|complete chain relation]].
This author argument classifies three-center degeneracies when both links
are nonzero, and gives an actual-word counterexample to the claim that
positive shifted banks force only endpoint transport or a zero link.

With three centers there are four nonzero terms. Any proper zero subsum
is a pair. For all positive A_b the pair y0+y1 cannot vanish, because
it is 2^n1 3^(S-s1) A1. The other possibilities are:

1. y0+y3=0 and y1+y2=0: the two endpoint centers are in exact transport;
2. y0+y2=0 and y1+y3=0: a crossing pair decomposition.

The second case need not have a zero link and need not put the endpoints
in transport. Thus positivity of centered banks does not exclude crossing degeneracy.
For ANY two-edge positive word, choose the cleared centered banks

    A0=2^K0, A1=3^D0+2^K1, A2=3^D1, L=1.

Then Q1=2^(K0+K1), Q2=-3^(D0+D1), and the primitive relation is
(3^D0,2^K1,-3^D0,-2^K1). On the unchanged 27 prefix the centers are
(57,40,706), the primitive relation is (9,32,-9,-32), and both residuals
are nonzero. Its paid W_star is 12877440>2^11, so it is a counterexample
to the classification, not to a favorable-price supplier or to L527.
The corresponding unchanged 379 and 4099 examples are recomputed by the evidence utility chain_checks.py.

There are sound repairs, with exact scope:

* If all nonzero Q_b are positive, the only negative term is the endpoint,
  and no proper subsum vanishes. This closes nondegeneracy in that class.
  The q=0 natural chain is included, at growing B.
* A selected arbitrary fixed-B chain can have every subset checked exactly;
  the cofinal supplier must impose that condition. It cannot be inferred
  from positive shifted banks. All eight retained three-center
  witnesses were checked under the primitive bounds
  and have no vanishing proper subsum.
* If a full nondegenerate-component reduction is desired, it still needs a
  price theorem across components. Discarding a component may discard the
  source-to-endpoint clock. Such a theorem is unproved here.

A necessary constraint on a source-containing component that omits the
endpoint can be proved. Divide by L 3^S and put
U_b=2^n_b m_(p_b)/3^s_b, v_b=2^n_b q_b/3^s_b. A source-plus-links zero
subsum would say

    M+sum_(b in J)(U_b-U_(b-1))
      =-v0-sum_(b in J)(v_b-v_(b-1)).

The left side is at least M. Every coefficient of the v_b on the right is
0 or +/-1, so some |v_b|>=M/(B+1). Since U_b<=M 2^E_j,

    |q_b| >= m_(p_b) 2^(-E_j)/(B+1).

This prices some bank-sized center to within sublinear loss. It does not
say that the center is at the needed separator, and does not prove a
componentwise telescope. The crossing examples pass this necessary test.
The proposed universal component deletion remains open at that exact step.

**Verification.** The displayed algebra is a complete author proof, with
all finite witnesses recomputed by the shared evidence entry point. No
component-deletion theorem or independent review is asserted.

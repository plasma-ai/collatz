---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/loss_induction
desc: "Local loss increments and monotone bank potentials fail; finite persistence pays a large original depth, while the global loss supplier stays open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/loss_induction

***

The global U-TO estimate is open. Its pointwise logarithmic-increment induction is refuted by [[theory/g1_tower/L12073_local_toll_one_loss_increment/_index|L12073]]. Arbitrarily long unchanged-source finite tails are supplied by [[theory/g1_tower/L12072_toll_one_finite_persistence/_index|L12072]], with the full original depth paid.

Put a=log2(3), F_j=3^S_j M+T_j=2^N_j m_j and
R_j=N_j-log2 M-epsilon log2 F_j. The exact increment is

    R_(j+1)-R_j=r_(j+1)+1-epsilon(a r_j+eta_j),
    eta_j=log2(1+1/(3^r_j m_j))>0.

The refuted local proposal bounds this by
C(epsilon) log2(3+r_j+r_(j+1)) at every extension. This is distinct
from bounding the accumulated residual after retaining all initial credit.

## Bounded-source census

The exact residue-tree census is rebuilt by the portable evidence.
It enumerates all odd M<2^28 at each initial depth 4,8,16,32, retaining
depths at least four and the stated local pd inequality. Every leaf closes;
no defensive depth cap is reached. It verifies

    2^N <= M product_(i<j)(3+r_i+r_(i+1))^2

on all represented prefixes. The least positive source in a class gives
the hardest instance of this inequality.

| Initial depth | Retained prefixes | Maximum resets | Maximum N | Extensions keeping the least source |
| --- | ---: | ---: | ---: | ---: |
| 4 | 584 | 6 | 41 | 33 |
| 8 | 926 | 8 | 45 | 72 |
| 16 | 1015 | 6 | 38 | 79 |
| 32 | 1005 | 6 | 41 | 59 |

All four exact global tests pass. Some unchanged-source extensions add
more than twice their local logarithmic charge to `N-log2 M`; the
largest observed ratios are 2.158, 2.202, 2.314 and 2.398. Thus even
inside this passing box the global inequality is not a pointwise
increment inequality. Accumulated slack matters.

## Paying persistence

### Bank-height potential

The size change is

    log2 m_(j+1)-log2 m_j=a r_j-r_(j+1)-1+eta_j.          (4)

On a constant-depth d>=2 step the bank strictly increases. Hence adding
to R any potential that is nondecreasing in the bank and depends otherwise
only on the unchanged depth cannot reduce the displayed residual increment. It cannot
repair the false logarithmic local bound.

For the linear attempt `R_j+lambda log2 m_j+f(r_j)`, a constant-depth
step has leading increment

    [1-epsilon a+(a-1)lambda]d.

It is positive for lambda>=0 and epsilon<1/a. A negative bank term can
cancel it, but then the terminal potential is no longer a lower bound
for R and cannot be discarded. Exact cancellation of both depth
coefficients by `lambda log2 m+mu r` requires

    lambda=(epsilon a-1)/(a-1)<0,  mu=lambda-1.

This merely recovers the retained bank-height identity. It leaves the
same large terminal cost, rather than proving the desired estimate.

**Standing:** the monotone bank-only repair is false at the specified
local task. A genuinely arithmetic potential involving the complete
source residue could still work; no such estimate is proved here.

### Retaining all initial credit

Full elimination gives the exact ledger

    R_j=N_j-(1+epsilon)log2 M-epsilon a S_j
          -epsilon log2(1+T_j/(3^S_j M)).                (5)

The last term is favorable. It does not control the first three terms.
In TO-H1, fixed M and tending runs make the desired global bound a real
restriction; the positive main coefficient remains. Restarting replaces
M by the already large m_J of (4), and elimination of that new bank
returns (5) with the original growing support. No free midpoint credit
survives this calculation.

Using L12072's exact congruence for 3^r_0 as an exponent-code repair also retains a legitimate object:
as the tail grows, the compatible residues e live modulo growing powers
of two. For fixed M and fixed initial r_0 they must all equal that one
ordinary exponent after the modulus passes it. To turn this into a
contradiction requires a quantitative lower height/location estimate for
those *particular* compatible residues. The Hensel construction gives
every finite tail such a residue, not that estimate. This is the exact
remaining arithmetic input, not an extra integrality filter.

**Standing:** U-TO-log and linear supremum growth remain open. Neither
the local counterexamples nor this recoding refute them.

### Evertse's exceptional-subspace induction

In Evertse (1984), Theorem 2, pp. 231--232, display (22), the subspace theorem supplies arbitrary rational beta
coefficients after a coordinate elimination; the constants in the next
induction step depend on their heights and denominators. Both subsidiary
applications also spend epsilon/2. The word's ordered valuations and
positivity remove zero positive subsums, but give no bound for those beta
coefficients or a controlled choice of their subspaces.

The finite first test uses the actual 1-cycle row (9,3,4). It has all
positive subsums, the coupled TO clock, and the exact dependence
`x_0=3x_1`, so the total is `4x_1+x_2`. No nonzero dependence with
coefficients in {0,1,-1} exists. It shows why the reduction is not simply
deleting a positive tail or using uncharged coefficients. As L1457
already cautions, this finite bounded-depth row does **not** refute an
asymptotic classification after justified exceptions.

**Standing:** the proposed classification/price bound for exceptional
subspaces is unproved here. No theorem saying that all possible improved
Subspace or S-unit arguments fail is asserted. The surviving actual-word
restriction is still the joint clock, which L1457's smooth sums lack.

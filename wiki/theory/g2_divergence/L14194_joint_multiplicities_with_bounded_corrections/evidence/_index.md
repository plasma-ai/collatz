---
name: theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/evidence
desc: |
  Check affine formulas, parity words, drop bins and image
  diameters on translated intervals. Two starts show why a
  common endpoint and count need not fix the next integer.
tags: []
sources: []
created: 2026-12-22T22:27:20Z
updated: 2026-12-22T22:29:46Z
---

# theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/evidence

[[theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/_index|..]]

[[theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. Both modes
use exact integer arithmetic and need no data files. Quick mode
stops both ranges at $k=5$ and keeps the two-start test.

## Intervals and rules

Use $2^k$ consecutive integers in each run, starting at date zero
and continuing for $k\lceil\log_2(k+1)\rceil$ steps. The prescribed
tables use $1\le k\le11$, initial count zero, one state and left
endpoints $1,-2^{k-1},5^{61},-3^{97}$. At date $i$ the three
tables give even and odd numerator offsets respectively
$$
 (0,1),\qquad
 (2(i\bmod5)-4,((6i+1)\bmod10)-6),\qquad
 (0,\varepsilon_i).
$$
For the last table choose the signs once by following the path
from $3$, taking $\varepsilon_i=1$ at $3\bmod4$ and $-1$ at
$1\bmod4$. Check that the path stays odd and grows by a factor
at least $4/3$ per step, and that $1$ stays in $\{1,2\}$ after
one step at each date. The even rule sends $2$ to $1$.

The [[theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/_index|three-state example]]
uses $1\le k\le12$, initial count $7$, initial state $2$ and left
endpoints $1,-5^{37},7^{53}$. Check that each correction
$(b_i-e_i)/2$ is positive and distinguishes the parity, and that
all $2^k$ schedules through the first $k$ steps are different.

In a separate test replace the state update by
$z_{i+1}=(i+z_i+e_i+C_i)\bmod3$. For starts $4$ and $9$ check
the records $(9,8,0)$ and $(9,8,1)$ at date two, followed by
integers $17$ and $18$ at date three. This test is outside the
totals below.

## The bins

For $1\le r\le k$ put $J_r=C_r-C_0$ and $P=3^{J_r}$.
Check the [[theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/_proof|affine identity (4)]]
in the form $2^r y_r=P y_0+P U_r$, carrying the integer $P U_r$
and checking $|P U_r|\le BP(2^r-1)$.
The bin is $d=r-\lceil\log_2 P\rceil$. Compute the ceiling as the
bit length of $P-1$, including zero for $P=1$. At $r=J_r=1$ the
bin is $-1$. Check the inequalities
$$
                   P2^{r+d}\le2^{2r}<P2^{r+d+1}
$$
even for negative bins, using $r+d\ge0$ since $P\le4^r$.
Find the first minimum of $P/2^r$ by cross multiplication,
including date zero. Check the bin there against both integer
inequalities and the maximum of the individual bins.

For each run check all $2^k$ words are distinct. Group the starts
by $(r,d)$ for $d\ge0$ before splitting by state. Check that
$J_r$ has one value $j$ in each group. Check that the group has
$\binom rj2^{k-r}$ starts and diameter at most $(1+2B)2^{k-d}$
in $y_r$.

Independently count groups without trajectories. Every
$0\le j\le r$ occurs, distinct counts give distinct bins and
$d\ge0$ exactly when $3^j\le2^r$. For $R$ runs at each width
through $K$ the total number of groups is
$$
 R\sum_{r=1}^K(K+1-r)(1+\lfloor r/\log_2 3\rfloor).
$$
Full mode uses $(R,K)=(12,11)$ and $(3,12)$. The image and record
columns sum the counts of distinct terminal integers and distinct
joint records within each run.

| Rule | Starts | Groups | Independent count | Images | Records |
| --- | ---: | ---: | ---: | ---: | ---: |
| Prescribed offsets | 49,128 | 2,556 | 2,556 | 4,156 | 5,379 |
| Three states | 24,570 | 804 | 804 | 2,610 | 3,014 |

The tests check finite arithmetic. The walk estimate, uniform
iteration and asymptotic bounds (1) to (3) require the proof.

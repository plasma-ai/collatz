---
name: theory/g0_cycles/L8692_variable_padding_fold/_proof
desc: "A common localized chart joins unbounded small-padding groups, arbitrary terminal padding, and two variable-chart recoveries."
created: 2026-10-28T19:04:57Z
updated: 2026-10-28T19:04:57Z
---

# theory/g0_cycles/L8692_variable_padding_fold/_proof

Write $T_e(x)=(3x+1)/2^e$, with $e\geq1$. Words are read in temporal
order. Padding labels are nonnegative integers; a zero label is never a
literal exponent. Put

$$P_a(X)=\frac{3^{a+4}(X+1)+2^{a+1}}{2^{a+8}},$$

and let $\Phi_s$ apply the listed $P_a$ in temporal order. For a padding
word with $N$ labels and sum $A$, write $k=4N+A$ and $e=8N+A$.
The actual source hypothesis is one positive unit integer cycle, of least
odd period $2k$ and minimum at least five, with its actual matched
$R_B$ half traversal given by this word and with $N$ odd. The two physical
paths of an unpadded return are $(3,1,2,1)$ and $(1,2,1,5)$; they exchange
the low/high sheets, whose values are $X$ and $2X+1$.

A closed joined literal word of length $k$ and sum $e$, with a localized
anchor greater than one, gives the ordinary integer target by
[[theory/g0_cycles/L8678_localized_return_descent/_index|L8678's denominator-intersection argument]].
Its least odd period is at most $k<2k$. Thus it contradicts a source
chosen once to have globally least nontrivial odd period. This source
hypothesis is conditional; an arbitrary rational word does not supply it.


## A common entrance and an unbounded exit

Use $K=(1888X-197)/729$, $J=(118X+13)/81$ and $O=(944X-139)/81$.
The empty-source entry and two one-edges are

$$J=T_{(1,3)}K,\qquad
OP_1=T_{(1,1,1,1,2)}J,\qquad
JP_1=T_{(5,1,1,4,1)}O.$$

Thus $J\Phi_{11}=T_UJ$ for $U=(1,1,1,1,2,5,1,1,4,1)$.
For every $b\geq2$ there is also

$$KP_b=T_{V_b}J,\qquad V_2=(1,1,3,1),
\quad V_b=(1,1,2,1^{b-3},2,1)\quad(b\geq3).$$

For the unbounded identity put $t=(3/2)^{b-3}$. The literal run sends
$z$ to $t(z+1)-1$. Comparing the coefficients of $tX$, $t$ and the
constant term proves the identity for all $b\geq3$; the $b=2$ identity
is separate. The entry plus exit has length $b+4$ and sum $b+8$.
Finally

$$K\Phi_{12}=T_{(1,1,1,1,2,5,2,1,1)}J.$$

Together with the entry this preserves the pair's source totals.
The identity $T_{(1,3,1,1,2)}K=(59X+35)/24$ shows that the all-$b\geq2$
subfamily is already covered by
[[theory/g0_cycles/L8680_cyclic_division_fold/_index|the five-return large-padding construction]].
The new content is compatibility with the following small-padding groups.

## Repeated groups at J

The same entry/repeat/exit argument as
[[theory/g0_cycles/L8691_repeated_group_fold/_index|the H-component repeat construction]]
applies, with boundary chart J. These three rows give exact certificates:

| Source entry F | Source repeat V | Source exit S | Intermediate chart | Literal entry A | Literal repeat U | Literal exit C |
|---|---|---|---|---|---|---|
| $(0,0,0,0)$ | $(0,0,0)$ | $(1)$ | $(944/27)X+(-409/27)$ | $(1,2,1,2,1,2,2,1,1,1,2,1,2,2,1,6,1)$ | $(5,1,3,2,1,1,1,2,1,1,3,3)$ | $(7,2,2,1)$ |
| $(0,1,0,0)$ | $(0,0,0)$ | $(1)$ | $(944/27)X+(-409/27)$ | $(1,2,1,2,1,2,1,2,3,2,1,1,1,2,1,1,3,3)$ | $(5,1,3,2,1,1,1,2,1,1,3,3)$ | $(7,2,2,1)$ |
| $(1,0,1)$ | $(0,1)$ | $(1)$ | $(3776/81)X+(-475/81)$ | $(1,1,1,1,2,7,1,1,1,1,1,1,1,1)$ | $(9,1,1,1,1,1,1,1,1)$ | $(7,1,1,4,1)$ |

They give $0^{4+3r}1$, $010^{2+3r}1$ for $r\geq0$, and
$1(01)^r1$ for $r\geq1$. The case $11$ is the two-edge loop above.
Each repeat and each entry/exit pair has the source totals, so arbitrary
concatenations remain at exactly the same J value.

## Variable charts and actual recovery

For each $b\geq4$ put $E_b(X)=59(128X-1)/3^{b+5}$. Direct substitution gives

$$E_bP_b=T_{(5,3,b-3)}O=\frac{59(X+1)}{3\,2^{b+1}}.$$

Both the chart and one target exponent depend on $b$; a fixed finite
atlas theorem cannot exclude this identity. A local identity alone
does not close a cycle. The following two exact recoveries do:

$$J\Phi_{\text{successor group}}=T_{R_b}E_b.$$

| b | Actual successor group | Literal recovery R_b |
|---|---|---|
| 4 | $(2,0,0,3)$ | $(1,1,3,1,2,1,1,1,3,1,1,2,2,2,2,3,1,1,1,1,1,1,1,2,6,1)$ |
| 6 | $(0,0,2,0,0,3)$ | $(1,1,1,1,1,2,1,1,1,2,3,1,4,2,2,1,1,1,3,1,1,2,2,2,2,3,1,1,1,1,1,1,1,2,6,1)$ |

Composing the initial $P_1$ edge, the $E_b$ identity, and the displayed
recovery gives the J-to-J groups $142003$ and $16002003$. Their target
length/sum pairs are $(34,58)$ and $(44,76)$, exactly the source totals.
All finite coefficients and these count identities are retained in
the evidence, including the complete target words.

## Closure and limits

Start each asserted block with the empty-source K-to-J entry, apply
its J groups in order, and take either allowed exit back to K. The
literal outputs concatenate. Because $K(5)>1$ and K is localized,
the closed word gives the claimed positive ordinary integer target
under the actual source hypothesis. No division by 43 is used.

The generalization $1,(2r+4),0^{2r},2,0,0,3$ at J is false at $r=2$;
the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/limitations|exact negative residual and remaining source]]
are retained. The successful recoveries require the given actual
successors; there is no permission to insert a convenient return into
a source cycle. Uniform recovery for arbitrary actual successors is open.

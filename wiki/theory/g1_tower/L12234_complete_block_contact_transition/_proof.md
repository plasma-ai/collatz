---
name: theory/g1_tower/L12234_complete_block_contact_transition/_proof
desc: "Complete author proof and exact scope of L12234."
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T20:50:00Z
---

# theory/g1_tower/L12234_complete_block_contact_transition/_proof

***

## Complete rows and the old head

Fix $F\in\mathbb Z\llbracket z\rrbracket$, $p\ge3$ odd, $q=2/p$, caps
$b=(b_0,\ldots,b_k)$, and $D=\max b_j$. A cap $-1$ means an empty
band. The contact lattice and original image are

$$
K_N(b)=\{S=\sum_{j=0}^k Q_j(z)Y^j:\deg Q_j\le b_j,
                 S(z,F)\in z^N\mathbb Z\llbracket z\rrbracket\},\qquad
E_b(S)=p^D S(q,-X).
$$

All coefficients of every $Q_j$, including $Q_0$, are coordinates of
$K_N(b)$. It is the integer kernel of the rows
$[z^{\ell-h}]F^j$, $0\le\ell<N$, indexed by $(j,h)$.
The kernel is saturated in its coefficient group because the target group
is torsion free. This does not say that its image under $E_b$ is saturated.

For $n_0<n_1$ put $P=F_{<n_0}$ and
$w=\sum_{n_0\le h<n_1}[z^h]F\,z^h$. The integral binomial theorem gives

$$
S(z,F)=\sum_{a=0}^k w^a D_Y^{[a]}S(z,P)\pmod {z^{n_1}},\qquad
D_Y^{[a]}Y^j=\binom jaY^{j-a}.
$$

If $m=\operatorname{ord}w>0$, terms with $am\ge n_1$ vanish. If $w=0$
only the constant term is needed. If $m=0$, retain all terms.
Thus the formula compresses zero plateaus without dropping the incoming
polynomial head or any reset term that reaches the block.

Let $r$ be its coefficient rows on $[n_0,n_1)$. By concatenating the
old and new row conditions,

$$
K_{n_1}(b)=\ker(r:K_{n_0}(b)\longrightarrow\mathbb Z^{n_1-n_0}).
$$

If caps widen during a frame calculation, first reconstruct $K_{n_0}$ at
the **final** caps. Merely padding the old smaller-cap kernel can omit
incoming directions. For an integer basis of this complete old kernel,
an integer kernel of its residual matrix gives every new contact.
Taking the original image and then odd saturation is a separate operation.
An odd denominator used to lift a saturated image must still be paid.

The same procedure handles the horizontal source $G=(1+F)/(1-z)$:
replace $\sum_j Q_jG^j$ by
$\sum_jQ_j(1-z)^{k-j}(1+F)^j$. Multiplication by the unit $(1-z)^k$
preserves contact order. Use the full old kernel before taking the new
block rows of this transformed expression.

## Literal controls and the nonlinear term

For the shortcut map, a source coefficient is
$c_\ell=2^{E_\ell}(2^{r_\ell}-1)$, where $r_\ell$ counts the even steps
at odd index $\ell$ and $E_\ell$ counts all preceding even steps.
The actual start $x=63$ gives
$F=7z^6+8z^8+16z^{11}+O(z^{15})$. On $[1,15)$, a linear expansion
of $Y^2$ about $P=0$ gives zero, but the true coefficient of $z^{12}$
is $49$. The full Hasse expansion recovers it.

The exact checker replays the fraction-free recurrence, once using direct
powers and once using the block expansion. It compares every discrepancy,
pivot, content divisor, degree change and final coefficient row. It then
compares the frame with the full capped image, both after odd saturation.
Here $W$ is the binary valuation of the gcd of all values at $C=x+1$.

| Start $x$, block | Final equal cap | Missing binary index bits | Frame $W$ | Full-cap $W$ |
| --- | ---: | ---: | ---: | ---: |
| $11417944064$, $[5,8)$ | 2 | 75 | 71 | 50 |
| $11417944064$, $[5,16)$ | 4 | 85 | 99 | 79 |
| $62$, $[20,64)$ | 13 | 7 | 89 | 88 |

These rows use $Y$-degree four in the $F$ convention. The separate
$G$ control has degree six, caps $6+j$, and orders $63\to64$; its full
image rank is $7\to6$, its value ideal remains $2^{87}\mathbb Z$,
and its zero-polynomial coefficient fiber is zero at both orders.
The transformed block kernel equals the direct kernel there too.

These are finite actual sources, not a cofinal H1 sequence. The identity
also holds for signed ternary and quinary sources and excludes none of
them. It supplies exact membership, not an upper bound for a selected
nonzero original norm.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence/_index|exact evidence entry point]] reconstructs every finite
input used above and checks the retained witness coordinates.

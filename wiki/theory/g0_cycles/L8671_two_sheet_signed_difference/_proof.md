---
name: theory/g0_cycles/L8671_two_sheet_signed_difference/_proof
desc: Two dyadic weights determine the level separation; successor exchange gives the signed row and connectedness forces odd exchange parity.
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8671_two_sheet_signed_difference/_proof

In each group there are two weights $2^{-h},2^{-H}$ with $H\ge h$.
Their sum has odd part one iff $H=h$. If all groups have equal levels,
$S_{i+k}-S_i=e$ for every $i$, where $k=K/2,e=E/2$; subtracting
successive equations gives $e_{i+k}=e_i$. Thus the word repeats.
Otherwise the odd part is $1+2^{H-h}$. A common $A>1$ fixes the same
positive separation $t=H-h$ at every phase.

If the labels are preserved by successor, both original exponents are
$b_j$, and subtraction of $2^t$ times the lower-level row minus the
higher-level row gives
$3z_j+c(2^t-1)=2^{b_j}z_{j+1}$. If labels are exchanged, the two
exponents are $b_j-t$ and $b_j+t$. The same subtraction gives
$3z_j+c(2^t-1)=-2^{b_j}z_{j+1}$, and their positivity requires
$b_j\ge t+1$.

After $k$ original successor steps the two indices in the starting group
are exchanged: the original successor is one cycle of length $2k$.
Thus the product of the label permutations is a transposition and
$\prod_j\sigma_j=-1$. Each $z_j$ is odd, because $X_j,Y_j$ are odd
and $t\ge1$, so it is nonzero. Its odd successor forces
$b_j=v_2(3z_j+c(2^t-1))$ exactly.

For $c=1$, write $B=2^t-1$. Multiplying signs around a closed walk
shows that an odd number of negative labels requires a vertex where
$(3z+B)/z<0$, precisely $-B/3<z<0$. Write $h=v_3(B)$.
If $v_3(z)<h$, the next valuation is greater than $v_3(z)$, with a
possible jump when $v_3(z)+1=h$. If $v_3(z)\ge h$, the next valuation
is exactly $h$. Sign and division by powers of two change no ternary
valuation. A periodic sequence can therefore have only valuation $h$.

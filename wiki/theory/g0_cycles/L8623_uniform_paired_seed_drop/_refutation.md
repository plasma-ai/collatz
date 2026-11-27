---
name: theory/g0_cycles/L8623_uniform_paired_seed_drop/_refutation
desc: "Exact ordinary lifts of the 1122 versus 2222 phase circuit and its saturated suffix budget."
created: 2026-10-28T09:48:51Z
updated: 2026-10-28T09:48:51Z
---

# theory/g0_cycles/L8623_uniform_paired_seed_drop/_refutation

For $r\ge1$ take $d=8r+1$, $L=1$, both phases $B$, and words
$\alpha=(1122)^r$, $\beta=2^{4r}$. The positive odd representative

$$
X=[-73\cdot17^{-1}]_{2^{6r+1}},\qquad Y=2^dX+1
$$

is native for $\alpha$: the block map is $(81X+73)/64$, with
odd rational fixed point $-73/17$, and the displayed congruence is its
exact finite native cylinder. The right word is native because
$Y\equiv1\pmod{2^{8r+1}}$, the cylinder for $4r$ consecutive twos.
Both orbits are positive ordinary integers throughout.

The first carry numerator is $4-2^d<0$. At the last cut, direct block
composition gives

$$
d_r=6r+1,\qquad
L_r=1-\frac{146(81^r-64^r)}{17}<0.
$$

Debt stays positive throughout: the greatest cumulative drop is $2r$.
The phase pair returns to $(B,B)$ after each four rows. Thus the total
drop is $2r$, contradicting any proposed constant $C$.

There is also an exact suffix identity:

$$
\frac{-L_r}{2^{d_r}}
=\frac{73}{17}\left((81/64)^r-1\right)-2^{-d_r}
=\sigma_s((1122)^r)-2^{-d_r}.
$$

Suffix growth and debt repayment coexist in one native ordinary pair.
The long stretch lies inside the initial free regime; this does not
refute its quarter-debt estimate or confinement specifically after that
regime. Unequal word counts and nonzero remaining debt prevent its use
as an order reversal or an ordinary cycle.

**Verification record.** Complete author argument, tier 0; finite native
replay is retained with the linked research evidence. No independent
review or formal verification is claimed.

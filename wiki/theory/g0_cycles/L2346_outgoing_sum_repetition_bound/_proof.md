---
name: theory/g0_cycles/L2346_outgoing_sum_repetition_bound/_proof
desc: "Closed-sum radius bound, outgoing tag injectivity, averaged windows and exact flag valuations."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# theory/g0_cycles/L2346_outgoing_sum_repetition_bound/_proof

***

## Source and closed-sum radius

Let the normalized half-word be $\beta=\gamma^k$ and let $\gamma$ have primitive length $n$, total $b$ and $h\ge1$ high letters. At any high cut, rotate $\gamma$ to end in its high exponent $\ell\ge H+1$. Write $X=2^b$, $Y=3^n$, $c=B-1$ and $N=\rho(\gamma)$. The unique closed sum is $z=N/(X-Y)$, and its positivity gives $X>Y$. The original pair satisfies

$$S=(B+1)z,\quad W=l-B\sigma,\quad |W|<cz=R.$$

If $P_j$ is the total before letter $j$, then $P_j\le b-\ell-(n-1-j)$. The geometric sum gives

$$cN\le cX2^{1-\ell}\big((3/2)^n-1\big)
<X\big((3/2)^n-1\big)<XY/2^n.$$

For $2\le n<100$, the evidence checks exactly, at the smallest power $X_0>3^n$,

$$X_0<2^n(X_0-3^n).$$

The ratio $X/(X-Y)$ decreases with $X$, so this suffices for every larger exponent total. For $n\ge100$, L328 gives

$$\eta=b-n\log_2 3>\frac1{360n^{133/10}}.$$

Using $\ln2>2/3$ and $e^x-1>x$ yields

$$\frac X{X-Y}=1+\frac1{e^{\eta\ln2}-1}<541n^{133/10}.$$

The exact base comparison $2^{1000}>541^{10}100^{133}$ and the positive derivative $\ln2-(133/10)/n>0$ for $n\ge100$ show that this is less than $2^n$. Hence $R<Y<X$ for all $n\ge2$. For $n=1$, $N=1$, $X\ge4$ and $c\le X/2-1$; direct substitution gives $R\le1<3$ at $X=4$ and $R<1<3$ at $X\ge8$.

The finite fringe and the monotone tail together prove the all-period bound. The tail consumes L328's derivation from Rhin's published Proposition at that card's source standing; Rhin's proof is not reconstructed here.

## Outgoing oddness and the same original cycle

The $k$ copies have a common sum and odd integer differences $W_j\in(-R,R)$. Give each copy the first $h-1$ high-slot flags of its following copy, omitting the final high flag. Two equal tags have the same pre-final-sign affine numerator $\pm YW+C_0$. Because either final sign must give an odd integer, that numerator is $X\pmod{2X}$. Thus

$$2X\mid W_i-W_j.$$

Since $|W_i-W_j|<2R<2X$, equality of tags forces $W_i=W_j$. The common $S$ then gives equal oriented pairs. Their original indices differ by $(j-i)n$ or $(j-i)n+t$ modulo $2t$, both nonzero for $0\le i<j<k$. This contradicts original primitive period $2t$. Therefore all tags differ and $k\le2^{h-1}$.

For a prefix ending at the $m$-th high slot, the same argument uses only its first $m-1$ flags and modulus $2^{P+1}$. If $R<2^P$, these tags also distinguish all copies. This proves the prefix assertion.

All integrality used here is on the complete $W$ plane of one closed source; the sum radius alone may be rational. Neither arbitrary two-adic points nor independently selected local lifts provide distinct original ordinary phases and a common real radius. Leastness and gcd guards are not used.

## Averaged windows

Put $R_*=(3/2)^nX/(X-Y)$ and $\lambda=\log_2(R_*)/b$. The geometric bound proves $R_u<R_*$ at every high cut $u$. Partition $\gamma$ into its $h$ stretches between consecutive high letters. Their totals sum to $b$. The $h$ windows of $m$ consecutive stretches have total sum $mb$, so one has total at least $mb/h$.

If $m=\lceil h\lambda\rceil\le h$, that window satisfies $2^{P}\ge R_*>R_u$ and the prefix bound gives $k\le2^{m-1}$. If $\lceil h\lambda\rceil>h$, use the full-copy bound instead. This proves the stated minimum formula, including the one-letter boundary case without needing $\lambda<1$ there.

## Finite partial function and two exact valuations

For a fixed integral sum cycle, every candidate at a high cut also obeys

$$W\equiv S-2B\pmod{4B}.$$

Each outgoing tag gives at most one integer in $(-R,R)$ satisfying its residue modulo $2X$. At any high slot at most one of the two output signs passes the next grid: both would require $4B\mid2W'$ for odd $W'$, which is impossible. Thus the retained candidates carry a partial function, an alternative representation of L2343's fixed-sum decision. Finiteness supplies no uniform acyclicity or contraction.

For two copy rows whose flags first differ at slot $j$ and last differ at slot $q$ of a length-$n$ sum word, let $P_{j+1}$ be the total through $j$. Write $W^{(u)}_0,W^{(v)}_0$ for their initial values and $W^{(u)}_n,W^{(v)}_n$ for their final values. On ordinary $3x+f$ phases with positive odd $f$,

$$\nu_2(W^{(u)}_0-W^{(v)}_0)=P_{j+1}+1,\qquad
\nu_3(W^{(u)}_n-W^{(v)}_n)=\nu_3(fc)+n-1-q.$$

At the first differing flag, subtract the reversed affine equations. The difference just before that slot is $\pm2^\alpha(W^{(u)}_{j+1}+W^{(v)}_{j+1})/3$. The two outputs have the same sum phase and the same ordinary grid, hence are congruent modulo 4. Both are odd, so their sum has binary valuation exactly one. Undoing the common earlier signs adds the earlier exponent total and proves the first identity.

For the second, the full signed closed return has odd three-free denominator $2^a+3^t$ and numerator divisible by $fc$. Therefore all integral $W$ phases are divisible by $3^{\nu_3(fc)}$. At the last differing flag their difference after the slot is

$$\frac{\pm\big(3(W^{(u)}_q+W^{(v)}_q)-2fc\big)}{2^{\alpha_q}}.$$

Its ternary valuation is exactly $\nu_3(fc)$, because the first numerator term has at least one more factor of three than the second. Every subsequent common sign adds one factor of three. These exact identities are useful refinements; the repetition theorem and the transport certificate require only the weaker divisibility for matching prefix flags proved above.

## Changed forcing and controls

For general odd $p,f$, the outgoing modulus remains $2X$. The injectivity proof remains conditional on the actual radius being below $X$. The forcing-one $R<Y$ estimate is asserted only for $p=3,f=1$: multiplying a rational return by $f$ multiplies its radius and cannot be suppressed. The evidence checks literal changed-forcing controls with their true radii, the positive $3x-1$ cycles through 5 and 17, the $5x+1$ cycles through 13 and 17, negative $3x+1$ cycles, and the local $(213,35)\mapsto(5,53)$ transition. Their natural equations and source domains are retained in the accompanying research account.

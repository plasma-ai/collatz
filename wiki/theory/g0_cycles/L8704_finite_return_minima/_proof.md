---
name: theory/g0_cycles/L8704_finite_return_minima/_proof
desc: "An attained upper bound makes exact composite congruence coverage finite without an arbitrary padding cutoff."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L8704_finite_return_minima/_proof

For a padding prefix $w$, compose its actual canonical equations as

$$\Phi_w(n)=\frac{3^\ell n+C}{2^e}.$$

An odd final integer is equivalent to
$3^\ell n+C\equiv2^e\pmod{2^{e+1}}$. This condition also forces all
earlier endpoints to be odd integers. Indeed, appending $a$ replaces
the numerator by
$3^{a+4}(3^\ell n+C)+2^e(3^{a+4}+2^{a+1})$; reduction modulo
$2^{e+1}$ forces the preceding congruence. Repeating this argument
recovers the whole prefix.

The multiplier $3^\ell$ is invertible modulo $2^{e+1}$. Combining its
unique residue with $n\equiv50\pmod{81}$ by CRT gives one least
positive representative $r$ modulo $81\cdot2^{e+1}$. The residue is
odd and cannot be zero. Thus the prefix has a starting integer at most
$U$ exactly when $r\leq U$.

If a prefix starts at $n\leq U$, its current value is at most
$V=\lfloor(3^\ell U+C)/2^e\rfloor$. By
[[theory/g0_cycles/L8703_ordinary_return_arithmetic/_index|L8703]],
every possible next padding satisfies $2^{a+1}\leq V+1$. This is a
finite, justified upper bound on $a$. Enumerate all such extensions,
recompute their CRT representatives, and discard only those exceeding
$U$. Induction on the prefix length proves exhaustive coverage.

Use the attained eighth-depth bound $U=14273775859645982903$.
The exact replay visits 70111 prefix nodes and considers 4622853
extensions. It returns the following least representatives and words.

| $r$ | $n_r$ | Attaining paddings |
|---|---:|---|
| 1 | 20381 | 0 |
| 2 | 654611 | 1,0 |
| 3 | 15530909 | 0,0,0 |
| 4 | 81015862685 | 0,2,0,2 |
| 5 | 5562481682615 | 2,0,0,0,0 |
| 6 | 824619846877367 | 2,1,2,0,1,0 |
| 7 | 2606205935809949 | 0,2,1,2,0,1,0 |
| 8 | 14273775859645982903 | 2,0,0,2,2,0,0,2 |

Each attaining word is replayed on both physical sheets, including
every intervening odd unit row. Since the attained minimum at each
depth is at most $U$, values outside the enumerated range cannot
improve it. This proves the finite global minima once the finite
executable obligations pass.

For the minimum-restricted assertion, begin with the 26 root progressions
of L8703. Store each current prefix as

$$n=r+Mt,\qquad \Phi_w(n)=b+Bt,\qquad t\geq0,$$

together with an upper bound on $n$ encoding all earlier minimum
inequalities. For a proposed $a$, odd integrality is the congruence

$$
\frac{3^{a+4}B}{2}t\equiv
2^{a+7}-2^a-\frac{3^{a+4}(b+1)}2\pmod{2^{a+8}}.
$$

Solve it by its exact gcd criterion; an insoluble congruence contributes
no child. For a solution $t=t_0+dt'$, the new progression follows by
substitution. The endpoint inequality $b'+B't'\geq r'+M't'$ is
automatic when $B'\geq M'$, because every prefix has positive
intercept. When $B'<M'$, it is either impossible already at $t'=0$,
or it gives the exact upper bound
$t'\leq\lfloor(b'-r')/(M'-B')\rfloor$. Retain that bound along
with all earlier ones. The same maximum-current-value argument bounds
the next padding.

With $U=6718442632655$, this finite traversal finds no smaller starting
integer at depth four, and finds the word $(3,5,4,0)$ at $U$ with
endpoint $8736629850311$. Direct replay checks every prefix inequality
and both incoming valuations. This supplies an attained upper bound
and an exhaustive lower bound in exactly the class stated.

The retained implementation is
`wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/util/ordinary_returns.py`,
called by the owning `evidence/main.py`. It uses exact integers, rejects
failed obligations explicitly even under Python optimization, and has
no queue, time, node, or padding cutoff. The finite computation is
author evidence; the cover argument above is its mathematical bridge.

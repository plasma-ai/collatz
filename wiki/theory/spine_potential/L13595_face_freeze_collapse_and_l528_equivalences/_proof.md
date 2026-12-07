---
name: theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_proof
desc: |
  Proof of L13595: self-contained preliminaries (including Div and (F) =>
  NT), row-free properties of eventually periodic positive T-orbits and
  equivalences for L527 and L528, and face collapse under L683 (FLOOR).
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:33:28Z
---

# theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_proof

[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|..]]

***

Let $T : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$ be the shortcut
Collatz map, $T(x) = (3x + 1)/2$ for odd $x$ and $T(x) = x/2$ for even
$x$. Fix $n \ge 1$ and write $x_k := T^k(n)$, $a_k := v_2(x_k + 1)$
($a_k = 0 \iff x_k$ even; $a_k \ge 1 \iff x_k$ odd),
$B_k := 3 a_k - 2k$, $O_r(N) := \#\{t : r \le t < r + N,\, x_t\text{ odd}\}$
($r \ge 0$, $N \ge 1$), and $O(k) := O_0(k)$ with $O(0) = 0$.

Whenever $x$ is odd, $T(x) + 1 = \frac{3}{2}(x + 1)$, so
$v_2(T(x) + 1) = v_2(x + 1) - 1$. An **anchor** $r \ge 0$ satisfies
$a_r \ge 1$ and ($r = 0$ or $a_{r-1} = 0$); its odd run occupies times
$r, \dots, r + a_r - 1$ at depths $a_r, a_r - 1, \dots, 1$ and exits at
the even time $e(r) := r + a_r$.

## Proof of clause (a) (zero-import preliminaries)

1. **Dichotomy and infinitude of parities and anchors.** If $x_i = x_j$
   for some $i < j$, determinism gives $x_{k + (j-i)} = x_k$ for all
   $k \ge i$, so $\mathrm{EP}(n)$ holds and $(x_k)_{k \ge 0}$ is
   bounded, hence $\neg\mathrm{Div}(n)$. Conversely, if the values
   $(x_k)_{k \ge 0}$ are pairwise distinct positive integers, then for
   every $M \ge 1$ at most $M$ indices satisfy $x_k \le M$, so
   $x_k \to \infty$ ($\mathrm{Div}(n)$). Even steps halve strictly until
   hitting an odd integer, while odd steps decrement $v_2(x + 1)$ by $1$
   until hitting an even integer; thus odd steps, even steps, and
   anchors all occur infinitely often.

2. **Attainment of $D_3$, pd-anchor recurrence, and clearance bound.**
   For every $x \ge 1$, $T(x) + 1 \le \frac{3}{2}(x + 1)$ (equality for
   odd $x$, and $\frac{x}{2} + 1 < \frac{3}{2}(x + 1)$ for even
   $x \ge 2$). By induction on $s \ge 0$,
   $$2^{a_{k+s}} \le x_{k+s} + 1 \le \left(\frac{3}{2}\right)^s (x_k + 1),$$
   so
   $$3 a_{k+s} - 2s \le 3 \log_2(x_k + 1) - (5 - 3 \log_2 3) s \to -\infty \qquad (s \to \infty),$$
   because $3^3 = 27 < 32 = 2^5$. Therefore
   $D_3(x_k) = \max_{s \ge 0} (3 a_{k+s} - 2s)$ is attained for every
   $k \ge 0$.

   Given $K \ge 0$, choose an anchor $r \ge K$ (so $a_r \ge 1$) and let
   $u \ge r$ maximize $B_j = 3 a_j - 2j$ over $j \ge r$ (attained since
   $B_j \to -\infty$). Every even time $j > r$ has $a_j = 0$, hence
   $B_j = -2j < 3 - 2r \le B_r \le B_u$, so $a_u \ge 1$. Let $r^*$ be
   the anchor of the odd run containing $u$. Because $r$ is itself an
   anchor, $r \le r^* \le u$; by the run law $a_{r^*} = a_u + (u - r^*)$,
   so $B_{r^*} = B_u + 5(u - r^*) \ge B_u$, forcing $r^* = u$ by
   maximality of $B_u$. Thus $u \ge K$ is a pd anchor.

   At any pd anchor $u$ with exit $e(u) = u + a_u$, every $s \ge 0$
   satisfies $B_{e(u)+s} \le B_u$, i.e.
   $3 a_{e(u)+s} - 2(a_u + s) \le 3 a_u$, hence
   $3 a_{e(u)+s} - 2s \le 5 a_u$. Taking $\max_{s \ge 0}$ gives
   $Q_u = D_3(x_{e(u)}) \le 5 a_u$.

3. **Exact base-invariance of tameness.** Fix $r \ge 0$, $W \in \mathbb{R}$,
   and $N \ge 1$. Since $O(r + N) = O(r) + O_r(N)$, multiplying
   $3^{O_r(N)} \le 2^{N + W}$ by $3^{O(r)}$ yields
   $$3^{O(r + N)} \le 2^{(r + N) + W - r + O(r)\log_2 3} = 2^{(r + N) + W'},$$
   where $W' := W - r + O(r)\log_2 3$. Thus
   $N \in T_{r,W}(n) \iff r + N \in T_{0,W'}(n)$. Since $N \mapsto r + N$
   bijects $\mathbb{Z}_{\ge 1}$ onto $\mathbb{Z}_{\ge r+1}$, finiteness
   of $T_{r,W}(n)$ is equivalent to finiteness of $T_{0,W'}(n)$.

4. **Self-contained `Div and (F) => NT`.** Multiplying $x_{t+1}/x_t = 1/2$
   (even $x_t$) and $x_{t+1}/x_t = \frac{3}{2}(1 + \frac{1}{3 x_t})$
   (odd $x_t$) over $r \le t < r + N$ gives
   $$x_{r+N} = x_r \cdot \frac{3^{O_r(N)}}{2^N} \prod_{\substack{r \le t < r+N \\ x_t\text{ odd}}} \left(1 + \frac{1}{3 x_t}\right) \le x_r \cdot \frac{3^{O_r(N)}}{2^N} \cdot P_\infty,$$
   where
   $$P_\infty := \exp\!\left(\frac{1}{3} \sum_{p=0}^\infty \frac{1}{x_p^{\mathrm{odd}}}\right) < \infty$$
   by $\mathrm{(F)}(n)$ and $1 + y \le e^y$. Every $N \in T_{r,W}(n)$
   therefore satisfies $x_{r+N} \le x_r \cdot 2^W P_\infty$. Because
   $\mathrm{Div}(n)$ gives $x_k \to \infty$, only finitely many
   $N \ge 1$ satisfy this bound, so $T_{r,W}(n)$ is finite for every
   $r \ge 0$ and $W \in \mathbb{R}$, i.e. $\mathrm{NT}(n)$ holds.

## Proof of clause (b) (zero-import `EP` properties and equivalences)

Suppose $\mathrm{EP}(n)$ holds: $x_{k + P} = x_k$ for all $k \ge k_0$
with $k_0 \ge 0$ and $P \ge 1$.

- **$\mathrm{Bdd}(n)$.** The sequence $(x_k)_{k \ge 0}$ assumes only the
  finitely many values $\{x_0, \dots, x_{k_0 + P - 1}\}$, so
  $B := \max_{0 \le k < k_0 + P} a_k < \infty$ (with $B \ge 1$ by
  clause (a)) satisfies $a_k \le B$ for all $k \ge 0$.

- **Uniform tameness and $\mathrm{CT}(n)$.** Put
  $O_{\mathrm{cyc}} := O_{k_0}(P) \ge 1$ (since odd steps recur
  infinitely often). Applying the exact step-product identity of
  clause (a) over one full period $[k_0, k_0 + P)$ yields
  $$x_{k_0} = x_{k_0 + P} = x_{k_0} \cdot \frac{3^{O_{\mathrm{cyc}}}}{2^P} \prod_{\substack{k_0 \le t < k_0 + P \\ x_t\text{ odd}}} \left(1 + \frac{1}{3 x_t}\right).$$

  Since $x_{k_0} \ge 1$ and $O_{\mathrm{cyc}} \ge 1$, the product is
  strictly larger than $1$, forcing $O_{\mathrm{cyc}} \log_2 3 - P < 0$.
  Put $W_0 := \max_{0 \le t < k_0 + P} (O(t)\log_2 3 - t)$. For any
  $t \ge k_0$, write $t = k_0 + q P + r'$ with $q \ge 0$ and
  $0 \le r' < P$; then
  $$O(t)\log_2 3 - t = \bigl(O(k_0 + r')\log_2 3 - (k_0 + r')\bigr) + q\bigl(O_{\mathrm{cyc}}\log_2 3 - P\bigr) \le W_0.$$

  Hence $T_{0,W_0}(n) = \mathbb{Z}_{\ge 1}$, establishing $\mathrm{CT}(n)$.

- **$\mathrm{H2}(n)$ and $\mathrm{ACT}_{C^{(i)}}(n)$ ($i = 1, 2, 3$).**
  By clause (a), there are infinitely many pd anchors $u \ge 1$. Every
  such $u$ satisfies $a_u \le B$, $Q_u \le 5 a_u \le 5 B$, and
  $u \in T_{0,W_0}(n)$, so $u \in C^{(i)}_B(n) \cap T_{0,W_0}(n)$ for
  all $i \in \{1, 2, 3\}$. Thus $\mathrm{H2}_B(n)$ and
  $\mathrm{ACT}_{C^{(i)}}(n)$ hold for $i = 1, 2, 3$.

- **Consequences and equivalences.** Contraposing
  $\mathrm{EP} \implies \mathrm{CT}$ and
  $\mathrm{EP} \implies \mathrm{H2}$ using
  $\neg\mathrm{EP} \iff \mathrm{Div}$ (clause (a)) yields
  $\mathrm{NT} \implies \mathrm{Div}$ and
  $\mathrm{H1} \implies \mathrm{Div}$. Therefore
  $\mathrm{Div}(n) \land \mathrm{H1}(n) \iff \mathrm{H1}(n) \iff \neg\mathrm{H2}(n)$,
  so `L527` $\iff (\forall n \ge 1,\, \mathrm{H2}(n))$. Likewise
  $\neg(\mathrm{Div}(n) \land \mathrm{H2}(n)) \iff (\mathrm{H2}(n) \implies \neg\mathrm{Div}(n)) \iff (\mathrm{H2}(n) \implies \mathrm{EP}(n))$,
  giving `L528` $\iff (\forall n \ge 1,\, \mathrm{H2}(n) \implies \mathrm{EP}(n))$.

## Proof of clause (c) (face collapse under `L683`)

Assume [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]:
every $n \ge 1$ with $\mathrm{Div}(n)$ satisfies $\mathrm{(F)}(n)$.

1. For every $n \ge 1$, $\mathrm{Div}(n) \implies \mathrm{(F)}(n)$ by
   `L683`, and $\mathrm{Div}(n) \land \mathrm{(F)}(n) \implies \mathrm{NT}(n)$
   by clause (a). Combining $\mathrm{Div} \implies \mathrm{NT}$ with
   $\mathrm{NT} \implies \mathrm{Div}$ from clause (b) yields
   $\mathrm{NT}(n) \iff \mathrm{Div}(n)$, and negating both sides gives
   $\mathrm{CT}(n) \iff \mathrm{EP}(n)$.

2. Because $\mathrm{Div}(n) \land \mathrm{CT}(n)$ is impossible,
   $\mathrm{FaceDIV} = \emptyset$. For any checkpoint reading
   $C = (C_V(n))_{V \ge 0}$, $\mathrm{ACT}_C(n)$ implies that
   $T_{0,W}(n) \supseteq C_V(n) \cap T_{0,W}(n)$ is infinite for some
   $W$, hence $\mathrm{CT}(n)$, which contradicts $\mathrm{Div}(n)$.

3. Fix $n \ge 1$. Under `L683`, $\mathrm{Div}(n)$ implies both
   $\mathrm{NT}(n)$ and $\mathrm{(F)}(n)$, so the three predicates
   $\mathrm{Div}(n) \land \mathrm{H2}(n)$, $\mathrm{FaceCARRY}(n)$, and
   $\mathrm{Div}(n) \land \mathrm{H2}(n) \land \mathrm{NT}(n) \land \mathrm{(F)}(n)$
   are pointwise equivalent. Furthermore, if
   $\mathrm{Div}(n) \land \mathrm{Bdd}(n)$ holds (with $a_k \le B$ for
   all $k$), clause (a) supplies pd times beyond every $K$, all of depth
   $\le B$, giving $\mathrm{H2}_B(n)$ and hence $\mathrm{H2}(n)$.
   Splitting $\mathrm{Div}(n) \land \mathrm{H2}(n)$ on $\mathrm{Bdd}(n)$
   versus $\neg\mathrm{Bdd}(n)$ therefore gives the zero-import
   pointwise equivalence
   $$\bigl(\mathrm{Div}(n) \land \mathrm{H2}(n)\bigr) \iff \bigl(\mathrm{Div}(n) \land \mathrm{Bdd}(n)\bigr) \lor \bigl(\mathrm{Div}(n) \land \mathrm{H2}(n) \land \neg\mathrm{Bdd}(n)\bigr).$$

   Quantifying $\forall n \ge 1,\, \neg(\cdots)$ across all four
   pointwise-equivalent predicates establishes all equivalences of
   clause (c). $\square$

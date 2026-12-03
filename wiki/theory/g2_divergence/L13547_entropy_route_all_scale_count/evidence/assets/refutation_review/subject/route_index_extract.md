## 1. Results and conventions

Let $\mathcal C(n)=n/2$ for even $n$ and $\mathcal C(n)=3n+1$ for odd $n$. On
positive odd integers let $S(n)=(3n+1)/2^{v_2(3n+1)}$. An ordinary step applies
$\mathcal C$ once; an odd or Syracuse step applies $S$ once. All unsubscripted
logarithms are natural. A point reaches itself in zero steps. For
$A\subseteq\mathbb N_{>0}$ put

$$
\underline d(A)=\liminf_{X\to\infty}
       X^{-1}\#\{n<X:n\in A\}.
$$

Set

$$
\begin{gathered}
 q=3561250,\quad N_*=240000,\quad
 \Lambda=2\cdot3^{327501},\quad K=N_*(\Lambda+1),\\[3pt]
 D_{\rm all}=2^{71+(21/10)K},\qquad D=2^{2^{2^{19}}}.
\end{gathered}
$$

**Theorem 1.1 (All-scale predecessor count).** One has $D_{\rm all}<D$. For
every real $X>0$, at least $\lfloor X/D_{\rm all}\rfloor$ odd positive integers
$n<X$ reach one within $\lfloor10.46\log n\rfloor$ ordinary steps and
$\lfloor3.4881\log n\rfloor$ Syracuse steps.

More generally, for every positive integer $t$ with $3\nmid t$, at least

$$
\boxed{\left\lfloor\frac{X}{t^{21/10}D_{\rm all}}\right\rfloor}
$$

odd $n<X$ reach $t$ within $\lfloor10.46\log(n/t)\rfloor$ ordinary steps and
reach the odd part of $t$ within $\lfloor3.4881\log(n/t)\rfloor$ Syracuse steps.
The same conclusions hold with $D$ in place of $D_{\rm all}$.

The proof of Theorem 1.1 is completed in
[[research/g2_divergence/positive_density_constant/entropy_route/s13_all_scale_bound|Section 13]].
Its odd starts alone have lower density at least $D_{\rm all}^{-1}$ inside all
positive integers. Disjoint dyadic dilations give $2D_{\rm all}^{-1}$ for all
starts. The following stronger asymptotic coefficient is proved separately.

**Theorem 1.2 (Stronger limiting coefficient).** Put $L=\log(4/3)$ and

$$
\boxed{\Delta=\frac{\Lambda^{N_*}3^{-q}2^{-K}}{450L}.}
$$

The set $\mathcal B$ of positive integers reaching one satisfies

$$
\underline d(\mathcal B)\ge\Delta
   >2^{-3^{327513}}>2^{-2^{2^{19}}}.
$$

For every fixed $c>3/L$, the same lower bound holds for those reaching one
within $c\log n$ ordinary steps. At $c=3/L$, the lower bound $\Delta/2$ holds.
On odd starts, measured relative to all positive integers, the corresponding
bounds for the Syracuse deadline are $\Delta/2$ for every $c_S>1/L$ and
$\Delta/4$ at $c_S=1/L$. No effective onset is asserted for these stronger
asymptotic coefficients.

Theorem 14.1 and Corollary 14.2, in
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|Section 14]],
prove the second statement without assuming that a natural density exists.
Corollary 14.3 adds a Gaussian profile of lower bounds for deadlines within a
square-root window of $(3/L)\log n$.

## How the argument runs

1. **An entropy tail (Sections 2 to 6).** The digit informations $J_h$ of the
   offset law satisfy $J_h\le6\cdot2^{96}h^{-7}$, hence
   $E(m)\le2^{96}m^{-6}$, with no Fourier decay estimate.
   [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|Section 2]]
   proves the information rules,
   [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|Section 4]]
   the adaptive-precision recurrence,
   [[research/g2_divergence/positive_density_constant/entropy_route/s05_harmonic_recurrence|Section 5]]
   the harmonic recurrence and
   [[research/g2_divergence/positive_density_constant/entropy_route/s06_continuous_reference|Section 6]]
   the final constant. Evidence clauses (a) to (d).
2. **A positive cylinder (Sections 7 and 8).** Square-root transport through
   fixed-length selected blocks, started from an exact enumeration of
   22-letter words, gives one unit cylinder of depth $q=3561250$ on every
   lift of which the selected densities satisfy $\sqrt{Z_j}>1/30$
   ([[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|Section 8]]).
   Evidence clauses (a) and (e).
3. **A route into the cylinder (Section 9).**
   [[research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing|Theorem 9.1]]
   gives, from every positive integer prime to 3, an inverse word of 480000
   odd steps and total valuation $K$ into any unit class mod $3^q$.
   Conditional on Vandehey's Theorem 5.1. Evidence clause (f).
4. **The all-scale count (Sections 10 to 13).** A terminal first crossing,
   a census of distinct sources by a second square-root comparison, and the
   two clocks give Theorem 1.1 from links 2 and 3. Evidence clause (g).
5. **The asymptotic density (Section 14).** Joint information of offset and
   total valuation, the sum over all routing words, their first-hit property
   at 1 and a local-limit count give Theorem 1.2 from links 1 to 3, without
   the terminal crossing of link 4.

## Where each numbered item lives

Equations are numbered through all sections and theorems by section.

- Section 2: equations (1) to (3), Lemma 2.1.
- Section 3: equations (4) and (5), Lemma 3.1.
- Section 4: equations (6) to (10), Theorem 4.1.
- Section 5: equations (11) to (16), Theorem 5.1, Corollary 5.2.
- Section 6: equations (17) to (21), Lemma 6.1, Proposition 6.2.
- Section 7: equations (22) to (26), Lemma 7.1.
- Section 8: equations (27) to (41).
- Section 9: equations (42) to (45), Theorem 9.1, Corollary 9.2, Lemma 9.3.
- Section 10: equations (46) to (56).
- Section 11: equations (57) to (62).
- Section 12: equations (63) to (68).
- Section 13: equation (69).
- Section 14: equations (70) to (92), Theorem 14.1, Corollaries 14.2 and
  14.3.
- Section 15: equations (93) and (94).

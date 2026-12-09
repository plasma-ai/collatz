---
name: theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/_proof
desc: |
  Proof that any weak signed affine assignment for the 11 rules has equal
  constants on both sides of every rule in every dimension: numeral values,
  passage to a natural weighted automaton costing binary length, carrying that
  cost through L1202 comparisons and L1205 estimates, tunable-length integer
  segments, and contradiction; followed by three direct finite-orbit-segment
  proofs in dimensions 2, 3, and 4, controls, and dependencies.
tags: []
sources: []
created: 2026-12-01T01:51:02Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/_proof

[[theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/_index|..]]

This page holds the argument for
[[theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/_index|L13517]].
It is author-recorded. The Setting fixes the objects and proves the two
facts every later section uses. Sections 1 to 6 prove the claim in every
dimension; they use the written proofs of three claims of the corpus, and
section 11 says exactly how. Sections 7, 8 and 9 prove the claim again in
dimensions two, three and four from finite orbit segments alone. Section
10 holds the controls.

## Setting

**The map and the numerals.** $T(n)=n/2$ for even $n$ and
$T(n)=(3n+1)/2$ for odd $n$, on the positive integers. The symbols are
$L,R,f,t,0,1,2$. The binary numeral of $n\ge1$ is the string
$L\,w(n)\,R$, where $w(n)$ lists the binary digits of $n$ below its
leading one, with $f$ for 0 and $t$ for 1. Read from the left from the
value 1, $f$ sends a value $v$ to $2v$, $t$ to $2v+1$ and the digit $i$
to $3v+i$. Put $L(n)=\lfloor\log_2 n\rfloor$, the length of $w(n)$.

**The eleven rules.** Six carries, $f0\to0f$, $f1\to0t$, $f2\to1f$,
$t0\to1t$, $t1\to2f$, $t2\to2t$; three leading rules, $L0\to Lt$,
$L1\to Lff$, $L2\to Lft$; and two dynamic rules, $fR\to R$ and
$tR\to2R$. The carries and the leading rules keep the value of a
string. For a carry this is $3(2v+b)+i=2(3v+i')+b'$ with
$3b+i=2i'+b'$.

**The canonical derivation.** For $n\ge2$: if $n$ is even, $fR\to R$
removes the last digit and leaves the numeral of $n/2$. If $n$ is odd,
$tR\to2R$ leaves a string of value $3(n-1)/2+2=(3n+1)/2$ with one
ternary digit at its right end; the carries move that digit to the left
across the binary digits, and the leading rule removes it at $L$. The
result is the numeral of $T(n)$. So one step of $T$ is a derivation with
exactly one dynamic rule, and each rule is applied inside a string
$p\,\ell\,q$ at a place where the prefix $p$ begins with $L$ and the
suffix $q$ ends with $R$.

**Assignments.** Fix an integer $d\ge1$. An assignment gives each
symbol $s$ a map of $\mathbb Z\times\mathbb N^{d-1}$,

$$
 A_s(x,y)=(x+\ell_s y+c_s,\ M_s y+v_s),
$$

where the row $\ell_s$, the matrix $M_s$ and the vector $v_s$ have
entries in $\mathbb N=\{0,1,2,\dots\}$ and the constant $c_s$ is an
integer. A string acts by composing the maps of its symbols, the first
symbol first, and its map has the same form: write
$A_u(x,y)=(x+\ell_u y+c_u,\ M_u y+v_u)$. The assignment is *weak* when,
for every rule $u\to u'$, every entry of $\ell_u$, $M_u$ and $v_u$ is at
least the corresponding entry for $u'$, and $c_u\ge c_{u'}$. The
*constant difference* of the rule is $\sigma=c_u-c_{u'}\ge0$. The
claim is that $\sigma=0$ for every rule of a weak assignment.

**Fact 1: contexts.** Let $u\to u'$ be a rule of a weak assignment, with
constant difference $\sigma$, and let $p,q$ be strings. Evaluate at the
origin. After $p$ the state is some $(x,y)$ with $y\in\mathbb N^{d-1}$.
Then $A_u(x,y)-A_{u'}(x,y)$ has first coordinate
$(\ell_u-\ell_{u'})y+\sigma\ge\sigma$ and a second coordinate in
$\mathbb N^{d-1}$: the signed coordinate $x$ enters both sides with
coefficient one and cancels. The suffix $q$ copies the first coordinate
with coefficient one and adds a row with entries in $\mathbb N$ times
the second coordinate, and it sends larger second coordinates to larger
ones. So the first coordinate of $p\,u\,q$ at the origin exceeds that
of $p\,u'\,q$ by at least $\sigma$, whatever the sign of $x$.

**Fact 2: the value of a numeral falls along an orbit.** Write $H(n)$
for the first coordinate of the numeral of $n$ evaluated at the origin,
both markers included. For a rule $\rho$ and integers $n\ge1$,
$m\ge0$ with $T^i(n)\ge2$ for $0\le i<m$, let $N_\rho(n,m)$ be the
number of applications of $\rho$ in the $m$ canonical derivations from
$n$. By Fact 1, for a weak assignment in which $\rho$ has constant
difference $\sigma$,

$$
 H(n)-H(T^m n)\ \ge\ \sigma\,N_\rho(n,m). \tag{0}
$$

In particular $H(n)\ge H(T(n))$ for every $n\ge2$, and a segment that
uses every rule gives $H(n)>H(T^m n)$ as soon as some rule has
$\sigma\ge1$. This is the exact loop transfer of
[[research/models_computation/non_well_founded_loop_exclusion/_index|the research page on loop exclusion]]
and the numeral simulation of
[[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_index|L5300]].

**What sections 1 to 6 prove.** Fix a weak assignment and a rule $\rho$
with $\sigma\ge1$, and put $K=\max(0,-c_f,-c_t)$. Section 1 builds
from the assignment a value $V$ of a natural weighted automaton, zero on
the multiples of three, such that (0) becomes inequality (1) below on
every segment that starts at an integer prime to three. Sections 2 to 6
prove that no such $V$ exists. In full: for every $K\in\mathbb N$,
every rule $\rho$, every $q\ge1$, all $u,v\in\mathbb N^q$ and
$N_0,N_1\in\mathbb N^{q\times q}$ for which
$V(n)=u^\top N_{w(n)}v$ vanishes on the multiples of three, and every
cutoff $H_0\ge2$, there are $m\ge1$ and an integer $n$ prime to three
with $T^i n\ge H_0$ for $0\le i<m$ and, with $y=T^m n$,

$$
 V(y)-V(n)\ >\ K\,[L(y)-L(n)]-N_\rho(n,m).
$$

## 1. Remove the signed constants at the price of binary length

Fix a weak assignment and a rule $\rho$ whose constant difference is at least one. By (0) of the Setting, on any finite segment $x_0\to x_1$ of the orbit with inputs at least two, with $N_\rho$ the number of applications of $\rho$ in its canonical derivations,

$$
 H(x_0)-H(x_1)\ \ge\ N_\rho.
$$

Take $K=\max(0,-c_f,-c_t)$. Start the signed coordinate at zero just after $L$, keep the auxiliary start $v_L$, use binary constants $c_b+K$, and read $x+\ell_R y$. In homogeneous column coordinates the start, digit matrices and output row are

$$
 z=(0,v_L,1)^T,\qquad
 A_b=\begin{pmatrix}1&\ell_b&c_b+K\\0&M_b&v_b\\0&0&1\end{pmatrix},
 \qquad u=(1,\ell_R,0).
$$

All entries are nonnegative integers. Transposing the digit matrices gives the usual left-to-right row automaton with initial row $z^T$ and final column $u^T$. Taking its product with the three-state automaton for the running numeral modulo three gives the value

$$
 V(n)=\mathbf1_{3\nmid n}\bigl(H(n)-c_L-c_R+K L(n)\bigr).
$$

The residue automaton starts at $1\bmod3$, updates by $r\mapsto2r+b$ and accepts the two units. An integer prime to three is called a *unit*. A step of $T$ from a unit gives a unit: halving keeps units, and an odd step lands at 2 modulo 3. Therefore, on every such segment beginning at a unit,

$$
 V(x_1)-V(x_0)\ \le\ K\bigl(L(x_1)-L(x_0)\bigr)-N_\rho. \tag{1}
$$

Inequality (1) is all that the later sections use. The value $V$ itself need not be weak, and to treat it as weak would be an error. For an integer $C>0$ let every symbol except $R$ send $(x,y)$ to $(x+y-C,\ C)$ and let $R(x,y)=(x+y,\ 0)$, in dimension two. All eleven rules are equalities, $K=C$ and $H=0$, so on units $V(n)=C(1+L(n))$, which rises at $5\to8$.

## 2. The length error preserves the growth conclusion of L1202

We use [[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_proof|the proof of L1202]] at its two comparisons of automaton values. The statement of L1202 asks for $V(T(n))\le V(n)$ on its steps, which $V$ does not satisfy; only its proof is used. Here are the changes needed to obtain its internal $0/1$ product conclusion from (1).

Trim the nonnegative automaton to the states on successful paths. If this set is empty, $V=0$. Otherwise let $G$ be the maximum of 1 and the supremum of $((N_w)_{ii})^{1/|w|}$ over trimmed states and nonempty binary words. The matrix facts in L1202, sections 1 to 6, concern this automaton. Its section 2 pumps a loop and obtains units $y_m$ with a lower bound on $V(y_m)$. Each selected inverse block takes a unit $y$ back to the unit $(2^J y-1)/3\ge y$, where $3\le J\le6$ is chosen by $y\bmod9$. Thus its iterated inverse source $n_m$ is a unit with $n_m\ge y_m$. Equation (1) gives $V(n_m)\ge V(y_m)$, exactly the comparison used there. The proof of the maximal-average-rate estimate and hence the compact-semigroup and heavy-word conclusions of sections 3 to 6 apply.

If $G>1$, those conclusions give the polynomial-times-exponential upper bound $V(n)\le C(L(n)+1)^hG^{L(n)}$ and a family of heavy words of value at least $cG^{L(y)}$, with fixed entrance and exit lengths absorbed in $c>0$. The arithmetic in L1202 gives, for arbitrarily large $N$, a unit source $n$ with a positive shortcut path to one such $y$, satisfying

$$
 L(n)\le L(y)-N+e_0,\qquad L(y)\le C_1(N+1)^2
$$

for constants independent of $N$. Its construction uses the $110$ chain from $8^j z-5$ to $9^j z-5$ and subsequent halvings. All inputs exceed one for large $N$. At this second comparison, (1) gives

$$
 cG^{L(y)}\le C(L(n)+1)^hG^{L(n)}+K L(y).
$$

After division by $G^{L(y)}$ the first term tends to zero by the length gap, and the second by $L(y)\ge N-e_0$. This excludes $G>1$. For $G=1$ each internal path entry is at most one, by appending a positive return path inside its strongly connected component to form a loop. Consequently every binary product restricted to each trimmed component has entries in $\{0,1\}$. This argument uses no weak one-step hypothesis on $V$ beyond the two segment comparisons just verified. The sections cited are those of [[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_proof|the proof page of L1202]], and the inverse blocks and the heavy family are on [[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/arithmetic|its arithmetic page]], sections 1 to 3.

## 3. The polynomial estimates used below

[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_proof|The proof of L1205]] has an exact path expansion and polynomial estimates before it invokes weak descent for its final small-value theorem. We use those earlier results, and not the statement of L1205.

Let the automaton have the internal $0/1$ property from section 2. Choose the marker $a$, the idempotent $e$ of the finite monoid of internal products, and the top and bottom marker $P=a^{D+1}$ of L1205, sections 2 to 3, where $D$ is the number of trimmed states. We use words after the leading 1 of the form $P h P$, the case with empty $y,z$ in its notation. A configuration records the monoid state and the running residue modulo three. Minimize over the pairs $(u,r')$ reachable from the state after the top $P$ with $ue=u$ and $r'\ne0\bmod3$. Every unit word of the required shape ends in this set because the image of $P$ is $e$. The set is finite and nonempty. For example the words $P0P,P1P$ differ in numeral value by $2^{|P|}$, so at least one is a unit. If there is no survivable component, every word with the specified top has value zero, and the degree-zero alternative below applies. For the zero automaton one may take a one-letter marker and the trivial monoid.

In the exact path expansion (D) of L1205, a skeleton $\gamma$ records the unbroken top and bottom marker copies, their boundary indices and the number $j$ of intervening detours. For fixed detour labels $\lambda_1,\ldots,\lambda_j$, write $\chi_\gamma(u,\lambda_1,\ldots,\lambda_j)$ for its nonnegative coefficient given the final monoid state $u$. Let $q_\lambda$ be the fair stationary mean weight of a detour of label $\lambda$, summed over its ranges. For configuration $c=(u,r')$ set

$$
 C_j(c)=\frac1{j!}\sum_{\deg\gamma=j}\ \sum_{\lambda_1,\ldots,\lambda_j}
 \chi_\gamma(u,\lambda_1,\ldots,\lambda_j)\prod_{i=1}^j q_{\lambda_i}.
$$

Let $d(c)$ be the largest $j\ge1$ with $C_j(c)>0$, or zero if there is none. At degree zero the value on **every** such word is the fixed constant $V_0(c)=C_0(c)$. At positive degree put $C(c)=C_{d(c)}(c)$. For a source word of length $L_0$ and an endpoint word of length $L_1$, the estimates at positive degree, with arbitrary tolerance $\epsilon>0$, are

$$
 V(x_0)\le (C(c)+\epsilon)L_0^{d(c)},\qquad
 V(x_1)\ge (C(c')-\epsilon)L_1^{d(c')}. \tag{2}
$$

Each estimate uses the respective word's own configuration. **(2) is a statement about selected segments.** It reads: for every tolerance $\epsilon>0$ and every cutoff, at all sufficiently large $k$ there is a segment of section 4, selected in section 5, whose source has the minimum configuration $c_*$ of section 5 and whose endpoint has some configuration $c'$, and on it both bounds hold. It is false for an arbitrary pair of words with the prescribed ends: with the count $U(w)=\#\{i<j:w_i=0,\ w_j=1\}$, whose leading coefficient on fair words is $1/8$, there are matched unit segments of every large size on which $U/L^2$ stays below $1/16$ at the endpoint. The sufficient digit estimates for (2) are as follows.

- For the source, fixed-window frequencies on its bulk intervals approach fair-bit frequencies to any prescribed tolerance outside sets of arbitrarily small probability. Long marker-free intervals have an exponential avoidance bound sufficient for the source detour tail.
- For the endpoint lower estimate it suffices that two bulk pieces, together occupying all but boundedly many digits, each have fair-bit law up to arbitrarily small total-variation error. They may be dependent.

More explicitly, the exact path sum (D) in L1205, section 3, counts at most $D-1$ detours between component paths containing the marker. Its stationary coefficient of degree $d$ is a sum of nonnegative products. A zero coefficient removes that degree identically on the given configuration by (Z) of section 4. For a fixed truncation of detour lengths, the finite-state window estimate (L) and the ordered-product estimate (I) of section 5 convert fair fixed-window frequencies into the corresponding leading coefficient, uniformly over the finitely many states and configurations. The full source upper estimate needs the discarded detour weights to have expected sum $o_J(1)L_0$ beyond cutoff $J$. A detour of range $r$ has weight polynomial in $r$ and contains a marker-free subinterval of length at least $r/c_0-1$. These are the bounds following (D). The endpoint lower estimate retains only nonnegative bounded-range terms. These deductions, including the exact degree-zero assertion and the estimates (E) of section 9, depend on the stated automaton and digit properties. The relevant properties for the particular segments in this proof are verified in sections 4 and 5. The statements (D), (Z), (L), (I) and (E) are those of [[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_proof|the proof page of L1205]], sections 3, 4, 5 and 9.

Write $\Xi_\lambda(i)$ for the detour weight at position $i$. Truncation, (L), and the source tail bound give partial sums $q_\lambda n+O(\varepsilon L_0)$, simultaneously for $n\le L_0$, with total mass $O(L_0)$. In a degree-$j$ source term of (D), dropping the separation restrictions between ordered detours bounds it above. Formula (I) gives the unrestricted leading term $L_0^j\prod q_{\lambda_i}/j!$, with error $O(\varepsilon L_0^j+L_0^{j-1})$. For the endpoint, use bounded truncations whose means approximate the same $q_\lambda$. Keeping positions separated by the truncation length and away from the bounded endpoints loses $O_J(L_1^{j-1})$ tuples. Each retained tuple is admissible in (D). Summing over the finitely many labels and skeletons gives (2) with the displayed $C_j(c)$. At degree zero only the no-detour contribution survives (Z).

## 4. Positive integer segments with a tunable length gain

Write $\alpha=\log_2 3$. We shall choose a fixed odd-parity probability $p$ in $[3/5,2/3]$. Let $s=|P|$ and $r$ be the unsigned binary value of $P$, allowing initial zeros. Prescribe the first $s$ parities of $r\bmod 2^s$, then take $k$ independent Bernoulli$(p)$ parities. Put $m=s+k$. For this word let $R\in[0,2^m)$ be its unique parity residue, $A$ its number of odd steps, $Q=3^A$, and $c=T^m(R)$, using the even branch at zero for residues. Parity coding is bijective at each length. In fact the two lifts of a residue modulo $2^i$ have their $i$-th iterates differing by the odd multiplier $3^{A_i}$, so their next parities differ. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Also $R\bmod 2^s=r$. For integers $t\ge1$,

$$
 x_0=2^m t+R,\qquad x_1=T^m(x_0)=Q t+c,\qquad 0\le c<Q. \tag{3}
$$

For the upper bound, start with $R<2^m$. An even step preserves the strict upper bound when halving it. At an odd step, an integer $n<U$ satisfies $(3n+1)/2\le (3U-2)/2<3U/2$. This gives $T^i(R)<3^{A_i}2^{m-i}$, where $A_i$ counts odd steps among the first $i$ transitions, and in particular $c<Q$. The dependence on the high part $t$ is exactly linear throughout the same parity word. Thus

$$
 3^{A_i}2^{m-i}t\le T^i(x_0)<3^{A_i}2^{m-i}(t+1). \tag{4}
$$

Every iterate is a positive integer, and $L_1-L_0=A\alpha-m+O(1)$, uniformly in $t$, where $L_i=L(x_i)$ for $i=0,1$.

There is a constant $\eta>0$, independent of $p$ in the indicated interval, such that with probability tending to one **every** rule occurs at least $\eta k$ times, uniformly for $t\ge2^m$. For $tR\to2R$ alone one can take $\eta=1/2$, since its count is $A$ and $A/k\to p\ge3/5$ in probability. To cover the transports, let $B=10110110110$ be a parity block with seven odd steps. Each complete $B^{11}$ contains both dynamical parities and the seven-bit parity windows $1010110,1011010$. Their respective residues modulo 128 are 33 and 57. At inputs of at least 128 in these two residue classes, the first six carries have left sides

| Low residue | First six carry left sides |
|---:|---|
| 33 | $f2,f1,f0,f0,t0,f1$ |
| 57 | $f2,f1,t0,t1,t2,f2$ |

These cover all six carries. At an odd $n$ with $l=L(n)$, the leading-rule digit is $\lfloor(3n+1)/2^l\rfloor-3$ by carrying across the $l-1$ binary digits. Its three mantissa bands have endpoints $1,4/3,5/3,2$. Each copy of $B$ starts at an odd input. For $Z_i=3^{A_i}2^{m-i}t$, the eleven ideal logarithmic phases $\log_2 Z_i\bmod1$ at these beginnings rotate by $\beta=\log_2(2187/2048)$. The inequalities $3^{70}<2^{111}$ and $3^{77}>2^{122}$ give $10\beta<1<11\beta$. Thus the largest circular gap among the eleven phases is $\beta$.

For an exact margin put $D_0=33/32$. Shrink each band $(u,v)$ to $(uD_0,v/D_0)$. Since $D_0^2(2187/2048)<6/5\le v/u$, each trimmed band has logarithmic width greater than $\beta$. It contains an ideal phase for every initial mantissa. For the actual input $n_i=T^i(x_0)$, (4) gives

$$
 1\le (n_i+1/3)/Z_i<1+4/(3t)<D_0\qquad(t\ge128).
$$

If the mantissa of $Z_i$ lies in a trimmed band, then $L(n_i)=L(Z_i)$ and $(n_i+1/3)/2^{L(n_i)}$ lies in the original band. The leading-rule formula gives the claimed digit. Thus every full packet uses all three leading rules for every $t\ge128$.

Partition the random parities into disjoint packets of 121 bits. Each equals $B^{11}$ with probability at least $3^{-121}$. Independence and the variance bound for a sum of indicators permit $\eta=3^{-121}/(4\cdot121)$. This argument is a finite-block version of the boundary count in [[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_proof|the proof of L1201]], part B.

Now $3/5<1/\alpha<2/3$ by $27<32$ and $9>8$. Choose a rational $p>1/\alpha$ in that interval so close to $1/\alpha$ that

$$
 0<d=p\alpha-1<\frac{\eta}{4(K+1)}.
$$

The weak law for $A$ and (3) imply, with probability tending to one,

$$
 \tfrac12 dk\le L_1-L_0\le 2dk,\qquad N_\rho\ge\eta k. \tag{5}
$$

The lower bound preserves a fixed positive length ratio once $L_0=O(k)$. The upper bound makes (1) force a loss of at least $\eta k/2$ in $V$ on unit starts.

## 5. Put the minimum configuration at the source

Choose a unit configuration $c_*$ of least degree and, in case of a positive-degree tie, least leading coefficient. We give the parameter and probability details that place this configuration and both estimates (2) on one of the paths (5).

**Common suffix, top and configuration.** Let $\tau$ be the integer with binary digits $1P0^8$ and let $h$ be its bit length. Choose

$$
 \begin{gathered}
 n'=2m+s+\Delta+j,\quad F=n'-h-s,\quad
 \rho_0=(r-c)Q^{-1}\bmod 2^s,\\
 t=\tau 2^{n'-h}+2^s v+\rho_0,\qquad 0\le v<2^F .
 \end{gathered} \tag{6}
$$

Conditionally on the parity word, $v$ is uniform. Here $\Delta$ is a fixed positive integer chosen for endpoint accuracy, and $j$ is a bounded phase correction. Both endpoints end in the same $s$ bits $P$. The start begins with $1P0^8$. We have $L_0=m+n'-1=3m+s+\Delta+j-1$, so $t\ge2^m$ and $L_0\le 4k$ for all sufficiently large $k$. In particular (5) gives $L_1/L_0\ge1+d/8$, with a bound independent of the later choice of $\Delta$.

For clarity, the configuration steering from [[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_proof|L1205, section 7]], works for **every** intervening word between the free $F$ bits and the final $P$. In the product of the internal monoid with the running residue, the state after the top $P$ lies in a closed recurrent class, as do its successors. This follows from the minimum ideal, and from each binary word acting as a permutation on residues modulo three. At a monoid state $u$ ending in $e$, reading any word $bP$ acts by right multiplication by the group element $e\mu(b)e$, where $\mu$ is the internal monoid morphism. A power of that action also fixes the residue. Thus $c_*$ has a predecessor for $bP$ in that same recurrent class. The intervening $b$ is fixed by the parity word and independent of $j,v$. Choose $j$ in one period of the class so the free bits have a compatible length to reach the predecessor from the state after $P0^8$. An irreducible finite fair-digit chain reaches every compatible state with probability bounded below at all sufficiently large compatible times. This gives a constant $c_{\rm conf}>0$ independent of the parity word and $k$. In the empty-automaton or all-killed case one can apply just the residue automaton here.

There is also a fixed $c_{\rm top}>0$ such that the endpoint begins with $1P$ with probability at least $c_{\rm top}$, uniformly for all free-bit choices on that event. Indeed, require $Q/2^{\lfloor\log_2 Q\rfloor}$ to lie in a sufficiently short interval immediately above 1. If $\tau_0$ has digits $1P$, choose $\xi>0$ such that $(1+\xi)(2^8\tau_0+1)<2^8(\tau_0+1)$. Equations (3) and (6) give the desired top on this mantissa interval. Since $\alpha$ is irrational, some finite set of translates $0,\alpha,\ldots,b_0\alpha$ meets the required open logarithmic arc from any phase. Conditional on all but the last $b_0$ random parities, each possible added odd count $0,\ldots,b_0$ has probability at least $3^{-b_0}$. The top event thus has the asserted lower bound.

**Source digit estimates.** The free bits are fair. In the $m$-bit parity residue $R$, the law of each fixed-width binary chunk at depth tending to infinity from the low end tends to uniform, by L5354, including after the fixed initial $s$ parities. This follows for the chunks of $R$ because its truncations are the parity residues of the corresponding prefix lengths. To get fixed-window frequency estimates, divide into chunks of a fixed large length $J'$. On a fair $J'$-bit chunk the mean absolute error of each fixed-window frequency tends to zero with $J'$, by the variance bound for overlapping windows. For this fixed $J'$ the same mean is arbitrarily close for all sufficiently deep chunks of $R$. Average the errors, discard the bounded shallow end and chunk boundaries, and apply Markov's inequality. This gives any prescribed frequency accuracy outside a set of arbitrarily small probability, with no independence requirement between chunks. Reading in the opposite order preserves the fair chunk law. The statement used is that of [[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_index|L5354]], with its clause on a fixed initial parity word: the chunk of $R$ ending at depth $i$ is the top of the parity residue of the first $i$ parities.

For the long detours there is a separate conditional estimate. Given all parities up to depth $i\ge s$, specifying the next $|a|$ binary digits of the residue picks exactly one continuation of $|a|$ parities, by the parity bijection. Its conditional probability is at least $3^{-|a|}$. Test disjoint blocks from the low end, prescribing the reverse of $a$ in that reading order. Thus any interval of length $b$ in the random residue digits misses the marker with probability at most $(1-3^{-|a|})^{\lfloor b/|a|\rfloor}$. A bounded initial fixed piece only changes the prefactor. The uniform free bits have the same type of bound conditionally on the parity word. For a detour of range $r'$ in the notation of section 3, a marker-free subinterval of length at least $r'/c_0-1$ contains a subinterval of length at least $r'/(3c_0)-O(1)$ wholly in a free or residue piece, for large $r'$. The other zones in (6) have bounded total length. Each possible beginning of that subinterval accounts for at most $O(r'+1)$ beginnings of the detour. The expected total omitted weight for $r'>J$ is therefore bounded by

$$
 C'(m+F_{\max}+1)\sum_{r'>J}(r'+1)^{h'} e^{-\gamma r'}
$$

with fixed $C',h',\gamma>0$ and $F_{\max}=O(m)$. For the free bits use their bound conditionally on the parity word. Count the residue positions from the low end, whose location is fixed. Since $L_0\ge 3k-1$, the expected omitted weight divided by $L_0$ is bounded by a constant times the displayed tail sum. Markov's inequality gives arbitrarily small upper-estimate failure probability by taking $J$ large before $k$.

**Endpoint digit estimates.** Conditional on the parity word, the $F$ bits of $x_1$ beginning at position $s$ from the low end are a bijective affine image of $v\bmod 2^F$, hence exactly fair. Write $H_1=\lfloor x_1/2^{n'}\rfloor$ and take $b=\lfloor\log_2 Q\rfloor-h-\Delta$. On the typical odd-count event $b$ grows linearly. The low $b$ bits of $H_1$ are within $O(2^{-\Delta})+o(1)$ of fair in total variation. Indeed $H_1=\lfloor A_0+Qv/2^{F+h}\rfloor$ for a fixed real $A_0$. Replacing $v$ by a continuous uniform variable in $[0,2^F)$ coupled by flooring changes this floor with probability at most $(Q/2^h+2)/2^F$. This counts unit subintervals crossing an integer boundary in the image. The continuous image is uniform on an interval of length $Q/2^h$. Dropping incomplete periods of length $2^b$ costs at most $2\cdot2^{b+h}/Q$. Finally $Q\le 3^m<4^m$ and $F+h=n'-s\ge2m+\Delta$. This proves the bound. Between or outside these two bulk pieces only $O(h+s+\Delta)$ digits remain. The pieces need not be independent for the lower bound (2).

**Intersection.** The constants $c_{\rm conf},c_{\rm top}$ precede the error tolerances and are independent of $\Delta$ and of sufficiently large $k$. The top event and steering together have probability at least their product. Fix the desired coefficient accuracy in (2). First choose $\Delta$ so $2^{1-\Delta}<c_{\rm conf}c_{\rm top}/16$. This controls the total-variation error for any single event on the upper endpoint piece, including a simultaneous test of finitely many windows. Next choose the detour truncation and fixed window lengths, then take $k$ sufficiently large. The total of the bad probabilities for (5), for the source estimates and for the endpoint estimates can thus be made less than $c_{\rm conf}c_{\rm top}$. There is a realization with both tops and bottoms as prescribed, $c(x_0)=c_*$, (5), and the applicable bounds (2) simultaneously for the finite configuration set. The starting residue is a unit and remains a unit. Thus $c(x_1)$ belongs to the set over which $c_*$ was minimized.

## 6. Contradiction

If $d(c_*)=0$, the starting value is the constant $V_0(c_*)$. The endpoint value is nonnegative. Their difference cannot pay the loss $\eta k/2$ in (1) and (5) for arbitrarily large $k$.

If $d(c_*)=d_*>0$, write $C_*=C(c_*)>0$. By (5) and (6), $L_1/L_0\ge1+\delta$ with $\delta=d/8>0$. Choose $\epsilon$ small enough that

$$
 (C_*-\epsilon)(1+\delta)^{d_*}>C_*+\epsilon
$$

and smaller than half every positive leading coefficient. If the endpoint has the same degree its coefficient is at least $C_*$, so (2) gives $V(x_1)>V(x_0)$. At any higher endpoint degree the same inequality holds for large $k$, as there are finitely many coefficients. Both conclusions contradict (1) and (5).

This excludes every choice of the marked rule in every finite dimension, with no bound on $K$ or any matrix entry. $\square$

## 7. Dimension two, directly

In dimension two write a symbol as $(\ell_s,m_s,c_s,v_s)$: $x'=x+\ell_s y+c_s$, $y'=m_s y+v_s$, with $\ell_s,m_s,v_s\in\mathbb N$.

**1. Read a binary numeral.** Apply $L$ to $(0,0)$. For $n\ge1$, read the binary digits of $n$ after its leading 1, using $f$ for 0 and $t$ for 1. Write $(X(n),Y(n))$ for the result before $R$. The first coordinate after $R$ is

$$
 H(n)=X(n)+\ell_R Y(n)+c_R,\qquad Y(1)=v_L.
$$

For every rule occurrence a weak comparison gives a weak decrease of both coordinates. Indeed the comparison before the suffix is evaluated at a natural auxiliary coordinate, and the coefficient of the signed coordinate on both sides is 1 in the first row and 0 in the second. If the first-offset difference is positive, the first coordinate drops by at least that difference. Every suffix preserves this drop because it copies the first coordinate and adds a nonnegative multiple of the auxiliary coordinate and a constant.

For $n\ge2$, the canonical derivation from $n$ to $T(n)$ removes a final $f$, or replaces a final $t$ by 2, pushes that ternary digit to the leading marker, and applies its leading rule. The six carry identities preserve the numeral value and move the ternary digit one position left. The leading rule removes it. Thus the endpoint is the binary numeral of $T(n)$. In particular $H(n)\ge H(T(n))$. These are Facts 1 and 2 of the Setting.

**2. A path using every rule.** The following consecutive shortcut values give $T^{50}(27)=433=16\cdot27+1$.

~~~
27 41 62 31 47 71 107 161 242 121 182 91 137 206 103 155 233
350 175 263 395 593 890 445 668 334 167 251 377 566 283 425 638
319 479 719 1079 1619 2429 3644 1822 911 1367 2051 3077 4616
2308 1154 577 866 433
~~~

Already in the first six steps, the canonical rewrites use the following left sides, in order within each row.

| Input | Left sides |
|---:|---|
| 27 | $tR,t2,f2,t1,L2$ |
| 41 | $tR,f2,f1,t0,f1,L0$ |
| 62 | $fR$ |
| 31 | $tR,t2,t2,t2,L2$ |
| 47 | $tR,t2,t2,t2,f2,L1$ |
| 71 | $tR,t2,t2,f2,f1,f0,L0$ |

Every rule occurs. Consequently it suffices to prove $H(433)\ge H(27)$ under the weak hypotheses. A strict first-offset difference anywhere would give the opposite strict inequality.

**3. Both binary slopes are positive.** Suppose $m_f\ge1$ and $m_t\ge1$; everything in this part is under that assumption. Every binary letter sends $y$ to $m_b y+v_b\ge y$, so $Y(n)\ge Y(1)$. For $b\in\{f,t\}$, put $i_f=0,\ i_t=1$. Direct substitution gives

$$
 H(2n+i_b)-H(n)=\bigl(\ell_b+\ell_R(m_b-1)\bigr)Y(n)+c_b+\ell_R v_b .
$$

The coefficient of $Y(n)$ is nonnegative. At $n=1$ the two increments are nonnegative by $2\to1$ and $3\to5\to8\to4\to2\to1$. Each increment is therefore nonnegative for all $n$. Appending the four bits $0001$ to 27 gives 433, as required. Prefix monotonicity is used here as in [[theory/models_computation/non_well_founded_loop_exclusion/L5358_prefix_monotone_potential_obstruction/_index|L5358]]; the rule coverage of part 2 extends that argument to a strict carry or leading rule.

**4. At least one binary slope is zero.** The binary numerals of 11 and 27 are $1011$ and $11011$. After their leading 1 they both end with $ftt$. Its auxiliary slope is $m_t^2m_f=0$, so its auxiliary output is independent of its input. Hence $Y(11)=Y(27)$.

For any binary suffix $u$, the first coordinate after $uR$ has the form $x+A y+B$. Relative to stopping immediately at $R$, the increment is $(A-\ell_R)y+B-c_R$. Equal values of $y$ give equal increments, irrespective of the two signed coordinates. Appending $0001$ thus gives

$$
 H(433)-H(27)=H(177)-H(11),
 \qquad 177=16\cdot11+1.
$$

The right side is nonnegative by the finite path

$$
 177\to266\to133\to200\to100\to50\to25\to38\to19\to29\to44\to22\to11 .
$$

This proves the required comparison in the remaining case. Parts 3 and 4 exhaust the natural slopes. Every nonnegative first-offset difference is therefore zero. $\square$

## 8. Dimension three, directly

Write $Y(n)\in\mathbb N^2$ for the auxiliary state just before $R$ on the binary numeral of $n$, $X(n)$ for its signed coordinate, and $H(n)$ for its first coordinate after $R$. Every suffix $uR$ has first coordinate $x+r_u y+b_u$ with $r_u\ge0$. Weak local comparisons give $H(n)\ge H(T(n))$ for $n\ge2$. A canonical path that uses a positive first-offset difference gives a strict comparison, since every suffix copies the signed coordinate with coefficient one. These are Facts 1 and 2 of the Setting, which hold for any number of auxiliary coordinates.

**1. The paths force a negative determinant.** Let $F=M_f$, let $s=\operatorname{tr}F\ge0$ and let $d=\det F$. Set $y_i=Y(2^i)$ for $i=0,1,2,3$. The recurrence $y_{i+1}=F y_i+v_f$ and Cayley–Hamilton on the differences $y_{i+1}-y_i$ give

$$
 y_3-(1+s)y_2+(s+d)y_1-dy_0=0 .
$$

The coefficients sum to zero, so every affine scalar functional on $y$ satisfies the same identity on these four points. Take the difference between appending $tR$ and appending $ftR$. Their signed input cancels. The four resulting scalars are

$$
 g_i=H(2^{i+1}+1)-H(2^{i+2}+1)\qquad (i=0,1,2,3).
$$

The following paths give $g_0\ge0,\ g_1\le0,\ g_2\ge0,\ g_3\le0$.

~~~
3 5
9 14 7 11 17 26 13 20 10 5
33 50 25 38 19 29 44 22 11 17
~~~

The middle row includes $9\to17$. On the last row the left sides used by its odd steps are as follows. There are also even steps using $fR$.

| Input | Left sides on the odd step |
|---:|---|
| 33 | $tR,f2,f1,f0,f0,L0$ |
| 25 | $tR,f2,f1,t0,L1$ |
| 19 | $tR,t2,f2,f1,L0$ |
| 29 | $tR,f2,t1,t2,L2$ |
| 11 | $tR,t2,f2,L1$ |

Every rule occurs on $33\to17$. Under the assumption of any strict rule, $g_3<0$. If $d\ge0$, the identity

$$
 0=g_3-(1+s)g_2+(s+d)g_1-dg_0
$$

has strictly negative right side. Thus $d<0$.

**2. Two zero digits give convexity.** Write $F=\left(\begin{smallmatrix}a&b\\c&e\end{smallmatrix}\right)$. Since $ae-bc<0$, the natural numbers $b,c$ are positive. The diagonal entries of $F^2$ are $a^2+bc$ and $e^2+bc$. It follows that $B=F^2\ge I$ entrywise.

The entire block $ff$ acts as $(x,y)\mapsto(x+h y+k,\ By+v)$, where $h,v\ge0$ and $k$ is signed. Fix any prefix and any suffix $uR$. Write $h_j$ for the first coordinate when $(ff)^j$ is inserted between them, and $z_j$ for the auxiliary state just before the suffix. Substitution gives

$$
 z_{j+1}=Bz_j+v\ge z_j,\qquad
 h_{j+1}-h_j=\bigl(h+r_u(B-I)\bigr)z_j+k+r_u v .
$$

The row multiplying $z_j$ is nonnegative. Therefore $h_2-h_1\ge h_1-h_0$.

**3. One trajectory violates this convexity.** Take the prefix of 2 and suffix $tttR$. The three numerals have values $23,71,263$, since they are $8(2\cdot4^j)+7$ for $j=0,1,2$. The following consecutive shortcut values visit 71, then 263, then 23.

~~~
71 107 161 242 121 182 91 137 206 103 155 233 350 175 263
395 593 890 445 668 334 167 251 377 566 283 425 638 319 479
719 1079 1619 2429 3644 1822 911 1367 2051 3077 4616 2308
1154 577 866 433 650 325 488 244 122 61 92 46 23
~~~

All rules occur before reaching 263. Applying $3b+i=2i'+b'$ at each carry gives the full count in the order $f0,f1,f2,t0,t1,t2,L0,L1,L2,fR,tR$:

$$
 (5,10,14,6,7,13,4,3,3,4,10).
$$

Hence

$$
 H(71)>H(263)\ge H(23).
$$

This contradicts $H(23)+H(263)\ge2H(71)$ from part 2. The contradiction discharges the assumption of any strict rule. $\square$

## 9. Dimension four, directly

Let $F=M_f$ be the $3\times3$ auxiliary matrix of the zero digit. Write $H(n)$ for the first coordinate of the binary numeral of $n$ evaluated at the origin, including both markers. A canonical step of $T$ gives a weak decrease in $H$. A path using every rule gives a strict decrease if any rule has unequal first offsets. These are Facts 1 and 2 of the Setting.

**1. A test on the powers of $F$.** For integers $a\ge0,\ p\ge1$, put

$$
 D=F^{a+p}-F^a,\qquad E=F^{a+2p}-2F^{a+p}+F^a.
$$

If $D,E\ge0$ entrywise, then inserting $a,a+p,a+2p$ zero digits between any fixed prefix and any fixed suffix gives three first-coordinate values $h_0,h_1,h_2$ satisfying $h_2-2h_1+h_0\ge0$.

To prove this, write $\ell=\ell_f,\ v=v_f,\ Q=I+F+\cdots+F^{p-1}$. Let $y\ge0$ be the auxiliary state after the prefix and $r\ge0$ the row by which the suffix, including $R$, reads the auxiliary state. One block of $p$ zeros has auxiliary update $z\mapsto F^p z+Qv$ and first-coordinate update $x\mapsto x+\ell Qz+b$, where $b$ can be signed. The change in auxiliary state from $a$ to $a+p$ zeros is $F^a((F^p-I)y+Qv)$, by applying the common final $a$ zeros. Subtract the two consecutive first-coordinate increments through the suffix. The constant $b+rQv$ cancels, and the result is

$$
 \begin{aligned}
 h_2-2h_1+h_0
 &=\bigl(\ell Q+r(F^p-I)\bigr)F^a\bigl((F^p-I)y+Qv\bigr)\\
 &=\ell Q D y+\ell QF^a Qv+r E y+r DQv .
 \end{aligned}
$$

The last four terms are nonnegative under the stated test. No sign assumption was made on $b$.

**2. Every three-dimensional auxiliary matrix passes one of two tests.** The pairs $(a,p)$ are $(1,2)$ and $(3,3)$. Use the directed graph of the positive entries of $F$, with edges $i\to j$ for $F_{ij}>0$. A closed walk of length $p$ gives a diagonal entry of $F^p$ at least one, since the weights are positive integers. If $F^p\ge I$, both tests on differences for that stride hold at every $a$, by $D=F^a(F^p-I)$ and $E=F^a(F^p-I)^2$.

*One strongly connected component of size three.* A directed three-cycle gives $F^3\ge I$. In its absence every vertex is on a two-cycle. Indeed each vertex has an edge to another vertex, and a shortest return path has length one or two. Length two would give a three-cycle. Thus $F^2\ge I$.

*One strongly connected component of size two.* Its submatrix $B$ has both off-diagonal entries positive and $B^2\ge I$. If the singleton has a loop, $F^2\ge I$ as well. Otherwise, up to permutation and transposition, $F=\left(\begin{smallmatrix}B&u\\0&0\end{smallmatrix}\right)$, because there cannot be edges between the components in both directions. For $n\ge1$ the top row of blocks in $F^n$ is $B^n,\ B^{n-1}u$. Their first and second differences of stride two are nonnegative, by factoring $B^2-I$ and $(B^2-I)^2$, respectively. Thus $(1,2)$ passes. Transposition preserves the two matrix inequalities.

*Three singleton components.* Put $F$ in upper-triangular order. Fix an entry of $F^n$ and group its walks by the sequence of visited vertices after deleting self-loops. For a fixed sequence with $j\le2$ moves to a different vertex, the contribution is its edge-weight product times the coefficient $h_{n-j}$ of $z^{n-j}$ in

$$
 G(z)=\prod_i(1-a_i z)^{-1},
$$

where $a_i$ are the loop weights at the visited vertices. This enumerates every distribution of the $n-j$ loops along that sequence. For $n\ge3$ we have $n-j\ge1$. If all weights vanish, the contribution is zero. With one positive weight $a_i$, the sequence is $h_m=a_i^m$, with nonnegative first and second differences. With at least two positive weights, both $(1-z)G$ and $(1-z)^2G$ have nonnegative coefficients. For each numerator factor use a distinct positive $a_i$ and the identity

$$
 (1-z)/(1-a_i z)=1+(a_i-1)z/(1-a_i z).
$$

Reading the coefficients at $m+1$ and $m+2$ gives $h_{m+1}-h_m\ge0$ and $h_{m+2}-2h_{m+1}+h_m\ge0$. Thus every entry of $F^n$ is nondecreasing with nondecreasing increments for $n\ge3$. Sums of three consecutive increments give the same properties at stride three. In particular $(3,3)$ passes.

**3. Both tests contradict actual paths.** Use the prefix $L$. The suffixes below include $R$. The displayed numbers within each row correspond to $a,a+p,a+2p$ zeros.

| $(a,p)$ | Suffix | Numbers | Chronological order on one $T$-path |
|---|---|---|---|
| $(1,2)$ | $tttR$ | $23,71,263$ | $71\xrightarrow{14}263\xrightarrow{40}23$ |
| $(3,3)$ | $ttR$ | $35,259,2051$ | $259\xrightarrow{51}2051\xrightarrow{17}35$ |

The first path and its rule coverage are given in part 3 of section 8. For the second, the initial segment is

$$
 259,389,584,292,146,73,110,55,83,125,188,94,47,71 .
$$

It then follows the displayed path of section 8 through $263,2051,23$. The next value after 23 is 35. In particular both paths include the complete $71\to263$ segment, with all eleven rules, before or at their first listed endpoint after the source. Any strict rule therefore makes the middle number's value strictly greater than the values at both ends in the same row. Part 1 requires the middle value to be at most their average. Part 2 ensures at least one row applies. This contradiction proves the theorem. $\square$

The proof is independent of any coefficient search. The evidence checks the two tests on natural matrices of every one of the 512 supports.

## 10. Controls

- In the $3x-1$ system, with $tR\to1R$ in place of $tR\to2R$, the selected inverse in section 2 would require a different numerator. On that system itself the loops through 5 and 17 together use all rules and already exclude a strict offset. The $5x+1$ control, with quinary digits and $tR\to3R$, likewise has a different multiplier in (3). For example its successor of 27 is 68.
- In the bounded control, with $tR\to fR$ in place of $tR\to2R$, an odd input goes to $n-1$. The length-gaining paths (5) cease to exist. An explicit odd-strict model uses $L(x,y)=(x,1)$, the five numeral operations on $y$ with $x$ fixed, and $R(x,y)=(x+y,0)$. The nine transports are equalities. The even rule is weak and the altered odd rule drops the first offset by one. On the original $tR\to2R$ the same assignment has first-coordinate difference $-y-1$.
- The divergent control replaces $tR\to2R$ by the two rules $ftR\to t0R$ and $ttR\to t2R$: an odd $n$ goes to $(3n+3)/2$ when $n\equiv1\bmod4$ and to $(3n+1)/2$ otherwise, so every odd integer goes to a larger odd one. There 41 goes to 63. Its parity offsets differ from (3), and the inverse chains of section 2 do not transfer. The claim imposes no condition on a weak value that grows along numerals. The finite-window obstruction of L958 and real bounds on a cycle identity are not premises.
- The suffix argument of the Setting uses ordinary addition and the coefficient one on $x$. Max-plus domination can erase an inner strict inequality. Every trajectory used in sections 2, 4 and 5 consists of finite positive numerals, with no rewrite loop inferred from an unanchored suffix.

## 11. What the argument uses, and what it does not give

**Three claims of the corpus, through their proofs.**

- [[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_index|L1202]]. Its statement assumes that the value does
  not rise on the steps it names. Here that fails by the term
  $K[L(x_1)-L(x_0)]$ of (1). Section 2 goes through the proof of L1202
  and replaces its two comparisons of values by (1): at the inverse
  sources the correction has the helpful sign, and at the heavy family
  it adds $K L(y)$, which is negligible beside $G^{L(y)}$. No other
  step of that proof compares values along an orbit.
- [[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_index|L1205]]. Sections 3 and 5 use the path expansion and
  the estimates (D), (Z), (L), (I) and (E) of its proof, and the steering
  of its section 7, all of which precede its one use of weak descent.
  Its own segments are replaced by those of section 4. Sections 7 to 10
  of the proof of L1205 are also the part that
  [[theory/models_computation/weak_proper_interpretations/L5301_natural_weak_properness_obstruction/_index|L5301 names as an assumption]].
- [[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_index|L5354]], used as stated.

All three are author-recorded, tier 0, so sections 1 to 6 stand on
arguments no independent review has accepted. Sections 7, 8 and 9 use no
claim.

**Not a statement about cycles.** A signed loop certificate would have
excluded every cycle of $T$ other than $\{1,2\}$. That no certificate of
this form exists says nothing about cycles. The argument produces, for
every candidate, an orbit segment on which the candidate fails; it does
not bound where.

**Not a statement about other formats.** The entries of $\ell_s$, $M_s$
and $v_s$ are natural numbers and the first coordinate enters with
coefficient one. Assignments with negative entries off the first row, with
another coefficient on the first coordinate, or over max-plus, are not
covered. Section 10 shows why the argument fails for the systems with the
odd rule changed.

---
name: research/spine_potential/fixed_source_phase_discrepancy/laplace_residue
desc: "Exact scale-dependent residue transport has a proved high-scale sign and an unpaid exit term; the universal integrated cone is refuted."
tags: []
sources: []
created: 2026-10-27T22:50:46Z
updated: 2026-10-28T01:34:39Z
---

# research/spine_potential/fixed_source_phase_discrepancy/laplace_residue

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|no divergent positive shortcut Collatz orbit]].
It remains open. This construction retains the original ordinary sources
while transporting the Laplace scale together with the residue. Its exact
hierarchy and positive-predecessor estimate are proved below at author-recorded
standing. The universal nonnegative integrated sign is refuted by
[[theory/models_computation/pair_trace/L7780_integrated_residue_sign/_index|an exact depth-sixteen counterexample]].
A bounded signed payment remains unproved.

The [[research/spine_potential/fixed_source_phase_discrepancy/realizer_harmonic|harmonic argument]]
is the scalar precursor. The [[theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer/_index|fixed-block consumer]]
and the open [[theory/models_computation/pair_trace/L7777_fixed_source_moment_supplier/_index|supplier L7777]]
retain their precise scope. Every implication to L529 here is conditional on
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's author-recorded carry bound]].
No necessity or strict weakening is asserted for the proposed Laplace
supplier. The integrated nonnegative hypothesis is false; its conditional
implication and exact formulas remain useful.

## 1. Consumer and the exact scope of the proposed bounds

Write

$$
x_n(m)=T^n(m),\quad \lambda_n(m)=3^{o_n(m)}/2^n,\quad
s=1/4,\quad a=(3/2)^s,\quad b=2^{-s},\quad\kappa=(a+b)/2<1,
$$
$$
\theta_n(m)=m+\sum_{u<n,\ x_u(m)\text{ odd}}\frac1{3\lambda_u(m)},
\qquad f_n(m)=\lambda_n(m)^s.
$$

**Standing: proved at the recorded premise.** Under the author-recorded
distinct-prefix carry bound L6000, a divergent fixed positive source has

$$
m\le\theta_n(m)\le m e^{C_0},\qquad\lambda_n(m)\longrightarrow\infty,
\quad C_0=8/[3(1-2^{-1/40})].
$$

Consequently, for any one fixed $z>0$, a finite limit inferior of

$$
E_n(z)=\sum_{m\ge1}f_n(m)e^{-z\theta_n(m)}                 \tag{1}
$$

excludes divergence: the contribution of the same $m$ at every horizon is at
least $f_n(m)\exp(-zm e^{C_0})$. One does **not** need $z<1/\theta_\infty$;
an arbitrarily small but fixed positive factor is enough. There is no
interchange of source and time limits here.

Each $E_n(z)$ is finite because $\theta_n(m)\ge m$ and $f_n(m)\le a^n$.
With $Q=2^n$,
the exact positive-source completions are

$$
E_n(z)=\frac{\sum_{m=1}^{Q}f_n(m)e^{-z\theta_n(m)}}{1-e^{-zQ}},
\quad
Z_n(z)=\frac{\sum_{2\le m<3Q,\ m=2\ (3)}f_n(m)e^{-z\theta_n(m)}}
                    {1-e^{-3zQ}}.                       \tag{2}
$$

Here $Z_n$ is the infinite residue-two Laplace sum, distinct from L7778's
finite harmonic $Z_n$. Formula (2) includes the positive lifts of source
zero: the $E$ numerator uses $m=Q$ with $\theta_n(Q)=Q$ and $f_n(Q)=b^n$.

Distinguish these open statements:

* **Z-sub:** finite $\liminf_n E_n(z_0)$ for one fixed $z_0>0$. Sufficient for
  L529 under L6000; no converse is proved.
* **Z-sup:** $\sup_n E_n(z)<\infty$ for every $z>0$. This is stronger than
  the condition needed by the consumer. The exact recursion below is an
  attempted construction of such bounds, not a proof of them.
* **GAP 1:** L7777's fixed-block bounded-subsequence moment supplier.
  It remains equivalent to L529 under L7774's L6000 premise and remains open.

There is an exact quantitative interpretation of Z-sup. Put
$M(m)=\sup_n\lambda_n(m)$, allowing infinity. Conditional on L6000,

$$
\text{Z-sup}\quad\Longleftrightarrow\quad
\forall\epsilon>0\ \exists A_\epsilon<\infty:
              M(m)\le A_\epsilon e^{\epsilon m}\quad(m\ge1).       \tag{3}
$$

For the reverse direction choose $\epsilon$ with $s\epsilon<z$, use
$\theta_n(m)\ge m$,
and sum a geometric series. For the forward direction (1) first excludes
divergence. Every orbit is then eventually periodic, with period coefficient
strictly less than one. Its maximum coefficient occurs before its first
repeat. On that distinct prefix $\theta_n(m)\le m e^{C_0}$, so

$$
\lambda_n(m)\le C(z)^{1/s}\exp(zm e^{C_0}/s).
$$

Choose $z=s\epsilon e^{-C_0}$. This proves (3). It applies to uniform
all-horizon bounds, not merely to Z-sub. Thus arbitrary $C(z)$ near zero does
not remove every quantitative excursion condition. No ordering of difficulty
or strict-weakness result is established by this quantitative equivalence.

## 2. Audit of the retained scalar links

**Standing: proved, with the following scope.** L7778 gives
$w_n^{\rm harm}=Z_n^{\rm harm}-(K^nR)(2,3)$, with the nonnegative regular part uniformly
bounded and tending to zero, and
$B_{n+1}=\beta B_n+\gamma Z_n^{\rm harm}$, $\beta=b/2<1$, $\gamma=3a/2$. Therefore

$$
\sup_n w_n^{harm}<\infty
\ \Longleftrightarrow\ \sup_n Z_n^{harm}<\infty
\ \Longleftrightarrow\ \sup_n B_n<\infty.                 \tag{4}
$$

The harmonic bound imposes a quantitative overshoot condition: for $Q>m$,
$\lambda_n(m)\le C^4\theta_n(m)^4$ if $B_n\le C$. Before a coefficient dip,
$\theta_n\le m+n/3$, giving a polynomial in $m+n$. Using L6000 on
distinct prefixes strengthens this conditionally to a polynomial source
envelope $O(m^4)$ for the maximum transient coefficient. For $Q\le m$ the trivial
$\lambda_n\le(3/2)^n\le m^{\log_2(3/2)}$ suffices. None of these upper bounds follows
from L529 by an argument available here.

The scale-eigenfunction assertion is valid **within the branchwise scalar
ansatz**: a positive continuous $F$ satisfying $F(2t)=c_1F(t)$ and
$F(2t/3)=c_2F(t)$ for all $t>0$ is a power. Take logs and use the dense additive
group generated by $\log2$ and $\log(2/3)$, together with continuity. Necessity of
these functional equations for every conceivable closed aggregate recursion
was not proved. Signed cancellation, extra state variables, and nonlocal
relations are outside this ansatz. This is not a universal scalar no-go.

**Open exact failure point:** (4) still needs the all-depth upper bound for
the signed modular root. The scale-graded continuation below does not inherit
such a bound from (4).

## 3. Exact Laplace residue hierarchy, with feedback retained

For $q=3^j$, $j\ge1$, and $r$ modulo $q$, define

$$
C_n(r,q;z)=\sum_{m\ge1,\ m=r\ (q)}f_n(m)e^{-z\theta_n(m)},
\quad D_n(r,q;z)=C_n(r,q;z)-E_n(z)/q,
\quad d_n(z)=D_n(2,3;z).
$$

Let $E(r,q)=(2^{-1}r\bmod q,q)$ and
$O(r,q)=(2^{-1}(3r+1)\bmod 3q,3q)$, and define

$$
\mathcal K F(r,q;z)=bF(E(r,q);2z)+aF(O(r,q);2z/3),
\quad (\mathcal L G)(z)=bG(2z)+(a/3)G(2z/3).              \tag{5}
$$

**Standing: proved.** The first-branch identities, for positive even sources
and positive odd sources respectively, are

$$
\lambda_{n+1}(2m)=\lambda_n(m)/2,\quad
\theta_{n+1}(2m)=2\theta_n(m),
$$
$$
\lambda_{n+1}(2m+1)=(3/2)\lambda_n(3m+2),\quad
\theta_{n+1}(2m+1)=(2/3)\theta_n(3m+2).
$$

Splitting the absolutely convergent sums gives exactly

$$
E_{n+1}=\mathcal L E_n+a d_n(2z/3),
\quad C_{n+1}=\mathcal K C_n,
$$
$$
D_{n+1}(r,q;z)=\mathcal K D_n(r,q;z)-(a/q)d_n(2z/3).     \tag{6}
$$

The odd-image residue condition in (6) includes its modulus 3q. Replacing
it by a fresh fair residue loses precisely the last term.

Write $E_0(z)=1/(e^z-1)$, $F_n=\mathcal L^nE_0$, $P_n=E_n-F_n$, and
$w_n(z)=(\mathcal K^nD_0)(2,3;z)$. Since
$\mathcal K[G(z)/q]=(\mathcal L G)(z)/q$, induction gives

$$
D_n=\mathcal K^n D_0-P_n/q,
\qquad d_n=w_n-P_n/3,
\boxed{P_{n+1}(z)=bP_n(2z)+a w_n(2z/3)},\quad P_0=0.     \tag{7}
$$

Equivalently,

$$
w_n(z)=Z_n(z)-F_n(z)/3,
\quad
P_n(z)=a\sum_{j=0}^{n-1} b^j
                   w_{n-1-j}(2^{j+1}z/3).              \tag{8}
$$

The source contribution $Z_n$ remains. The fair term is explicit:

$$
F_n(z)=\sum_{o=0}^n {n\choose o} b^{n-o}(a/3)^o
       \frac1{\exp(z2^n/3^o)-1},\qquad
0<F_n(z)\le\kappa^n/z.                                 \tag{9}
$$

The bound uses $E_0(z)\le1/z$ and $\mathcal L(1/z)=\kappa/z$. There is no
estimate for the positive part of the signed sum (8).

A scale/conductor check is useful: along either branch of $\mathcal K$ the
product $qz$ doubles. Thus after $n$ branches the terminal product is
$2^nqz$, independently of the word. The scale variable preserves the terminal
conductor; it does not average it away.

## 4. Two tempting signs are false, with certified witnesses

**False:** $E_{n+1}(z)\le E_n(z)$ for all $n,z$. At $z=1/4$ the full positive-source
sums satisfy

$$
0.00213034737491026220<E_{23}(1/4)<0.00213034737491026222,
$$
$$
0.00226540625744436837<E_{24}(1/4)<0.00226540625744436839.   \tag{10}
$$

These bounds use only $m\le256$, exact trajectories, outward fourth-root and
exponential enclosures, and the entire omitted tail bounded by
$(3/2)^n(4/5)^{257}/(1-4/5)$. Contributions with $z\theta\ge100$ are bounded by
$2^{-100}$ before multiplying their enclosed weights. The omitted tail is
retained. Monotonicity at selected horizons does not supply an all-horizon
premise.

**False:** $d_n(z)\le0$ at every scale. A full-period computation using (2) gives

$$
0.26859922389162899679<d_9(2^{-30})<0.26859922389162899680. \tag{11}
$$

There is also an exact zero-scale explanation. With $c=3^{1/4}$,

$$
\lim_{z\downarrow0}d_9(z)
  =\frac{b^9}{3}(-2-14c-11c^2+19c^3)>0.                 \tag{12}
$$

The c polynomial in (12) is the same nine-step boundary polynomial already
retained in the radial zero-atom repair failure, not an independent new
arithmetic obstruction. Formula (11) supplies a positive rational scale
and retains its entire geometric tails. Neither (10) nor (11) refutes
boundedness or the signed accumulation (8).

## 5. A uniform high-scale sign, proved from the positive predecessor

**Proved:** [[theory/models_computation/pair_trace/L7779_laplace_predecessor_domination/_index|L7779 gives the positive-predecessor comparison]].
For every $n\ge0$ and $z>0$,

$$
Z_n(z)\le e^{-2z/3}E_n(z),\qquad
d_n(z)\le(e^{-2z/3}-1/3)E_n(z).                         \tag{13}
$$

For a positive $m\equiv2\pmod3$ let $p=(2m-1)/3$. It is an odd positive integer,
the assignment $m\mapsto p$ is injective, and $T(p)=m$. The first-branch identities
and the fact that one step multiplies f by at most a give

$$
f_n(p)\ge f_n(m),\qquad
\theta_n(p)\le\theta_{n+1}(p)=(2/3)\theta_n(m).
$$

The second inequality uses the positive carry. Hence
$\theta_n(m)-\theta_n(p)\ge\theta_n(m)/3\ge m/3\ge2/3$. Comparing each pair of
Laplace terms and summing over the injective predecessors proves (13).
In particular,

$$
d_n(z)\le0\quad\text{for every }n\text{ when }
z\ge z_*=(3/2)\log3.                                  \tag{14}
$$

This proves a scale threshold; it does not prove that the empirically tested
smaller threshold $1/16$ works at every horizon.

## 6. Best direct repair of the high-scale recursion: retain its exit term

Put $A_n(z)=zE_n(z)$ and $z_b=3z_*/2$. Above $z_b$, (6) and (14) imply

$$
A_{n+1}(z)\le(b/2)A_n(2z)+(a/2)A_n(2z/3).              \tag{15}
$$

Use the finite two-branch walk starting at $z\ge z_b$, with multipliers $2$ and $2/3$
and probabilities $b/(a+b)$, $a/(a+b)$. Let $\tau$ be its first exit below $z_b$.
Repeated finite substitution in (15), stopping at that boundary, gives

$$
A_n(z)\le\kappa^n\mathbb E[A_0(Z_n)1_{\tau>n}]
 +\mathbb E[\kappa^\tau A_{n-\tau}(Z_\tau)1_{\tau\le n}]. \tag{16}
$$

Here $z_*\le Z_\tau<z_b$ and $A_0\le1$. Equation (16) is a finite induction, not
an invocation of an unproved optional-stopping estimate. Both the terminal
at time $n$ and the scale-boundary term are retained.

**Open exact failure point:** a uniform bound for the second term in (16).
The needed compact-band values are actual E_(n-tau) at unbounded remaining
times. No estimate for them follows from the fair factor $\kappa<1$.

The inference from the high-scale inequality alone is **false** even for
positive Laplace transforms. The relaxed family

$$
\widetilde E_n(z)=a^n e^{-3z}
$$

has initial value $\le E_0$, obeys the same crude upper bound $a^nE_0$, and
satisfies $\widetilde E_{n+1}\le\mathcal L\widetilde E_n$ for all $z\ge\log3$, since

$$
\frac{\mathcal L(e^{-3z})}{e^{-3z}}
       =b e^{-3z}+(a/3)e^z\ge a.
$$

Nevertheless it grows at every fixed z. This is a counterexample only to
that high-scale inference; it is not a Collatz orbit and does not satisfy
the complete arithmetic hierarchy. The exact missing input is the signed
payment at the boundary band, not positivity or an omitted terminal.

## 7. Integrated residue corrector and its refutation

This construction retains original realizers and gives exact polynomial
tests for the full signed input (8). Its universal nonnegative sign is
false. The identities, conditional consumer and declared finite
nonnegative domains below survive; they do not establish an all-depth cone.

Let $H_0(t)=\sum_{m\ge1}(t-m)_+$, for real $t\ge0$, and put

$$
H_n(t)=\sum_{m\ge1}f_n(m)(t-\theta_n(m))_+,
\quad H_n^{(2)}(t)=\sum_{m=2\ (3)}f_n(m)(t-\theta_n(m))_+.
$$

Each sum is finite, since $\theta_n(m)\ge m$. Define

$$
(\mathcal M H)(t)=2bH(t/2)+(2a/9)H(3t/2),
\quad \widehat H_n=\mathcal M^nH_0,
\quad R_n(t)=\widehat H_n(t)/3-H_n^{(2)}(t).              \tag{17}
$$

**Proved conditional implication:** if $R_n(t)\ge0$ for every $n,t$, then
$w_n(z)\le0$ for every $n,z$, and $E_n(z)\le F_n(z)\le\kappa^n/z$. Indeed

$$
z^2\int_0^\infty e^{-zt}(t-\theta)_+\,dt=e^{-z\theta},
\quad
z^2\int_0^\infty e^{-zt}R_n(t)\,dt=F_n(z)/3-Z_n(z).
$$

The integrations are justified separately for the two nonnegative sums;
for fixed $n$ each is at most polynomial in $t$. Then use (7) from $P_0=0$.
This proves L529 only conditionally on the all-depth integrated inequality
and on L6000. A paid negative part of R would also be usable through (8);
no sufficient payment bound for that part is established here.

This nonnegative integrated inequality is stronger than necessary. In
particular integrating its Laplace consequence also imposes the stronger
harmonic root sign. It is a concrete sufficient construction with a new
exact test, not a proof that the Laplace supplier is strictly easier than
the scalar one.

### Exact algebraic form and finite-period reduction

Set $c=a/b=3^{1/4}$ and $Q=2^n$. After division by $b^n$, (17) is the polynomial

$$
\mathcal R_n(c,t)=\frac13\sum_{o=0}^n{n\choose o}\frac{c^o}{3^o}
          \sum_{k\ge1}(t-Qk/3^o)_+
       -\sum_{m=2\ (3)}c^{o_n(m)}(t-\theta_n(m))_+.      \tag{18}
$$

For rational $t$ all its coefficients are rational. For fixed $n$ they are
piecewise affine in $t$; breakpoints are exactly the actual $\theta$ values and
the rational lattice $Qk/3^o$. The constituent signed point measure is periodic
with period $L=3Q$ and has zero total mass in each period. The actual mass is
$(1+c)^n$ per period, as is the fair mass. Therefore

$$
\mathcal R_n(c,t+L)=\mathcal R_n(c,t)+\mathcal R_n(c,L).   \tag{19}
$$

There are no zero-source exceptions in (19): use actual representatives
$m=2,5,\ldots,3Q-1$ and fair endpoints in $(0,L]$. The canonical realizer bound
places every actual representative in $(0,L)$. Formula (19) is an exact
reduction of each fixed depth's all-t inequality to one finite period.

One tested sufficient cone is

$$
\mathcal R_n(c,t)=\sum_{k=0}^n A_{n,k}(t)(c-5/4)^k,
\qquad A_{n,k}(t)\ge0.                                 \tag{20}
$$

Since $3>(5/4)^4$, this cone includes the actual $c$. It keeps the different
odd-count weights coupled before taking a sign.

**Proved finite coverage, author computation:** exact rational coefficients
in (20) are nonnegative for every real $0\le t\le256$ at $n=1,\ldots,12$.
The exact coefficients of the normalized period increment
$\mathcal R_n(c,L)/L$ are also nonnegative in the same shifted basis through
$n=12$. At $n\le6$, a whole period $L\le192$ lies in the checked interval, so
(19) proves (20) for every $t\ge0$ at those depths. At $n=7,\ldots,12$ there is
still an unchecked part of the first period; positive drift does not fill
it. The separate actual-$c$ interval calculation checks both $\widehat H_n-H_n$ and
$R_n$ on $[0,256]$ through $n=8$. None of this supplies all-depth induction.

The first induction step has a short full proof: at $n=1$ the breakpoints
of one period are $t=2k/3$, $k=0,\ldots,9$. Substituting in (18), all values are
nonnegative for $c\ge6/5$, with equality at the critical breakpoints $t=10/3$
and $4$ when $c=6/5$. The period increment is $\mathcal R_1(c,6)=2(c-1)$.
Conversely the $t=4$ value is $(10c-12)/9$, so $c\ge6/5$ is necessary.
Thus the choice $5/4$
is a sufficient margin for this first step, not an inferred all-depth
threshold.

### Where the attempt to propagate the cone stops

For the centered hinge residue

$$
D_n^H(r,q;t)=
 \sum_{\substack{m\ge1\\m\equiv r\pmod q}}f_n(m)(t-\theta_n(m))_+-H_n(t)/q,
$$

direct source splitting gives

$$
D_{n+1}^H(r,q;t)=2bD_n^H(E(r,q);t/2)
 +(2a/3)D_n^H(O(r,q);3t/2)
 -(2a/(3q))D_n^H(2,3;3t/2).                            \tag{21}
$$

Thus the operator needed for an induction moves both the residue and the
threshold. Root positivity alone is not invariant under its branches.
The simplest componentwise extension is **false** already at $n=0$:
$D_0^H(1,3;2)=2/3>0$, while $(1,3)$ is the even child of $(2,3)$. Its positive
term must be combined with the odd child $(8,9)$; it cannot be dropped or
assigned the root sign. This is the same reason a coefficientwise sign on
unrestricted individual residues is not a supplier.

The full joint update also has endpoint coordinates.
Let $N_n^{(2)}(x,o)$ count positive inverse paths of length $n$, odd count
$o$, ending at a source congruent to two modulo three.
Each word contributes one endpoint class modulo $3^{o+1}$: its odd
divisions specify a class modulo $3^o$, and the source residue specifies
one further ternary digit. All allowed inverse branches from a positive
endpoint stay positive. The count is periodic modulo $3^{o+1}$,
with exact mean $\binom{n}{o}/3^{o+1}$. Grouping the actual sources gives

$$
\mathcal R_n(c,t)=
\sum_o c^o\sum_{x\ge1}
\left(\frac{\binom{n}{o}}{3^{o+1}}-N_n^{(2)}(x,o)\right)
(t-2^nx/3^o)_+.
\tag{22}
$$

This solves the coupling as an exact count, without forcing its sign.
The mean is a complete-period count, not a small-endpoint upper bound.

**Refuted universal cone.** At $n=16,t=1245$, the exact quartic
calculation in
[[theory/models_computation/pair_trace/L7780_integrated_residue_sign/_index|L7780]]
gives $\mathcal R_{16}(3^{1/4},1245)<-6356135/1000$.
No invariant cone containing all actual data can imply (20) at every
depth and threshold.

The natural summed repairs also fail. At $n=50,t=1500$,

$$
\frac{H_{50}(1500)-\widehat H_{50}(1500)}{b^{50}}>871240922,
$$

and the complete positive-source Laplace sum satisfies

$$
E_{50}(1/500)>165.9741996304
 >132.5003298823>500\kappa^{50}.
\tag{23}
$$

The first is an exact quartic sign; the second uses an outward lower
bound from sources through 4000 and an outward upper fair bound.
Since $F_{50}\le500\kappa^{50}$, both $E\le F$ and the constant-one
fair envelope are false. Recurrence (7) also rules out a universal
nonpositive sign for $w$. An arbitrary finite envelope or a paid
negative part in (8) is not refuted.

The [[research/spine_potential/fixed_source_phase_discrepancy/coalesced_transport|endpoint-max repair]]
removes merged-source multiplicity before taking a norm. Its recurrence,
failed contractions and open packing bound are separate from this cone.
The [[research/spine_potential/fixed_source_phase_discrepancy/bit_pressure|ordered-window continuation]]
retains the full ternary phase and collision loss at the remaining
bit-crossing cut.

## 8. Controls and original-source tests

For $3x-1$, the source $5$ has, at $n=3k$,

$$
\lambda_{3k}(5)=(9/8)^k,\quad
\theta_{3k}(5)=5(8/9)^k,
$$

so its term in $E_{3k}(z)$ tends to infinity at every fixed $z>0$. The positive
carry inequality $\theta_n(p)\le\theta_{n+1}(p)$ used in (13) reverses for this
map. Its residue is one rather than two, including at the initial centered
kernel. For example its integrated total domination fails already at $n=1$,
$t=1$: source $1$ contributes $a/3$, while the identical fair reference is $a/9$.
Thus the arithmetic sign step, not the fair factor, distinguishes the maps.

For $5x+1$, $\kappa_5=[2^{-1/4}+(5/2)^{1/4}]/2>1$. An exact certificate
is $2^{-1/4}>84/100$ and $(5/2)^{1/4}>5/4$. The fair contraction in (9),
(15), and the intended consumer bound is lost. No divergent five-map
positive orbit is assumed or inferred from a finite prefix.

The exact first-branch identities were checked on the same starts 27,31 at
22,55,120; on 63728127 at 100,375,800; and on moving all-odd sources
2^H-1 at H=10,22,55, for all three maps. The actual moving +1 source has

$$
\lambda_H=(3/2)^H,\quad\theta_H=2^H-(2/3)^H,
\quad f_H e^{-z\theta_H}=a^H e^{-z[2^H-(2/3)^H]}.
$$

It is suppressed at each fixed positive z. Translating its phase onto a
fixed source would remove exactly this source price; that translation is
not made. The original 27/31 cuts and the Np_H-mu0 correction remain in the
consumer chain through L6001/L7501; none is replaced by a new zero mode.

## Remaining obligation and reproducible evidence

The high-scale estimate pays a genuine arithmetic sign, but its direct
iteration leaves the boundary contribution in (16). The positive transform
counterexample shows that this contribution cannot be dropped. The exit
payment from the boundary scale is equivalent to a uniform bound for
actual Laplace values at the lower band edge, as proved in the
[[research/spine_potential/fixed_source_phase_discrepancy/coalesced_transport|coalesced continuation]].
The universal integrated cone is refuted at (22)-(23); a bounded signed
payment at arbitrary depth remains open.

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared evidence entry point]]
calls `util/laplace.py`, `util/laplace_cone.py` and `util/coalesced.py`.
It regenerates the universal-cone refutation, both failed summed repairs,
and the two
full-sum counterexamples, rational zero-scale polynomial, actual-coefficient
hinge checks through depth eight, and shifted polynomial checks through
depth twelve. The cutoff 256 is explicitly included among the breakpoints.
The period extension covers every threshold only through depth six; the
unexamined portion of the first period remains open at depths seven through
twelve. No cached output or floating diagnostic is used for these verdicts.

The exponential and fourth-root witnesses use outward Decimal enclosures at
60 digits, with correctly rounded elementary functions widened by adjacent
representable values. Directed arithmetic includes every geometric tail.
Polynomial signs use exact fractions and the certified enclosure
$[1316074012952492,1316074012952493]/10^{15}$ for $3^{1/4}$.
These checks support the stated finite evidence and counterexamples.
They do not certify L529 or an independent verification tier; the universal
integrated inequality is refuted.

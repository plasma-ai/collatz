---
name: library/schinzel_1967_two_theorems_gelfond/fundamental_logarithm_estimate_interfaces
desc: |
  Schinzel's Section 2 Theorems 1 and 2: prime-ideal order and ordinary
  modulus estimates, with complete opening parameters and dependence cases.
tags: []
sources: []
created: 2026-09-14T20:54:21Z
updated: 2026-09-14T21:28:37Z
---

# library/schinzel_1967_two_theorems_gelfond/fundamental_logarithm_estimate_interfaces

A. Schinzel, *On two theorems of Gelfond and some of their applications*,
Acta Arithmetica 13(2) (1967), 177–236, §2, **Theorems 1 and 2**, printed
p. 180. Both statements occupy the left half of
[schinzel_1967_two_theorems_gelfond.pdf](schinzel_1967_two_theorems_gelfond.pdf#page=3),
after the opening integer notation and before Lemma 1. Their definitions begin
on printed p. 179, the right half of
[file page 2](schinzel_1967_two_theorems_gelfond.pdf#page=2).
The [source card](_index.md) records the held edition and wider reading limits.

Read status: **claims checked** for these two statements and their opening
definitions on pp. 179–180, by author reading and comparison with the page
images. This is source-attributed extraction, not independent verification.
No source proof is verified. The two outputs are an upper bound for a
prime-ideal order and a lower bound for a normalized logarithm of an ordinary
modulus; neither is presented here as a general many-term linear-form theorem.

## Opening notation: fields, representations, and size

The following data are from §2, “Notation,” p. 179. Schinzel takes an algebraic
number field $R$ of degree $\nu$ and discriminant $D$, with nonzero
$\alpha,\beta\in R$, and writes

$$
\alpha=\frac{\alpha''}{\alpha'},\qquad
\beta=\frac{\beta''}{\beta'},
$$

where $\alpha',\alpha'',\beta',\beta''$ are integers of $R$, meaning
algebraic integers. The fractions require nonzero denominators; the numerators
are also nonzero because the bases are nonzero. The displayed definitions impose
no coprimality, minimality, or preferred choice on these representations.

**Notation translation.** Write $\operatorname{house}(\gamma)$ for the
maximum of the absolute values of the algebraic conjugates of $\gamma$,
which Schinzel denotes by an overbarred absolute-value expression. This is the
maximum-conjugate quantity used in every size parameter below. Ordinary
$|\gamma|$, without that bar, retains its ordinary complex-modulus meaning.
In particular, the size parameters are defined from the displayed
representations and discriminants; they are not replaced by a Weil height.

The first size parameter is

$$
a=\log\max\left\{
 |eD|^{1/\nu^2},
 \operatorname{house}(\alpha'\beta'),
 \operatorname{house}(\alpha'\beta''),
 \operatorname{house}(\alpha''\beta'),
 \operatorname{house}(\alpha''\beta'')
\right\}.
$$

For the ordinary-modulus statement, $R_0$ is a field containing
$|\alpha|,|\beta|$, of degree $\nu_0$ and discriminant $D_0$. Schinzel
does not require $R_0=R$. Write

$$
|\alpha|=\frac{\alpha_0''}{\alpha_0'},\qquad
|\beta|=\frac{\beta_0''}{\beta_0'},
$$

where the four primed elements are integers of $R_0$, and set

$$
a_0=\log\max\left\{
 |eD_0|^{1/\nu_0^2},
 \operatorname{house}(\alpha_0'\beta_0'),
 \operatorname{house}(\alpha_0'\beta_0''),
 \operatorname{house}(\alpha_0''\beta_0'),
 \operatorname{house}(\alpha_0''\beta_0'')
\right\},\qquad
a_1=\max\left\{\frac{2\pi}{\nu},a\right\}.
$$

The field degrees and discriminants in $a$ and $a_0$ belong to their
respective fields. These definitions, including $e$ and the powers of the
degrees, must accompany use of the constants in the statements.

## Opening notation: prime ideal and order

Let $\mathfrak p$ be a prime ideal of $R$, with norm $p^\rho$, where
$p$ is a rational prime. Schinzel denotes the $\mathfrak p$-adic completion
by $R_{\mathfrak p}$ and sets

$$
\mu=\frac{\nu}{\rho\log p},\qquad
\varphi=\operatorname{ord}_{\mathfrak p}p.
$$

Retain $\operatorname{ord}_{\mathfrak p}$ and $\varphi$ together. The
theorem bounds an order, not a $p$-adic absolute value, and its displayed
parameters do not set $\varphi=1$.

**Terminology made explicit.** The standard additive prime-ideal order of a
nonzero element is the exponent of $\mathfrak p$ in its fractional principal
ideal; with this terminology, a $\mathfrak p$-adic unit has order zero and
$\varphi$ is the order of $p$. The selected passage uses the order symbol
and the term “unit” without a separate definition of them. This explanation identifies
the conventional meaning of those terms; the explicit source normalization
data being retained are the norm $p^\rho$ and
$\varphi=\operatorname{ord}_{\mathfrak p}p$. A replacement by an order
normalized to send $p$ to 1 would require a corresponding change of formulas.

## Opening notation: dependence parameter and integer exponents

Suppose $|\alpha|\ne1$ or $|\beta|\ne1$, and choose rational integers
$u_0,v_0$ such that

$$
|\alpha|^{u_0}=|\beta|^{v_0},\qquad (u_0,v_0)=1.
$$

Here $(u_0,v_0)=1$ means that their greatest common divisor is 1. Schinzel
defines the following parameter using the primed representatives of the
original bases in $R$, not those of their moduli in $R_0$:

$$
a_2=
\begin{cases}
\displaystyle
\max\left\{
\frac{2\pi}{\nu},\frac{\log|eD|}{\nu^2},
\log\operatorname{house}\!\left((\alpha')^{|u_0|}(\beta')^{|v_0|}\right),
\log\operatorname{house}\!\left((\alpha'')^{|u_0|}(\beta'')^{|v_0|}\right)
\right\}, & u_0v_0\le0,\\[6pt]
\displaystyle
\max\left\{
\frac{2\pi}{\nu},\frac{\log|eD|}{\nu^2},
\log\operatorname{house}\!\left((\alpha')^{|u_0|}(\beta'')^{|v_0|}\right),
\log\operatorname{house}\!\left((\alpha'')^{|u_0|}(\beta')^{|v_0|}\right)
\right\}, & u_0v_0>0.
\end{cases}
$$

The zero-product boundary belongs to the first branch. The absolute values
of the relation exponents occur in the products in both branches.

At the top of p. 180, the notation continues: $m,n,n_1,n_2$ are rational
integers, $n_1\ne0$, and

$$
N=\max\{|m|,|n|\}>0,\qquad H=\max\{|n_1|,|n_2|\}.
$$

Theorems 1 and 2 use $m,n,N$; they do not use $n_1,n_2,H$. Thus their
exponents are integers of either sign, with $N>0$; the separate restriction
$n_1\ne0$ is not a restriction on $n$ or $m$.

**Dependence and modulus conventions.** In the standard terminology used here,
two nonzero numbers $x,y$ are multiplicatively dependent if
$x^u y^v=1$ for some integers $u,v$, not both zero; independence means
there is no such relation. For the positive numbers $x=|\alpha|$ and
$y=|\beta|$ in the definition of $a_2$, the source chooses a primitive
relation in the opposite-side form $x^{u_0}=y^{v_0}$. Dependence of
$\alpha,\beta$ and dependence of $|\alpha|,|\beta|$ are kept separate below.

The opening passage uses ordinary moduli without naming an embedding. Reading
its formulas fixes a complex realization of the algebraic numbers throughout;
$R_0$ contains the moduli for that realization. No extra uniformity over
embeddings is asserted here. We use $\log$ in its conventional natural-log
sense and $e$ as its base; the opening passage does not separately define
the logarithm base. Theorem 2 takes logarithms of positive real moduli and
does not select a branch of a complex logarithm.

## Theorem 1 — prime-ideal order input/output specification

**Source:** §2, Theorem 1, printed p. 180, file page 3 left.

**Input.** Use $R,\nu,D,\alpha,\beta$, their algebraic-integer
representations, $a$, and $\mathfrak p,p,\rho,\mu,\varphi$ as defined above.
Choose integers $m,n$ with $N=\max\{|m|,|n|\}>0$. Require
$\alpha$ **or** $\beta$ to be a $\mathfrak p$-adic unit, and require
$\alpha^n-\beta^m\ne0$.

**Output.** Schinzel states the strict bound

$$
\operatorname{ord}_{\mathfrak p}(\alpha^n-\beta^m)
<10^6\mu^7\varphi^{-2}a^4p^{4\rho+4}
\left(\log N+\varphi a p^\rho+2a^{-1}\right)^3.
$$

The outer power of $p$ is $4\rho+4$. The other occurrence is
$\varphi a p^\rho$ inside the cubed bracket. The unit condition is
disjunctive; it does not say that both bases must be units. No multiplicative
independence assumption appears in Theorem 1. Nonvanishing is a separate
condition, and the displayed theorem supplies no value for the order of a zero
difference. Its bound uses neither $R_0$ nor $a_0,a_1,a_2$.

## Theorem 2 — ordinary-modulus input/output specification

**Source:** §2, Theorem 2, printed p. 180, file page 3 left.

**Input.** Use $R,\nu,D,\alpha,\beta$ and integer exponents $m,n$ as above,
with $N=\max\{|m|,|n|\}>0$. Supply the representations and size parameters
required by the applicable case: $a_1$ in the first; $R_0,\nu_0,D_0,a_0$
and the primitive relation defining $a_2$ in the second; $R_0,\nu_0,D_0,a_0$
in the third. Require $\alpha^n-\beta^m\ne0$. Exclude the case in which
$|\alpha|=|\beta|=1$ and the bases $\alpha,\beta$ are multiplicatively
independent. There is no prime-ideal or unit hypothesis in this theorem.

For readability, abbreviate the source's left-hand side by

$$
G=\log|\alpha^n-\beta^m|
-\max\{n\log|\alpha|,\ m\log|\beta|\}.
$$

This $G$ is only an abbreviation for the displayed expression. The
coefficients in its size maximum are the signed exponents $n$ and $m$;
$N$ uses their absolute values.

**Output.** Schinzel states the following strict lower bounds:

$$
G>
\begin{cases}
-10^5\nu^5 a_1(\log N+\nu)^2,
& |\alpha|=|\beta|=1\ \text{and }\alpha,\beta
  \text{ are multiplicatively dependent},\\[4pt]
-\max\left\{10^5\nu^5a_2^3(\log N+\nu)^2,\quad
              \nu_0(2a_0+5)\right\},
& (|\alpha|\ne1\ \text{or }|\beta|\ne1)\ \text{and }|\alpha|,|\beta|
  \text{ are multiplicatively dependent},\\[4pt]
-5\cdot10^6\nu_0^7a_0^4
  (\log N+a_0+1+a_0^{-1})^3,
& |\alpha|,|\beta|\ \text{are multiplicatively independent}.
\end{cases}
$$

In the second case, choose the primitive $u_0,v_0$ relation and use the
corresponding $a_2$ defined on p. 179, including its sign-dependent branch.
The maximum in that case includes the separate term $\nu_0(2a_0+5)$.
The first case involves dependence of the bases; the second and third involve
dependence or independence of the moduli. Replacing those predicates by a
single dependence test changes the statement.

## Source-use and carrier hypothesis matrix

The available comparison text from the [de Weger source card](../de_weger_1989_algorithms_diophantine_equations/_index.md)
is the 374-byte slice [3459,3833), original lines 69–75, at repository
revision `ef9869617fe97a09087916dd75606907577a29d6`.
It mentions §2.4, pp. 29–32, and lower bounds quoted without proof with
explicit constants, then
starts the description of Lemma 2.4 (Waldschmidt 1980), ending at “for real and”.
It contains no Lemma 2.5, no Schinzel attribution, and no statement of that
lemma. Thus this is a comparison boundary, not a claim that either extracted
theorem is de Weger's Lemma 2.5 or a verified premise used by that book.

| Input or output | Schinzel Theorem 1 | Schinzel Theorem 2 | De Weger Lemma 2.5 in the available excerpt |
| --- | --- | --- | --- |
| Object and conclusion | Prime-ideal order of a nonzero difference of two powers; strict upper bound. | Log ordinary modulus of that difference minus a size maximum; strict lower bound in three cases. | Statement unavailable. |
| Field and embedding | Number field $R$, degree and discriminant; prime ideal of $R$. | Original field $R$ and a field $R_0$ containing the ordinary moduli; keep the complex realization fixed. | Conventions unavailable. |
| Size data | $a$ from the discriminant and four houses of products of representatives. | $a_1$, or $a_2$ together with $a_0$, or $a_0$, according to the case. | Height definition unavailable. |
| Coefficients | Signed integers $m,n$; their maximum absolute value is $N>0$. | Same signed exponents and $N$; the size maximum uses signed exponents. | Coefficient domain unavailable. |
| Nonvanishing | $\alpha^n-\beta^m\ne0$. | $\alpha^n-\beta^m\ne0$. | Nonvanishing condition unavailable. |
| Dependence | No independence hypothesis in the statement. | Three cases and an excluded case, distinguishing bases from moduli. | Dependence conditions unavailable. |
| Finite-place condition | At least one base a $\mathfrak p$-adic unit; norm $p^\rho$, $\mu=\nu/(\rho\log p)$, $\varphi=\operatorname{ord}_{\mathfrak p}p$. | No finite-place condition. | Valuation and unit conventions unavailable. |
| Constants | Exact formula in Theorem 1 above. | Exact three formulas in Theorem 2 above. | Constants unavailable. |
| Source lineage | Primary statement read directly. | Primary statement read directly. | The requested Schinzel attribution is absent from this excerpt. |

A common estimate-family name cannot supply the missing objects, hypotheses,
normalizations, or formulas on the carrier side. The excerpt's general statement
about explicit constants does not identify an estimate with either formula above.

## Reading coverage and unresolved source questions

| Material | Printed/file location | Coverage |
| --- | --- | --- |
| §2 notation, through the piecewise definition of $a_2$ | p. 179, file 2 right | Definitions read and compared clause by clause. |
| Integer notation continuation | p. 180, file 3 left, first two lines | Read and compared; unused $n_1,n_2,H$ distinguished. |
| Theorem 1 | p. 180, file 3 left | Complete statement and constants read and compared. |
| Theorem 2 | p. 180, file 3 left, ending before Lemma 1 | Complete statement, excluded case, and three bounds read and compared. |
| Source proofs | Not inventoried by proof location | Not studied or verified. |
| Sections 3–5 applications and other results | Outside the extracted regions | Not extracted. |

The selected statements and explicit opening definitions are legible in the
held scan; no selected formula is supplied from another edition. The page
images used for these clauses are on two substantive printed pages, 179–180.
Whole-spread navigation also displayed neighboring introduction, lemma and
proof material; that exposure is not statement extraction or proof coverage.

The following limitations remain:

- The carrier attribution and statement of de Weger Lemma 2.5 are absent from
  the inspected excerpt. No source-to-carrier identification is established.
- The selected text does not separately specify an embedding, define the
  logarithm base, or expand the conventional terms prime-ideal order, unit,
  and multiplicative dependence. The explanatory conventions above make the
  reading explicit; they are not additional quotations from the source.
- Exact theorem-proof locations and their arguments have not been examined.
  This page supplies statement interfaces only, with no proof-verification
  claim and no imported proof dependency.
- No alternate edition or erratum has been inspected, and no assertion that
  none exists is made. No corpus specialization or numerical cutoff is derived
  here; using these estimates for a further object requires a separate match
  of that object's hypotheses and conventions.

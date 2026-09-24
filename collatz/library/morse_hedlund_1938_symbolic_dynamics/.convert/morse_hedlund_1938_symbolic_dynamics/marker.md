# SYMBOLIC DYNAMICS.

By Marston Morse and Gustav A. HEDLUND.

1. Introduction. In both its qualitative and quantitative aspects, modern theoretical dynamics is largely concerned with recurrence and transitivity. The qualitative study of dynamics owes its inception to Hill and Poincaré. Its development in the past three decades has been dominated by the work of Birkhoff, to whom belongs the principal credit for the trend of modern research in dynamics. The quantitative (metrical) study of dynamical systems is of more recent origin, but with the establishment of the ergodic theorems of Birkhoff and von Neumann, its development has been rapid.

The methods used in the study of recurrence and transitivity frequently combine classical differential analysis with a more abstract symbolic analysis. This involves a characterization of the ordinary dynamical trajectory by an unending sequence of symbols termed a symbolic trajectory such that the properties of recurrence and transitivity of the dynamical trajectory are reflected in analogous properties of its symbolic trajectory. For general research of this character one may refer to papers by Hadamard, Birkhoff and the authors. Papers which are special in that they refer to spaces of constant curvature, but which are significant by virtue of the symbolisms involved have been written by Artin, Koebe, Martin, Myrberg and Nielsen. Martin and tobbins have contributed papers on purely symbolic aspects.

In the general theory as developed up to the present, the dividing line between symbolic and differential methods has not been sharply defined. It is a first aim of the present paper to separate the symbolic aspects from the differential aspects and to develop the symbolic theory on its own account. In this way many interesting and important dynamical questions can be given an algebraic formulation quite apart from the classical theories of differential equations.

A symbolic trajectory 7' is formed from symbols taken from a finite set of generating symbols subject to rules of admissibility which are dependent on the underlying Poincaré fundamental group. The trajectory 7 taken with one of its symbols is called a symbolic element. Symbolic elements are analogues of line elements on an ordinary trajectory. A metric is assigned to the space of symbolic elements and this space turns out to be perfect, compact, and totally disconnected. The necessary first theorems on symbolic recurrence and transitivity are then rapidly developed in a way suggestive of the differential treatment of Birkhoff.

gl

ra

eX

su cl

qu wi th (2 (2 (2 (2 wi

[-1 sy ha

she of rb

the

If

[-b the ge

We come to the more novel developments of the paper. Recall that the recurrency index k(n) of 7 is a minimum number m such that each block of m successive symbols of 7' contains every block of n successive symbols of 7. If K(n) exists for each n, T is termed recurrent (cf. Morse [2], p. 94). In § 7 we are concerned with conditions on R(n). <A typical condition is that R(n) > 2n for every non-periodic recurrent T. In § 8 we make a special study of the Morse recurrent trajectory (Morse [2], p. 95) obtaining R(n) explicitly. This is the first and only known evaluation of R(n) for a non-periodic recurrent trajectory. We give a definition of almost periodicity of symbolic trajectories somewhat similar to the ordinary definition of Besicovitch ([1], p. 77) and show that the Morse trajectory is not almost periodic. Most of the known recurrent trajectories are almost periodic. In § 9 we give general methods for deriving new recurrent trajectories from a given recurrent trajectory. For the Morse trajectory, #(n)/n is shown to have an inferior limit of 5.5 and a superior limit of 10. In § 10 we define a recurrent trajectory for which the inferior limit of R(n) /n is finite while the superior limit is + «.

We continue with a study of transitivity. An admissible symbolic sequence of the form a,a,a;:-- is termed a ray. We assign the Baire metric (cf. Hausdorff [1], p. 101) to the space of rays. Let 6(n) be the minimum length of a block which contains a copy of each admissible n-block. A ray R which contains a copy of each admissible block is termed transitive. If FR is transitive, let (7) be the minimum length of an initial block cf H which contains a copy of each admissible n-block. We generalize a theorem of Martin [1] and include a hitherto unpublished theorem of R. Oldenburger on the impossibility that ¢(n) = 6(n) for two successive values of n (n >1). A typical general theorem states that the set of transitive rays for which

$$\lim_{n \to \infty} \inf \frac{\phi(n)}{\theta(n)} = 1$$

is a residual set of the second category.

Symbolic dynamics as the authors conceive it forms one of the three divisions

- (1) representation theory,
- (2) symbolic dynamics,
- (3) existence of space forms,

of the whole theory. The representation theory is concerned with the colditions on space forms under which trajectories admit a one-to-one symbolic representation in terms of which the recurrence or transitivity of the trajectory can be determined. These conditions will involve the Poincaré fundamental ig ¢

group of the space and differential conditions such as that of uniform instability (cf. Morse [4], p. 64). In (3) one is concerned with the existence of space forms satisfying the conditions discovered in (1). The questions involved are rather deep extensions of the Hilbert, Koebe theory of spaces of negative curvature (cf. Hilbert [1], and Koebe [1]). A simple typical theorem is that there exists no two-dimensional Riemannian manifold of the topological type of the torus satisfying the condition of uniform geodesic instability. The bearing of such studies on questions of topological and metric transitivity will be made clear in later papers.

2. Symbolic sequences. Having seen the significance of symbolic sequences we shall now develop their theory on an independent basis. We start with a finite set of » distinct symbols termed generating symbols. We suppose that » > 1. If a» represents a generating symbol, sequences of the form

| (2. 1) |  |  |  |  |
|--------|--|--|--|--|

$$(2.2')$$
  $a_r a_{r+1} a_{r+2} \cdots$ 

$$(2.2'') \cdot \cdot \cdot a_{m-2} a_{m-1} a_{m},$$

$$(2.3) a_{r+1} a_{r+2} \cdot \cdot \cdot a_{r+n}$$

will be termed indexed sequences (written J-sequences). More particularly [-sequences of the forms (2.1), (2.2) and (2.3) will be termed I-trajectories, I-rays, and I-blocks respectively. It will be convenient to term the generating symbol represented by a» the value of a,. The I-blocks (2.3) will be said to have the length n and will frequently be termed n-blocks.

Suppose A and B are J-sequences of symbols ad and bm respectively. We shall regard A and B as identical and write A = 8B if and only if the ranges of the indices n and m are the same and a, and by, have the same value. Let rbe an integer, positive, negative or zero. Suppose that the ranges of n and m are such that symbols a, and b,, correspond in a one-to-one manner with dy corresponding to by... If then ad» and b,,, have the same value we shall say that A and B are similar and write A~ B. We shall also write

$$B \equiv D_r A$$
,  $A \equiv D_{-r} B$ .

lfr—0, D,.A =A, but in general D,A is different from A when rr 0.

The class of J-sequences similar respectively to an I-trajectory, J-ray, or I-block will be termed a trajectory, ray, or block, and will be represented by the sequence of values involved without indices. For example if 1 and 2 are generating symbols, the unending sequence

is a trajectory but not an J-trajectory.

Corresponding to an /-sequence A we shall refer to J-subblocks or I-subrays, We shall thereby mean subsets of consecutive symbols of A ' indexed as' in 4 with successive indices differing by unity. Thus if A is of the form

ig a if

( Ir

E to

(3 (3 Re (3 In

Tec Ev

of thi

Suy can def;

(3, as eXis

$$a_1 a_2 a_3 a_4,$$

a2d; is an [-subblock, but a,a, is not an J-subblock.

In classical dynamics an element based on a mction 7 is a point P of 7 together with the direction tangent to 7' at P. The symbolic analogue of such an element is defined as follows. Let (a) be an I-trajectory and a, the r-th symbol of (a). The I-trajectory (a) taken with a, will be termed an J-element based on (a) at a,, and will be denoted by H(r,a). We term r the indez of E(r,a) and a, the preferred symbol. Let H(s,6) be an J-element of index s based on an J-trajectory (b). Weshall regard H#(r,a) and EH(s, b) as identical and write

$$E(r,a) \equiv E(s,b)$$

if and only if (a) =(b) and r=s. We shall say that H(r,a) is similar to E(s,b) and write L(r,a) ~ E(s,6) if

$$D_{-r}(a) \equiv D_{-s}(b)$$
.

The class of J-elements similar to a given J-element H(1r, a) will be termed a symbolic element E. Two symbolic elements are regarded as identical if the corresponding classes of J-elements are identical. We say that F is based on (a) and represented by E(r, a).

We shall give an illustrative example. Let (a) be an J-trajectory in which a equals 1 or 2 according as n is even or odd, and let (6) be an J-trajectory in which dn. Evidently

$$E(0,a) \not\equiv E(0,b), \qquad E(0,a) \sim E(1,b).$$

More generally if m is even and m is odd,

$$E(n,a) \sim E(m,b)$$

and these similar elements serve to define a symbolic element H. There are just two different symbolic elements based on (a) or (6).

3. The space of symbolic elements. We shall assign a distance Fh, to any two symbolic elements £,, #,. To that end we say that an I-block of the form

$$c_{r-m} \cdot \cdot \cdot c_r \cdot \cdot \cdot c_{r+m}$$

is centered at c,. Let H, and EH, be represented by indexed elements E(r, a) and L(s,6) respectively. If #,AH2, let m be the length of the longest I-blocks of (a) and (b) which are similar and centered ata, and bs respectively. We then set

(3.1) 
$$E_1E_2 = E(r,a)E(s,b) = 1/m \quad (m \neq 0).$$

In the special case where m = 0 we regard the distance (3.1) as infinite. If H,= H., the distance (3.1) is taken as zero. It is clear that the distance is independent of the particular J-elements H(r,a) and E(s,b) chosen to represent H, and /, respectively.

The distances so defined satisfy the usual metric axioms:

$$(3.2) E_1 E_2 = 0 \text{ if and only if } E_1 = E_2,$$

$$(3.3) E_1 E_2 = E_2 E_1,$$

$$(3.4) E_1 E_3 \leq E_1 E_2 + E_2 E_3.$$

Relation (3.4) follows from the stronger relation

$$(3.5) E_1 E_3 \leq \max(E_1 E_2, E_2 E_3).$$

In case any one of the distances involved in (3.5) is 0 or «, (3.5) holds trivially as is readily seen. Excepting these cases, let h, k, and m be the reciprocals of H,H#;, H,H, and EH,H; respectively. Consider the case k = m. Evidently then h = m so that h = min(k,m). The latter relation yields the condition

$$1/h \le \max(1/k, 1/m)$$

from which (3.5) follows. The case m = k leads to the same result.

Recall that a metric space M is compact if each infinite sequence of points of M contains at least one subsequence which converges to a point of M. With this understood we shall prove the following.

THEOREM 3.1. The space M of all symbolic clements 1s compact.

Let F, be the n-th element in an arbitrary sequence of symbolic elements. Suppose H, is based on the J-trajectory (a"). Without loss of generality we can suppose that the preferred symbol in (a") has the index 0. We shall define a doubly infinite matrix of J-trajectories

$$(3.6) T_{ij} (i, j = 1, 2, \cdots)$$

a8 follows. Since there is at most a finite number of generating symbols there exists an infinite subset of the symbols

$$a_0^n \qquad (n=1,2,\cdots)$$

which have the same " value" ¢ . Let the J-trajectories 7',; be a subsequence of the J-trajectories (a") in which do" has the value cy. Proceeding inductively we suppose that the first / — 1 rows of the matrix (3.6) have been determined, The k-th row shall then be a subsequence T;.; of the (& — 1)-st row such that the symbols of 7; of index k — 1 have a common value cx\_1, while the symbols of index 1— sk have a common value ¢,-;.

Let (c) be the I-trajectory

$$\cdot c_{-1} c_0 c_1 \cdot \cdot \cdot$$

Then (c) has an I-block of length 2k — 1, with center at co, in common with Tx. Let & be the element of index 0 based on Tm, and let € be the element of index 0 based on (c). Then

$$\varepsilon \varepsilon_k \leq \frac{1}{2k-1}$$
,

so that the elements €; converge to €. Moreover the elements &; are a subsequence of the given elements €,, and the proof of the theorem is complete.

A metric space is termed totally disconnected if its connected subsets all reduce to points. Cf. Hausdorff [1], p. 152. Recall also that if C is a connected set and d is a distance assumed by a pair of points of C, there exists a pair of points of C which assumes an arbitrary distance between 0 and d. In the case of the space M of symbolic elements, the distances take on only the discrete values 1/n, so that the space M is totally disconnected.

Finally, the space M is perfect. We already know that M is compact. To prove that M is perfect it is necessary to show that in every neighborhood of an indexed element F(0,a) there is an J-element H(0,0) not similar to H(0,a). To that end we take (b) so that it has a prescribed block A of (a) centered at a), in common with (a), but that all longer blocks of (a) with centers at a differ from corresponding blocks of (b). The element /(0,)) will not be similar to #(0,a) but will have an arbitrarily small distance from F(0,a) if the block A is sufficiently long. We accordingly have the following theorem.

THEOREM 3.2. The space of all symbolic elements is compact, perfect and totally disconnected.

By virtue of a well known theorem in point set theory (cf. Hausdorff [1], p. 160), Theorem 3.2 has the following corollary.

CorotLary. The space of all symbolic elements is the homeomorph of the Cantor, perfect, nowhere dense, linear set.

tic

le

lf m

de W

Wi eX

wl

de th esl

4, The space of rays and the space of I-trajectories. Let R, and R, be rays with indexed representations of the form

$$a_r a_{r+1} \cdot \cdot \cdot$$

li Ry A Re, the rays R, and Rk, have common initial blocks of finite maximum length m. With Baire (cf. Hausdorff, p. 101) we then set

$$R_1 R_2 = \frac{1}{m+1}.$$

lf R, =Rf., we set k,R,—0. The distance so defined satisfies the usual metric axioms including a stronger triangle relation similar to (3.5). One readily sees that the space of rays is compact, perfect and totally disconnected.

This distance function in the space of rays is similar to that previously defined in the space of elements. We define a distance between J-trajectories which is based on an entirely different concept and is analogous to the Besicovitch metric of the theory of almost periodic functions (cf. Besicovitch [1], p. 73).

Let (a) and (b) be J-trajectories. Let | a; — 0; | be 0 if a; and b; have the same symbolic value, and 1 if this is not the case. We then set

$$[a, b] = \lim_{n \to \infty} \sup_{n \to \infty} \frac{1}{2n+1} \sum_{-n}^{n} |a_i - b_i|.$$

It is easily shown that this distance function satisfies the usual metric axioms with the exception that [a,b] 0 does not imply (a) = (6b). A simple example proving this last statement is obtained by letting all the symbols of (a) be 1, and all those of (b) be 1 with the exception of the symbol of index 0 which shall be 2.

If (a') ~(a) and (b') ~(b), it will not in general be true that [a', b'] = [a,b], but corresponding to (a') there always exists a (b') ~ (b) such that the equality does hold. Recalling the notation of § 2, let D,(a) denote the I-trajectory (a') in which a'j,,—=a;. Thus D,(a) ~ (a). Furthermore, if (a') ~ (a), there exists an r such that D,(a) = (a'). We shall establish the following lemma.

Lemma 4.1. Jf (a) and (b) are two I-trajectories and r is integral,

$$[D_r(a), D_r(b)] = [a, b].$$

Since D,(D\_-(a)) = (a), it is sufficient to prove (4. 1) under the assumption that r > 0. Denoting D,(b) by (b') we have

$$\frac{1}{2n+1} \sum_{-n}^{n} |a'_{i} - b'_{i}| = \frac{1}{2n+1} \sum_{-n-r}^{n-r} |a_{i} - b_{i}| 
= \frac{1}{2n+1} \sum_{-n}^{n} |a_{i} - b_{i}| + \frac{1}{2n+1} \sum_{-n-r}^{n-1} |a_{i} - b_{i}| - \frac{1}{2n+1} \sum_{n-r+1}^{n} |a_{i} - b_{i}|.$$

pa of

ad ter Th

ger SU ant

at of

yr Tl

the

mi of in t ¢

se at to

(5

wl

Since 0 = | a; — b; | = 1, the last two terms approach 0 as n becomes infinite, Thus

$$\lim_{n\to\infty}\sup_{n\to\infty}\frac{1}{2n+1}\sum_{-n}^n\mid a'_i-b'_i\mid=\lim_{n\to\infty}\sup_{n\to\infty}\frac{1}{2n+1}\sum_{-n}^n\mid a_i-b_i\mid,$$

which is the stated result.

Let T be a trajectory and let (a) be an I-trajectory representing 7'. Given e > 0, will be said to admit the «-translation r if [D,(a),a] From (4.1), this definition is independent of the J-trajectory chosen to represent 7'. Any trajectory admits the e-translation 0, and this will be termed the trivial e-translation.

As in the theory of almost periodic functions, a set of integers pot ae <M is termed relatwely dense if the numbers |—Ti-|, 1—=0,+1,---, form a bounded set. We define the trajectory T as almost periodic if given e > 0, T admits a relatively dense set of e-translations. A periodic trajectory is evidently almost periodic. We shall presently define recurrent trajectories and shall use the notion of almost periodicity in the classification of such trajectories. Most of the known examples of recurrent trajectories turn out to be almost periodic, but the Morse recurrent trajectory of § 8 is not almost periodic, as we shall see. | pp

> 5. Restricted sequences. In the applications to dynamical theory the sequences admitted are not formed freely from the generating symbols, but are subject to certain limitations. The simplest of these restrictions may be called the restriction of inverses. In this case the generating symbols form a set of the form

$$a_1, \dots, a_p, a_1^{-1}, \dots, a_p^{-1}, \qquad (p > 1)$$

in which a;\* is termed the inverse of a;. In this case a sequence is inadmissible if a symbol and its successor are inverses. In other cases a circular order ( of the generating symbols may appear and an integer r, with the restriction that p-blocks in the order C with p >, are to be excluded. Another type of restriction prohibits successive blocks of certain definite forms.

In general problems restrictions of all of these types will appear. What these restrictions are in any problem depends upon the underlying group theory and topology. A detailed study of these restrictions will appear in a later paper. In the present paper we are fortunately able to abstract the essentials of these conditions as follows.

Certain blocks of the generating symbols will be distinguished and termed admissible. A ray or trajectory all of whose subblocks are admissible will be termed admissible as well as any element based on an admissible trajectory. The conditions of admissibility on blocks are as follows.

- (a). A block is admissible if and only if all its subblocks are admissible.
- (8). Corresponding to any admissible block A there exist at least two generating symbols e, dependent at most upon the last two symbols of A and such that Ae is admissible. A similar condition holds replacing last by first and Ae by eA.
- (y). Corresponding to any two admissible blocks A and B there exists at least one generating symbol e dependent at most upon the last two symbols of A and the first two symbols of B and such that AeB 1s admissible.
- (8). There exist at least two generating symbols « and B such that all blocks formed from « and B alone are admissible.

These conditions are satisfied when there are at least two generating symbols and their inverses and the only restriction is the restriction of inverses. They are also satisfied by the well known Nielsen symbolism (cf. Nielsen [2], pp. 211-217) for surfaces of genus p> 1. Various symbolisms developed by the authors satisfy these conditions, including one which replaces the Nielsen symbolism to advantage.

We state the following theorem.

<sup>~</sup>THEOREM 5.1. The set of admissible elements form a compact, perfect, totally disconnected subset Q of the space M of all elements.

That © is compact may be seen as follows. Let H, be a sequence of admissible elements based respectively on trajectories ¢,. Let H be a limit element of the sequence Z,. Suppose that H is based on the trajectory ¢. Each block int must appear in some trajectory ¢t, and accordingly be admissible. Hence tand # are admissible, and 2 is compact.

To show that © is perfect let / be an arbitrary admissible element. Represent by an I-element H(0,a). Let A be a (2n + 1)-block of (a) centered at dy. By virtue of admissibility condition (8), the block A can be extended to form an admissible J-trajectory of the form

$$(5.1) \cdot \cdot \cdot e_{-n-2}e_{-n-1}Ae_{n+1}e_{n+2} \cdot \cdot \cdot ,$$

where the symbols e; and e;, 1 > n, can be successively chosen in two different

ways. Let L' be an element of index 0 based on (5.1). With the freedom of choice of the symbols e; and e\_, it appears that the elements EH' include elements different from H. But these elements also include elements arbitrarily near # since A is arbitrarily long.

The set Q is accordingly perfect. It is totally disconnected since the space M is totally disconnected, and the proof of the theorem is complete.

A theorem similar to the above is true of the set of admissible rays, taking the metric of rays into account. Unless otherwise stated, the only trajectories and rays which will be used will be those which are admissible in the sense of this section. | pa

> 6. Limit trajectories and minimal trajectories. Let ¢ be a trajectory represented by an I-trajectory (a). If there exists a positive integer r such that

$$a_{n+r} = a_n$$
  $(n = 0, \pm 1, \pm 2, \cdots),$ 

If blo

(6

Wi T of

de firs re

Bi fe

nu

(6 A

ab Wi

an tr

=

/ will be said to have the period r. A trajectory of period 7 is determined by each of its r-blocks. There are accordingly at most countably infinite many distinct periodic trajectories.

Let = be an arbitrary set of admissible trajectories. A trajectory ¢ will be termed a limit trajectory of = if the elements based on trajectories of 3 include among their limit elements at least one element based on ¢t. The set > can consist of a single trajectory, for example of the trajectory ¢ given by

$$(6.1) \cdot \cdot \cdot 22202202202222 \cdot \cdot \cdot$$

The trajectory - - - 222. - - is a limit trajectory of the trajectory (6.1).

A periodic trajectory has no limit trajectory because it bears at \*aost a finite number of elements. Let ¢ be a non-periodic trajectory, and (a) an [-trajectory representing ¢. Any two J-elements with indices n and r respectively based on (a), with n >vr, are dissimilar. For a similarity relation between these two elements would imply that (a) had the period n —r, contrary to hypothesis. The elements based on ¢ with positive indices must then have at least one limit element, and we term such elements positive limit elements of t. Negative limit elements are similarly defined.

A trajectory can have more than one distinct limit trajectory. Letting a" stand for a block a- - -a of length n we see that a trajectory of the form

$$(6.2) \cdot \cdot \cdot \beta^4 \alpha^3 \beta^2 \alpha \beta^2 \alpha^3 \beta^4 \cdot \cdot \cdot$$

has the trajectories - --a@aa---and:- - BBB: - - as limit trajectories. More generally let the set of admissible blocks be enumerated in the form

$$A_0, A_1, \cdots$$

If generating symbols é, and b» are successively chosen in accordance with block condition (y) the trajectory om |

$$(6.3) \cdot \cdot \cdot A_2 b_2 A_1 b_1 A_0 e_1 A_1 e_2 A_2 \cdot \cdot \cdot$$

de ily

Ce

es of

at

y

]

t

|

will be admissible. It will have every admissible trajectory as a limit trajectory. The elements based on the trajectory (6.3) are everywhere dense in the set © of admissible elements. Such a trajectory is termed transitive.

In the remainder of this section we shall be concerned with a fundamental type of limit trajectories termed minimal trajectories. The dynamical counterpart of such trajectories was first introduced by Birkhoff [1]. Birkhoff also developed their general theory. In this connection the symbolic method was first used by Morse ([1], [2]) to establish the existence of non-periodic recurrent motions. Theorems 6.1 and 6.3 of this section and Theorem 7. 2 of the following section are the abstract symbolic analogues of dynamical theorems of Birkhoff. The proofs presented here are independent of the theory of differential equations.

Let s be an admissible trajectory and n an arbitrary positive integer. The number of different n-blocks of s is finite. It will be denoted by P,(n) and termed the n-th permutation number of s. If t is a limit trajectory of s,

$$(6.4) P_s(n) \ge P_t(n).$$

A trajectory s such that the equality holds in (6.4) for every n and every limit trajectory ¢ of s will be termed minimal.

We understand that periodic trajectories are minimal. They satisfy the above definition vacuously since they have no limit trajectories. We continue with a proof of the following theorem.

THEOREM 6.1. Among the positive (or negative) limit trajectories of anadmissible non-periodic trajectory T there is al least one admissible minimal trajectory.

We shall give the proof for the case of positive limit trajectories. To that end we shall define certain symbols inductively as follows:

> H, =the set of positive limit trajectories of 7'. p, =the minimum of P;(1) for ¢ in Ho.

H, =the subset of H, for which P:(1) = py.

pn =the minimum of P;(n) for ¢ in Hy. H,, = the subset of Hy\_, for which P:(") = pn.

The set Ho is not empty since 7 is non-periodic. Hence H,» is not empty. Moreover

$$H_0 \supset H_1 \supset H_2 \cdots$$

We continue with a proof of the following statement.

(a). The set H, is closed in the sense that it includes its limit trajectories,

That H, is closed follows from the definition of limit trajectories. Proceeding inductively we shall assume that Hyn-\_, is closed and prove that H, is closed. In case the set H, has no limit trajectories, Hy is certainly closed, Suppose then that H, has a limit trajectory ¢. To show that ¢ is in Hn, recall that Hy», © Hn and that ¢ is accordingly a limit trajectory of Hn. Since Hy, is assumed to be closed ¢ is in H,\_,. By virtue of the definition of py,

$$(6.5) P_t(n) \ge p_n.$$

On the other hand, ¢ is a limit trajectory of trajectories of Hn», and the n-th permutation numbers of trajectories of Hy, equal pn. . Hence

$$(6.6) P_t(n) \leq p_n.$$

Hence the equality prevails in (6.5) and (6.6), and ¢ isin Hy. Thus Ay is closed.

The sets H, form a decreasing sequence of closed sets. It follows from the compactness of the space of admissible elements that the intersection H of the sets H» is closed and non-void. Let s be a trajectory of H. If s is periodic, s is minimal and the proof is complete. If s is not periodic, let ¢ be a limit trajectory of s. Since ¢ and s are both in H, for every n, ¢ and s have the same n-th permutation number for every n. Hence s is minimal, and the proof is complete.

THEOREM 6.2. If s is a minimal trajectory and t a limit trajectory of 8, then t is a minimal trajectory and s a limit trajectory of t.

of

al R,

B m

di

H

th

ea in h

Every n-block of s is in ¢ since s is minimal, so that s is a limit trajectory of t. To show that ¢ is minimal, let r be one of its limit trajectories. Then r is also a limit trajectory of s. Since s is minimal, the n-th permutation numbers of ¢ and 7 equal that of s, and so equal each other. Hence ¢ is minimal, and the proof is complete.

The set of limit trajectories of a trajectory ¢ will be termed the derived set of t. If s is a non-periodic minimal trajectory, each member of its derived set S has s as a limit trajectory, and hence has the same derived set. That

this property is characteristic of non-periodic minimal trajectories is implied by the following theorem.

THEOREM 6.3. A set S of trajectories which is the derived set of each of its members consists of non-pertodic minimal trajectories.

Since the derived set of a periodic trajectory is empty, no trajectory of the set S can be periodic.

If s is a trajectory of 8 and ¢ is a limit trajectory of s,

$$(6.7) P_s(n) \geqq P_t(n).$$

But ¢ is in S and thus s is a limit trajectory of ¢, so that the equality sign must hold in (6.7). Hence s is minimal and the proof is complete.

The elements based on trajectories of § form a compact, perfect, totally disconnected set H. This is behind an earlier result of Morse that there exist discontinuous recurrent motions. Cf. Morse [2], p. 99. The set H is the homeomorph of the Cantor, perfect, nowhere dense, linear set. In particular H has the power 8 of the continuum. Since there is at most a countable infinity 8\_ of elements based on each trajectory of S we can conclude that the trajectories of S have a power a such that Sa—w8. But 8.a =a (cf. Hausdorff, pp. 30-31) so thata—=8. The set 8 thus has the power of the continuum.

We shall refer to the following definition. A set of trajectories which is the derived set of each of its members or which reduces to a single periodic trajectory is termed a minimal set of trajectories.

7. Recurrent trajectories. Let h be an admissible sequence, finite or infinite, and n a positive integer. A least integer m (if any exists) such that each m-block of h contains every n-block of h will be called the n-th recurrency index Ry(n) of h. If h is a ray or a trajectory and Ra(n) exists for each n, i will be termed recurrent and Ry(n) the recurrency function of h.

We begin with the following theorem.

is

g

3

]

h

y:

8,

ig 1, ll

> THEOREM 7.1. If s is a recurrent trajectory and t is a limit trajectory of s, then ¢ is recurrent and s is a limit trajectory of t. Moreover

$$R_s(n) = R_t(n)$$
.

Each block of ¢ appears in s since ¢ is a limit trajectory of s. Let A be an arbitrary n-block of s. A copy of A is found in each block of s of length R,(n), and hence in each block of ¢ of length R,(n). Hence R:(n) exists with

$$(7.1) R_t(n) \leq R_s(n).$$

Since each block A of s appears in ¢, s is a limit trajectory of 4. The rdles of s and ¢ can then be interchanged so that the equality prevails in (7.1), The proof of the theorem is complete.

The following theorem is the symbolic analogue of a theorem of Birkhoff. Cf. Birkhoff [2], p. 199.

THEOREM 7.2. A necessary and sufficient condition that a trajectory s be recurrent is that it be minimal.

We begin by assuming that s is minimal but not recurrent, and seek a contradiction. If s is not recurrent, there exists a block U of s with the following property. There exists a sequence A, of blocks of s whose lengths become infinite with n and which do not contain U. Without loss of generality we can suppose that the length of A, is odd. Let #, then be the element based on s with preferred symbol at the center of A». Since the space of admissible elements is compact there exists a subsequence of the elements #, which converges to an admissible element H. Let t be the trajectory on which E£ is based. It is clear that ¢ does not contain the block U. Hence ts. It follows that ¢ is a limit trajectory of s. Since s is minimal, ¢ and s must then contain the same blocks. From this contradiction we infer that s is recurrent.

It remains to show that s is minimal if recurrent. If s is periodic, s is minimal. Assume then that s is not periodic and let S be the derived set of s. It follows from Theorem 7.1 that S is the derived set of each of its members. We conclude from Theorem 6.3 that s is minimal, and the proof is complete.

It is natural to ask what limitations on recurrency indices (n) and permutation indices P(n) are imposed by conditions of periodicity or recurrency. We give a partial answer in the following lemmas and theorems.

m

Te A eat

ha

(Y

fo

P in¢

m m sit of

(7

in Wi

(7

th:

the

of val W

Lemma 7.1. If P(n) is the number of different n-blocks in a trajectory t, P(n+1)=P(n).

Let the different n-blocks in / be enumerated in the form

(7.2) 
$$B_i = [i = 1, 2, \cdots, P(n)],$$

and let e; be the successor of B; in some position in ¢. The (n + 1)-blocks Bye; are all different, and the lemma follows immediately.

If (a) is an indexed trajectory, a block B of (a) whose first and last symbols are a, and a» will be denoted by [r,m]. We shall term r the first index of B and m the final index of B.

THEOREM 7.3. A trajectory t for which P(m +1) = P(m) for some m has a period » = P(m).

Let (a) be an indexed representation of ¢. There are P(m) dissimilar m-blocks B; in (a). The elements immediately following copies of B,; in (a) must always be the same. Otherwise there would be at least P(m) + 1 dissimilar (m + 1)-blocks. Similarly the elements immediately preceding copies of B; must always be the same.

Consider the blocks B=[1+1,1+m]. Since there are just P(m) dissimilar m-blocks, for some 1 there must exist a similarity relation of the form

$$[i+1, i+m] \sim [i+1+\omega, i+m+\omega],$$

in which 0< w= P(m). We shall show that (a) has a period w. We begin with an inductive proof of the relations,

$$(7.4) a_{i+r} = a_{i+r+\omega} (r = 1, 2, \cdots).$$

That (7.4) holds for r—1,2,- --,m follows from (7.3). Assuming that (7.4) holds for r=1,2,- --,n =m, we shall prove that (7.4) holds forr—n-+1. The m-blocks with final indices 1 + and wo respectively are similar by virtue of our inductive hypothesis. It then follows from the principle stated in the first paragraph of this proof that (7.4) holds for r=n-+1.

It follows similarly that = disr10 for r= 0. We thereby make use of the fact that two similar m-blocks must be preceded by symbols with equal values. One starts with the similarity relation (7.3) and proceeds inductively. We conclude that (a) has the period w, and the proof is complete.

CoroLuaRy. For a non-periodic trajectory P(m-+ 1) > P(m) for each m> 0.

There exist trajectories for which P(n+ 1) =—P(n) +1, so that the relation P(n +1) > P(n) of the corollary is in a sense the best possible. An example of a recurrent trajectory for which P(n+ 1) = P(n) +1 for each n > 0 will be given in a later paper.

Lemma 7.2. If ¢ is a trajectory which involves p generating symbols and has no period less than w, then

$$(7.5) P(n) \ge n + \mu - 1$$

for all values n for which P(n) <w.

Relation (7.5) is clearly true when n= 1. From the preceding theorem P(m+-1) > P(m) for each m for which P(m) <. Relation (7.5) follows inductively,

THEOREM 7.4. If t is a non-periodic trajectory involving p generating symbols,

Me

(7

int

by Re

(7 R

m th co H it

(7 L T in

in

Ri

fi no >

of

$$P(n) \ge n + \mu - 1.$$

Lema 7.3. If t is a recurrent trajectory with no period less than o, then

$$R(n) \ge P(n) + n \ge 2n + \mu - 1$$

for each n such that P(n) < o.

Suppose that P(n) <w and set R(n) =m. Since ¢ is recurrent, each m-block B contains each of the P(n) n-blocks of t. Hence

$$(7.7) m \geqq P(n) + n - 1.$$

We shall exclude the equality in (7.7).

Suppose B has the form [r+ 1,7 -+ m] in an indexed representation (a) of t. Suppose m = P(n) +n—1. Then no two n-blocks of B are similar. In particular the initial n-block A of B does not appear twice in B. But R(n) =m so that A appears in the J-block [r + 2,r-+ m-+ 1], and since A appears but once in B, A appears with final index r + m+ 1. Since A appears with final index as well, = for arbitrary r. Hence ¢ has a period

$$m-n+1 = \lceil P(n) + n - 1 \rceil - n + 1 = P(n) < \omega.$$

This is contrary to the hypothesis that ¢ has no period less than w. Hence m > P(n) +n—1, and (7.6) follows with the aid of (7.5).

Lemma 7.3 and Theorem 7. 4 yield the following theorem.

THEOREM 7.5. If ¢ is a non-periodic recurrent trajectory involving p generating symbols,

(7.8) 
$$R(n) \ge P(n) + n \ge 2n + \mu - 1,$$

where R(n) and P(n) are respectively the recurrency and permutation 1ndices of t.

It will be convenient to set P(0) —0 for each trajectory 1.

THEOREM 7.6. If a trajectory t involves w generating symbols and has amimimum period ow,

(7.9) 
$$R(n) \leq n + \omega - 1$$
  $(n = 1, 2, \cdots).$ 

Moreover there exists a largest integer m such that P(m) < w. For such an m,

(7.10) 
$$R(n) \ge 2n + \mu - 1$$
  $(n = 1, 2, \dots, m \le \omega - \mu),$ 

(7.11) 
$$R(n) = n + \omega - 1$$
  $(n = m + 1, m + 2, \cdots).$ 

Relation (7.9) is immediate. To establish the existence of a largest integer m such that P(m) <, observe that each integer n > 0 for which P(n) < satisfies the relations

$$2n + \mu - 1 \leq R(n) \leq n + \omega - 1,$$

by virtue of (7.6) and (7.9). It follows that m exists and is at most w — yp. Relation (7.10) follows from (7.6).

To establish (7.11) let n be any integer > m. Then P(n) =o and

(7.12) 
$$R(n) \ge P(n) + n - 1 \ge \omega + n - 1$$

Relation (7.11) follows from (7.12) and (7.9).

Let (a) be an arbitrary J-trajectory. Let n be a positive integer, and let m be an integer, positive, negative or zero. For n and m fixed, let H(m) be the minimum length of those blocks of (a) with initial index m which contain copies of all n-blocks of (a). If no such block with initial index m exists, let H(m) =-+ o. If, as m ranges over all integers, the set H(m) is bounded, it is clear that the n-th recurrency index R(n) of (a) exists and

(7.13) 
$$R(n) = \max H(m)$$
.

Let r be any integer such that H(r-+ 1) assumes the maximum of H(m). The R(n)-block [7 + 1,r-+ R(n)] will then be termed a minimax n-covering in (a) or in the trajectory ¢ represented by (a). The length of a minimax n-covering B in ¢ is R(n) and the final n-block in B does not otherwise appear in B. These two properties are characteristic provided R(n) exists.

We are led to the following theorem.

THEoREM 7.7%. If ¢ 1s a trajectory for which R(n+ 1) and R(n) exist, R(n+1) > R(n).

To prove the theorem let B be a minimax n-covering in ¢. Let A be the final n-block in B and e the symbol following A. The (n-+ 1)-block Ae does not appear in B since A has no second appearance in B. Hence R(n + 1) >R(n), as stated.

It may happen that R(n +1) —R(n) + 1 for infinitely many values of n as the recurrent trajectory of the following section shows.

8. The Morse recurrent trajectory. In this section we shall recall the definition of the non-periodic I-trajectory T' first defined by Morse [2], p. 95, and shall give the explicit values of the corresponding recurrency function, denoting this function by p(7).

Recall that the symbols « and 8 can be combined in any way to form admissible blocks. We here take « and 8 as 1 and 2 respectively. Set

(8.0) 
$$a_0 = 1, & b_0 = 2, \\ a_1 = a_0 b_0, & b_1 = b_0 a_0, \\ \vdots & \vdots & \vdots \\ a_{n+1} = a_n b_n, & b_{n+1} = b_n a_n,$$

understanding that the blocks anbn and bpd, are to be expanded as blocks of 1's and 2's of length 2"\*\*. The J-trajectory T shall have the representation

(8. 1) \* \* In T we set (8. 2) Col1° ° CoM,

Note that (8.2) is consistent for all n, since dm is an initial subblock of a, for m<n. The symbols c; are thereby defined for 1>0. To complete the definition of (8.1) we set

ane

an

(8.

tra eXé

wl Ka

of

by she (8

se]

bn the

(if of

the

ane

(8.3) 
$$c_{-r} = c_{r-1}$$
  $(r > 0)$ . The subray

$$(8.4) R = c_0 c_1 c_2 \cdot \cdot \cdot$$

of 7 thus starts as follows:

# (8. 5) 1221 2112 2112 1221 2112 1221 1221 2112: --.

Corresponding to an arbitrary block A, the block which consists of the symbols of A in inverse order will be denoted by A-. We note that

(8. 6') 
$$a_n = a_n^{-1}, \quad b_n = b_n^{-1}, \quad (n \text{ even})$$
  
(8. 6'')  $a_n = b_n^{-1}, \quad b_n = a_n^{-1}, \quad (n \text{ odd}).$ 

Relations (8.6) are clearly true when n = 0, and their truth in general follows inductively from the relations

$$a^{-1}_{m+1} = (a_m b_m)^{-1} = b_m^{-1} a_m^{-1},$$
  
 $b^{-1}_{m+1} = (b_m a_m)^{-1} = a_m^{-1} b_m^{-1}.$ 

From (8.6) we infer that the 2"-block of (8.1) whose final index is —1 8 = when n is even and when n is odd. Thus the 2\*\*?-block

whose initial index is — 2" ig dnd, when n is even and Bnd, when n is odd. Each block of 7' appears in such a 2"\*!-block for n sufficiently large. Since

$$a_{n+3} = a_n b_n b_n a_n b_n a_n a_n b_n,$$

each block of 7' appears in the subray R of (8.4). The recurrency indices of 7' (if they exist) are thus completely determined by this subray.

Let A be an arbitrary block of 1's and 2's. The block obtained from A by replacing 1 by 2 and 2 by 1 will be denoted by A'. An easy inductive proof shows that

$$(8.7) a'_n = b_n, b'_n = a_n.$$

of

The trajectories T' and T,. Let T' be a trajectory with an indexed representation (@) in which e; = c; for i= 0, and for 1 < 0 equals 1 or 2 according as ¢; 18 2 or 1 respectively. The 2"-block of 7' whose final index is —1 is m OF by according as nm is even or odd. The corresponding 2"-block of 7" is then @'n = bn or b'n = dn according as n is even or odd. We infer that each block of 7" has a copy in the subray R of (8.4). The recurrency indices of 7" (if they exist) are then completely determined by ?. Since this is also true of T we have proved the following lemma.

LemMaA 8.1. The recurrency indices of T and T', if they exist, are equal and are uniquely determined by the ray R in (8.4).

We introduce a trajectory Tn, n = 0, whose generating symbols are dn and b,, and which is obtained from T or T" according as n is even or odd, by replacing 1 by ad and 2 by bn. It follows from the relations (8.0), (8.3) and (8.6) that an expansion of the symbols a, and bn in T, into blocks of 1's and 2's will yield 7. Unless otherwise stated JT, shall be regarded as a trajectory in the symbols a, and by, unexpanded as blocks of 1's and 2's. For example dnb, will be regarded as a 2-block of Tn, or, if we choose, as a 2"\*? block of 7'.

We shall make use of the following properties of the ray F# of (8.4).

- (a). There are no more than two successwe 1's or 2's in R,
- (b). Hach 5-block of R contains the blocks 12 and 21.
- (c). Hach 5-block of R contains either the block 11 or else the block 22.

To establish (a) we note that each 3-block of R will be found in one of the expanded 2-blocks of 7'; that is, in one of the blocks

$$a_1b_1 = 1221,$$
  $a_1a_1 = 1212,$   $b_1a_1 = 2112,$   $b_1b_1 = 2121,$ 

and no more than two successive 1's or 2's appear in these blocks.

To verify (b) observe that a 5-block B which did not contain 12 would contain 21 in its first 3-block by virtue of (a). Its final 3-block would then be 111 contrary to (a). We infer that B contains 12, and similarly 21.

inc

ant fo

int th, is fa

the

th eve p( firs of firs

Th

in

To prove (c) we infer from (a) that there can be no more than two consecutive a,'s or b,'s in T,. In particular R cannot contain the block 12121 since R would then contain the block a,a,a, or 6,b,b, according as 12121 possessed an even or odd first index. Similarly R contains no block 21212, and (c) follows directly.

Statements (a), (b) and (c) are true if R is replaced by T or T" since each block in 7 or T"' appears in the subray R.

We continue with the following lemma.

LemMa 8. 2. The recurrency index p(n) of the trajectory T has the values

$$\rho(1) = 3, \quad \rho(2) = 9, \quad \rho(3) = 11.$$

That p(1) = 3 follows from (a). We continue by showing that p(2) S 9. To that end consider a 5-block B of 7';. The block B will contain the blocks

$$(8.8) a_1b_1 = 1221, b_1a_1 = 2112,$$

by virtue of (b) and either

$$(8.9) a_1 a_1 = 1212 or b_1 b_1 = 2121,$$

by virtue of (c). The only 2-blocks in T are 12, 21, 11 and 22. If B, denotes the block B expanded in terms of 1's and 2's, we see that each 2-block of 7 appears in By interior to By. Thus the end symbols of By can be deleted and the resulting block B', contains all 2-blocks of T. But any 9-block of 7 will contain some block of the nature of B', so that p(2) = 9.

That p(2) is not less than 9 follows upon considering the 9-block of 7 with initial index 10. This block has the form

12 1221 211,

and will contain no block 11, if the final 1 is removed. Thus p(2) = 9.

To show that p(3) = 11, recall that there are no more than two successive 1's or 2's in T so that the only 3-blocks are

$$(8.10)$$
 112, 122, 121, 211, 221, 212,

Consider the block B, of the preceding proof. It contains the blocks (8.8) and at least one of the blocks (8.9). It follows that B, contains each 3-block (8.10). But any 11-block of T will contain a By, so that p(3) = 11.

That p(3) = 11 follows upon noting that the 11-block of 7' with initial index 3 has the form

## 1 2112 2112 12,

and that removal of the final symbol from this block leaves no subblock of the form 212. Hence p(3) = 11, and the proof of the lemma is complete.

Let T'; be the trajectory obtained from 7" by grouping the symbols of 7" into 2-blocks with even first indices, regarding 7'; as generated by the blocks a,,b;. It is readily seen that 7', is formed from the blocks a, 6; exactly as T is formed from the symbols 1 and 2 respectively. We shall make use of this fact in proving the following lemma.

LemMMA 8.3. No two r-blocks of T(T') for which r = 4 are equal unless their first indices are equal mod 2.

It is sufficient to prove the lemma for the case 7 = 4. To that end observe that each 4-block of T7(T') as it stands is in some 6-block A of T(T') with even first index. Let A, be the 3-block of 7,(7',) determined by A. Since p(3) = 11, each 3-block of T,(T',) appears in the 11-block of 7,(7',) with first index 0. The lemma follows upon verifying its truth for the 22-block of T with first index 0. For each 4-block of 7 appears in this 22-block with a first index which is unchanged mod 2.

The following lemma is useful.

Lemma 8.4. If p(m-+1) exists and m= 2,

$$\rho(2m) \leq 2\rho(m+1) - 1.$$

We need only to show that each block B of T of length 2p(m-+1)—1 contains a copy of each 2m-block x of 7'. We distinguish two cases.

Case 1. The first index of x is even. Here x determines an m-block of I, and so appears in each expanded p(m)-block of T;. Hence x appears in each [2p(m) + 1]-block of T. Thus p(2m) exists and

$$2\rho(m)+1 \geqq \rho(2m).$$

But

1ce

ld en

n-2] 21 2,

Les

9,

$$\rho(m+1) \geqq \rho(m) + 1,$$

in accordance with Theorem 7.7%. Hence

$$2\rho(m+1)-1 \ge 2\rho(m)+1 \ge \rho(2m).$$

This completes the proof in Case 1.

di

H a

de

|

W la

0

Case 2. The first index of x is odd. Let c' and c" be respectively the elements of 7' which precede and follow the above block B. If B has an odd first index, c'B has an even first index and a length 2p(m + 1) and so contains a copy of each (m + 1)-block of 7. Hence c'B must contain a copy y of z. But the index of y is odd in accordance with Lemma 8. 3, so that y does not include c'. Hence z appears in B. If B has an even first index, Bc" contains a copy y of x. But the index of c" is odd, while the final index of z is even. Hence y does not include c" and lies in B.

The proof of the lemma is complete.

Since p(3) exists it follows from the lemma that p(4) exists, then p(6), p(10), etc. But if p(m) exists, p(m) exists for m <n. We conclude that p(n) exists for all n.

We come to a principal theorem.

THEOREM 8.1. For m= 2 the recurrency function p(m) of T' satisfies the relations (8. 11) p(2m) = 2p(m + 1) —1,

(8.11) 
$$\rho(2m) = 2\rho(m+1) - 1$$

(8.12) 
$$\rho(2m+1) = 2\rho(m+1).$$

Proof of (8.11). It will be sufficient to show that the equality prevails in Lemma 8.4. To that end let g be a minimax (m + 1)-covering in 7', as defined in §7. The length of g is p(m-+1), and the final (m + 1)-block of g appears only once in g. Let x be an arbitrary 2m-block of 7 of odd first index, and let y be an (m + 1)-block of 7, which when expanded contains 2. When m = 2, x appears only as an interior block of the expanded y in accordance with Lemma 8.3. Since a 2-block of T of even index is uniquely determined by either of its symbols we see that y is uniquely determined by z. It thus requires copies of all (m + 1)-blocks of T, to cover all 2m-blocks of 7 of odd index. In particular it will require a copy of the final (m + 1)-block of g. As a block of 7', g can then be shortened on the right by at most one symbol and, when expanded, still cover all 2m-blocks of 7. The equality accordingly holds in Lemma 8.4, and the proof of (8.11) is complete.

Proof of (8.12). Recall that p(2m + 1) exceeds p(2m). It follows then from (8.11) that

(8.13) 
$$\rho(2m+1) \ge 2\rho(m+1).$$

It remains to show that the equality prevails in (8.13). To that end let J be a 2p(m + 1)-block of 7, and let c' and c" be respectively the symbols preceding and following B. Let z be an arbitrary (2m-+1)-block of T. We distinguish between several cases:

Case 1. The index of c' is even, that of x odd.

Case 2. The index of c' is even, that of x even.

Case 3. The index of c' is odd.

the odd ins

not ins el),

); lat |

ls 1S

st

Case 1. The block w appears in some expanded (m-- 1)-block of 7). Hence x has a copy y in c'B, for the first 2p(m + 1)-block of c'B determines ap(m-+1)-block of 7;. But the index of y is odd so that y does not include c' and thus lies in B.

Case 2. Here c" has an odd index and the last 2p(m + 1)-block of Bc" determines a p(m-+ 1)-block of 7,. Hence x has a copy y in Be'. But the final index of y is even so that y les in B.

Case 3. In this case B determines a p(m + 1)-block of 7';, hence contains a copy of each (m-- 1)-block of 7, and accordingly a copy of z.

Thus a copy of x appears in B in all cases. The equality accordingly prevails in (8.13), and the proof of (8.12) is complete.

With the aid of the preceding theorem we can derive a general formula for p(n) when n= 3. To that end we first show that integers n = 3 can be represented in the form

$$(8.14) n = 2^r + p, (p = 2, 3, \dots, 2^r + 1),$$

where r= 0 and vr and p are uniquely determined by n. The smallest and largest values of » given by (8.14) for a fixed r are respectively

$$2^r + 2$$
,  $2^{r+1} + 1$ ,

and when r is replaced by r + 1 the smallest value of n is

$$2^{r+1} + 2$$
.

Thus as r ranges over the values 0,1,2,- - - and p over the corresponding values listed in (8.14), n takes on each of the integers 3,4,- - - once and only once. We continue with the proof of the following theorem.

THEOREM 8.2. For values of n of the form (8.14) the recurrency function p(n) of T has the value

(8.15) 
$$\rho(n) = 10 \cdot 2^r + p - 1.$$

When + = 0 in (8.14) p=2 and n=3. We have seen that p(3) = 11,

so that (8.15) holds when n=3. When r=1, we see that p=2 and 3 while n=4 and 5 respectively in (8.14). Relation (8.15) affirms that  $\rho(4)=21$  and  $\rho(5)=22$ , and these values are correct as follows from (8.11) and (8.12) respectively upon setting m=2. We proceed inductively assuming that (8.15) holds for a fixed r and the related values of p, and seek to prove that

T

no

ta

ρ(

in

W

W

(8

aı

0

ir

as

a

F

V

(8.16) 
$$\rho(\mu) = 10 \cdot 2^{r+1} + q - 1$$

where

(8.17) 
$$\mu = 2^{r+1} + q \qquad (q = 2, \dots, 2^{r+1} + 1).$$

We distinguish between the cases where q is even and q is odd.

Case 1. q even. Here q has the form 2s and

$$\mu = 2(2^r + s)$$
.

Upon setting  $m = 2^r + s$  in (8.11) we find that

(8.18) 
$$\rho(\mu) = 2\rho(2^r + s + 1) - 1.$$

Upon referring to (8.17) we see that s+1 ranges over the values

$$(8.19) 2, 3, \cdots, 2^r + 1.$$

When  $n = 2^r + s + 1$ , p = s + 1 in (8.14) and the range (8.19) is also the range prescribed in (8.14). We can accordingly use our inductive hypothesis to infer that

(8.20) 
$$\rho(2^r + s + 1) = 10 \cdot 2^r + p - 1 = 10 \cdot 2^r + s.$$

Upon returning to (8.18) we conclude that

$$\rho(\mu) = 2(10 \cdot 2^r + s) - 1 = 10 \cdot 2^{r+1} + q - 1.$$

Relation (8.16) thus holds when q is even.

Case 2. q odd. Let q and  $\mu$  be values of q and  $\mu$  given by (8.17) with q odd. Corresponding to q and  $\mu$  there exists a pair of even integers  $q_1$ ,  $\mu_1$  again satisfying (8.17) with  $\mu_1 = 2m$  and

$$q = q_1 + 1, \quad \mu = 2m + 1.$$

Upon using the result established under Case 1,

$$\rho(\mu_1) = \rho(2m) = 10 \cdot 2^{r+1} + q_1 - 1.$$

But

$$\rho(2m+1) = \rho(2m) + 1$$

by virtue of (8.11) and (8.12), so that in Case 2

$$\rho(\mu) = 10 \cdot 2^{r+1} + q_1 = 10 \cdot 2^{r+1} + q - 1.$$

Thus (8.16) holds in Case 2, and the proof of the theorem is complete.

This explicit determination of p(n) is the first such determination for a non-periodic, recurrent trajectory.

The manner in which p(n) varies with n is illustrated by the following table :

m==1,2, 8, 4, 5, 6, 7%, 8, 9, 10, 11, 12, 18, 14, 15, 16, 17, 18, p(n) = 3, 9, 11, 21, 22, 41, 42, 43, 44, 81, 82, 83, 84, 85, 86, 87, 88, 161, where the groups underlined are related in an obvious manner. For a given r in (8.14) the smallest and largest values of p(n) are respectively

$$10 \cdot 2^r + 1$$
,  $11 \cdot 2^r$ 

We see that for a fixed r,

$$10 > \frac{10 \cdot 2^r + 1}{2^r + 2} \ge \frac{\rho(n)}{n} = \frac{10 \cdot 2^r + p - 1}{2^r + p} \ge \frac{11 \cdot 2^r}{2^{r+1} + 1}.$$

We are thus led to the following theorem.

THEOREM 8.3. If p(n) 1s the recurrency function of T,

(8.21) 
$$\lim_{n \to \infty} \inf \frac{\rho(n)}{n} = \frac{11}{2}, \qquad \lim_{n \to \infty} \sup \frac{\rho(n)}{n} = 10,$$

and 10 and 11/2 are the limits respectiely of p(n) /n for sequences of values of n given by

$$n = 2^r + 2, \qquad n = 2^{r+1} + 1, \qquad (r = 0, 1, \cdots).$$

If e is a prescribed positive constant and r is a sufficiently large positive integer, the ratios

$$\frac{\rho(n)}{n} = \frac{10 \cdot 2^r + p - 1}{2^r + p} \qquad (p = 2, 3, \dots, 2^r + 1)$$

assume values within e of each value k& between the limits (8.21). There accordingly exists a subsequence of values of n for which

$$\lim_{n \to \infty} \frac{\rho(n)}{n} = k.$$

For all values of n, p(n) < 10n, while for each positive e and sufficiently large Values of n, 2p(n) > (11—e)n.

That the trajectory 7' is not periodic follows from Theorem 7. 6.

In § 4 a trajectory has been defined as almost periodic if it admits a

relatively dense set of e-translations for any positive «. We show that a recurrent trajectory is not necessarily almost periodic by proving that the Morse recurrent trajectory admits only the trivial e-translation if «< 1/4. To that end we first prove two lemmas.

th

a

ex

ot

it

tr

W

Lemma 8.5. If: 1s a sequence of the numbers 0 or 1, and p and x are integers, x > 0, then

$$\lim_{n\to\infty} \sup_{i\to\infty} \frac{1}{2n+1} \sum_{i=-n}^{n} \delta_{i} = \lim_{n\to\infty} \sup_{n\to\infty} \frac{1}{2n+1} \sum_{i=-n}^{n+p} \delta_{i} = \lim_{m\to\infty} \sup_{i\to\infty} \frac{1}{2\kappa m+1} \sum_{i=-\kappa m}^{\kappa m} \delta_{i}.$$
The first equality follows at once from the relationship

$$\lim_{n\to\infty} \left| \frac{1}{2n+1} \sum_{i=-n}^{n} \delta_{i} - \frac{1}{2n+1} \sum_{i=-n}^{n+p} \delta_{i} \right| \leq \lim_{n\to\infty} \frac{p}{2n+1} = 0.$$

As to the second, let n=«m+r,0=r<k«. Then

$$\frac{1}{2n+1} \sum_{i=-n}^{n} \delta_{i} = \frac{1}{2n+1} \sum_{i=-\kappa m}^{\kappa m} \delta_{i} + \frac{1}{2n+1} \sum_{i=-\kappa m-r}^{-\kappa m-1} \delta_{i} + \frac{1}{2n+1} \sum_{i=\kappa m+1}^{\kappa m+r} \delta_{i},$$

where the last two sums are not present if r 0. Each of these last two sums approaches 0 as n becomes infinite. It follows that

$$\lim_{n\to\infty} \sup_{n\to\infty} \frac{1}{2n+1} \sum_{i=-n}^{n} \delta_{i} = \lim_{n\to\infty} \sup_{n\to\infty} \frac{1}{2n+1} \sum_{i=-\kappa m}^{\kappa m} \delta_{i}$$

$$= \lim_{n\to\infty} \sup_{n\to\infty} \frac{2\kappa m+1}{2n+1} \cdot \frac{1}{2\kappa m+1} \sum_{i=-\kappa m}^{\kappa m} \delta_{i} = \lim_{m\to\infty} \sup_{n\to\infty} \frac{1}{2\kappa m+1} \sum_{i=-\kappa m}^{\kappa m} \delta_{i}$$

The proof of the lemma is complete.

We recall that 7, is the trajectory with generating symbols a, and b, obtained from T' or 7', according as n is even or odd, by replacing 1 by a, and 2 by b, and that an expansion of the symbols a, and b, in T,, into blocks of 1's and 2's will yield 7.

Lemma 8.6. If r= 2?q, p= 0, and (c) and (d) are I-trajectories representing T and T>, respectwely,

$$[D_r(c), (c)] = [D_q(d), (d)].$$

It follows from Lemma 4. 1 that the value of [D,(c), (c)] is independent of the particular indexed representation (c) of 7' which we use. We shall find it convenient to take (c) as the J-trajectory (8.1). Then D,(c) is an / trajectory (c') in which c'; =c;\_,. Similarly we can suppose that in (4), d; in expanded form is given by

$$d_i = c_{i_2}{}^{p} \cdot \cdot \cdot c_{(i+1)_2}{}^{p}_{-1},$$

for (d) is then an indexed representation of Ty. Since r= 2?q, Dg(d) has the form (d') where = = Ci2"-r\* \* \* Ccis1)2?-r-1, in expanded form.

Since d; and d'; are either a, or bp, it follows from (8.7%) that in their expanded form, d; and d'; are either identical, or one is obtained from the other by replacing 1 by 2 and 2 by 1. If we set

$$\{d'_i - d_i\} = \sum_{j=1}^{(i+1)2^p-1} |c'_j - c_j|,$$

it follows that

ns

|

hat

und

$$\{d'_i - d_i\} = 2^p \mid d'_i - d_i \mid.$$

With the aid of Lemma 8. 5, we then see that

$$\begin{split} [D_r(c),(c)] &= \lim_{n \to \infty} \sup_{n \to \infty} \frac{1}{2n+1} \sum_{i=-n}^n |c'_i - c_i| \\ &= \lim_{m \to \infty} \sup_{n \to \infty} \frac{1}{2 \cdot 2^p m + 1} \sum_{i=-m2^p}^{m2^p} |c'_i - c_i| \\ &= \lim_{m \to \infty} \sup_{n \to \infty} \frac{1}{2^{p+1} m + 1} \sum_{i=-m2^p}^{m2^p + 2^p - 1} |c'_i - c_i| \\ &= \lim_{m \to \infty} \sup_{n \to \infty} \frac{1}{2^{p+1} m + 1} \sum_{i=-m}^{m} \{d'_i - d_i\} \\ &= \lim_{m \to \infty} \sup_{n \to \infty} \frac{2^p}{2^{p+1} m + 1} \sum_{i=-m}^{m} |d'_i - d_i| \\ &= \lim_{m \to \infty} \sup_{n \to \infty} \frac{1}{2m+1} \sum_{i=-m}^{m} |d'_i - d_i| = [D_r(d), (d)]. \end{split}$$

The proof of the lemma is complete.

We come to the proof of the desired theorem.

THEOREM 8.4. The Morse recurrent trajectory admits only the trivial translation 0 if « << 1/4.

It is sufficient to show that

$$[D_r(c), (c)] \ge \frac{1}{4}, \qquad r \ne 0,$$

where (c) is again the indexed representation (8.1) of the Morse recurrent trajectory.

Case 1. r odd. Let

$$\sigma_n = \sum_{i=n}^{n+8} |c'_i - c_i| = \sum_{i=n}^{n+8} |c_{i-r} - c_i|.$$

Since r ig odd, the first indices Of Cn-r€n-rs1€n-rs2Cn-r+g3 ANA Cn€ny1Cns2Cnsg ae not

congruent mod 2. It follows from Lemma 8. 3 that these two 4-blocks cannot be similar, so that o, = 1. Applying Lemma 8. 5, we find that

p a 0

p ' d

u

t] d

b

$$[D_r(c), (c)] = \lim_{n \to \infty} \sup_{n \to \infty} \frac{1}{2n+1} \sum_{i=-n}^{n} |c'_i - c_i|$$

$$= \lim_{n \to \infty} \sup_{n \to \infty} \frac{1}{8n+1} \sum_{i=-4n}^{4n+3} |c'_i - c_i|$$

$$= \lim_{n \to \infty} \sup_{n \to \infty} \frac{1}{8n+1} \sum_{i=-n}^{n} \sigma_{4i}.$$

Since on = 1, it follows that } ou, = 2n+- 1, and hence i=-n n d

$$(8.23) \quad [D_r(c), (c)] = \lim_{n \to \infty} \sup_{n \to \infty} \frac{1}{8n+1} \sum_{i=-n}^n \sigma_{4i} \ge \lim_{n \to \infty} \frac{2n+1}{8n+1} = \frac{1}{4}.$$

We have proved (8. 22) when r is odd.

Let (€) be the I-trajectory obtained from (c) by replacing Cn, n < 0, by 1 if ¢, is 2, and by 2 if c, is 1. Then (é) is an indexed representation of the trajectory T'. Since Lemma 8. 3 holds for T', as well as 7', a proof similar to that given for (c) yields the relation

$$(8.24) \lceil D_r(\bar{c}), (\bar{c}) \rceil \geqq \frac{1}{4}, r \text{ odd.}$$

Case 2. reven. Since r~ 0, r = 2?q, where g is odd. From Lemma 8. 6,

$$[D_r(c), (c)] = [D_q(d), (d)].$$

The symbols of (d) are a» and by, and if in (d) we set a> —1, bp = 2, we obtain (c) or (é) according as p is even or odd. Since q is odd, (8. 23) or (8. 24) applied to the right side of (8.25) yields

$$[D_q(d), (d)] \ge \frac{1}{4}.$$

Combining this inequality with (8.25) we conclude that

$$[D_r(c),(c)] \ge \frac{1}{4},$$
 r even.

The proof of the theorem is complete.

The following corollary is an immediate consequence of the preceding theorem.

Corottary. The Morse recurrent trajectory is not almost periodic. | i 5

> Upon distinguishing recurrent trajectories according to whether they are almost periodic or not, we can state that recurrent trajectories of the type of

Morse are the only ones so far defined which are not almost periodic. In particular, the recurrent trajectories defined by Birkhoff ([4], p. 22) are almost periodic. The proof of this and the further development of the theory of almost periodic trajectories will be given in a later paper by the authors.

9. The derivation of recurrent trajectories. Having exhibited a nonperiodic recurrent trajectory 7', we shall describe four methods of deriving a recurrent trajectory from 7', termed respectively derivation by projection, reduction, association and substitution. We also introduce a general method of derivation which includes each of the preceding. If the given trajectory consists exclusively of the free symbols « and £, these derived trajectories will all be admissible. In general they may or may not be admissible. If the given trajectory 7 is recurrent, the derived trajectories will be recurrent although usually differing in high degree from 7. We suppose that 7' has an indexed representation (c) in terms of generating symbols ,- ° -, dp.

Projection. The trajectory obtained from (c) by omitting a, whenever it occurs in (c) will be said to be the k-th projection of (c).

Reduction. If the generating symbols consist of a finite set of integers, the trajectory obtained by reducing the elements c; mod p will be said to be derived by reduction mod p.

Association. Let m be a positive integer at least 2, and let B, be the m-block of (c) whose first index isi. There is at most a finite set of different blocks B;. We introduce the J-trajectory

$$(B) \cdot \cdot \cdot B_{-1}B_0B_1 \cdot \cdot \cdot ,$$

not

he

regarding the blocks B; as the generating symbols.

Substitution. Let A,,: -,Ap be s-blocks of the generating symbols, s>0. The trajectory (c\*) of a;'s obtained by replacing a; in (c) by Ay and expanding will be said to be derived from (c) by block substitution.

Generalized substitution. Let i'm be a fixed set of integers, positive, negative, or zero. Let be a single-valued function (either numerical or symbolic) of its arguments 2; as each 2; ranges over the set (4,,°- \*,day) of generators of (c). We include the convention that a null set may be one of the symbolic values of ¢. We introduce the symbols

$$E_{i} = \phi[c_{i+r_{1}}, c_{i+r_{2}}, \cdots, c_{i+r_{m}}],$$

and thereby define an J-trajectory (#). The number of different symbols £, is finite. We add the convention that a null set H; is to be dropped from the trajectory (#). Derivation by generalized substitution includes all of the preceding types of derivation. We shall illustrate this fact for the case of derivation by association. Derivation by association is obtained if we set | (9.

Mo

(k spe

(9

wh R'

(n fin

(9

TI

$$\phi(x_1,\cdots,x_m)=(x_1,\cdots,x_m),$$

and understand that

$$(r_1, \dots, r_m) = (0, 1, \dots, m-1).$$

The symbol F; reduces to the block

$$B_i = c_i c_{i+1} \cdot \cdot \cdot c_{i+m-1},$$

as in the case of derivation by association.

We shall illustrate these processes further by deriving two recurrent trajectories from the trajectory 7 of the preceding section. We shall use the method of association letting m = 2. The generating symbols are the 2-blocks of T, namely 11, 12, 22, 21. We shall denote these blocks respectively by 1, 2, 3, 4 and write a few terms of the resulting trajectory. The symbols with indices 1 = 0 written above the corresponding symbols of 7 begin as follows:

# 2342412341242342412 12212112211212212112.

Upon reducing the first of these trajectories mod 2 we obtain a trajectory which contains

#### 0100010101000100010.

This trajectory is distinct from 7' since it has sequences of three equal symbols. These new trajectories are recurrent as we shall see.

A trajectory T' derived from a recurrent trajectory 7 by projection or reduction is clearly recurrent. The trajectory 7' may however be periodic when 7' is non-periodic. The facts for the case of derivation by association are otherwise, as the following theorem shows.

THEorEM 9.1. If (c') is a recurrent I-trajectory derwed from a recurrent I-trajectory (c) by association in r-blocks, and R'(n) and R(n) are the recurrency functions of (c') and (c) respectively, then

(9.1) R'(n) = R(n+r—1)—r+1.

Moreover (c') is periodic if and only if (c) is periodic.

A block [& +-1,4-+ n] of (c') is determined by the (n + 7— 1)-block (k+1,4-+ of (c) and conversely. We term these blocks corresponding. Hach (n+ 1\*—1)-block of (c) appears in each R(n + r—1) block H of (c). But H corresponds in the above sense to a block (c') of length

$$(9.2) R(n+r-1)-(r-1),$$

while an (nm + 7 — 1)-block of (c) corresponds to an n-block of (c'). Hence R'(n) is at most the integer (9. 2).

To show that R'(n) is at least the integer (9.1), let H be a minimax (n+ \*—1)-covering in (c), that is an R(n-+17—1)-block of (c) whose final (n + 7—1)-block appears just once in H. Let K be the block of (c') corresponding to H. The final n-block of K corresponds to the final (n +- r—1) block of H and appears just once in K, so that R'(n) is at least the integer (9.1), and the proof of (9.1) is complete.

If (c) is non-periodic, R(n) > 2n in accordance with Theorem 7%. 5. It follows then from (9.1) that

$$R'(n) > 2n + r - 1.$$

The I-trajectory (c') is accordingly non-periodic, and the proof of the theorem is complete.

The preceding theorem leads to the following extension of Theorem 7. 5.

THEOREM 9.2. If P(r) is the number of different r-blocks in a recurrent non-pertodic I-trajectory (c), then form =r,

$$(9.3) R(m) \ge 2m + P(r) - r.$$

Let (c') be derived from (c¢) by association in r-blocks. If R'(n) is the recurrency function of (c'), it follows from Theorem 7. 5 that

$$R'(n) \ge 2n + P(r) - 1.$$

But from the preceding theorem we then see that

$$R(n+r-1)-r+1=R'(n) \ge 2n+P(r)-1,$$

from which (9.3) follows upon setting m = n+ r—1.

Before coming to the next theorem we shall need the following definition.

ry

=

rahe ks by th

the the e of

A definition. Let there be given a finite set S of qg-blocks B,,- - -,B, of a set of generating symbols. Let nm be a positive integer less than q. A least integer r(n) Sq (if such exists) such that each n-block appearing in a block of the set S appears in each r(n)-subblock of each of the blocks B; will be called the n-th recurrency index of the set S. For example, let the blocks B; be the blocks

$$(9.4) B_1 = 1221, B_2 = 2112, B_3 = 1212, B_4 = 2121.$$

These blocks have a recurrency index r(1) = 3. The recurrency index does not exist.

> tl in

la tl

se P re

of

ine

2 ) Ri

The following theorem concerns the /-trajectory (c\*) derived from the [-trajectory (c) by substitution. The /-trajectory (c\*) is formed as described above by substituting the respective s-blocks A; for the generating symbols a; appearing in (c). These blocks A; are then expanded to form the I-trajectory (c\*) of the symbols a;. We shall apply the preceding definition of the recurrency index of a set of blocks to the set 8 of 2s-blocks A;A;. Each m-block of (c\*) for which ms + 1 lies in one of these 2s-blocks of (c\*) so that in the case where the set 9 has a recurrency index r(m) = s + 1 it is clear that the recurrency index R\*(m) of (c\*) exists and is at most r(m). This is affirmed in part (a) of the theorem. Part (b) conditions K\*(n) on the lower side instead of on the upper side. This theorem is useful in the following section.

THEOREM 9.3. Let (c\*) be an I-trajectory derwed from an I-trajectory (c) by substitution as described above.

(a) If the set of 2s-blocks A,A; of (c\*) has an m-th recurrency index r(m) Ss-+1, then (9. 5) R\*(m) Sr(m).

(b) If some block A; appears r times consecutively in (c\*) with r >1, and if (c\*) does not have the period s, then

$$(9.6) R^*(s+1) > sr,$$

or else R\*¥\*(s-+ 1) fatls to exist. | be

> Statement (a) has already been proved. We therefore turn to the proof of (b).

H un

It is assumed that the block B = A;- - - Aj, of length sr, appears in (c\*). Since the length of A; is s, any (s + 1)-block of B has equal terminal elements.

If R\*(s-+ 1) exists and R\*(s-+ 1) Ssr, every (s+ 1)-block of (c\*) has a copy in B. Thus every (s+ 1)-block of (c\*) has equal terminal elements and (c\*) has the period s, contrary to hypothesis.

The proof of the theorem is complete.

p \ a ]

)

} t

The following theorem has a special interest in view of the mode of formation of the Morse recurrent trajectory. The trajectory H thereby affirmed to exist is not necessarily admissible. It will be admissible if the only symbols employed are « and

THEOREM 9.4. Corresponding to an arbitrary recurrent ray

$$R = a_0 a_1 a_2 \cdot \cdot \cdot ,$$

there exists a recurrent trajectory H with R as subray and with the recurrency indices of R. The trajectory H is in general not uniquely determined by R.

Let B, be the initial r-block of R, r= 1,2,---. The block B, appears later in immediately preceded by some 1-block A,. Of the blocks Ay, there exists an infinite subset S, with last symbol in common. We take a\_, as this last symbol. Of the blocks of S, there exists an infinite subset S. with the second from the last symbol in common. We take a\_, as this common symbol. Proceeding in this way we define sets S;,S4,- - - and symbols a\_3, a\_4,° °° respectively. That the resulting trajectory H is recurrent and has the same recurrency indices as #2 follows from the fact that each block of H appears in R.

That H is not uniquely determined is shown by the trajectories 7' and 7" of §8 which have the recurrent ray R of (8.4) as a common subray.

10. Deferred recurrence. In this section we shall exhibit a recurrent trajectory H for which R(n) exceeds a prescribed function f(n) for infinitely many values of n but which is such that the limit inferior of R(n)/n is finite. That a recurrent trajectory exists for which k(n) exceeds a prescribed function f(n) for all values of n has already been shown by Robbins ([1], Theorem 2). Our example shows the possibility of extreme variability in the indices R(n). The trajectories / here defined form an extended class of which the trajectory T' of § 8 is a member.

The generating symbols shall be the free symbols # and B. Let 19,71,° ° be an arbitrary set of positive integers. We shall make use of powers of blocks, understanding that these powers are to be formally expanded. Set

$$A_0 = \alpha,$$
  $B_0 = \beta,$   $A_1 = A_0^{r_0} B_0^{r_0},$   $B_1 = B_0^{r_0} A_0^{r_0},$   $A_{n+1} = A_n^{r_n} B_n^{r_n},$   $B_{n+1} = B_n^{r_n} A_n^{r_n}.$ 

Let s, be the length of A, and B,. Observe that

$$(10.1) s_{n+1} = 2s_n r_n.$$

Let (c) be an I-trajectory such that the initial sn-block of the ray ¢o¢,c.° - is A, for each n. This definition is self consistent since A,»\_; is an initial block of Ay. We further set

T

a

a

(.

(1

M

p(

$$(10.2) c_{-m-1} = c_m (m = 0, 1, \cdots).$$

Proceeding inductively we see that

$$A_n^{-1} = A_n,$$
  $B_n^{-1} = B_n,$  (n even)  
 $A_n^{-1} = B_n,$   $B_n^{-1} = A_n,$  (n odd).

Hence the sn-block with final index —1 is An when n is even and B, when n is odd. If the symbols of (c) are grouped into s,-blocks with first indices = 0 mod s;, one obtains an J-trajectory H, with generating symbols A, and B,.

If the integers 7; are all 1 and «1, B=2, (c) yields the recurrent trajectory T of § 8. We shall make use of the recurrency function p(n) of 7. The trajectory defined by (c) will be denoted by #. It is uniquely determined by the symbols and and the integers

THEOREM 10.1. The trajectory E is recurrent and non-pertodic with a recurrency function R\*(n) such that

$$(10.3) s_{n+1} \le R^*(s_n+1) \le 2s_{n+3}.$$

Let B be an arbitrary (s, + 1)-block of #. The block B appears in some expanded 2-block of #,. But each such 2-block of #, appears in both Ans; and Bnsg as is easily seen. The latter two blocks are sn,s-blocks of H and one of them at least is in each 2sn,3-block of #. Hence the right-hand condition in (10.3) is valid. It follows that # is recurrent.

The left condition in (10.3) follows from (b) in Theorem 9.3. For the block A» appears 27, consecutive times in #. Moreover FZ does not have the period s, since # contains the block A,B, and By is different from An. From (9.6) we then find that

$$R^*(s_n+1) \ge 2r_n s_n = s_{n+1},$$

and the proof of (10.3) is complete. Moreover we see that

$$R^*(s_n+1) \ge 2s_n$$

and it follows from Theorem 7. 6 that # cannot be periodic.

Jf ts an arbitrary positive integral function, it is possible to choose the r,'s or any subset of the ry's so that for corresponding values of n,

$$(10.4) R^*(s_n+1) > f(s_n+1).$$

Recall that sy.; = 28,1'n. In order that (10.4) may hold we have merely to take 7, so large that

$$s_{n+1} > f(s_n + 1)$$

and (10.4) will follow from (10.3).

|

We continue with the following theorem.

THEOREM 10.2. If the sequence of integers r; used in defining E contains arbitrarily long blocks of 1's,

(10.5) 
$$\lim_{n \to \infty} \inf \frac{R^*(n)}{n} \leq \frac{11}{2}.$$

If p(m) is the recurrency function of the trajectory T of § 8, there exists a sequence of integers m; becoming infinite with 7 and such that

a sequence of integers 
$$m_i$$
 becoming infinite with  $i$ .

(10.6) 
$$\lim_{i \to \infty} \inf \frac{\rho(m_i)}{m_i} = \frac{11}{2}.$$

We suppose integers m; so chosen. The sequence of integers 7; contains arbitrarily long blocks of 1's. It follows that there exists a sequence of positive integers

$$(10.7) h_1 < k_1 < h_2 < k_2 < \cdots,$$

such that for each 7,

such that for each 
$$i$$
,
$$(10.8) r_{h_i} = r_{h_{i+1}} = \cdots = r_{k_i} = 1.$$

Moreover these integers can be chosen so that

$$\mu_i = k_i - h_i > \rho(m_i).$$

We shall prove the following statement.

(a). The m,-th recurrency index of Ey, is at most the recurrency indes p(m;).

The trajectory 4, is generated from the blocks An,, Bi, These blocks combine to form the blocks Ax,, Bz, in exactly the way in which the symbols land 2 combine to form the blocks ay, and by, of the Morse trajectory T. In Fy, the blocks

|

$$(10.9) A_{k_i}B_{k_i}, A_{k_i}A_{k_i}, B_{k_i}A_{k_i}, B_{k_i}B_{k_i}$$

regarded as blocks of the symbols Aj, and Bn,, accordingly have an mj,-th recurrency index p(m;). For

$$\rho(m_i) < k_i - h_i < 2^{k_i - h_i} = 2^{\mu_i}$$

and 2"¢ is the length of the blocks A,, and By, regarded as blocks of the symbols An,, Bn,. It follows from (a) of Theorem 9. 3 that Hy, has an m,-th recurrency index at most p(m,), and the proof of («) is complete.

We now regard £ as derived from Ex, by expansion of the blocks An, and Bn, of Hy, into blocks of @'s and f's. Set

$$(10.10) n_i = s_{h_i}(m_i - 1).$$

An arbitrary n-block of # is found in some expanded m,-block of Hn,, and hence in each expanded p(m;)-block of and finally in each + sa, block of #. Hence

(10.11) 
$$R(n_i) \leq s_{h_i}[\rho(m_i) + 1].$$

It follows from (10.10), (10.11) and (10.6) that

$$\lim_{i\to\infty}\inf \frac{R(n_i)}{n_i} \leq \lim_{i\to\infty}\inf \frac{\rho(m_i)+1}{m_i-1} = \frac{11}{2}$$

and the proof of the theorem is complete.

The preceding theorems and corollary combine to give use the following.

wil

wh :

is

W

ft

be th M

ca ex sr

we

pos

Fu

\$(1 is j Ole

THEOREM 10.3. If f(n) is an arbitrary positive integral function of 1, then for suitable choices of the integers r; defining E, the recurrency function R\*(n) of E exceeds f(n) for infinitely many values of n while

$$\lim_{n\to\infty}\inf \frac{R^*(n)}{n} \leq \frac{11}{2}.$$

11. Transitive rays and their ergodic functions. We shall concern ourselves with rays of the form

Col1C2°

Such a ray will be termed transitive if it contains a copy of each admissible subblock. Transitive rays exist. If A,, A2,--- is an enumeration of admissible blocks, the ray

$$X = A_1 e_1 A_2 e_2 \cdot \cdot \cdot$$

! )

is admissible provided the symbols e; are successively chosen in a suitable way. The ray X is clearly transitive. Let R be an arbitrary ray and let n be a positive integer. Suppose an initial r-block B of R contains each admissible n-block while no initial subblock of B has this property. The integer r will then be termed the n-th transitivity index o(n) of R. If R is transitive, the n-th transitivity index of F# exists for each value of n and will be termed the ergodic function p(n) of R.

lg

d

A block H(n) of minimum length containing each admissible n-block will be termed a minimum n-covering. The length 0(n) of H(n) will be termed the n-th covering index. In the case where the generating symbols are all free, Martin [1] has shown that for each n there exists a minimum n-covering in which no n-block is repeated. We shall presently extend Martin's result to the case where successive inverses are prohibited. We are concerned here with the existence of transitive rays whose ergodic function is in some sense relatively small. Noting that each ergodic function (nm) satisfies the condition

$$\phi(n) \ge \theta(n)$$
,

we are led to the question, does there exist a transitive ray such that \$(n) = 6(n) for each n? The answer is no, in general, as we shall see.

We begin with the case where there are just two generating symbols, namely the free symbols « and 8. In this case it follows from Martin's theorem that

$$\theta(n) = 2^n + n - 1.$$

The only minimum 1-coverings are #8 and Ba. The only minimum 2-covering which starts with «8 is aBBaa. If we wish a minimum 3-covering which starts with this 5-block we may continue with 8 or a, but we must then continue with a8 or BaB respectively, thereby obtaining the blocks

$$(\alpha\beta\beta\alpha\alpha)\beta\alpha\beta,$$
  $(\alpha\beta\beta\alpha\alpha)\alpha\beta\alpha\beta.$ 

Further continuation subject to the condition that no 3-block repeats is impossible. Since 0(3) — 10, there exists no transitive ray for which

$$\phi(n) = \theta(n) \qquad (n = 1, 2, 3).$$

It is conceivable that there might exist a transitive ray for which ¢(n) = 6(n) for all values of n exceeding some fixed integer m. That this is impossible is shown by the following previously unpublished theorem of R. Oldenburger.

THEOREM 11.1. If the generating symbols reduce to two free symbols a and B there exists no transitwe ray whose ergodic function ¢(n) equals the covering index 0(n) for two successive values of n > 1.

The proof as given by Oldenburger is essentially as follows.

We assume the theorem false. There then exists a minimum n-covering H{n), n> 2, which starts with a minimum (n—1)-covering H(n—1), No n-block repeats in H(n), nor (n—1)-block in H(n—1). We shall arrive at a contradiction.

Since « and f can be interchanged throughout it is no essential restriction to assume that in H(m—1) the (n—1)-block 8" occurs before «"\*. We shall then show that H(m—1) has the form

(11.1) 
$$H(n-1) = [\beta^{n-1}\alpha \cdot \cdot \cdot \beta\alpha^{n-1}],$$

and that H(n) has the form

(11.2) 
$$H(n) = H(n-1)[\alpha\beta \cdots \alpha\beta^n].$$

The block of H(n) which remains when H(n — 1) is removed will be denoted by J. To establish the correctness of the representations (11.1) and (11.2) one reasons as follows.

The block «" appears in H(n). It cannot appear wholly in H(n—1), for this would imply repetition of «"\* in H(n—1), and thus Ba" appears in H(n). Since precedes in H(n—1), Ba" appears in H(n—1). Since Ba"-! appears just once in H(n), it must appear as the initial n-block of Ba", and since this latter block is not wholly in H(n —1), H(n —1) ends with Ba" and J begins with «. This « is of course followed by £.

The block 8" is in H(n) and not wholly in H(n—1). Since J begins with a, 8" must appear wholly in J, and hence #8"! and «§" appear in J. It follows that 8"-!, which appears in H(n—1), must appear at the left of H(n—1) ; otherwise it would be preceded by a, and #8"! would appear twice in H(n). Hence H(n—1) begins with 8". If J does not end with pf', Ba appears in J, and B"-« appears both in J and H(n—1). Hence J ends with a" and the representations (11.1) and (11.2) are correct.

We now make use of the assumption that n > 2. Then n— 2 > 0 and a8" occurs in H(n—1). This block cannot be followed by £ without repetition of B"\* in H(n—1). Hence a@"-\*a appears in H(n—1). But B"-a already appears at the beginning of H(n—1). Hence H(m) cannot start with a minimum (n—1)-covering, and the proof of the theorem Is complete.

We turn to the case where the only condition on the generating symbols is the restriction of inverses. This is the simplest case of strict dynamical significance. It arises in the case of surfaces of negative curvature with boundaries. Cf. Morse [1]. In this case one has a set of generating symbols of the form

$$(11.3) a_1, \cdots, a_p; a_1^{-1}, \cdots, a_p^{-1} (p > 1),$$

the

ng

all

on Ne

)

); in

ak 1g

f

( t

if

ols

with the restriction that successive symbols shall not be inverses. We shall prove the following theorem by suitably modifying Martin's proof.

THEOREM 11.2. Lor generating symbols of the form (11.3), subject to no condition beyond the restriction of imverses, there exists a minimum r-covering in which no r-block repeats.

The following rule for the formation of a minimum r-covering H (7) was first given by Martin for the case of free generating symbols ¢,,: - -,¢n. Start with c,""\* and continue successively adjoining the generating symbol of highest index consistent with the condition that no r-block be repeated. This will lead to a minimum r-covering in the case of free symbols c;. For the case of inverses we adjoin the condition that successive symbols shall not be inverses. With this condition added the process will not always lead to a minimum r-covering. We are able however to prove the following lemma.

Lemma 11.1. A necessary and sufficient condition that the application of the Martin rule, subject to the restriction of inverses, shall lead to a mintmum r-covering is that c, and C» shall not be inverses in the set ¢,,° - +, Cn of generating symbols.

Let M, be the block of maximum length obtained by applying the Martin tule subject to the restriction of inverses. If A is any admissible (r—1) block, the r-blocks

$$(11.4) Ac_n, \cdots, Ac_1$$

appear in M,, if at all, in the order written. One of the blocks (11.4) is inadmissible since the last symbol in A cannot be followed by its inverse. If Ac, is in M,, all other admissible blocks in (11.4) are in M,. If Ac, is not admissible, Ac. is admissible and is in M, only if all of its predecessors in (11.4) are in M,. We set = We continue with a proof of (a) and (b).

(a). The block M, ends with FE. If M, ended with an (7 —1)-block ASF, M, could not begin with A, since M, begins with #. A would then M, with c, (or c, if Ac, is inadmissible), contrary to the hypothesis that WV, ends with A. Hence M, ends with Z. appear in M, at most n — 1 times; otherwise some one of the n — 1 admissible blocks c,A would appear twice. Following A's last appearance we can continue

(b). The block M, ends with Ec,. Suppose M, ends with an r-block BALc,. Set B= bE in accordance with (a). We are supposing that b + ¢,. The block # appears n times in M,; otherwise M, could be continued. Hence Ec, appears in M, but not at the end. But He, cannot be continued in accordance with the Martin rule. From this contradiction we infer the truth of (b).

H

is

H

a

t (

the th

We shall now make use of the assumption that c, and c. are not inverses and show that M, contains all r-blocks.

We first observe that each admissible block Hc; appears in M, since M, ends with Hc,. Hence M, contains n copies of FE. It follows that M, contains each admissible block cjZ. Let B=b,---b, be an arbitrary admissible r-block. We shall show that M, contains B.

Suppose that M, does not contain B. Set b.---b,—D. Then DAH by virtue of (b). Hence D appears at most n— 2 times in M,; otherwise each admissible block c;D would appear in M,, including B. Hence Dc, does not appear in M, (or Dez, if Dc, is inadmissible). We now apply the same reasoning to Dc, (or Dez) that we have applied to B and infer that b;- - - b-c,¢; (or b,: - - byc2c,) does not appear in M,. Continuing we arrive at the conclusion that c," does not appear in M,, contrary to (b).

The condition of the lemma is accordingly sufficient.

To prove the condition necessary we suppose that c,; = c.-'. If M, were an r-covering ¢c." would appear in M,, but not in the last position, by virtue of (a). But c." cannot be continued without violating the Martin rule, or else the condition on inverses. Hence the condition is necessary, and the proof of the lemma is complete.

Theorem 11. 2 is an immediate consequence of the lemma.

If there are n generating symbols subject merely to the restriction of inverses, there are n(n —1)\*\* different admissible r-blocks so that the r-th covering index 6(") has the value

$$\theta(r) = n(n-1)^{r-1} + r - 1.$$

With this understood we shall prove the following theorem.

THEOREM 11.3. When there are n generating symbols subject merely 10

the restriction of inverses, each ergodic function w(r) is at least 0(r) and there exists an ergodic function (17) such that

(11.5) 
$$\phi(r) < \left(\frac{n-1}{n-2}\right) n(n-1)^{r-1} < \frac{n-1}{n-2} \theta(r).$$

Let H, be a minimum r-covering and let H\*, be the block obtained from H, by omitting the first r— 1 cymbols c,. The ray

$$R = H_1 H_2^* H_3^* \cdots$$

is admissible and transitive. We note in particular that H\*, is preceded by ¢' in R. For this ray ¢(1r) is at most the length of the block H,H\*,: - - H\*,, that is

$$\phi(r) \leq \sum_{m=1}^{r} n(n-1)^{m-1}$$

Hence

$$\phi(r) \leq n \left[ \frac{1 - (n-1)^r}{1 - (n-1)} \right] = \left( \frac{n-1}{n-2} \right) n \left[ (n-1)^{r-1} - \frac{1}{n-1} \right],$$

and (11.5) follows at once.

We conclude this section by proving the following theorem.

THEOREM 11.4. Jf N(1) is the number of admissible r-blocks under our general conditions of admissibility, there exists an ergodic function (1) such that

(11.6) 
$$\phi(r) < (r+1)N(r),$$

while each ergodic function is at least N(r) + r—1.

We begin by proving the following.

(a). There exists an r-covering of length less than (r+ 1)N(r).

Statement (a) is true ifr—1. For if a,,: - -,d, 1s the set of generating symbols, there exists a 1-covering of the form @n-1@n provided the symbols e; are suitably chosen. This 1-covering has the length 2n—1 <2N(1). We assume then that A, is an r-covering of length less than (r+1)N(r). We shall show how to form an (r+ 1)-covering of length less than (r + 2)N(r +1).

There are N(r) distinct r-blocks in A,r and hence at least N(r) —1 distinct (r + 1)-blocks. There remain at most

$$\mu = N(r+1) - N(r) + 1$$

cas ple

sec

of

ade

lin of

to an

of its

is

R,

R

al

0

18

a

f

(r+1)-blocks, say  $B_1, \dots, B_{\mu}$  not in A. The block

$$A_{r+1} = A_r e_1 B_1 e_2 B_2 e_3 \cdot \cdot \cdot e_{\mu} B_{\mu},$$

in which the symbols  $e_i$  are chosen so as to make  $A_{r+1}$  admissible, is an (r+1)-covering. Let  $s_i$  be the length of  $A_i$ . We see that

$$s_{r+1} = s_r + (r+2)\mu$$
.

By virtue of the hypothesis that  $s_r < (r+1)N(r)$  we infer that

(11.7) 
$$s_{r+1} < (r+1)N(r) + (r+2)[N(r+1) - N(r) + 1]$$
  
=  $(r+2)N(r+1) - N(r) + r + 2$ .

But for r > 1,

$$N(r) \ge 2^r \ge r+2,$$

so that (11.7) yields the relation

$$s_{r+1} < (r+2)N(r+1),$$

and the proof of (a) is complete.

In proving (a) we have defined r-coverings  $A_r$ ,  $r = 1, 2, \cdots$ , such that  $A_r$  is an initial block of  $A_{r+1}$ . A ray whose first  $s_r$  symbols are those of  $A_r$  for each r will satisfy (11.6). The final statement of the theorem is immediate.

12. Category and sets of transitive rays. In this section we shall determine the category of the set of transitive rays or of sets of relatively transitive rays. More particularly, we shall determine the category of various subsets of transitive rays defined by limitations on the ergodic functions. In this way we obtain an idea of the distribution of transitive rays. A similar use can be made of measure theory (cf. § 13), but the development of this phase of the theory is deferred to a later paper.

In the category theory, the space used will be the space S of admissible rays with the Baire metric. Cf. § 4. Recall that the space S is compact, perfect, and totally disconnected. Let H be a perfect subset of S. A set A is of the *first category* relative to H if it is the sum of an at most enumerable set of nowhere dense (relative to H) subsets of H. These subsets will be called the components of A. The components of A may vary from the extreme

case where they are all null to the case where they are perfect. The complement H — A of a set A of the first category is termed a residual set of the second category. Such a set is everywhere dense in H and has the power of the continuum. Cf. Hobson [1], p. 132.

Let & be a given ray. The rays obtained by deleting a finite initial block of R will be said to be based on RF, those obtained by the inverse process of adding a finite block to R will be termed extensions of R. The rays which are limit rays in the space S of the set of rays based on R will be called limit rays of R. A ray R which is a limit ray of itself will be said to be transitive relative to its limit rays. It is thereby necessary and sufficient that R be non-periodic and that every block of R appear infinitely many times in R. The limit rays of a relatively transitive ray R form a closed set H. This set is identical with its derived set since each ray based on F is a limit ray of the set. The set H is accordingly perfect. Concerning the set H we have the following theorem.

1)-

lat or te,

il] ly

n ir is

e

THEOREM 12.1. In the set H of limit rays of a relatwely transitive ray R, the rays which are transitive relative to H form a residual set in H.

Let A;,A:,- - - be an enumeration of the blocks of R. Let Ey be the subset of rays of H which contain no copy of An. The set #, is closed and contains no rays based on #. It is nowhere dense in H since the rays based on Ff are everywhere dense in H. Finally the set § of rays which are transitive relative to H is of the form

$$S = H - \Sigma E_n,$$

and the theorem follows from the definition of a residual set in H.

The above sets H, may all be null, in fact are all null if R is a subray of a non-periodic recurrent trajectory. In the case where F is transitive, that is transitive relative to the set of all admissible rays, the sets #, are never null as the following lemma shows.

LemMA 12.1. The set K of rays which exclude an admissible r-block B for which r > 2 is closed, nowhere dense, and of the power of the continuum.

It is clear that K is closed. That K is nowhere dense in S follows from the existence of a transitive ray R. For the rays based on R are everywhere dense in § and transitive. Since K is closed, it must then be nowhere dense.

It remains to prove that K is of the power of the continuum. To that end we consider the admissible rays

(12.1) 
$$\alpha^{r_1}\beta\alpha^{r_2}\beta\alpha^{r_3}\beta\cdots, \qquad r_i=2 \text{ or } 3,$$

formed from the free symbols  $\alpha$  and  $\beta$ . This set is in one-to-one correspondence with the dyadic decimals

$$. r_1 r_2 r_3 \cdot \cdot \cdot , \qquad r_i = 2 \text{ or } 3,$$

ch

tr

ci be

de

in

CO

a

(

T

r

tl

t

i

1

and hence is of the power of the continuum.

Similarly, the set

$$(12.2) \beta^{r_1} \alpha \beta^{r_2} \alpha \beta^{r_3} \cdots, r_4 = 2 or 3,$$

consists of admissible rays and is of the power of the continuum.

A ray of the form (12.1) has no 3-blocks in common with a ray of the form (12.2). Since the length of B is at least 3, it cannot appear in a ray of (12.1) and a ray of (12.2). Hence at least one of the sets (12.1) and (12.2) is contained in K. Thus K must be of the power of the continuum.

The set of non-transitive rays is of the first category. But much more than this can be said, as the following theorem shows.

THEOREM 12.2. The set  $\Sigma$  of non-transitive rays is everywhere dense in S and is the sum of countably many nowhere dense, closed sets, each of which is of the power of the continuum.

That the set  $\Sigma$  is everywhere dense follows from the fact that an arbitrary block B and a sequence A of the symbols  $\alpha$  can be combined in the form BeA to form a non-transitive ray. Rays of this form are everywhere dense in S. Let  $A_1, A_2, \cdots$  be an enumeration of admissible r-blocks with r > 2. The set  $E_n$  of rays which exclude  $A_n$  is closed, nowhere dense and of the power of the continuum, in accordance with Lemma 12.1. The set  $\Sigma$  is the sum of the sets  $E_n$ , and the proof is complete.

THEOREM 12.3. If f(n) is an arbitrary positive function of the positive integers n, the set F of transitive rays with ergodic function  $\phi(n) > f(n)$ , for all values of n, has the power of the continuum.

Let  $A_1, A_2, \cdots$  be an enumeration of admissible blocks consistent with their lengths. Let  $r_1, r_2, \cdots$  be an arbitrary sequence of positive integers and let  $c_1c_2\cdots$  be an arbitrary sequence of the symbols  $\alpha$  and  $\beta$ . We introduce the block

$$B_i = \alpha^{r_i} c_i \alpha^{r_i} e_i \Lambda_i \qquad (i = 1, 2, \cdots),$$

choosing  $e_i$  so that  $B_i$  is admissible. We then introduce the ray

 $E = B_1 b_1 B_2 b_2 \cdots,$ 

choosing the symbols  $b_i$  so that the ray E is admissible. It is clear that E is transitive.

Let  $\phi(n)$  be the ergodic function of E. We choose  $r_1$  so that  $\phi(n) > f(n)$  for n = 1, 2, 3. Let B be the initial f(4)-block of E. If  $r_2$  is chosen sufficiently large, blocks  $A_1, A_2, \dots, A_p$  entering into the definition of B will all be 1-blocks. In fact, if  $r_2$  is sufficiently large only  $A_1$  will enter into the definition of B. If  $A_i$  is a 1-block,  $e_iA_ib_i$  is a 3-block so that B cannot contain  $\beta^4$ . With  $r_2$  so chosen,  $\phi(4) > f(4)$ .

Proceeding inductively with m>2 we choose  $r_m$  so large that in the initial f(m+2)-block C of E, at most (m-1)-blocks  $A_i$  are employed. The corresponding blocks  $e_iA_ib_i$  are at most (m+1)-blocks so that  $\beta^{m+2}$  does not appear in C. Hence

(12.3) 
$$\phi(m+2) > f(m+2) \qquad (m=3,4,\cdots).$$

Thus  $\phi(n) > f(n)$  for all values of n.

ence

the

ray

ind

an

in

ch

ry

S.

et

he

ts

10

n

The above symbols  $c_i$  can be chosen arbitrarily from the set  $\alpha$ ,  $\beta$ , the  $r_i$ 's remaining fixed. For fixed  $r_i$ 's there are then as many different rays E as there are different sequences  $c_1c_2\cdots$ , that is a number equal to the power of the continuum.

The proof of the theorem is complete.

The set F of the theorem is not closed. The set of transitive rays not in F is open in the set of all transitive rays so that F is everywhere dense only if it includes all transitive rays.

THEOREM 12.4. Given an arbitrary function f(n), the set  $\omega$  of transitive rays R with ergodic functions  $\phi(n) \leq f(n)$  for n exceeding some integer dependent on R is a set of the first category.

Let  $D_m$  be the set of transitive rays for which  $\phi(n) \leq f(n)$  for n exceeding m. The set  $D_m$  is closed. But we have seen in Theorem 12.2 that the set of intransitive rays is everywhere dense. Hence  $D_m$  is nowhere dense. But  $\omega = \Sigma D_m$ , and the proof is complete.

Let H(n) be a block of minimum length  $\theta(n)$  covering all admissible *n*-blocks. We have termed  $\theta(n)$  the *n*-th covering index. As we have seen in §11, there is in general no transitive ray with ergodic function  $\phi(n) = \theta(n)$ . We have however the following theorem.

Theorem 12.5. The set G of transitive rays with ergodic function  $\phi(n)$  such that

(12.4) 
$$\lim_{n\to\infty}\inf_{\theta(n)}\frac{\phi(n)}{\theta(n)}=1,$$

where  $\theta(n)$  is the n-th covering index, is a residual set of the second category.

We begin with a proof of the following.

## (a). The set G is not empty.

To prove (a) let  $\delta_n$  be a sequence of positive constants converging to zero. We shall consider a ray of the form

po w

E

$$R = H(r_0) e_1 H(r_1) e_2 H(r_2) \cdot \cdot \cdot ,$$

where H(n) is defined as above and the symbols  $e_i$  are chosen so that R is admissible. The integers  $r_i$  are chosen as follows. Let  $r_0 = 1$ . Proceeding inductively we suppose that  $r_{n-1}$  is defined and that the block

$$H(r_0)e_1H(r_1)e_2\cdot\cdot\cdot e_{n-1}H(r_{n-1})e_n$$

has the length  $m_n$ . We then choose  $r_n$  so large that

$$\frac{\theta(r_n) + m_n}{\theta(r_n)} < 1 + \delta_n.$$

If  $\phi(n)$  is the ergodic function of the resulting ray R, it is clear that

$$\phi(r_n) \leqq \theta(r_n) + m_n,$$

since the initial block of length  $\theta(r_n) + m_n$  in R contains  $H(r_n)$  and hence all  $r_n$ -blocks. The function  $\phi(n)$  will satisfy (12.4) by virtue of (12.5), and the proof of (a) is complete.

If A is an arbitrary admissible r-block, the ray X = AeR is admissible if e is suitably chosen. Moreover the ray R and the ray X have ergodic functions  $\phi$  and  $\psi$  respectively such that

$$\theta(n) \le \psi(n) \le \phi(n) + r + 1.$$

Hence X satisfies the condition (12.4) and is in G. We conclude that the rays of G are everywhere dense.

To come to a proof of the theorem let m be a positive integer and p a rational number > 1. The rays for which the transitivity index  $\psi(m)$  satisfies the condition

$$\psi(m) > \theta(m) p$$

form a closed set D,,".\_ The intersection

$$E_{q}^{p} = D_{q}^{p} D^{p}_{q+1} D^{p}_{q+2} \cdots$$

isclosed. The complement of G is the sum of the sets H as q ranges over all positive integers and p ranges over all rational numbers > 1. But G is everywhere dense so that H" is nowhere dense, and the proof of the theorem is complete.

THEOREM 12.6. The set Z of transitive rays with ergodic functions \$(n) such that

$$\lim_{n\to\infty}\inf_{\theta(n)}\frac{\phi(n)}{\theta(n)}>1$$

is everywhere dense, has the power of the continuum, and 1s of the first category.

The set Z includes the set of transitive rays for which ¢(n) > 20(n), and so has the power of the continuum in accordance with Theorem 12.3. The set Z is a subset of the complement of the residual set G of Theorem 12. 5 and so is of the first category. It remains to show that Z is everywhere dense.

If F is a ray of Z, any ray FR' based on FR is again transitive. If the initial symbol of FR' is the (r + 1)-st symbol of R, the ergodic functions y(n) and ¢(n) of R' and R, respectively, satisfy the conditions

$$\psi(n) \geqq \phi(n) - r$$
,  $\lim_{n \to \infty} \inf \frac{\psi(n)}{\theta(n)} > 1$ .

Hence f' belongs to Z. But the rays R' based on the transitive ray PR are everywhere dense so that Z is everywhere dense as stated.

The proof of the theorem is complete.

13. Trajectories with the separation property. The results of this section will form the basis of a more extensive treatment to be presented later. No proofs will be given in this place.

Let ¢ be a trajectory involving two generating symbols « and f. By the alength (B-length) of a block B of ¢ we shall mean the number of @'s (f's) in B. The trajectory ¢ will be said to have the separation property and be of type § if the following holds.

The a-lengths of any two n-blocks of t differ by at most 1.

ig ng

ce d

if 18

a

The preceding condition implies the corresponding condition for  $\beta$ -lengths. Trajectories of type S arise in many ways. In particular let

(13.1) 
$$\frac{d^2y}{dx^2} + f(x)y = 0$$

be a differential equation in which f(x) is continuous and has the period 1. Let u(x) be a solution of (13.1) which vanishes at least once, but not identically. We are concerned with the distribution of the zeros of u(x). Without loss of generality we can suppose that none of these zeros occur at the points x = n, where n is an integer, positive, negative or zero. For the zeros of u(x) are countable, and for our purposes any transformation of the form  $\bar{x} = x + c$  is admissible. With this understood let a trajectory t be defined as follows. Let each point on the t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at which t-axis at t-axis at which t-axis at which t-axis at t-axis at which t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t-axis at t

Let  $\alpha_n(\beta_n)$  denote the  $\alpha$ -length ( $\beta$ -length) of some n-block of a trajectory t of type S. It can be shown that there exists a number  $\theta$ ,  $0 \le \theta \le 1$ , such that

$$\lim_{n\to\infty}\frac{\alpha_n}{n}=\theta,\qquad \lim_{n\to\infty}\frac{\beta_n}{n}=1-\theta.$$

The number  $\theta$  will be termed the rotation number of t. Cf. Poincaré [1].

The trajectory is not uniquely determined by the rotation number. If  $\theta$  is irrational, there are infinitely many trajectories of type S having  $\theta$  as rotation number and these trajectories are all recurrent. Thus trajectories of type S are in general recurrent. A simple exceptional example is the trajectory in which all the symbols are  $\alpha$  except for one  $\beta$ , in which case the rotation number is 1.

Given  $\theta$ ,  $0 \le \theta \le 1$ , the recurrent trajectories of type S which have  $\theta$  as rotation number form a minimal set which consists of a single periodic trajectory if and only if  $\theta$  is rational. Since all of the trajectories of one of these minimal sets have the same recurrency function, it can be denoted by  $R_{\theta}(n)$ . The behavior of  $R_{\theta}(n)$  varies widely with the choice of  $\theta$ , but in all cases

$$\lim_{n\to\infty}\inf\frac{R_{\theta}(n)}{n}\leq 4.$$

There exist irrational values of  $\theta$ , and thus non-periodic recurrent trajectories such that

$$\lim_{n\to\infty} \sup_{n\to\infty} \frac{R_{\theta}(n)}{n} \leq 6.5.$$

Qn the other hand, given an arbitrary function f(n), there exist irrational values of 6 such that Ry(n) > f(n) for infinitely many values of n.

If certain exceptional 6-sets of (Lebesgue) measure zero are excluded, R,(n) displays great regularity in its asymptotic behavior. We can state that, except for a 6-set of measure zero,

$$\lim_{n\to\infty}\sup_{n\to\infty}\frac{R_{\theta}(n)}{n}=+\infty,$$

while if c > 1, except for a 6-set of measure zero,

$$\lim_{n\to\infty}\sup_{n}\frac{R_{\theta}(n)}{n^c}\leqq 1.$$

- 14. Typical open questions. Let F be a ray of the form coc,c.- - and let ¢ be a trajectory containing F as a subray. Among the positive limit trajectories of ¢ are found one or more distinct minimal sets of trajectories. Cf. Theorem 6.1. Suppose v; of these sets are periodic trajectories, and vz of these sets general minimal sets. The number 1, is at most aleph null, and vz is at most aleph. That v. may equal aleph will be shown by an example in a later paper. The numbers v, and vz are uniquely determined by R and will be called the limit indices of R of the first and second types respectively. Our first question is as follows.
- (1). What are the limit indices of algebraic numbers, regarding decimal representations as rays? Are these rays ever transitive or recurrent? What are the answers to similar questions concerning m and e?
- (2). Let ¢ be a non-periodic recurrent trajectory. In all known examples R(n)/n fails to converge. Is this true in general ?
- (3). If ¢ is a non-periodic recurrent trajectory, R(n) = kn where k = 2. Cf. Theorem 7.5. What is the least value of k such that R(n) = kn for each hon-periodic recurrent trajectory ?
- (4). Inthe case of general admissibility certain blocks and finite sequences of blocks are prohibited. Knowing these prohibitions, is it possible to give a constructive rule for the formation of a minimum block covering all admissible t-blocks, and what is the most general such r-covering ?
- (5). Does there exist an ergodic function ¢(n) such that the ratio of \$(n) to 6(n) tends to the limit 1? Cf. Theorem 12. 5.

1. nti-

rths,

out ints (z)

Ws, l a, ry be

ory hat

of

6 on

as a-

in

se ).

- (6). Is a theorem similar to that of Oldenburger true in case the generating symbols suffer the restriction of inverses, or in the general case?
- (7). What is the most general minimal set with a given recurrency funetion K(n)? With permutation index P(n)? With P(n) and R(n) both given? These questions should be answered first when there are just two generating symbols.

These questions seem to point to an algebraic analysis. Questions more intimately connected with measure theory, or the analysis of space forms will be presented in a later paper.

THE INSTITUTE FOR ADVANCED StTupy, AND Bryn MAwrk COLLEGE.

## BIBLIOGRAPHY.

#### ARTIN, E.

1. "Ein mechanisches System mit quasiergodischen Bahnen," Abhandlungen aus dem Mathematischen Seminar der Hamburgischen Universitat, Bd. 3 (1924), pp. 170-175.

#### BEsIcovircu, A. S.

1. Almost periodic functions, Cambridge, University Press (1932).

#### BirkuHorr, G. D.

- 1. ' Quelques théorémes sur le mouvement des systémes dynamiques," Bulletin de la Société Mathématique de France, t. 40 (1912), pp. 303-323.
- 2. "Dynamical systems," American Mathematical Society Colloquium Publications, vol. 9 (New York, 1927).
- 3. "Nouvelles recherches sur les systémes dynamiques," Memoriae Pont. Acad. Scient. Novi Lyncaei (Série 3), t. 1, pp. 85-216.
- 4. "Sur le probléme restreint des trois corps" (Second Mémoire), Annali della R. Scuola Normale Superiore di Pisa (Serie II), t. 5 (1936), pp. 1-42.

#### HADAMARD, J.

1. "Les surfaces & courbure opposées et leur lignes géodésiques," Journal de Mathématiques pures et appliquées (5th series), t. 4 (1898), pp. 27-73.

#### HAUSDORFF, F.

gen-

unc-

both

two

nore

will

aux

24),

de

ons.

cad. ella

hé.

1. Mengenlehre, Leipzig, Walter de Gruyter (1927).

## HEDLUND, G. A.

- 1. "On the metrical transitivity of the geodesics on closed surfaces of constant negative curvature," Annals of Mathematics, vol. 35 (1934), pp. 787-808.
- "A metrically transitive group defined by the modular group," American Journal of Mathematics, vol. 57 (1935), pp. 668-678.
- "Two-dimensional manifolds and transitivity," Annals of Mathematics, vol. 37 (1936), pp. 534-542.

#### HILBERT, D.

 "Über Flächen von konstanter Gaussscher Krümmung," Transactions of the American Mathematical Society, vol. 2 (1901), pp. 87-99.

## Hobson, E. W.

1. The Theory of Functions of a Real Variable, Cambridge, University Press (1921).

#### KOEBE, P.

"Riemannsche Mannigfaltigkeiten und nicht euklidische Raumformen," Sitzungsberichte der Preussischen Akademie der Wissenschaften (1927), pp. 164-196; (1928), pp. 345-442; (1929), pp. 414-457; (1930), pp. 304-364, 505-541; (1931), pp. 506-534.

#### MARTIN, M. H.

- "A problem in arrangements," Bulletin of the American Mathematical Society, vol. 40 (1934), pp. 859-864.
- "The ergodic function of Birkhoff," Duke Mathematical Journal, vol. 3 (1937), pp. 248-278.

#### MORSE, M.

- "A one-to-one representation of geodesics on a surface of negative curvature," *American Journal of Mathematics*, vol. 43 (1921), pp. 33-51.
- "Recurrent geodesics on a surface of negative curvature," Transactions of the American Mathematical Society, vol. 22 (1921), pp. 84-100.
- "A fundamental class of geodesics on any closed surface of genus greater than one," Transactions of the American Mathematical Society, vol. 26 (1924), pp. 25-61.
- "Instability and transitivity," Journal de Mathématiques pures et appliquées (9th series), t. 14 (1935), pp. 49-71.

## MYRBERG, P. J.

- "Einige Anwendungen der Kettenbrüche in der Theorie der binären quadratischen Formen und der elliptischen Modulfunktionen," Annales Acad. Sc. Fennicae, t. 23 (1924).
- 2. "Ein Approximationssatz für die Fuchsschen Gruppen," Acta Mathematica, t. 57 (1931), pp. 389-409.

## NIELSEN, J.

- "Om geodaetiske Linier i lukkede Mangfoldigheder med konstant negativ Krumning," Matematisk Tidskrift B, (1925), pp. 37-44.
- "Untersuchungen zur Topologie der geschlossenen zweiseitigen Flächen," Acta Mathematica, t. 50 (1927), pp. 189-358.

## POINCARÉ, H.

1. "Sur les courbes définies par les équations différentielles," Journal de Mathématiques pures et appliquées (Série 4), t. 1 (1885), pp. 167-244.

#### ROBBINS, H. E.

 "On a class of recurrent sequences," Bulletin of the American Mathematical Society, vol. 43 (1937), pp. 413-417.